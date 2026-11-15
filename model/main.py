from build123d import *
import ocp_vscode as ocp
from copy import copy
from data import *
from keys import *


def main():
    """
    a = Part()
    (bearing, bearing_face) = make_bearing(
        width=20,
        lever_width=10,
        rad=12,
        wall_thickness=1.5,
        lever_thickness=12,
        start_ang=-70,
        end_ang=70,
        tol=.4
    )
    a += bearing
    a += extrude(bearing_face, 15)
    a = extrude(make_keyswitch_pcb_profile(), 5)
    ocp.show(a)
    export_step(a, "output/model.step")

    """
    keyswitch_part = import_step("assets/keyswitch.stp")
    keyswitch_part.label = "keyswitch"
    things = Compound([
        *[
            Pos(
                white_key_width / 2 + i * (white_key_width + key_gap),
                0,
                white_key_height - key_thickness,
            )
            * make_white_key(i)
            for i in range(7)
        ],
        *[
            Pos(
                i * (white_key_width + key_gap) + offset - key_gap / 2,
                0,
                white_key_height - key_thickness,
            )
            * make_black_key()
            for (i, offset) in enumerate(black_key_offsets)
            if offset is not None
        ],
        
        Pos(0, 0, -base_plate_thickness) * make_base(),
    ])
    """
    [
                Pos(
                    i * (white_key_width + key_gap) + white_key_width / 2,
                    -white_key_length + keyswitch_distance_from_front_wall + key_thickness,
                    -3,
                )
                * copy(keyswitch_part)
                for i in range(7)
            ],
    """
    ocp.show(things)
    export_step(things, "output/base.step")


def make_base() -> Part:
    # base plate
    plate_area = Pos(Y=base_bearing_receptacle_length) * Rectangle(
        base_width, base_plate_length, align=(Align.MIN, Align.MAX)
    )
    plate_profile = copy(plate_area)
    for i in range(7):
        plate_profile -= (
            Pos(
                i * (white_key_width + key_gap) + white_key_width / 2,
                -white_key_length + keyswitch_distance_from_front_wall + key_thickness,
            )
            * make_keyswitch_pcb_profile()
        )
    for i, black_key_offset in enumerate(black_key_offsets):
        if black_key_offset is not None:
            plate_profile -= (
                Pos(
                    (white_key_width + key_gap) * i + black_key_offset,
                    -black_key_length + keyswitch_distance_from_front_wall,
                )
                * make_keyswitch_pcb_profile()
            )
    plate_part = extrude(plate_profile.face(), base_plate_thickness)
    # legs
    plate_part += extrude(
        (plate_area - offset(plate_area, -base_leg_thickness).face()).face(),
        -base_leg_height,
    )
    # bearing receptacle
    receptacle_body_profile = Rectangle(
        base_bearing_receptacle_length,
        white_key_height,
        align=(Align.MIN, Align.MIN),
    )

    bearing_pos = Pos(key_bearing_lever_len + key_bearing_rad, white_key_height )
    receptacle_body_profile -= bearing_pos * Circle(
        key_bearing_rad, align=(Align.CENTER, Align.CENTER)
    )

    receptacle_body_profile -= bearing_pos * make_face(
        Polyline([(0, 0), (-100, 0), (-100, -100)], close=True)
    )
    receptacle_body = extrude(Plane.YZ * receptacle_body_profile.face(), base_width)
    
    key_back_widths = gen_key_back_widths()
    current_offset = 0
    for key_back_width in key_back_widths:
        receptacle_body -= Pos(
            current_offset + key_back_width / 2,
            key_bearing_lever_len + key_bearing_rad,
            white_key_height - key_thickness/2,
        ) * Box(
            key_bearing_stake_thickness + tight_tol * 2,
            key_bearing_stake_size + tight_tol * 2,
            key_bearing_rad + key_bearing_stake_length + tight_tol * 3,
            align=(Align.CENTER, Align.CENTER, Align.MAX),
        )
        current_offset += key_back_width + key_gap
        
    plate_part += receptacle_body
    return plate_part


def make_keyswitch_pcb_profile() -> Sketch:
    tol = 0.1
    profile = Circle(2 + tol)
    profile += Pos(5.08, 0) * Circle(1.7 / 2 + tol)
    profile += Pos(-5.08, 0) * Circle(1.7 / 2 + tol)
    profile += Pos(-3.81, 2.54) * Circle(1.5 / 2 + tol)
    profile += Pos(2.54, 5.08) * Circle(1.5 / 2 + tol)

    return profile


def make_keyswitch_socket() -> Part:
    cross_profile = Polyline(
        [
            (0, keyswitch_trigger_cross_size / 2),
            (keyswitch_trigger_cross_thickness / 2, keyswitch_trigger_cross_size / 2),
            (
                keyswitch_trigger_cross_thickness / 2,
                keyswitch_trigger_cross_thickness / 2,
            ),
            (keyswitch_trigger_cross_size / 2, keyswitch_trigger_cross_thickness / 2),
            (keyswitch_trigger_cross_size / 2, 0),
        ]
    )
    cross_profile += mirror(cross_profile, Plane.XZ)
    cross_profile += mirror(cross_profile, Plane.YZ)
    cross_profile = make_face(cross_profile.wires())
    socket_profile = Circle(keycap_socket_wall_radius)
    socket_profile -= cross_profile

    socket_part = extrude(socket_profile.face(), -keyswitch_trigger_height)
    return socket_part


if __name__ == "__main__":
    main()
