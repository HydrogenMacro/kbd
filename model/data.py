from build123d import *

black_key_offsets: list[float | None] = [None, -2, 2, None, -3, 0, 3, None]

thin_wall_thickness = 1.6
tight_tol = 0.15

key_thickness = 2.5
key_gap = 1

white_key_width = 6.5 / 7 * IN
white_key_length = 150
white_key_height = 24

black_key_width = 12
black_key_length = 100
black_key_height = 12

keyswitch_height = 11.6
keyswitch_trigger_height = 3.6
keyswitch_trigger_cross_size = 4.1
keyswitch_trigger_cross_thickness = 1.2

keyswitch_distance_from_front_wall = 12
keycap_socket_wall_radius = 2.4

keycap_width = white_key_width - 4
keycap_length = keycap_width
keycap_thickness = 2

key_hammer_rad = 8
key_hammer_offset = -2
key_hammer_height = (
    white_key_height - key_thickness - keyswitch_height - keyswitch_trigger_height
)
key_hammer_width = 7

key_bearing_lever_len = 2
key_bearing_tol = 0.15
key_bearing_wall_thickness = 2

key_bearing_rad = 10
key_bearing_wall_thickness = 2
key_bearing_tol = 0.15

key_bearing_stake_size = 4
key_bearing_stake_length = 10
key_bearing_stake_thickness = 8

base_width = white_key_width * 7 + key_gap * 6
base_lip_len = 6
base_lip_height = 2
base_bearing_receptacle_length = (
    key_bearing_rad * 2 + key_bearing_lever_len + thin_wall_thickness
)
base_plate_key_swing_leeway = 5
base_plate_length = base_bearing_receptacle_length + 150 - base_plate_key_swing_leeway
base_plate_thickness = 1.6
base_leg_height = 10
base_leg_thickness = 3.5
base_side_wall_thickness = 2
