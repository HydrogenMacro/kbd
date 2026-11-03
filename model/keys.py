from typing import Literal

from build123d import *
from data import *
from bearing import make_bearing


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
    return Compound([key_part, key_accessories])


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
    return Compound([key_part, key_accessories])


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
    hammer_pos = Pos(
        Y=-key_length + key_thickness + keyswitch_distance_from_front_wall,
    )

    hammer_part = Part()
    if key_hammer_height > key_hammer_rad:
        hammer_part += hammer_pos * Cylinder(
            key_hammer_rad,
            key_hammer_height - key_hammer_rad,
            align=(Align.CENTER, Align.CENTER, Align.MAX),
        )
    hammer_part += (
        hammer_pos
        * Pos(0, key_hammer_offset, -key_hammer_height + key_hammer_rad)
        * (
            Sphere(key_hammer_rad)
            & Pos(Z=-key_hammer_rad)
            * Box(
                key_hammer_width,
                key_hammer_rad * 2,
                key_hammer_height,
                align=(Align.CENTER, Align.CENTER, Align.MIN),
            )
        )
    )

    # bearing
    bearing_width = key_back_width - key_bearing_wall_thickness / 2 - key_bearing_tol
    bearing_part = Pos(
        key_back_width / 2 - key_width / 2 + key_back_offset,
        key_bearing_rad + key_bearing_lever_len,
        key_thickness / 2,
    ) * make_bearing(
        width=bearing_width,
        rad=key_bearing_rad,
        lever_thickness=key_thickness,
        start_ang=-45,
        end_ang=45,
        wall_thickness=key_bearing_wall_thickness,
        tol=key_bearing_tol,
    ).rotate(
        Axis.X, 180
    )
    # bearing lever
    bearing_part += Pos(
        -(key_width - key_back_width) / 2 + key_back_offset, 0, 0
    ) * Box(
        bearing_width - 2 * key_bearing_wall_thickness - 2 * key_bearing_tol,
        key_bearing_lever_len,
        key_thickness,
        align=(Align.CENTER, Align.MIN, Align.MIN),
    )
    return Compound([hammer_part, bearing_part], label="Key Accessories")
