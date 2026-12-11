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
keyswitch_socket_height = white_key_height - keyswitch_height - tight_tol
keyswitch_socket_wall_radius = 2.4


key_back_connector_inset_width = 4
key_back_connector_inset_thickness = 4
key_back_connector_head_thickness = 4
key_back_connector_head_height = 6

base_width = white_key_width * 7 + key_gap * 6
base_plate_back_thickness = 25
base_plate_back_height = white_key_height + 10

base_plate_key_swing_leeway = 5
base_plate_length = (
    -base_plate_key_swing_leeway + white_key_length + base_plate_back_thickness
)
base_plate_thickness = 1.6
base_leg_height = 10
base_leg_thickness = 3.5
base_side_wall_thickness = 2
