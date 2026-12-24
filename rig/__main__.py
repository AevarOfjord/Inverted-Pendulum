"""Command line for the rig.  Add --simulate to any command to try it without hardware."""
from __future__ import annotations

import argparse
import gc
import sys
from dataclasses import replace
from pathlib import Path
from typing import Any, List, Optional

import numpy as np

from rig import protocol
from rig.config import DEFAULT_RIG, Rig, load_rig
from rig.controller import RigController, find_joint_zero
from rig.measure import drive_cart, fit_cart, fit_swing, record_joints
from rig.run import Connection, SerialPort, StartRefusedError, prepare, save_log, swing_up


def _connect(options: argparse.Namespace, rig: Rig) -> Connection:
    if not options.simulate:
        if not options.port:
            raise SystemExit("Give --port (for example /dev/ttyACM0) or --simulate.")
        return Connection(SerialPort(options.port))
    from rig.simulated import SimulatedRig, Truth

    bare = options.command == "cart"
    swinging = options.command == "swing"
    truth = Truth(
        joint_zero=(0.7, -1.2), mass_scale=(1.0e-6, 1.0e-6) if bare else (1.0, 1.0),
        start_angles=(0.35, 0.35) if swinging else (0.0, 0.0),
    )
    port = SimulatedRig(rig, truth)
    if swinging:  # the cart is clamped for this measurement
        port.dynamics.total_mass = 1.0e6
        if options.joint == 2:
            raise SystemExit("The simulated rig can only show the swing of joint 1.")
    if bare:
        port.dynamics.joint_damping[:] = port.dynamics.joint_dry[:] = 0.0
    connection = Connection(port)
    connection.send(protocol.configure(rig))
    if not swinging:
        port.push_to_both_ends()
    return connection


def _home(connection: Connection, rig: Rig) -> None:
    report = prepare(connection, rig)
    if not report.homed:
        print("Push the cart by hand to one end until its limit switch clicks, then to the other end,")
        print("then to the middle, and let the links hang still.")
        while not report.homed:
            report = connection.next(newest=True)
    print("The track center is known.")


def _wait_until_still(connection: Connection) -> np.ndarray:
    still: List[np.ndarray] = []
    print("Waiting for the links to hang still ...")
    while len(still) < 25:
        zero = find_joint_zero(connection.next())
        still = [*still, zero] if zero is not None else []
    return np.mean(still, axis=0)


def monitor(options: argparse.Namespace, rig: Rig) -> int:
    connection = _connect(options, rig)
    prepare(connection, rig)
    count = 0
    while options.seconds is None or count < options.seconds * 50:
        report = connection.next(newest=True)
        if count % 10 == 0:
            joints = "  ".join(f"{value:+8.4f}" for value in report.joint[-1])
            print(
                f"{report.state.name:8} {report.fault.name:14} homed {'yes' if report.homed else 'no '} "
                f"cart {report.cart[-1]:+.4f} m  speed {report.cart_speed:+.3f} m/s  joints {joints} rad", flush=True,
            )
        count += 1
    return 0


def run(options: argparse.Namespace, rig: Rig) -> int:
    connection = _connect(options, rig)
    print("Preparing the controller ...")
    controller = RigController(rig, np.zeros(rig.n_links))
    _home(connection, rig)
    rest = _wait_until_still(connection)
    controller.joint_zero = np.asarray(options.zero, dtype=float) if options.zero else rest[: rig.n_links]
    if np.max(np.abs(controller.joint_zero - rest[: rig.n_links])) > 0.03:
        raise SystemExit(f"The links hang at {rest[: rig.n_links].round(4)} rad, more than 0.03 rad from --zero.")
    if not options.simulate:
        input("Stand clear, hold the emergency stop, and press Enter to start. ")
        connection = Connection(connection.port)  # forget what arrived meanwhile
        connection.port.receive()
    gc.collect()
    gc.disable()  # a collection in the middle of a swing could make an answer late
    try:
        result = swing_up(connection, controller, options.seconds or 20.0)
    except StartRefusedError as error:
        raise SystemExit(f"The microcontroller refused to start: {error}.") from error
    finally:
        gc.enable()
        connection.send(protocol.stop())
    if options.log and result.steps:
        save_log(result, controller, Path(options.log))
        print(f"Saved {options.log}")
    if result.fault or result.problem:
        print(f"Stopped early: {result.problem or result.fault.name.lower().replace('_', ' ')}.")
    print(
        f"{'Balancing' if result.balanced_at_end else 'Not balancing'} at the end; {len(result.steps)} intervals, "
        f"{result.late} late, {result.recovered} recovered."
    )
    return 0 if result.balanced_at_end else 1


def cart(options: argparse.Namespace, rig: Rig) -> int:
    print("Take the links off for this measurement.")
    bare = replace(rig, tracking_bandwidth=0.0, friction_compensation=0.0)
    connection = _connect(options, bare)
    _home(connection, bare)
    if not options.simulate:
        input("Stand clear, hold the emergency stop, and press Enter to start. ")
        connection.port.receive()
    try:
        fit = fit_cart(*drive_cart(connection, bare))
    finally:
        connection.send(protocol.stop())
    print(f"moving mass      {fit.moving_mass:.3f} kg   (the rig file gives {rig.moving_mass:.3f})")
    print(f"dry friction     {fit.dry_friction:.2f} N    (the rig file gives {rig.dry_friction:.2f})")
    print(f"viscous friction {fit.viscous_friction:.2f} N per m/s (the rig file gives {rig.viscous_friction:.2f})")
    print("Change cart_mass by the difference in moving mass, so that the total fits.")
    return 0


def swing(options: argparse.Namespace, rig: Rig) -> int:
    link = rig.links[options.joint - 1]
    moment = link["mass"] * 9.81 * link["com"]
    if options.joint == 1 and rig.n_links == 2:
        raise SystemExit("Measure joint 1 in the one-link build: use --links 1.")
    print("Clamp the cart" + (" and link 1" if options.joint == 2 else "") + ", let the link go from about 20 degrees, and wait.")
    connection = _connect(options, rig)
    prepare(connection, rig)
    times, joints = record_joints(connection, options.seconds or 12.0)
    fit = fit_swing(times, joints[:, options.joint - 1], moment)
    known = link["inertia"] + link["mass"] * link["com"] ** 2
    print(f"raw reading when hanging  {fit.zero:+.4f} rad")
    print(f"inertia about the joint   {fit.pivot_inertia:.6f} kg m^2 (the rig file gives {known:.6f})")
    print(f"inertia for the rig file  {fit.pivot_inertia - link['mass'] * link['com'] ** 2:.7f} kg m^2")
    print(f"dry friction              {fit.dry_friction:.2e} N m  (the rig file gives {link['dry_friction']:.2e})")
    print(f"damping                   {fit.damping:.2e} N m per rad/s (the rig file gives {link['damping']:.2e})")
    return 0


def benchmark(options: argparse.Namespace, rig: Rig) -> int:
    from rig.benchmark import RESULTS
    from rig.benchmark import benchmark as run_benchmark

    output = RESULTS if options.rig.resolve() == DEFAULT_RIG else RESULTS / options.rig.stem
    payload = run_benchmark(options.links, options.trials, options.first_seed, options.workers, output, options.rig.resolve())
    print(payload["summary"])
    return 0


def main(arguments: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(prog="python -m rig", description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    actions: Any = {
        "monitor": (monitor, "show the sensors, without driving the motor"),
        "swing": (swing, "measure inertia and friction of one joint from a free swing"),
        "cart": (cart, "measure mass and friction of the cart; drives the motor"),
        "run": (run, "swing up and balance; drives the motor"),
        "benchmark": (benchmark, "many simulated swing-ups with a rig that differs from its description"),
    }
    for name, (_, description) in actions.items():
        command = commands.add_parser(name, help=description, description=description)
        command.add_argument("--links", type=int, choices=(1, 2), default=1, help="links mounted on the cart")
        command.add_argument("--rig", type=Path, default=DEFAULT_RIG, help="rig description")
        if name == "benchmark":
            command.add_argument("--trials", type=int, default=50)
            command.add_argument("--first-seed", type=int, default=1000)
            command.add_argument("--workers", type=int, default=2)
            continue
        command.add_argument("--port", help="serial port of the microcontroller")
        command.add_argument("--simulate", action="store_true", help="use the simulated rig")
        command.add_argument("--seconds", type=float, help="how long to run or record")
        if name == "swing":
            command.add_argument("--joint", type=int, choices=(1, 2), default=1)
        if name == "run":
            command.add_argument("--zero", type=float, nargs="+", help="raw joint readings when hanging, from 'swing'")
            command.add_argument("--log", help="write every reading to this CSV file")
    options = parser.parse_args(arguments)
    try:
        return int(actions[options.command][0](options, load_rig(options.links, options.rig)))
    except KeyboardInterrupt:
        return 130


if __name__ == "__main__":
    sys.exit(main())
