#![no_std]
#![no_main]
#![deny(
    clippy::mem_forget,
    reason = "mem::forget is generally not safe to do with esp_hal types, especially those \
    holding buffers for the duration of a data transfer."
)]
#![deny(clippy::large_stack_frames)]

use core::net::Ipv4Addr;

use anyhow::Result;
use embassy_executor::{SendSpawner, Spawner, task};
use embassy_net::tcp::TcpSocket;
use embassy_net::{
    Config as NetConfig, DhcpConfig, IpCidr, Ipv4Cidr, Runner, Stack, StackResources,
    StaticConfigV4,
};
use embassy_sync::once_lock::OnceLock;
use embassy_time::{Duration, Timer};
use esp_backtrace as _;
use esp_hal::clock::CpuClock;
use esp_hal::peripherals::{Peripherals, WIFI};
use esp_hal::rng::Rng;
use esp_hal::timer::timg::TimerGroup;
use esp_radio::wifi::ap::AccessPointConfig;
use esp_radio::wifi::{
    AccessPointStationEventInfo, Config, ControllerConfig as WifiControllerConfig, Interface,
    WifiController,
};
use firmware::conn;
use firmware::web_server::run_web_server;
use leasehund::DhcpServer;
use log::info;
use static_cell::StaticCell;

extern crate alloc;

const CONNECTIONS_MAX: usize = 1;
const L2CAP_CHANNELS_MAX: usize = 1;

esp_bootloader_esp_idf::esp_app_desc!();

#[allow(
    clippy::large_stack_frames,
    reason = "it's not unusual to allocate larger buffers etc. in main"
)]
#[esp_rtos::main]
async fn main(spawner: Spawner) -> ! {
    esp_println::logger::init_logger_from_env();

    let config = esp_hal::Config::default().with_cpu_clock(CpuClock::max());
    let peripherals = esp_hal::init(config);

    esp_alloc::heap_allocator!(#[esp_hal::ram(reclaimed)] size: 98768);
    esp_alloc::heap_allocator!(size: 64 * 1024);

    let timg0 = TimerGroup::new(peripherals.TIMG0);
    let sw_interrupt =
        esp_hal::interrupt::software::SoftwareInterruptControl::new(peripherals.SW_INTERRUPT);
    esp_rtos::start(timg0.timer0, sw_interrupt.software_interrupt0);

    info!("Embassy initialized!");

    spawner.spawn(set_up_wifi(spawner.clone()).unwrap());
    loop {
        core::future::pending::<()>().await;
    }
}

const GATEWAY_IP_ADDRESS: Ipv4Addr = Ipv4Addr::new(192, 168, 0, 1);
#[task]
async fn set_up_wifi(spawner: Spawner) {
    let (mut wifi_controller, interfaces) =
        esp_radio::wifi::new(unsafe { WIFI::steal() }, WifiControllerConfig::default()).unwrap();
    static STACK_RESOURCES: StaticCell<StackResources<1>> = StaticCell::new();
    let stack_resources = STACK_RESOURCES.init(StackResources::<1>::new());

    let (stack, runner) = embassy_net::new(
        interfaces.access_point,
        NetConfig::ipv4_static(StaticConfigV4 {
            address: Ipv4Cidr::new(GATEWAY_IP_ADDRESS, 24),
            gateway: Some(GATEWAY_IP_ADDRESS),
            dns_servers: Default::default(),
        }),
        stack_resources,
        Rng::new().random().into(),
    );

    spawner.spawn(run_net(runner).unwrap());
    spawner.spawn(handle_connections(wifi_controller).unwrap());
    spawner.spawn(run_dhcp_server(stack).unwrap());
    spawner.spawn(run_web_server(stack).unwrap());
    
    stack.wait_config_up().await;
}
#[task]
async fn handle_connections(mut wifi_controller: WifiController<'static>) {
    let _ = wifi_controller.set_config(&Config::AccessPoint(
        AccessPointConfig::default()
            .with_ssid("Abc")
            .with_password("def".into()),
    ));
    loop {
        match wifi_controller
            .wait_for_access_point_connected_event_async()
            .await
        {
            Ok(AccessPointStationEventInfo::Connected(info)) => {
                log::info!("connected {:?}", info);
            }
            Ok(AccessPointStationEventInfo::Disconnected(info)) => {
                log::info!("disconnected {:?}", info);
            }
            _ => {
                
            }
        }
    }
}

#[task]
async fn run_net(mut runner: Runner<'static, Interface<'static>>) {
    runner.run().await;
}

#[task]
async fn run_dhcp_server(stack: Stack<'static>) {
    let mut server: DhcpServer<2, 1, 1, 1> = DhcpServer::new(
        GATEWAY_IP_ADDRESS,
        Ipv4Addr::new(255, 255, 255, 0),
        GATEWAY_IP_ADDRESS,
        Ipv4Addr::new(1, 1, 1, 1),
        Ipv4Addr::new(192, 168, 1, 100),
        Ipv4Addr::new(192, 168, 1, 200),
    );
    server.run(stack).await.unwrap();
}
