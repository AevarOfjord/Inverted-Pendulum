"""Tests for the hardware side: firmware decisions, protocol, simulated rig and measurements."""
from __future__ import annotations

import ctypes
import json
import shutil
import struct
import subprocess
from dataclasses import replace
from pathlib import Path

import numpy as np
import pytest

from rig import protocol
from rig.__main__ import main
from rig.config import DEFAULT_RIG, load_rig
from rig.controller import RigController
from rig.measure import fit_cart, fit_swing
from rig.protocol import Decoder, Fault, Push, StartReply, State
from rig.run import Connection, StartRefusedError, prepare, swing_up
from rig.simulated import ChainDynamics, SimulatedRig, Truth, load_firmware
from template_simulator import Rk4Model

ROOT = Path(__file__).resolve().parent.parent


def ready_rig(n_links: int = 1, truth: Truth | None = None, home: bool = True):
    rig = load_rig(n_links)
    simulated = SimulatedRig(rig, truth or Truth())
    connection = Connection(simulated)
    prepare(connection, rig)
    if home:
        simulated.push_to_both_ends()
        connection.next(newest=True)
    return rig, simulated, connection


def start(connection: Connection):
    connection.send(protocol.start())
    while True:
        report = connection.next()
        if report.state != State.IDLE or report.start_reply != StartReply.ACCEPTED:
            return report


def push_until_stopped(connection: Connection, force_at, seconds: float = 3.0):
    """Send a force every interval, without regard for anything, until the firmware stops."""
    report = connection.next()
    for _ in range(round(seconds / 0.02)):
        if report.state != State.RUNNING:
            break
        force = force_at(report)
        gain = np.clip(force, -60.0, 60.0) / 2.5 * 0.02  # speed gained per interval, so that tracking helps
        push = Push(force, report.cart_speed + gain, report.cart_speed + 2.0 * gain)
        connection.send(protocol.plan(report.interval + 2, push, push))
        report = connection.next()
    return report


# ---- models --------------------------------------------------------------------------------------


@pytest.mark.parametrize("n_links", [1, 2])
def test_the_simulated_machine_agrees_with_the_controllers_model(n_links):
    # They were derived separately.  Damping is left out: the controller damps absolute rates.
    rig = load_rig(n_links)
    rig = replace(rig, links=tuple({**link, "damping": 0.0} for link in rig.links))
    machine = ChainDynamics(rig, Truth(dry_friction=0.0, joint_dry_friction=(0.0, 0.0)))
    model = Rk4Model(rig.controller_params())
    position, velocity = np.array([0.0, 3.0, 2.5])[: n_links + 1], np.array([0.1, 1.0, -2.0])[: n_links + 1]
    state = np.concatenate((position, velocity))
    for tick in range(200):
        force = 20.0 * np.sin(0.02 * tick)
        position, velocity = machine.step(position, velocity, force, 1e-3)
        state = model.advance(state, force, 1e-3)
    np.testing.assert_allclose(np.concatenate((position, velocity)), state, atol=1e-4)


def test_the_rig_file_matches_the_drawings():
    drawn = json.loads((ROOT / "hardware" / "cad" / "mass_properties.json").read_text())
    for n_links, build in ((1, "one_link_build"), (2, "two_link_build")):
        for link, part in zip(load_rig(n_links).links, drawn[build]):
            assert (link["mass"], link["com"], link["inertia"]) == pytest.approx((part["mass"], part["com"], part["inertia"]))


@pytest.mark.parametrize("old, new, message", [
    ("trip_position = 0.70", "trip_position = 0.60", "trip_position"),
    ("trip_speed = 2.6", "trip_speed = 1.0", "trip_speed"),
    ("joint_1_sign = 1", "joint_1_sign = 0", "signs"),
])
def test_a_bad_rig_file_is_refused(tmp_path, old, new, message):
    text = DEFAULT_RIG.read_text(encoding="utf-8")
    assert old in text
    path = tmp_path / "rig.toml"
    path.write_text(text.replace(old, new), encoding="utf-8")
    with pytest.raises(ValueError, match=message):
        load_rig(1, path)


# ---- protocol and devices ------------------------------------------------------------------------


def test_telemetry_survives_damaged_and_split_bytes():
    _, simulated, _ = ready_rig()
    simulated.receive()
    simulated.pass_time(0.1)
    stream = simulated.receive()
    frame = len(stream) // 5
    damaged = bytearray(b"\xa5noise\xa5\x5a" + stream)
    damaged[8 + 2 * frame + 100] ^= 0x40  # one bit in the third frame
    decoder = Decoder()
    reports = [report for i in range(0, len(damaged), 7) for report in decoder.feed(bytes(damaged[i : i + 7]))]
    intervals = [report.interval for report in reports]
    assert intervals == [intervals[0] + k for k in (0, 1, 3, 4)]


def test_the_firmware_ignores_a_damaged_command_and_reads_the_next():
    _, _, connection = ready_rig()
    broken = bytearray(protocol.start())
    broken[-1] ^= 1
    connection.send(bytes(broken))
    connection.next()
    assert connection.next().state == State.IDLE
    assert start(connection).state == State.RUNNING


def test_encoder_and_motor_messages_are_read_as_documented():
    library = load_firmware()
    assert library.rig_amt22_valid(0x61AB) == 1  # the example in the AMT22 data sheet
    assert not any(library.rig_amt22_valid(0x61AB ^ (1 << bit)) for bit in range(16))
    assert library.rig_amt22_valid(0x0000) == 0 and library.rig_amt22_valid(0xFFFF) == 0  # unplugged

    library.rig_unwrap.restype = ctypes.c_double
    turn = [0, 6000, 12000, 1616, 7616, 1616, 12000]
    assert library.rig_unwrap((ctypes.c_int * 7)(*turn), 7) == pytest.approx(2 * np.pi * 12000 / 16384, rel=1e-6)

    outputs = (ctypes.c_double * 4)()
    estimate = struct.pack("<ff", 1.5, -2.25)
    library.rig_odrive(0x009, (ctypes.c_uint8 * 8)(*estimate), 8, outputs)
    assert outputs[2:] == [1.5, -2.25]
    heartbeat = struct.pack("<IBBBB", 0, 8, 0, 0, 0)
    library.rig_odrive(0x001, (ctypes.c_uint8 * 8)(*heartbeat), 8, outputs)
    assert outputs[:2] == [1.0, 8.0]
    library.rig_odrive(0x001, (ctypes.c_uint8 * 8)(*struct.pack("<IBBBB", 0x800, 8, 0, 0, 0)), 8, outputs)
    assert outputs[0] == 0.0  # it reports an error


def test_the_microcontroller_program_compiles():
    compiler = shutil.which("g++") or shutil.which("clang++")
    if compiler is None:
        pytest.skip("no C++ compiler")
    subprocess.run([
        compiler, "-std=c++14", "-Wall", "-Wextra", "-Werror", "-fsyntax-only", "-I", str(ROOT / "tests" / "arduino_stubs"),
        "-x", "c++", str(ROOT / "hardware" / "firmware" / "pendulum_rig" / "pendulum_rig.ino"),
    ], check=True)


# ---- starting and stopping -----------------------------------------------------------------------


def test_start_is_refused_until_everything_is_in_order():
    rig, simulated, connection = ready_rig(home=False)
    assert start(connection).start_reply == StartReply.NOT_HOMED
    simulated.push_to_both_ends()
    simulated.position[0] = 0.2
    simulated.pass_time(0.1)
    connection.next(newest=True)
    assert start(connection).start_reply == StartReply.NOT_CENTERED
    simulated.position[0] = 0.0
    simulated.emergency_stop_closed = False
    simulated.pass_time(0.1)
    connection.next(newest=True)
    assert start(connection).start_reply == StartReply.NOT_READY


def test_a_track_of_the_wrong_length_is_not_accepted():
    rig, simulated, connection = ready_rig(home=False)
    for position in (-rig.trip_position - 0.005, 0.0):  # the second switch sticks near the middle
        simulated.position[0] = position
        simulated.tick()
    simulated.position[0] = rig.trip_position + 0.005
    connection.send(protocol.configure(replace(rig, trip_position=0.6, position_limit=0.5)))
    simulated.tick()
    assert not connection.next(newest=True).homed


@pytest.mark.parametrize("friction, delay, mass", [(3.0, 2, 1.1), (3.0, 1, 0.9), (8.0, 2, 1.1)])
@pytest.mark.parametrize("direction", [-1.0, 1.0])
def test_a_runaway_command_never_reaches_the_bumper(friction, delay, mass, direction):
    truth = Truth(dry_friction=friction, force_delay_ticks=delay, moving_mass_scale=mass, motor_lag_s=0.002)
    rig, simulated, connection = ready_rig(truth=truth)
    start(connection)
    report = push_until_stopped(connection, lambda _: direction * 1000.0)
    simulated.pass_time(1.0)
    assert report.fault in (Fault.POSITION, Fault.SPEED)
    assert simulated.state == State.FAULT and simulated.torque == 0.0
    assert simulated.bumper_speed == 0.0
    assert simulated.max_speed < rig.trip_speed + 0.3


@pytest.mark.parametrize("force", [5.0, 8.0, 12.0, 16.0, 20.0, 30.0, 45.0])
@pytest.mark.parametrize("n_links", [1, 2])
def test_a_steady_push_never_hits_the_bumper_hard(force, n_links):
    # Slower than a runaway, so only the stopping distance can catch it.  The cart is 30% heavier
    # and runs more freely than the rig file says, and the motor is slow.
    truth = Truth(dry_friction=2.0, force_delay_ticks=3, moving_mass_scale=1.3, motor_lag_s=0.003)
    _, simulated, connection = ready_rig(n_links, truth=truth)
    start(connection)
    push_until_stopped(connection, lambda _: force, seconds=5.0)
    simulated.pass_time(1.0)
    # Links that still swing can push the freed cart against the rubber, but only gently.
    assert simulated.state == State.FAULT and simulated.bumper_speed < 0.3


def test_the_cart_brakes_when_the_computer_goes_silent():
    _, simulated, connection = ready_rig()
    start(connection)
    push_until_stopped(connection, lambda _: 20.0, seconds=0.2)
    assert abs(simulated.velocity[0]) > 0.5
    simulated.pass_time(0.5)
    assert simulated.fault == Fault.HOST_SILENT and simulated.state == State.FAULT
    assert abs(simulated.velocity[0]) < 0.3 and simulated.bumper_speed == 0.0


@pytest.mark.parametrize("break_it, fault", [
    (lambda rig: setattr(rig, "emergency_stop_closed", False), Fault.EMERGENCY_STOP),
    (lambda rig: setattr(rig, "motor_ok", False), Fault.MOTOR),
    (lambda rig: setattr(rig, "joint_ok", [False, True]), Fault.JOINT_SENSOR),
])
def test_a_failure_during_a_run_stops_the_motor(break_it, fault):
    _, simulated, connection = ready_rig()
    start(connection)
    push_until_stopped(connection, lambda _: 5.0, seconds=0.1)
    break_it(simulated)
    simulated.pass_time(0.006)
    if fault != Fault.JOINT_SENSOR:
        assert not simulated.enabled  # at once, without braking first
    push_until_stopped(connection, lambda _: 5.0, seconds=0.5)
    simulated.pass_time(0.5)
    assert simulated.fault == fault and simulated.torque == 0.0 and not simulated.enabled


def test_one_late_answer_uses_the_reserve_and_a_stale_one_is_ignored():
    _, simulated, connection = ready_rig()
    report = start(connection)
    connection.send(protocol.plan(report.interval + 2, Push(3.0, 0.0, 0.1), Push(4.0, 0.1, 0.2)))
    connection.next()  # the interval in between carries no force
    connection.send(protocol.plan(report.interval + 2, Push(50.0, 0.0, 0.0), Push(50.0, 0.0, 0.0)))  # too late now
    forces = [connection.next().force for _ in range(2)]
    np.testing.assert_allclose(forces[0], 3.0)
    np.testing.assert_allclose(forces[1], 4.0)


def test_numbers_that_are_not_finite_stop_the_run():
    _, simulated, connection = ready_rig()
    report = start(connection)
    bad = Push(float("nan"), 0.0, 0.0)
    connection.send(protocol.plan(report.interval + 2, bad, bad))
    simulated.pass_time(0.5)
    assert simulated.fault == Fault.BAD_COMMAND


# ---- the whole loop ------------------------------------------------------------------------------


@pytest.mark.parametrize("n_links", [1, 2])
def test_the_simulated_rig_swings_up_and_balances(n_links):
    truth = Truth(joint_zero=(0.4, -2.0), dry_friction=7.0, mass_scale=(1.01, 0.99))
    rig, simulated, connection = ready_rig(n_links, truth)
    controller = RigController(rig, np.array(truth.joint_zero))
    result = swing_up(connection, controller, 5.0)
    assert not result.fault and not result.problem
    # The clock of the test machine decides about late answers, so only the outcome is checked.
    assert np.max(np.abs(np.sin(simulated.position[1:]))) < 0.1 and np.all(np.cos(simulated.position[1:]) > 0.9)
    assert simulated.max_cart < rig.trip_position


def test_a_refused_start_is_reported():
    rig, _, connection = ready_rig(home=False)
    controller = RigController(rig, np.zeros(1))
    with pytest.raises(StartRefusedError, match="not homed"):
        swing_up(connection, controller, 1.0)


# ---- measurements --------------------------------------------------------------------------------


def test_a_free_swing_gives_zero_inertia_and_friction():
    rig = load_rig(1)
    simulated = SimulatedRig(rig, Truth(joint_zero=(0.7, 0.0), start_angles=(0.35, 0.0)))
    simulated.dynamics.total_mass = 1.0e6  # clamped cart
    readings = []
    for _ in range(10000):
        readings.append(simulated._joint_readings()[0])
        simulated.tick()
    link = rig.links[0]
    fit = fit_swing(np.arange(10000) * 1e-3, np.array(readings), link["mass"] * 9.81 * link["com"])
    assert fit.zero == pytest.approx(0.7, abs=5e-4)
    assert fit.pivot_inertia == pytest.approx(link["inertia"] + link["mass"] * link["com"] ** 2, rel=0.01)
    assert fit.dry_friction == pytest.approx(link["dry_friction"], rel=0.15)


def test_cart_mass_and_friction_are_found():
    time = np.arange(12000) * 1e-3
    position = 0.2 * np.sin(2.5 * time) + 0.05 * np.sin(7.0 * time)
    speed = 0.5 * np.cos(2.5 * time) + 0.35 * np.cos(7.0 * time)
    acceleration = -1.25 * np.sin(2.5 * time) - 2.45 * np.sin(7.0 * time)
    force = 2.4 * acceleration + 4.0 * np.sign(speed) + 1.5 * speed
    fit = fit_cart(np.round(position / 5e-5) * 5e-5, force)
    assert fit.moving_mass == pytest.approx(2.4, rel=0.03)
    assert fit.dry_friction == pytest.approx(4.0, rel=0.05)
    assert fit.viscous_friction == pytest.approx(1.5, abs=0.3)


@pytest.mark.parametrize("arguments, expected", [
    (["monitor", "--seconds", "0.4"], "homed yes"),
    (["cart"], "moving mass"),
])
def test_the_commands_run_on_the_simulated_rig(capsys, arguments, expected):
    assert main([*arguments, "--simulate"]) == 0
    assert expected in capsys.readouterr().out


@pytest.mark.parametrize("n_links", [1, 2])
def test_benchmark_uses_the_chosen_rig_file(n_links, monkeypatch):
    import rig.__main__ as command_line
    import rig.benchmark as rig_benchmark

    chosen = DEFAULT_RIG.with_name("printed_rig.toml")
    calls = []

    def record(links, trials, first_seed, workers, output, rig_file):
        calls.append((links, output, rig_file))
        return {"summary": {}}

    monkeypatch.setattr(rig_benchmark, "benchmark", record)
    for arguments in ([], ["--rig", str(chosen)]):
        assert command_line.main(["benchmark", "--links", str(n_links), *arguments]) == 0
    assert calls == [
        (n_links, rig_benchmark.RESULTS, DEFAULT_RIG),
        (n_links, rig_benchmark.RESULTS / "printed_rig", chosen),
    ]
