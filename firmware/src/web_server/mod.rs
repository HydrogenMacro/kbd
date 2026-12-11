use embassy_executor::task;
use embassy_net::{Stack, tcp::TcpSocket};
use picoserve::{
    self, KeepAlive, Router, Server, Timeouts,
    response::{Directory, File},
    routing::{self, get},
};

use crate::generated::frontend_files::FRONTEND_FILES;

#[task]
pub async fn run_web_server(stack: Stack<'static>) {
    let (mut rx_buf, mut tx_buf) = ([0; 1024], [0; 1024]);
    let tcp_socket = TcpSocket::new(stack, &mut rx_buf, &mut tx_buf);
    let router = Router::new().nest_service("/", FRONTEND_FILES);
    let mut buf = [0; 2048];
    let server = Server::new(
        &router,
        &picoserve::Config::new(Timeouts {
            start_read_request: None,
            persistent_start_read_request: None,
            read_request: None,
            write: None,
        }),
        &mut buf,
    );

    server.serve(tcp_socket);
}
fn directory_from_path() {}
