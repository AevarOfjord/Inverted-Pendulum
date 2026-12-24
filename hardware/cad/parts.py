"""Custom parts of the first rig, their assembly check and their mass properties.

Run with CadQuery installed (it is not a dependency of the controller):

    pip install cadquery
    python hardware/cad/parts.py

It writes one STEP file per part and ``mass_properties.json``, and fails if two parts
overlap where they must not.  Lengths are in millimeters.  Axes: x along the track, y up,
z out of the front face of the beam.  Origin: top front edge of the beam, middle of the track.

The outlines of purchased parts (encoders, motor, slip ring) are envelopes for the
clearance check, not drawings of those parts.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

import cadquery as cq

HERE = Path(__file__).resolve().parent
ALUMINIUM, STEEL, PLASTIC = 2.70e-6, 7.85e-6, 1.25e-6  # kg/mm^3

LINK_LENGTH = 250.0
PIVOT_Y = 45.0
TRAVEL = 750.0  # cart position where the bumpers touch
RAIL_Y = -20.0
CARRIAGE_SPACING = 90.0
PULLEY_RADIUS = 40 * 5.0 / (2 * math.pi)  # 40 teeth, 5 mm pitch
BELT_Y = -95.0
BELT_BACK = 1.13  # the belt's back runs this far outside its pitch line (HTD 5M)
PULLEY_Y = BELT_Y - BELT_BACK - PULLEY_RADIUS  # so that the belt leaves the pulley level with the clamp
BELT_Z = -11.0
MOTOR_X = 930.0
BUMPER_DEPTH = 37.0  # the encoder of joint 2 swings past, 39 mm in front of the beam


def cylinder(diameter: float, z0: float, z1: float, x: float = 0.0, y: float = 0.0) -> cq.Workplane:
    return cq.Workplane("XY", origin=(x, y, z0)).circle(diameter / 2).extrude(z1 - z0)


def box(x0: float, x1: float, y0: float, y1: float, z0: float, z1: float) -> cq.Workplane:
    return cq.Workplane("XY").box(x1 - x0, y1 - y0, z1 - z0, centered=False).translate((x0, y0, z0))


def drill(part: cq.Workplane, diameter: float, points: list[tuple[float, float]]) -> cq.Workplane:
    """Cut holes along z right through the part."""
    for x, y in points:
        part = part.cut(cylinder(diameter, -200, 200, x, y))
    return part


def ring(count: int, diameter: float, x: float = 0.0, y: float = 0.0, first_deg: float = 45.0) -> list[tuple[float, float]]:
    angles = [math.radians(first_deg + 360.0 * k / count) for k in range(count)]
    return [(x + diameter / 2 * math.cos(a), y + diameter / 2 * math.sin(a)) for a in angles]


def cart_plate() -> cq.Workplane:
    """8 mm aluminium.  Carries both rail carriages, the first joint and the belt clamp."""
    plate = box(-80, 80, -110, 78, 16, 24).edges("|Z").fillet(8)
    carriage = [
        (side * CARRIAGE_SPACING / 2 + dx, RAIL_Y + dy)
        for side in (-1, 1) for dx in (-12.5, 12.5) for dy in (-12.5, 12.5)
    ]
    plate = drill(plate, 3.4, carriage)
    plate = drill(plate, 14.0, [(0, PIVOT_Y)])                 # shaft of joint 1
    plate = drill(plate, 5.0, ring(4, 52, y=PIVOT_Y))           # M6 thread: bearing housing
    plate = drill(plate, 5.5, [(-20, -103), (0, -103), (20, -103)])  # belt clamp
    plate = drill(plate, 4.3, [(-60, 60), (60, 60), (-60, 25), (60, 25)])  # slip ring bracket, electronics
    for side in (-1, 1):
        x0, x1 = sorted((side * 12, side * 68))
        plate = plate.cut(box(x0, x1, -90, -46, 0, 40).edges("|Z").fillet(6))
    return plate


def bearing_housing() -> cq.Workplane:
    """Aluminium, turned.  Two 6000 bearings (10 x 26 x 8) for the shaft of joint 1."""
    body = cylinder(64, 24, 30, y=PIVOT_Y).union(cylinder(38, 24, 56, y=PIVOT_Y))
    body = body.cut(cylinder(22, 0, 100, y=PIVOT_Y))
    body = body.cut(cylinder(26, 24, 32, y=PIVOT_Y)).cut(cylinder(26, 48, 56, y=PIVOT_Y))
    return drill(body, 6.5, ring(4, 52, y=PIVOT_Y))


def shaft_1() -> cq.Workplane:
    """10 mm h6 steel, 6 mm bore for the wires of encoder 2, which enter through the cross hole.

    The cross hole is on the side of the shaft.  A knock on the link bends the shaft most at the
    side that faces along the link, and a hole there would let it yield.
    """
    shaft = cylinder(10, -14, 79, y=PIVOT_Y).cut(cylinder(6, -100, 100, y=PIVOT_Y))
    return shaft.cut(cq.Workplane("YZ", origin=(0, PIVOT_Y, 64)).circle(2.5).extrude(20))


def hub(shaft_diameter: float, z0: float, z1: float, y: float, wire_hole: bool) -> cq.Workplane:
    """Aluminium, turned.  Fixed to its shaft by two M4 set screws on filed flats.

    With a wire hole, the link screws sit at 45 degrees so that none of them crosses the wires.
    """
    part = cylinder(30, z0, z1, y=y).cut(cylinder(shaft_diameter, -100, 200, y=y))
    part = drill(part, 3.3, ring(4, 22, y=y, first_deg=45 if wire_hole else 0))  # M4 thread: link
    middle = (z0 + z1) / 2
    for degrees in (0, 90) if wire_hole else (45, 135):  # 0 is up, 90 is -x
        screw = cq.Workplane("XZ", origin=(0, 0, 0)).circle(1.65).extrude(-30)
        part = part.cut(screw.rotate((0, 0, 0), (0, 0, 1), degrees).translate((0, y, middle)))
    if wire_hole:
        part = part.cut(cq.Workplane("YZ", origin=(0, y, middle)).circle(2.5).extrude(20))
    return part


def link_1() -> cq.Workplane:
    """8 mm aluminium flat bar, 30 mm wide, hanging down from joint 1.

    At 6 mm a sideways knock of 50 N bent its tip by 11 mm.
    """
    end = PIVOT_Y - LINK_LENGTH
    bar = box(-15, 15, end, PIVOT_Y, 71, 79)
    bar = bar.union(cylinder(30, 71, 79, y=PIVOT_Y)).union(cylinder(36, 71, 79, y=end))
    bar = drill(bar, 10.0, [(0, PIVOT_Y)])
    bar = drill(bar, 4.3, ring(4, 22, y=PIVOT_Y))
    bar = drill(bar, 8.0, [(0, end)])
    bar = drill(bar, 3.2, ring(4, 27, y=end))
    slot = box(-7, 7, end + 40, PIVOT_Y - 40, 60, 90).edges("|Z").fillet(6)
    return bar.cut(slot)


def joint_2_housing() -> cq.Workplane:
    """Steel, turned.  Two 686 bearings (6 x 13 x 5) for the shaft of joint 2.

    Its weight is wanted: the heavier the links, the less joint friction makes them wobble.
    """
    y = PIVOT_Y - LINK_LENGTH
    body = cylinder(50, 59, 71, y=y).cut(cylinder(11, 0, 100, y=y))
    body = body.cut(cylinder(13, 59, 64, y=y)).cut(cylinder(13, 66, 71, y=y))
    return drill(body, 2.5, ring(4, 27, y=y))                   # M3 thread: link 1, encoder plate


def end_weight_1() -> cq.Workplane:
    """Steel.  Takes the place of joint 2 when the rig is built with one link."""
    y = PIVOT_Y - LINK_LENGTH
    return drill(cylinder(36, 59, 71, y=y), 2.5, ring(4, 27, y=y))


def end_weight_2() -> cq.Workplane:
    """Steel, screwed to the tip of link 2 with one M5 screw."""
    y = PIVOT_Y - 2 * LINK_LENGTH + 17
    return drill(cylinder(34, 87, 101, y=y), 4.2, [(0, y)])


def shaft_2() -> cq.Workplane:
    """6 mm h6 steel."""
    return cylinder(6, 48, 97, y=PIVOT_Y - LINK_LENGTH)


def link_2() -> cq.Workplane:
    """5 mm aluminium flat bar, 20 mm wide."""
    y = PIVOT_Y - LINK_LENGTH
    bar = box(-10, 10, y - LINK_LENGTH, y, 82, 87).union(cylinder(30, 82, 87, y=y))
    bar = drill(bar, 6.0, [(0, y)])
    bar = drill(bar, 5.3, [(0, y - LINK_LENGTH + 17)])
    return drill(bar, 4.3, ring(4, 22, y=y, first_deg=0))


CLAMP_SCREWS = [(x, z) for x in (-30, 0, 30) for z in (-22.0, 0.0)]


def drill_down(part: cq.Workplane, diameter: float, points: list[tuple[float, float]]) -> cq.Workplane:
    """Cut holes along y right through the part."""
    for x, z in points:
        part = part.cut(cq.Workplane("XZ", origin=(x, 0, z)).circle(diameter / 2).extrude(300))
    return part


def belt_clamp() -> cq.Workplane:
    """Aluminium block behind the cart plate.  Both belt ends lie against its underside."""
    block = box(-36, 36, BELT_Y, -86, -26, 16).union(box(-36, 36, -109, -86, 4, 16))
    for x in (-20, 0, 20):
        block = block.cut(cylinder(4.2, 0, 16, x, -103))        # M5 thread from the front
    return drill_down(block, 2.5, CLAMP_SCREWS)                 # M3 thread from below


def belt_clamp_plate() -> cq.Workplane:
    """Printed or milled plate that presses the belt up.  Its grooves take the belt teeth."""
    plate = box(-36, 36, BELT_Y - 9.0, BELT_Y - 2.0, -26, 3.5)
    for k in range(-7, 8):
        plate = plate.cut(cq.Workplane("XY", origin=(5.0 * k, BELT_Y - 2.0, -30)).circle(1.65).extrude(50))
    return drill_down(plate, 3.4, CLAMP_SCREWS)


def motor_plate(slotted: bool) -> cq.Workplane:
    """8 mm aluminium, behind the beam on 30 mm spacers.  The slotted one is the idler side."""
    plate = box(-55, 55, -180, -5, -78, -70).edges("|Z").fillet(8)
    if slotted:
        plate = drill(plate, 10.0, [(0, PULLEY_Y)])
        for x in (-35, 35):
            for y in (-20, -60):
                plate = plate.cut(cq.Workplane("XY", origin=(x, y, -100)).slot2D(26, 8.4).extrude(60))
        return plate
    plate = drill(plate, 20.0, [(0, PULLEY_Y)])
    plate = drill(plate, 4.3, ring(4, 40, y=PULLEY_Y))
    return drill(plate, 8.4, [(x, y) for x in (-35, 35) for y in (-20, -60)])


STAND_X = 700.0
STAND_HEIGHT = 210.0  # beam top to stand base; the plates of motor and idler reach down to 180


def countersink(part: cq.Workplane, diameter: float, points: list[tuple[float, float, float]], direction: tuple[float, float, float]) -> cq.Workplane:
    """Widen holes to 90 degree countersinks.  Each point is on the surface; direction leads into the part."""
    for point in points:
        part = part.cut(cq.Workplane(obj=cq.Solid.makeCone(diameter / 2, 0.0, diameter / 2, cq.Vector(*point), cq.Vector(*direction))))
    return part


def stand_upright() -> cq.Workplane:
    """10 mm aluminium, bolted to both slots at the back of the beam with four M8 screws."""
    plate = box(-50, 50, -STAND_HEIGHT, 0, -50, -40)
    plate = drill(plate, 8.4, [(x, y) for x in (-35, 35) for y in (-20, -60)])
    for x in (-38, 38):                                         # M6 thread from below: base
        plate = plate.cut(cq.Workplane("XZ", origin=(x, -STAND_HEIGHT, -45)).circle(2.5).extrude(-18))
    screws = [(0, 40 - STAND_HEIGHT), (0, 100 - STAND_HEIGHT)]
    plate = drill(plate, 5.5, screws)
    return countersink(plate, 11, [(x, y, -40) for x, y in screws], (0, 0, -1))


def stand_base() -> cq.Workplane:
    """10 mm aluminium, screwed to the bench behind the beam with four M8 screws."""
    y0, y1 = -STAND_HEIGHT - 10, -STAND_HEIGHT
    plate = box(-70, 70, y0, y1, -170, -40)
    holes = [(-38, -45, 6.5), (38, -45, 6.5), (0, -110, 5.5)] + [(x, z, 8.4) for x in (-58, 58) for z in (-65, -155)]
    for x, z, diameter in holes:
        plate = plate.cut(cq.Workplane("XZ", origin=(x, 0, z)).circle(diameter / 2).extrude(300))
    plate = countersink(plate, 13, [(-38, y0, -45), (38, y0, -45)], (0, 1, 0))
    return countersink(plate, 11, [(0, y0, -110)], (0, 1, 0))


def stand_gusset() -> cq.Workplane:
    """10 mm aluminium.  Keeps the upright square to the base when the cart brakes."""
    h = STAND_HEIGHT
    outline = [(-50, -h), (-150, -h), (-150, 15 - h), (-65, 130 - h), (-50, 130 - h)]
    web = cq.Workplane("YZ", origin=(-5, 0, 0)).polyline([(y, z) for z, y in outline]).close().extrude(10)
    for y in (40 - h, 100 - h):                                 # M5 thread: upright
        web = web.cut(cylinder(4.2, -66, -50, 0, y))
    return web.cut(cq.Workplane("XZ", origin=(0, -h, -110)).circle(2.1).extrude(-14))  # M5 thread: base


def bumper_bracket() -> cq.Workplane:
    """Aluminium angle on the lower front slot of the beam.  The left one is its mirror image."""
    bracket = box(0, 45, -80, -46, 0, 10).union(box(0, 12, -80, -46, 0, BUMPER_DEPTH))
    bracket = bracket.cut(cq.Workplane("YZ", origin=(0, -63, 22)).circle(3.4).extrude(12))  # M8 thread
    return drill(bracket, 8.4, [(31, -60)])


def switch_cam() -> cq.Workplane:
    """Printed or milled.  Presses the limit switch from 700 mm up to the bumper."""
    cam = box(0, 66, -69, -39, 0, 3.2).faces("<X").edges(">Z").chamfer(2.4)
    return countersink(drill(cam, 4.3, [(40, -60)]), 8.4, [(40, -60, 3.2)], (0, 0, -1))


def slip_ring_bracket() -> cq.Workplane:
    """4 mm printed plastic or aluminium, on two 40 mm spacers behind the cart plate."""
    plate = box(-68, 68, 28, 72, -28, -24).edges("|Z").fillet(6)
    plate = drill(plate, 22.3, [(0, PIVOT_Y)])
    return drill(plate, 4.3, [(-60, 60), (60, 60)])


CUSTOM = {
    # name: (shape, density, group that moves together)
    "cart_plate": (cart_plate, ALUMINIUM, "cart"),
    "bearing_housing": (bearing_housing, ALUMINIUM, "cart"),
    "belt_clamp": (belt_clamp, ALUMINIUM, "cart"),
    "belt_clamp_plate": (belt_clamp_plate, PLASTIC, "cart"),
    "slip_ring_bracket": (slip_ring_bracket, PLASTIC, "cart"),
    "shaft_1": (shaft_1, STEEL, "link_1"),
    "hub_1": (lambda: hub(10, 57, 71, PIVOT_Y, True), ALUMINIUM, "link_1"),
    "link_1": (link_1, ALUMINIUM, "link_1"),
    "end_weight_1": (end_weight_1, STEEL, "one_link"),
    "end_weight_2": (end_weight_2, STEEL, "link_2"),
    "joint_2_housing": (joint_2_housing, STEEL, "joint_2"),
    "shaft_2": (shaft_2, STEEL, "link_2"),
    "hub_2": (lambda: hub(6, 87, 97, PIVOT_Y - LINK_LENGTH, False), ALUMINIUM, "link_2"),
    "link_2": (link_2, ALUMINIUM, "link_2"),
    "motor_plate": (lambda: motor_plate(False), ALUMINIUM, "beam"),
    "idler_plate": (lambda: motor_plate(True), ALUMINIUM, "beam"),
    "stand_upright": (stand_upright, ALUMINIUM, "beam"),
    "stand_base": (stand_base, ALUMINIUM, "beam"),
    "stand_gusset": (stand_gusset, ALUMINIUM, "beam"),
    "bumper_bracket": (bumper_bracket, ALUMINIUM, "beam"),
    "switch_cam": (switch_cam, PLASTIC, "beam"),
}

# Purchased parts: mass in kg and distance below joint 1 in mm.  The AMT22 mass is from its
# data sheet, the rest are estimates to be replaced by a kitchen-scale reading.
BOUGHT_ON_LINKS = {
    "link_1": [("screws", 0.006, 0.0)],
    "joint_2": [("AMT22 encoder", 0.0157, LINK_LENGTH), ("two 686 bearings", 0.005, LINK_LENGTH), ("wires", 0.006, LINK_LENGTH / 2)],
    "link_2": [("screws", 0.006, LINK_LENGTH)],
}
BOUGHT_ON_CART = [("two MGN15H carriages", 0.18), ("two 6000 bearings", 0.038), ("encoder 1", 0.03), ("slip ring", 0.03), ("electronics and box", 0.15), ("screws", 0.06), ("belt", 0.25), ("cable chain, moving half", 0.15)]


# Where along the track the parts on the beam sit.  Stands, bumper brackets and cams come in pairs.
PLACES = {"motor_plate": MOTOR_X, "idler_plate": -MOTOR_X, "stand_upright": STAND_X, "stand_base": STAND_X, "stand_gusset": STAND_X, "bumper_bracket": TRAVEL + 112, "switch_cam": TRAVEL + 17}


def envelopes() -> dict[str, tuple[cq.Workplane, str]]:
    end = PIVOT_Y - LINK_LENGTH
    return {
        "beam": (box(-1000, 1000, -80, 0, -40, 0), "beam"),
        "rail": (box(-850, 850, RAIL_Y - 7.5, RAIL_Y + 7.5, 0, 10), "beam"),
        "carriages": (box(-74.4, 74.4, RAIL_Y - 16, RAIL_Y + 16, 4, 16).cut(box(-80, 80, RAIL_Y - 7.6, RAIL_Y + 7.6, 0, 10.1)), "cart"),
        "encoder_1": (cylinder(50, -9, 16, y=PIVOT_Y).cut(cylinder(10, -50, 50, y=PIVOT_Y)), "cart"),
        "slip_ring": (cylinder(22, -52, -24, y=PIVOT_Y), "cart"),
        "encoder_2": (cylinder(40, 39, 59, y=end).cut(cylinder(6, 0, 100, y=end)), "link_1"),
        "motor": (cylinder(92, -70, -23.5, MOTOR_X, PULLEY_Y), "beam"),
        "pulley": (cylinder(70, -23.5, 1.5, MOTOR_X, PULLEY_Y), "beam"),
        "belt_top": (box(-MOTOR_X, MOTOR_X, BELT_Y - 4.0, BELT_Y, BELT_Z - 7.5, BELT_Z + 7.5), "belt"),
        "belt_bottom": (box(-MOTOR_X, MOTOR_X, 2 * PULLEY_Y - BELT_Y, 2 * PULLEY_Y - BELT_Y + 4.0, BELT_Z - 7.5, BELT_Z + 7.5), "belt"),
        "bumpers": (box(-862, -832, -78, -48, 7, BUMPER_DEPTH).union(box(832, 862, -78, -48, 7, BUMPER_DEPTH)), "beam"),
    }


def group_properties(shapes: dict[str, cq.Workplane], group: str, joint_y: float) -> tuple[float, float, float]:
    """Return (mass, distance of the centre of mass below the joint, inertia about it) in kg and m."""
    items = []
    for name, (_, density, member) in CUSTOM.items():
        if member == group:
            solid = shapes[name].val()
            volume_inertia = cq.Shape.matrixOfInertia(solid)[2][2]
            items.append((solid.Volume() * density, joint_y - cq.Shape.centerOfMass(solid).y, volume_inertia * density))
    items += [(mass, joint_y - (PIVOT_Y - below), 0.0) for _, mass, below in BOUGHT_ON_LINKS.get(group, [])]
    mass = sum(item[0] for item in items)
    com = sum(m * d for m, d, _ in items) / mass
    inertia = sum(i + m * (d - com) ** 2 for m, d, i in items)
    return mass, com * 1e-3, inertia * 1e-6


def combine(*parts: tuple[float, float, float]) -> dict[str, float]:
    mass = sum(p[0] for p in parts)
    com = sum(p[0] * p[1] for p in parts) / mass
    inertia = sum(p[2] + p[0] * (p[1] - com) ** 2 for p in parts)
    return {"mass": round(mass, 4), "com": round(com, 4), "inertia": round(inertia, 7)}


def check_clearances(shapes: dict[str, cq.Workplane]) -> int:
    """Move cart and links through their range and fail on any overlap that is not a joint."""
    groups: dict[str, list[tuple[str, cq.Workplane]]] = {}
    for name, (_, _, group) in CUSTOM.items():
        shape = shapes[name]
        shape = shape.translate((PLACES.get(name, 0.0), 0, 0))
        if group == "one_link":
            continue  # fits inside the envelope of the joint 2 housing it replaces
        groups.setdefault("link_1" if group == "joint_2" else group, []).append((name, shape))
    for name, (shape, group) in envelopes().items():
        groups.setdefault(group, []).append((name, shape))
    # Parts that touch by design: the belt in its clamp and pulley.
    allowed = {("belt_clamp_plate", "belt_top"), ("belt_top", "pulley"), ("belt_bottom", "pulley")}
    checked = 0

    def overlap(first: list[tuple[str, cq.Workplane]], second: list[tuple[str, cq.Workplane]], where: str) -> None:
        nonlocal checked
        for name_a, a in first:
            for name_b, b in second:
                checked += 1
                volume = a.intersect(b).val()
                size = volume.Volume() if volume is not None else 0.0
                if size > 1.0 and tuple(sorted((name_a, name_b))) not in allowed:
                    raise SystemExit(f"{name_a} and {name_b} overlap by {size:.0f} mm^3 {where}")

    def turned(items: list[tuple[str, cq.Workplane]], degrees: float, y: float) -> list[tuple[str, cq.Workplane]]:
        return [(name, shape.rotate((0, y, 0), (0, y, 1), degrees)) for name, shape in items]

    for items in groups.values():  # parts that move together must fit together
        for index, item in enumerate(items):
            overlap([item], items[index + 1 :], "as assembled")
    for x in (-TRAVEL, 0.0, TRAVEL):
        moved = [(name, shape.translate((x, 0, 0))) for name, shape in groups["cart"]]
        overlap(moved, groups["beam"] + groups["belt"], f"with the cart at {x:.0f} mm")
    bumpers = [item for item in groups["beam"] if item[0] in ("bumpers", "bumper_bracket")]
    for angle_1 in range(0, 360, 15):  # joint 2 meets the bumpers before the cart does
        for x in range(500, 751, 50):
            shifted = [(name, shape.translate((x, 0, 0))) for name, shape in turned(groups["link_1"], angle_1, PIVOT_Y)]
            overlap(shifted, bumpers, f"at link 1 angle {angle_1}, cart {x} mm")
    for angle_1 in range(0, 360, 30):
        link_1_now = turned(groups["link_1"], angle_1, PIVOT_Y)
        for x in (-TRAVEL, 0.0, TRAVEL):
            shifted = [(name, shape.translate((x, 0, 0))) for name, shape in link_1_now]
            overlap(shifted, groups["beam"] + groups["belt"], f"at link 1 angle {angle_1}, cart {x:.0f} mm")
        overlap(link_1_now, groups["cart"], f"at link 1 angle {angle_1}")
    for angle_2 in range(0, 360, 15):  # relative to link 1, so one angle of link 1 covers all
        overlap(turned(groups["link_2"], angle_2, PIVOT_Y - LINK_LENGTH), groups["link_1"], f"at joint 2 angle {angle_2}")
    # Link 2 always stays in front of everything on the cart.
    front = max(shape.val().BoundingBox().zmax for name, shape in groups["cart"] + groups["beam"])
    back = min(shape.val().BoundingBox().zmin for name, shape in groups["link_2"] if name != "shaft_2")
    if back <= front:
        raise SystemExit("Link 2 does not pass in front of the cart.")
    return checked


def main() -> None:
    shapes = {name: make() for name, (make, _, _) in CUSTOM.items()}
    for name, shape in shapes.items():
        if len(shape.solids().vals()) != 1:
            raise SystemExit(f"{name} is not one solid.")
    checked = check_clearances(shapes)
    output = HERE / "step"
    output.mkdir(exist_ok=True)
    for name, shape in shapes.items():
        cq.exporters.export(shape, str(output / f"{name}.step"))

    bar = group_properties(shapes, "link_1", PIVOT_Y)
    joint = group_properties(shapes, "joint_2", PIVOT_Y)
    weight = group_properties(shapes, "one_link", PIVOT_Y)
    second = group_properties(shapes, "link_2", PIVOT_Y - LINK_LENGTH)
    cart = sum(shapes[n].val().Volume() * d for n, (_, d, g) in CUSTOM.items() if g == "cart") + sum(m for _, m in BOUGHT_ON_CART)
    result = {
        "units": "kg, m, kg m^2; com is measured from the joint, inertia is about the centre of mass",
        "cart_mass_without_motor": round(cart, 3),
        "one_link_build": [combine(bar, weight)],
        "two_link_build": [combine(bar, joint), combine(second)],
        "part_mass_kg": {n: round(s.val().Volume() * CUSTOM[n][1], 4) for n, s in shapes.items()},
    }
    (HERE / "mass_properties.json").write_text(json.dumps(result, indent=1) + "\n", encoding="utf-8")
    print(f"{checked} clearance checks passed")
    print(json.dumps(result, indent=1))


if __name__ == "__main__":
    main()
