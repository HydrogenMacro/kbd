from build123d import *
import ocp_vscode as ocp
from copy import copy
from keys import *
from data import *


def main():
    keyswitch_part = import_step("assets/keyswitch.stp")
    keyswitch_part.label = "keyswitch"
    things = Compound(
        [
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
            *[
                Pos(
                    i * (white_key_width + key_gap) + white_key_width / 2,
                    -white_key_length
                    + keyswitch_distance_from_front_wall
                    + key_thickness,
                    -3,
                )
                * copy(keyswitch_part)
                for i in range(7)
            ],
            Pos(0, 0, -base_plate_thickness) * make_base(),
        ]
    )
    ocp.show(things)
    _ = export_step(things, "output/base.step")


def make_base() -> Part:
    # base plate
    plate_area = Pos(Y=0) * Rectangle(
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
    receptacle_body_profile = Rectangle(base_width)

    receptacle_body = extrude(receptacle_body_profile, 10)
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


if __name__ == "__main__":
    main()
