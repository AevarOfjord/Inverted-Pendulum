"""Tests for the hardware side: firmware decisions, protocol, simulated rig and measurements."""
from __future__ import annotations

import ctypes
import shutil
import struct
import subprocess
from dataclasses import replace
from pathlib import Path

import numpy as np
import pytest

from pendulum.simulator import Rk4Model
from rig import protocol
from rig.__main__ import main
from rig.config import DEFAULT_RIG, load_rig
from rig.controller import RigController
from rig.measure import fit_cart, fit_swing
from rig.protocol import Decoder, Fault, StartReply, State
from rig.run import Connection, StartRefusedError, find_center, prepare, swing_up
from rig.simulated import FIRMWARE, ChainDynamics, SimulatedRig, Truth, load_firmware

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
        connection.send(protocol.plan(report.interval + 2, [force] * protocol.TICKS, force))
        report = connection.next()
    return report


# ---- models --------------------------------------------------------------------------------------


@pytest.mark.parametrize("n_links", [1, 2, 5])
def test_the_simulated_machine_agrees_with_the_controllers_model(n_links):
    # They were derived separately.  Damping is left out: the controller damps absolute rates.
    rig = load_rig(n_links)
    rig = replace(rig, links=tuple({**link, "damping": 0.0} for link in rig.links))
    truth = Truth(dry_friction=0.0, joint_dry_friction=(0.0,) * n_links)
    machine = ChainDynamics(rig, truth)
    machine.total_mass += machine.rotor_mass  # a belt that does not stretch
    model = Rk4Model(rig.controller_params())
    position, velocity = np.array([0.0, 3.0, 2.5, 2.8, 3.3, 3.1])[: n_links + 1], np.array([0.1, 1.0, -2.0, 0.5, 0.0, 1.0])[: n_links + 1]
    state = np.concatenate((position, velocity))
    n = n_links + 1

    def slope(state, force):
        return np.concatenate((state[n:], machine.acceleration(state[:n], state[n:], force)))

    expected, h = state, 1e-3
    for tick in range(200):
        force = 20.0 * np.sin(0.02 * tick)
        k1 = slope(state, force)
        k2 = slope(state + h / 2 * k1, force)
        k3 = slope(state + h / 2 * k2, force)
        state = state + h / 6 * (k1 + 2 * k2 + 2 * k3 + slope(state + h * k3, force))
        expected = model.advance(expected, force, h)
    np.testing.assert_allclose(state, expected, atol=1e-4)


def test_the_belt_stretches_as_much_as_its_stiffness_says():
    rig = load_rig(1)
    machine = ChainDynamics(rig, Truth(dry_friction=0.0))
    machine.total_mass = 1.0e6  # clamped cart
    position, velocity = np.array([0.3, np.pi, 0.3]), np.zeros(3)
    for _ in range(3000):
        position, velocity = machine.step(position, velocity, 50.0, 1e-3)
    near = rig.belt_to_motor - 0.3
    expected = 50.0 / rig.belt_stiffness * near * (rig.belt_length - near) / rig.belt_length
    assert position[-1] - position[0] == pytest.approx(expected, rel=0.02)


@pytest.mark.parametrize("old, new, message", [
    ("trip_position = 1.25", "trip_position = 1.15", "trip_position"),
    ("trip_speed = 5.5", "trip_speed = 1.0", "trip_speed"),
    ("joint_signs = [1,", "joint_signs = [0,", "signs"),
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


def test_the_joint_sensor_is_read_as_documented():
    library = load_firmware()

    def reading(angle: int, status: int = 0) -> list[int]:
        value, crc = angle << 3 | status, 0
        for byte in value.to_bytes(3, "big"):
            crc ^= byte
            for _ in range(8):
                crc = (crc << 1 ^ (0x107 if crc & 0x80 else 0)) & 0xFF if crc & 0x80 else crc << 1 & 0xFF
        return [*value.to_bytes(3, "big"), crc]

    good = reading(1234567)
    assert library.rig_mt6835((ctypes.c_uint8 * 4)(*good)) == 1234567
    for bit in range(32):  # any damaged bit is noticed
        damaged = list(good)
        damaged[bit // 8] ^= 1 << bit % 8
        assert library.rig_mt6835((ctypes.c_uint8 * 4)(*damaged)) == -1
    for status in (1, 2, 4):  # too fast, magnet too weak, voltage too low
        assert library.rig_mt6835((ctypes.c_uint8 * 4)(*reading(1234567, status))) == -1


def test_many_readings_give_the_angle_at_the_tick():
    library = load_firmware()
    rng = np.random.default_rng(1)
    turn, speed = 2**21, 2.0  # steps per microsecond, about 6 rad/s
    times = np.arange(-245.0, 250.0, 25.0)
    for angle in (100.0, turn - 3.4, 1.0e6):
        steps = np.round(angle + speed * times + rng.normal(0.0, 4.0, len(times))).astype(int) % turn
        found = library.rig_average((ctypes.c_int * len(times))(*steps), (ctypes.c_double * len(times))(*times), len(times))
        error = (found / 8 - angle + turn / 2) % turn - turn / 2
        assert abs(error) < 4.0  # below one reading's noise
    assert library.rig_average((ctypes.c_int * 3)(1, 2, 3), (ctypes.c_double * 3)(0.0, 1.0, 2.0), 3) == -1


def test_joint_angles_arrive_at_their_tick_and_do_not_jump_after_a_turn():
    truth = Truth(joint_zero=(3.1, -3.1), zero_error=(0.0, 0.0))
    _, simulated, connection = ready_rig(2, truth=truth)
    simulated.dynamics.step = lambda position, velocity, force, dt: (position + dt * np.array([0, 4.0, -6.0, 0]), velocity)
    truth_angles, tick = [], simulated.tick

    def record():
        truth_angles.append(simulated.position[1:].copy())
        tick()

    connection.next(newest=True)
    simulated.tick = record
    reports = [connection.next() for _ in range(100)]
    measured = np.concatenate([report.joint[:, :2] for report in reports])
    assert np.isfinite(measured).all()
    position = np.array(truth_angles)
    relative = np.column_stack((position[:, 0], position[:, 1] - position[:, 0]))
    np.testing.assert_allclose(np.diff(measured, axis=0), np.tile([4e-3, -10e-3], (len(measured) - 1, 1)), atol=3e-4)
    assert abs(measured[-1, 1] - measured[0, 1]) > 6 * np.pi and len(relative)


def test_a_lost_radio_message_leaves_a_gap_and_a_silent_joint_ends_the_run():
    _, simulated, connection = ready_rig(2)
    start(connection)
    radio, dropped = simulated._library.rig_radio, []

    class Library:  # loses one message of joint 2
        def __getattr__(self, name):
            return getattr(simulated_library, name)

        def rig_radio(self, core, data, length):
            if data[2] == 1 and not dropped:
                dropped.append(data)
                return
            radio(core, data, length)

    simulated_library, simulated._library = simulated._library, Library()
    reports = []
    for _ in range(4):
        report = connection.next()
        connection.send(protocol.plan(report.interval + 2, [0.0] * protocol.TICKS, 0.0))
        reports.append(report)
    missing = np.isnan(np.concatenate([report.joint[:, :2] for report in reports]))
    assert missing[:, 1].sum() == 5 and not missing[:, 0].any()
    assert reports[-1].state == State.RUNNING


def test_motor_messages_are_read_as_documented():
    library = load_firmware()
    outputs = (ctypes.c_double * 4)()
    estimate = struct.pack("<ff", 1.5, -2.25)
    library.rig_odrive(0x009, (ctypes.c_uint8 * 8)(*estimate), 8, outputs)
    assert outputs[2:] == [1.5, -2.25]
    heartbeat = struct.pack("<IBBBB", 0, 8, 0, 0, 0)
    library.rig_odrive(0x001, (ctypes.c_uint8 * 8)(*heartbeat), 8, outputs)
    assert outputs[:2] == [1.0, 8.0]
    library.rig_odrive(0x001, (ctypes.c_uint8 * 8)(*struct.pack("<IBBBB", 0x800, 8, 0, 0, 0)), 8, outputs)
    assert outputs[0] == 0.0  # it reports an error


@pytest.mark.parametrize("program", ["pendulum_rig", "joint_radio"])
def test_the_programs_compile(program):
    compiler = shutil.which("g++") or shutil.which("clang++")
    if compiler is None:
        pytest.skip("no C++ compiler")
    subprocess.run([
        compiler, "-std=c++14", "-Wall", "-Wextra", "-Werror", "-fsyntax-only", "-I", str(ROOT / "tests" / "arduino_stubs"),
        "-x", "c++", str(FIRMWARE / program / f"{program}.ino"),
    ], check=True)


def test_both_programs_have_the_same_radio_messages():
    copies = [(FIRMWARE / program / "joint_radio.hpp").read_bytes() for program in ("pendulum_rig", "joint_radio")]
    assert copies[0] == copies[1]


# ---- starting and stopping -----------------------------------------------------------------------


def test_start_is_refused_until_everything_is_in_order():
    rig, simulated, connection = ready_rig(home=False)
    assert start(connection).start_reply == StartReply.NOT_HOMED
    simulated.push_to_both_ends()
    simulated.place_cart(0.2)
    simulated.pass_time(0.1)
    connection.next(newest=True)
    assert start(connection).start_reply == StartReply.NOT_CENTERED
    simulated.place_cart(0.0)
    simulated.emergency_stop_closed = False
    simulated.pass_time(0.1)
    connection.next(newest=True)
    assert start(connection).start_reply == StartReply.NOT_READY


@pytest.mark.parametrize("n_links, place, friction", [(1, 0.4, 3.0), (5, -1.0, 1.0), (1, -1.27, 2.0), (1, 1.27, 2.0)])
def test_the_cart_finds_the_center_by_itself(n_links, place, friction):
    rig, simulated, connection = ready_rig(n_links, truth=Truth(start_position=place, dry_friction=friction), home=False)
    report = find_center(connection)
    assert report.homed and report.state == State.IDLE and not simulated.enabled
    simulated.pass_time(1.0)
    assert abs(simulated.position[0]) < 0.03 and simulated.max_speed < 0.2 and simulated.bumper_speed == 0.0
    assert abs(simulated.position[0] - connection.next(newest=True).cart[-1]) < 0.002


def begin_homing(connection: Connection, seconds: float = 1.0):
    connection.send(protocol.home(begin=True))
    for _ in range(round(seconds * 50)):
        report = connection.next()
        connection.send(protocol.home(begin=False))
    return report


def test_homing_stops_with_the_button_the_door_or_a_silent_computer():
    _, simulated, connection = ready_rig(home=False)
    assert begin_homing(connection).state == State.HOMING
    simulated.emergency_stop_closed = False
    simulated.pass_time(0.3)
    assert simulated.fault == Fault.EMERGENCY_STOP and not simulated.enabled
    with pytest.raises(StartRefusedError, match="door"):
        connection.send(protocol.clear_fault())
        find_center(connection)
    _, simulated, connection = ready_rig(home=False)
    begin_homing(connection)
    simulated.pass_time(0.5)
    assert simulated.fault == Fault.HOST_SILENT and not simulated.enabled


def test_homing_refuses_a_blocked_cart_and_a_wrong_track_length():
    _, simulated, connection = ready_rig(truth=Truth(dry_friction=30.0), home=False)
    with pytest.raises(StartRefusedError, match="position"):
        find_center(connection)
    assert not simulated.enabled
    rig, simulated, connection = ready_rig(home=False)
    connection.send(protocol.configure(replace(rig, trip_position=1.1, position_limit=1.0)))
    with pytest.raises(StartRefusedError, match="limit switch"):
        find_center(connection)


def test_a_track_of_the_wrong_length_is_not_accepted():
    rig, simulated, connection = ready_rig(home=False)
    for position in (-rig.trip_position - 0.005, 0.0):  # the second switch sticks near the middle
        simulated.place_cart(position)
        simulated.tick()
    simulated.place_cart(rig.trip_position + 0.005)
    connection.send(protocol.configure(replace(rig, trip_position=1.1, position_limit=1.0)))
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
    assert simulated.max_speed < rig.trip_speed + 0.4


@pytest.mark.parametrize("force", [5.0, 8.0, 12.0, 16.0, 20.0, 30.0, 45.0])
@pytest.mark.parametrize("n_links", [1, 5])
def test_a_steady_push_never_hits_the_bumper_hard(force, n_links):
    # Slower than a runaway, so only the stopping distance can catch it.  The cart is 30% heavier
    # and runs more freely than the rig file says, and the motor is slow.
    truth = Truth(dry_friction=2.0, force_delay_ticks=3, moving_mass_scale=1.3, motor_lag_s=0.003)
    _, simulated, connection = ready_rig(n_links, truth=truth)
    start(connection)
    push_until_stopped(connection, lambda _: force, seconds=5.0)
    simulated.pass_time(1.0)
    # Links that still swing can push the freed cart against the rubber, but only gently.
    assert simulated.state == State.FAULT and simulated.bumper_speed < 0.9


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
    (lambda rig: setattr(rig, "joint_ok", [False] * 6), Fault.JOINT_SENSOR),
])
def test_a_failure_during_a_run_stops_the_motor(break_it, fault):
    _, simulated, connection = ready_rig()
    start(connection)
    push_until_stopped(connection, lambda _: 5.0, seconds=0.1)
    break_it(simulated)
    simulated.pass_time(0.006)
    if fault == Fault.MOTOR:
        assert not simulated.enabled  # at once, without braking first
    push_until_stopped(connection, lambda _: 5.0, seconds=0.5)
    simulated.pass_time(0.5)
    assert simulated.fault == fault and simulated.torque == 0.0 and not simulated.enabled


def test_the_stop_button_brakes_before_its_relay_cuts_the_power():
    _, simulated, connection = ready_rig()
    start(connection)
    push_until_stopped(connection, lambda _: 40.0, seconds=0.2)
    assert abs(simulated.velocity[0]) > 1.0
    simulated.emergency_stop_closed = False
    simulated.pass_time(0.5)  # the relay's delay
    assert simulated.fault == Fault.EMERGENCY_STOP and abs(simulated.velocity[0]) < 0.3
    simulated.motor_ok = False
    simulated.pass_time(0.01)
    assert simulated.state == State.FAULT and not simulated.enabled


def test_one_late_answer_uses_the_reserve_and_a_stale_one_is_ignored():
    _, simulated, connection = ready_rig()
    report = start(connection)
    connection.send(protocol.plan(report.interval + 2, [3.0] * 20, 4.0))
    connection.next()  # the interval in between carries no force
    connection.send(protocol.plan(report.interval + 2, [50.0] * 20, 50.0))  # too late now
    forces = [connection.next().force for _ in range(2)]
    np.testing.assert_allclose(forces[0], 3.0)
    np.testing.assert_allclose(forces[1], 4.0)


def test_numbers_that_are_not_finite_stop_the_run():
    _, simulated, connection = ready_rig()
    report = start(connection)
    connection.send(protocol.plan(report.interval + 2, [float("nan")] * 20, 0.0))
    simulated.pass_time(0.5)
    assert simulated.fault == Fault.BAD_COMMAND


# ---- the whole loop ------------------------------------------------------------------------------


@pytest.mark.parametrize("n_links", [1, 2])
def test_the_simulated_rig_swings_up_and_balances(n_links):
    truth = Truth(joint_zero=(0.4, -2.0), dry_friction=2.5, mass_scale=(1.01, 0.99))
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
    simulated = SimulatedRig(rig, Truth(joint_zero=(0.7,), start_angles=(0.35,)))
    simulated.dynamics.total_mass = 1.0e6  # clamped cart
    readings = []
    for _ in range(10000):
        readings.append(simulated.joint_readings()[0])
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
def test_benchmark_uses_the_chosen_rig_file(n_links, monkeypatch, tmp_path):
    import rig.__main__ as command_line
    import rig.benchmark as rig_benchmark

    chosen = tmp_path / "other.toml"
    chosen.write_text(DEFAULT_RIG.read_text(encoding="utf-8"), encoding="utf-8")
    calls = []

    def record(links, trials, first_seed, workers, output, rig_file):
        calls.append((links, output, rig_file))
        return {"summary": {}}

    monkeypatch.setattr(rig_benchmark, "benchmark", record)
    for arguments in ([], ["--rig", str(chosen)]):
        assert command_line.main(["benchmark", "--links", str(n_links), *arguments]) == 0
    assert calls == [
        (n_links, rig_benchmark.RESULTS, DEFAULT_RIG),
        (n_links, rig_benchmark.RESULTS / "other", chosen),
    ]
