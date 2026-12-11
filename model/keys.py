from typing import Literal

from build123d import *
from data import *


def make_white_key(key: int):
    key_profile = Rectangle(
        white_key_width, white_key_length, align=(Align.CENTER, Align.MAX)
    )
    left_black_key_offset = black_key_offsets[key]
    right_black_key_offset = black_key_offsets[key + 1]
    key_back_width = white_key_width
    key_back_offset = 0
    if left_black_key_offset is not None:
        black_key_area_width = black_key_width / 2 + left_black_key_offset + key_gap / 2
        key_profile -= Pos(-white_key_width / 2, 0) * Rectangle(
            black_key_area_width,
            black_key_length + key_gap,
            align=(Align.MIN, Align.MAX),
        )
        key_back_width -= black_key_area_width
        key_back_offset = black_key_area_width

    if right_black_key_offset is not None:
        black_key_area_width = (
            black_key_width / 2 - right_black_key_offset + key_gap / 2
        )
        key_profile -= Pos(white_key_width / 2, 0) * Rectangle(
            black_key_area_width,
            black_key_length + key_gap,
            align=(Align.MAX, Align.MAX),
        )
        key_back_width -= black_key_area_width

    key_part = extrude(key_profile.face(), key_thickness)
    front_wall_profile = Pos(0, -white_key_length) * Rectangle(
        white_key_width, key_thickness, align=(Align.CENTER, Align.MIN)
    )

    # front wall
    key_part += extrude(
        front_wall_profile, white_key_height - key_thickness, dir=Vector(0, 0, -1)
    )
    key_accessories = make_key_accessories("white", key_back_width, key_back_offset)
    key_part += key_accessories
    return key_part


def gen_white_key_back_widths() -> list[float]:
    back_widths = []
    for i in range(7):
        white_key_back_width = white_key_width
        left_offset = black_key_offsets[i]
        right_offset = black_key_offsets[i + 1]

        if left_offset is not None:
            back_widths.append(black_key_width)
            white_key_back_width -= black_key_width / 2 + left_offset + key_gap / 2
        if right_offset is not None:
            white_key_back_width -= black_key_width / 2 - right_offset + key_gap / 2
        back_widths.append(white_key_back_width)
    return back_widths


def make_black_key():
    base_profile = Rectangle(
        black_key_width, black_key_length, align=(Align.CENTER, Align.MAX)
    )
    base_wall_profile = base_profile - Pos(Y=-key_thickness) * Rectangle(
        black_key_width - key_thickness * 2,
        black_key_length - key_thickness * 2,
        align=(Align.CENTER, Align.MAX),
    )
    taper = 1

    top_profile_pos = Pos(0, 0, black_key_height)
    top_profile = Rectangle(
        black_key_width - taper * 2,
        black_key_length - taper,
        align=(Align.CENTER, Align.MAX),
    )
    top_wall_profile = top_profile - Pos(Y=-key_thickness) * Rectangle(
        black_key_width - taper * 2 - key_thickness * 2,
        black_key_length - taper - key_thickness * 2,
        align=(Align.CENTER, Align.MAX),
    )
    # walls
    key_part = loft(
        [base_wall_profile.face(), top_profile_pos * top_wall_profile.face()]
    )
    # top surface
    key_part += top_profile_pos * extrude(top_profile, -key_thickness)
    # base surface
    key_part += extrude(top_profile, key_thickness)

    key_accessories = make_key_accessories("black", black_key_width)
    key_part += key_accessories
    return key_part


def make_key_accessories(
    key_type: Literal["white", "black"],
    key_back_width: float,
    key_back_offset: float = 0,
) -> Compound:
    # hammer to strike keycap
    if key_type == "white":
        key_length = white_key_length
        key_width = white_key_width
    else:
        key_length = black_key_length
        key_width = black_key_width
    keyswitch_socket_pos = Pos(
        Y=-key_length + key_thickness + keyswitch_distance_from_front_wall,
    )

    keyswitch_socket_part = extrude(
        keyswitch_socket_pos * make_keyswitch_socket(), -keyswitch_socket_height
    )

    return Compound([keyswitch_socket_part])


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
    socket_profile = Circle(keyswitch_socket_wall_radius)
    socket_profile -= cross_profile

    socket_part = extrude(socket_profile.face(), -keyswitch_trigger_height)
    return socket_part
