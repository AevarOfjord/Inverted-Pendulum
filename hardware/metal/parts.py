"""The metal parts for four and five links, as STEP files for a machining service.

    pip install cadquery
    python hardware/metal/parts.py

The same shapes are in the 3D model.  Lengths in mm.  x runs along the track, y away from the
viewer, z up.  The link ends are drawn from their upper joint, the cart body from the beam.
Joints near the cart carry more, so their shafts and bearings are larger.  Parts are numbered as in a
build with five links.  Four links leave out link 1 and use cart_body_four.
"""
from pathlib import Path
from typing import NamedTuple

import cadquery as cq

HERE = Path(__file__).resolve().parent
TUBE_Y = -21.0       # the tube's axis, in front of the joint
LINK = 300.0


class Joint(NamedTuple):
    shaft: float        # diameter
    outer: float        # bearing outside
    width: float        # bearing width
    gap: float          # between the two bearings
    groove: float       # for the retaining ring behind the front bearing
    screw: int          # thread in the front end of the shaft

    @property
    def depth(self) -> float:
        """From the front of the housing to its back."""
        return 2 + 2 * self.width + self.gap


JOINTS = {
    1: Joint(17, 40, 12, 28, 16.2, 5),   # bearing 6203
    2: Joint(15, 35, 11, 19, 14.3, 5),   # 6202
    3: Joint(12, 32, 10, 14, 11.5, 5),   # 6201
    4: Joint(10, 26, 8, 12, 9.6, 4),     # 6000, also for joint 5
}
TUBES = {1: 25.4, 2: 19.05, 3: 19.05, 4: 19.05}


def along_y(x: float, z: float, d: float, y0: float, y1: float) -> cq.Workplane:
    """A cylinder between two y values."""
    return cq.Workplane("XZ", origin=(x, max(y0, y1), z)).circle(d / 2).extrude(abs(y1 - y0))


def along_z(x: float, y: float, d: float, z0: float, z1: float) -> cq.Workplane:
    return cq.Workplane("XY", origin=(x, y, min(z0, z1))).circle(d / 2).extrude(abs(z1 - z0))


def along_x(y: float, z: float, d: float, x0: float, x1: float) -> cq.Workplane:
    return cq.Workplane("YZ", origin=(min(x0, x1), y, z)).circle(d / 2).extrude(abs(x1 - x0))


def seat(part: cq.Workplane, joint: Joint, z: float, front: float) -> cq.Workplane:
    """Cut the bearing seat, open at the back, and the four holes for the sensor cap."""
    back = front + joint.depth
    part = part.cut(along_y(0, z, joint.outer - 3.5, front - 1, back + 1))
    part = part.cut(along_y(0, z, joint.outer + 0.02, front + 2, back + 1))
    r = (joint.outer + 6) / 2 * 0.5**0.5
    for a in (-1, 1):
        for b in (-1, 1):
            part = part.cut(along_y(a * r, z + b * r, 2.1, back - 9, back + 1))
    return part


def upper_end(link: int) -> cq.Workplane:
    joint, tube = JOINTS[link], TUBES[link]
    screw_z = round(joint.shaft / 2 + 4.6, 1)
    radius = round(screw_z + 5.2, 1)
    part = along_y(0, 0, 2 * radius, -4, -24)
    part = part.union(along_z(0, TUBE_Y, tube + 5.4, -56, -4 if link == 1 else 0))
    part = part.cut(along_y(0, 0, joint.shaft + 0.02, 0, -24)).cut(along_y(0, 0, joint.shaft + 6, -24, -50))
    part = part.cut(cq.Workplane("XY").box(1.5, 24, radius + 2, centered=(True, False, False)).translate((0, -25, 0)))
    for y in (-9, -19):  # M4, threaded on the far side of the slit
        part = part.cut(along_x(y, screw_z, 4.3, 0, 30)).cut(along_x(y, screw_z, 7.6, 7, 30))
        part = part.cut(along_x(y, screw_z, 3.3, -30, 0))
    part = part.cut(along_z(0, TUBE_Y, tube + 0.1, -60, -20))
    for z in (-32, -46):
        part = part.cut(along_x(TUBE_Y, z, 3.3, -30, 30))
    return part


def lower_end(link: int) -> cq.Workplane:
    joint, tube = JOINTS[link + 1], TUBES[link]
    front = -12 - joint.depth
    part = along_y(0, -LINK, joint.outer + (13 if link == 1 else 10), -12, front)
    part = part.union(along_z(0, TUBE_Y, tube + 5.4, -LINK, 56 - LINK))
    part = part.cut(along_y(0, -LINK, joint.outer + 13.5, -12, 10))
    part = seat(part, joint, -LINK, front)
    part = part.cut(along_z(0, TUBE_Y, tube + 0.1, 24 - LINK, 60 - LINK))
    for z in (35 - LINK, 49 - LINK):
        part = part.cut(along_x(TUBE_Y, z, 3.3, -30, 30))
    return part


def cart_body(joint: Joint) -> cq.Workplane:
    front = -46.0
    part = cq.Workplane("XY").box(160, 10, 184).edges("|Y").fillet(10).translate((0, -21, -15))
    part = part.faces(">Y").edges("|Z").chamfer(5)
    # These ears reach the buffers before the lower carriages come to the ends of their rail.
    part = part.union(cq.Workplane("XY").box(200, 10, 40).edges("|Y").fillet(5).translate((0, -21, -60)))
    part = part.union(along_y(0, 45, joint.outer + 12, front, front + joint.depth))
    part = seat(part, joint, 45, front)
    for x in (-57.5, -32.5, 32.5, 57.5):
        for z in (-72.5, -47.5, -32.5, -7.5):
            part = part.cut(along_y(x, z, 3.4, 0, -30)).cut(along_y(x, z, 7, -22, -30))
    for x in (-20, 0, 20):
        part = part.cut(along_y(x, -101, 5.5, 0, -30))
    for z in (34, 70):
        part = part.cut(along_y(-54, z, 2.5, 0, -30))
    return part


def shaft(number: int) -> cq.Workplane:
    joint = JOINTS[number]
    part = along_y(0, 0, joint.shaft, -24, joint.depth)
    ring = 2 + joint.width
    part = part.cut(along_y(0, 0, 40, ring, ring + 1.1).cut(along_y(0, 0, joint.groove, ring, ring + 1.1)))
    return part.cut(along_y(0, 0, joint.screw - 0.8, -24, -11))


PARTS = {
    "cart_body": cart_body(JOINTS[1]),
    "cart_body_four": cart_body(JOINTS[2]),      # four links start at joint 2
    **{f"upper_{n}": upper_end(n) for n in (1, 2, 3, 4)},
    **{f"lower_{n}": lower_end(n) for n in (1, 2, 3)},
    **{f"shaft_{n}": shaft(n) for n in (1, 2, 3, 4)},
}

if __name__ == "__main__":
    for name, shape in PARTS.items():
        cq.exporters.export(shape, str(HERE / f"{name}.step"))
        print(f"{name}: {shape.val().Volume() / 1000:.1f} cm3")
