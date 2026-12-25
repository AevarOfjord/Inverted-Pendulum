"""The three metal parts for four and five links, as STEP files for a machining service.

    pip install cadquery
    python hardware/metal/parts.py

The same shapes are in the 3D model.  Lengths in mm.  x runs along the track, y away from the
viewer, z up.  The link ends are drawn from their upper joint, the cart body from the beam.
"""
from pathlib import Path

import cadquery as cq

HERE = Path(__file__).resolve().parent
TUBE_Y = -21.0       # the tube's axis, in front of the joint
TUBE_D = 19.15       # for a 19.05 mm tube
SOCKET_D = 24.5
SEAT_D = 26.02       # 26 mm bearing, light sliding fit
LINK = 300.0


def along_y(x: float, z: float, d: float, y0: float, y1: float) -> cq.Workplane:
    """A cylinder between two y values."""
    return cq.Workplane("XZ", origin=(x, max(y0, y1), z)).circle(d / 2).extrude(abs(y1 - y0))


def along_z(x: float, y: float, d: float, z0: float, z1: float) -> cq.Workplane:
    return cq.Workplane("XY", origin=(x, y, min(z0, z1))).circle(d / 2).extrude(abs(z1 - z0))


def along_x(y: float, z: float, d: float, x0: float, x1: float) -> cq.Workplane:
    return cq.Workplane("YZ", origin=(min(x0, x1), y, z)).circle(d / 2).extrude(abs(x1 - x0))


def ring(z: float) -> list:
    """The four sensor cap screws around a bearing seat."""
    r = 16.0 * 0.5**0.5
    return [(a * r, z + b * r) for a in (-1, 1) for b in (-1, 1)]


def upper_end() -> cq.Workplane:
    part = along_y(0, 0, 40, -4, -24).union(along_z(0, TUBE_Y, SOCKET_D, -56, 0))
    part = part.cut(along_y(0, 0, 33, -4, -16)).cut(along_y(0, 0, 11, -4, -20))
    part = part.cut(along_x(-10, 10, 9, 8, 20))
    for x in (-8, 8):
        for z in (-8, 8):
            part = part.cut(along_y(x, z, 4.4, -4, -40)).cut(along_y(x, z, 8.4, -21, -40))
    part = part.cut(along_z(0, TUBE_Y, TUBE_D, -56, -20))
    for z in (-32, -46):
        part = part.cut(along_x(TUBE_Y, z, 3.3, -15, 15))
    return part


def lower_end() -> cq.Workplane:
    part = along_y(0, -LINK, 36, -12, -42).union(along_z(0, TUBE_Y, SOCKET_D, -LINK, 52 - LINK))
    part = part.cut(along_y(0, -LINK, 39.5, 0, -12))
    part = part.cut(along_y(0, -LINK, 22.5, 0, -50)).cut(along_y(0, -LINK, SEAT_D, 0, -40))
    for x, z in ring(-LINK):
        part = part.cut(along_y(x, z, 2.1, -12, -21))
    part = part.cut(along_z(0, -26, 6, -LINK - 19, -LINK - 5))
    part = part.cut(along_z(0, TUBE_Y, TUBE_D, 20 - LINK, 52 - LINK))
    for z in (32 - LINK, 46 - LINK):
        part = part.cut(along_x(TUBE_Y, z, 3.3, -15, 15))
    return part


def cart_body() -> cq.Workplane:
    part = cq.Workplane("XY").box(160, 10, 184).edges("|Y").fillet(10).translate((0, -21, -15))
    part = part.faces(">Y").edges("|Z").chamfer(5)
    part = part.union(along_y(0, 45, 50, -26, -46)).cut(along_y(0, 45, 22.5, 0, -50)).cut(along_y(0, 45, SEAT_D, 0, -44))
    for x, z in ring(45):
        part = part.cut(along_y(x, z, 2.1, -16, -25))
    part = part.cut(along_z(0, -30, 6, 55, 77))
    for x in (-57.5, -32.5, 32.5, 57.5):
        for z in (-32.5, -7.5):
            part = part.cut(along_y(x, z, 3.4, 0, -30)).cut(along_y(x, z, 7, -22, -30))
    for x in (-20, 0, 20):
        part = part.cut(along_y(x, -101, 5.5, 0, -30))
    for x, z, width, height in ((58, 52, 18.6, 22.6), (-58, 47, 21, 32)):
        part = part.cut(cq.Workplane("XY").box(width, 7, height).translate((x, -22.5, z)))
    return part


if __name__ == "__main__":
    for make in (upper_end, lower_end, cart_body):
        solid = make()
        assert solid.solids().size() == 1
        cq.exporters.export(solid, str(HERE / f"{make.__name__}.step"))
        print(make.__name__, f"{solid.val().Volume() / 1000:.1f} cm3")
