from build123d import *

def make_bearing(
    width: float,
    rad: float,
    wall_thickness: float,
    start_ang: float,
    end_ang: float,
    lever_thickness: float,
    tol=1.5,
    ang_tol=2,
) -> Compound:
    lever_width = width - (wall_thickness + tol) * 2 
    shell_part = Cylinder(rad, width).rotate(Axis.Y, 90)
    shell_part -= Cylinder(rad - wall_thickness, width - wall_thickness * 2).rotate(Axis.Y, 90)
    ang_sketch_l1 = PolarLine((0, 0), 10 * rad, start_ang)
    ang_sketch_l2 = PolarLine((0, 0), 10 * rad, end_ang)
    ang_sketch = make_face(
        [
            ang_sketch_l1,
            ang_sketch_l2,
            Line(ang_sketch_l1 @ 1, ang_sketch_l2 @ 1),
        ]
    )
    shell_part -= extrude(
        Plane.YZ * ang_sketch, amount=lever_width / 2 + tol, both=True
    )
    lever_part = Cylinder(rad - wall_thickness - tol, width - wall_thickness * 2 - tol * 2).rotate(Axis.Y, 90)
    lever_part_angle = (end_ang + start_ang) / 2
    lever_part += Box(
        lever_width, rad, lever_thickness, align=(Align.CENTER, Align.MIN, Align.CENTER)
    ).rotate(Axis.X, lever_part_angle)

    shell_part.label = "shell"
    lever_part.label = "lever"

    lever_mate_pos = Vector(0, rad, 0).rotate(Axis.X, lever_part_angle)

    bearing_assembly = Compound(
        label="bearing",
        children=[shell_part, lever_part],
    )
    
    return bearing_assembly
