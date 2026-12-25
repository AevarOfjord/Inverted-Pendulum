"""A stand-in for the physical rig: the real firmware logic driving a simulated machine.

The machine is modelled here from scratch, not with the controller's own model, and it has
what the controller does not know about: dry friction, sensor steps and errors, a belt that
stretches, a motor that lags and cogs, and joint readings that arrive late or never.  Bytes go
in and out exactly as over USB and radio.
"""
from __future__ import annotations

import ctypes
import hashlib
import os
import shutil
import subprocess
import tempfile
from dataclasses import dataclass, field
from functools import cache
from pathlib import Path
from typing import List, Optional, Tuple

import numpy as np

from rig.config import MAX_LINKS, Rig

FIRMWARE = Path(__file__).resolve().parent.parent / "hardware" / "firmware"
BUILD = Path(__file__).resolve().parent.parent / "c_generated_code" / "rig_firmware"
TICK_S = 0.001
MOTOR_COUNTS = 2**12
COGS_PER_TURN = 120  # 24 slots and 40 magnets
MOTOR_SPEED_BANDWIDTH = 500.0  # rad/s, axis0.config.encoder_bandwidth on the ODrive
GRAVITY = 9.81
STICTION_SPEED = 0.005  # m/s, below which the cart friction fades to zero
BATCH = 5               # readings in one radio message
BATCH_BYTES = 22
TURN = 2**24            # steps per turn in a radio message
RADIO_DELAY_TICKS = 3   # from the last reading of a message to its arrival, all joints, both tries


@cache
def load_firmware() -> ctypes.CDLL:
    """Compile the firmware logic for this computer if needed, and load it."""
    compiler = os.environ.get("CXX") or shutil.which("c++") or shutil.which("g++") or shutil.which("clang++")
    sources = [FIRMWARE / "host_library.cpp", *sorted((FIRMWARE / "pendulum_rig").glob("*.hpp"))]
    digest = hashlib.sha256(str(compiler).encode())
    for source in sources:
        digest.update(source.read_bytes())
    path = BUILD / f"librig_{digest.hexdigest()[:16]}.so"
    if not path.exists():
        if compiler is None:
            raise RuntimeError("The simulated rig needs a C++ compiler (c++, g++ or clang++).")
        BUILD.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=BUILD) as scratch:
            built = Path(scratch) / path.name
            command = [compiler, "-std=c++11", "-O2", "-Wall", "-Wextra", "-Werror", "-fPIC", "-shared", "-o", str(built), str(sources[0])]
            result = subprocess.run(command, capture_output=True, text=True)
            if result.returncode != 0:
                raise RuntimeError(f"Compiling the firmware logic failed:\n{result.stderr}")
            os.replace(built, path)
    library = ctypes.CDLL(str(path))
    pointer, doubles, data = ctypes.c_void_p, ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_uint8)
    for name, result_type, arguments in (
        ("rig_create", pointer, []), ("rig_destroy", None, [pointer]),
        ("rig_receive", None, [pointer, ctypes.c_char_p, ctypes.c_int]),
        ("rig_radio", None, [pointer, ctypes.c_char_p, ctypes.c_int]), ("rig_block", ctypes.c_int, [pointer]),
        ("rig_tick", ctypes.c_int, [pointer, doubles, data, doubles]),
        ("rig_pack", None, [ctypes.c_int, ctypes.c_int, ctypes.POINTER(ctypes.c_int), data]),
        ("rig_telemetry", ctypes.c_int, [pointer, data]),
        ("rig_state", ctypes.c_int, [pointer]), ("rig_fault", ctypes.c_int, [pointer]),
    ):
        function = getattr(library, name)
        function.restype, function.argtypes = result_type, arguments
    return library


@dataclass
class Truth:
    """What the simulated machine is really like, as opposed to what the rig file says."""

    mass_scale: Tuple[float, ...] = (1.0,) * MAX_LINKS
    moving_mass_scale: float = 1.0
    dry_friction: Optional[float] = None               # N; None: as in the rig file
    joint_dry_friction: Optional[Tuple[float, ...]] = None  # N m
    joint_zero: Tuple[float, ...] = (0.0,) * MAX_LINKS         # rad, raw reading while the link hangs
    zero_error: Tuple[float, ...] = (0.0,) * MAX_LINKS         # rad, sensor nonlinearity near upright
    motor_lag_s: float = 0.001
    motor_angle_error: float = 0.0     # rad, repeats once per turn of the motor
    cogging: float = 0.0               # N m
    belt_stiffness_scale: float = 1.0
    clock_error_s: float = 0.0         # a joint reads its sensor this much early or late, at random
    lost_messages: float = 0.0         # share of radio messages that never arrive
    force_delay_ticks: int = 1
    start_angles: Tuple[float, ...] = (0.0,) * MAX_LINKS       # rad away from hanging, absolute
    start_position: float = 0.0


class ChainDynamics:
    """Cart and links with absolute angles from upright, written out by hand."""

    def __init__(self, rig: Rig, truth: Truth):
        n = rig.n_links
        scale = np.asarray(truth.mass_scale[:n], dtype=float)
        mass, com, length = rig.link_values("mass") * scale, rig.link_values("com"), rig.link_values("length")
        outer = np.array([mass[i + 1 :].sum() for i in range(n)])
        self.n_links = n
        self.first_moment = mass * com + outer * length
        self.coupling = np.zeros((n, n))
        for i in range(n):
            self.coupling[i, i] = rig.links[i]["inertia"] * scale[i] + mass[i] * com[i] ** 2 + outer[i] * length[i] ** 2
            for j in range(i + 1, n):
                self.coupling[i, j] = self.coupling[j, i] = length[i] * self.first_moment[j]
        self.rotor_mass = rig.rotor_mass
        self.total_mass = rig.moving_mass * truth.moving_mass_scale - self.rotor_mass + mass.sum()
        self.belt_stiffness = rig.belt_stiffness * truth.belt_stiffness_scale
        self.belt_length, self.belt_to_motor = rig.belt_length, rig.belt_to_motor
        self.cart_damping = rig.viscous_friction
        self.cart_dry = rig.dry_friction if truth.dry_friction is None else truth.dry_friction
        self.joint_damping = rig.link_values("damping")
        self.joint_dry = rig.link_values("dry_friction") if truth.joint_dry_friction is None else np.asarray(truth.joint_dry_friction[:n])

    def acceleration(self, position: np.ndarray, velocity: np.ndarray, force: float) -> np.ndarray:
        """Cart and links pulled by ``force`` in the belt."""
        n, angle, rate = self.n_links, position[1:], velocity[1:]
        sin, cos = np.sin(angle), np.cos(angle)
        mass = np.empty((n + 1, n + 1))
        mass[0, 0] = self.total_mass
        mass[0, 1:] = mass[1:, 0] = self.first_moment * cos
        difference = angle[:, None] - angle[None, :]
        mass[1:, 1:] = self.coupling * np.cos(difference)
        load = np.empty(n + 1)
        load[0] = force - self.cart_damping * velocity[0] - self.cart_dry * np.tanh(velocity[0] / STICTION_SPEED)
        load[0] += self.first_moment @ (sin * rate**2)
        load[1:] = GRAVITY * self.first_moment * sin - (self.coupling * np.sin(difference)) @ rate**2
        # Joint friction acts between neighbours, so it pushes back on the link before.
        relative = np.diff(rate, prepend=0.0)
        torque = self.joint_damping * relative + self.joint_dry * np.tanh(relative / 0.05)
        load[1:] -= torque
        load[1:-1] += torque[1:]
        return np.linalg.solve(mass, load)

    def with_motor(self, position: np.ndarray, velocity: np.ndarray, force: float) -> np.ndarray:
        """The same with the motor as the last entry, in meters of belt; ``force`` acts on its rotor."""
        near = self.belt_to_motor - position[0]  # one end of the belt goes straight to the motor, the other round
        stiffness = self.belt_stiffness * (1.0 / near + 1.0 / (self.belt_length - near))
        damping = 0.06 * np.sqrt(stiffness * self.rotor_mass)
        belt = stiffness * (position[-1] - position[0]) + damping * (velocity[-1] - velocity[0])
        return np.append(self.acceleration(position[:-1], velocity[:-1], belt), (force - belt) / self.rotor_mass)

    def step(self, position: np.ndarray, velocity: np.ndarray, force: float, dt: float) -> Tuple[np.ndarray, np.ndarray]:
        k1v = self.with_motor(position, velocity, force)
        v2 = velocity + 0.5 * dt * k1v
        k2v = self.with_motor(position + 0.5 * dt * velocity, v2, force)
        v3 = velocity + 0.5 * dt * k2v
        k3v = self.with_motor(position + 0.5 * dt * v2, v3, force)
        v4 = velocity + dt * k3v
        k4v = self.with_motor(position + dt * v3, v4, force)
        return position + dt / 6 * (velocity + 2 * v2 + 2 * v3 + v4), velocity + dt / 6 * (k1v + 2 * k2v + 2 * k3v + k4v)


@dataclass
class SimulatedRig:
    """Behaves like an open serial port.  Time moves only when ``pass_time`` is called."""

    rig: Rig
    truth: Truth = field(default_factory=Truth)
    seed: int = 0

    def __post_init__(self) -> None:
        self._library = load_firmware()
        self._core = self._library.rig_create()
        self.dynamics = ChainDynamics(self.rig, self.truth)
        n = self.rig.n_links
        self.position = np.concatenate(([self.truth.start_position], np.pi + np.asarray(self.truth.start_angles[:n], dtype=float)))
        self.velocity = np.zeros(n + 1)
        self._motor = np.array([self.truth.start_position, 0.0])  # position and speed, in meters of belt
        self.time = 0.0
        self.torque = 0.0
        self.enabled = False
        # Faults a test can inject.
        self.emergency_stop_closed = True
        self.motor_ok = True
        self.joint_ok = [True] * MAX_LINKS
        self.max_cart = 0.0
        self.max_speed = 0.0
        self.peak_power = 0.0
        self.bumper_speed = 0.0  # m/s, the hardest contact so far
        self._force = 0.0
        self._tracked_angle = self.position[0] / self.rig.pulley_radius
        self._tracked_speed = 0.0
        self._pending = [0.0] * self.truth.force_delay_ticks
        self._arriving: List[Tuple[float, bytes]] = []
        self._outgoing: List[bytes] = []
        self._block: List[np.ndarray] = []
        self._block_number = -1
        self._flying: List[Tuple[int, bytes]] = []
        self._ticks = 0
        self._buffer = (ctypes.c_uint8 * 1100)()
        self._noise = np.random.default_rng([self.seed, n, 11])

    def __del__(self) -> None:
        if getattr(self, "_core", None):
            self._library.rig_destroy(self._core)
            self._core = None

    @property
    def state(self) -> int:
        return int(self._library.rig_state(self._core))

    @property
    def fault(self) -> int:
        return int(self._library.rig_fault(self._core))

    def send(self, data: bytes, delay_s: float = 0.0) -> None:
        """Deliver bytes to the microcontroller after ``delay_s`` of simulated time."""
        self._arriving.append((self.time + delay_s, data))

    def receive(self) -> bytes:
        data = b"".join(self._outgoing)
        self._outgoing.clear()
        return data

    def joint_readings(self) -> np.ndarray:
        """What the joint sensors measure now, in rad."""
        n = self.rig.n_links
        relative = np.diff(self.position[1:], prepend=np.pi)
        # The error of a sensor changes slowly over the turn: none while hanging, full at upright.
        # Only joint 1 turns between the two; the others are straight in both.
        error = np.asarray(self.truth.zero_error[:n], dtype=float).copy()
        error[0] *= 0.5 * (1.0 - np.cos(relative[0]))
        late = self.truth.clock_error_s * self._noise.uniform(-1.0, 1.0, n) * np.diff(self.velocity[1:], prepend=0.0)
        raw = np.asarray(self.rig.joint_signs) * (relative + error + late) + np.asarray(self.truth.joint_zero[:n])
        return raw + self.rig.sensor_noise * self._noise.standard_normal(n)

    def _radio(self) -> None:
        """Read the joints for this tick; send five readings at a time, and deliver what has arrived."""
        number = self._library.rig_block(self._core)
        if number >= 0:
            self._block, self._block_number = [], number
        if self._block_number >= 0:
            self._block.append(np.round(self.joint_readings() / (2 * np.pi) * TURN).astype(np.int64) % TURN)
        if len(self._block) == BATCH:
            for link in range(self.rig.n_links):
                if not self.joint_ok[link] or self._noise.random() < self.truth.lost_messages:
                    continue
                message = (ctypes.c_uint8 * BATCH_BYTES)()
                self._library.rig_pack(link, self._block_number, (ctypes.c_int * BATCH)(*(int(row[link]) for row in self._block)), message)
                self._flying.append((self._ticks + RADIO_DELAY_TICKS, bytes(message)))
            self._block_number, self._block = -1, []
        for when, data in self._flying:
            if when <= self._ticks:
                self._library.rig_radio(self._core, data, len(data))
        self._flying = [(when, data) for when, data in self._flying if when > self._ticks]

    def _motor_speed(self, angle: float) -> float:
        """Speed from the stepped angle by a tracking loop, as the motor controller does it at 8 kHz."""
        for _ in range(8):
            dt = TICK_S / 8
            self._tracked_angle += dt * self._tracked_speed
            error = angle - self._tracked_angle
            self._tracked_angle += dt * 2 * MOTOR_SPEED_BANDWIDTH * error
            self._tracked_speed += dt * MOTOR_SPEED_BANDWIDTH**2 * error
        return self._tracked_speed

    def tick(self) -> None:
        """Advance the machine and the firmware by one millisecond."""
        due = [data for when, data in self._arriving if when <= self.time + 1e-9]
        self._arriving = [(when, data) for when, data in self._arriving if when > self.time + 1e-9]
        for data in due:
            self._library.rig_receive(self._core, data, len(data))

        self._radio()
        step = 2 * np.pi / MOTOR_COUNTS
        turned = self._motor[0] / self.rig.pulley_radius
        motor_angle = step * np.round((turned + self.truth.motor_angle_error * np.sin(turned)) / step)
        inputs = (ctypes.c_double * 2)(motor_angle, self._motor_speed(motor_angle))
        flags = (ctypes.c_uint8 * 4)(
            self.emergency_stop_closed,
            bool(self.position[0] < -self.rig.trip_position), bool(self.position[0] > self.rig.trip_position), self.motor_ok,
        )
        outputs = (ctypes.c_double * 2)()
        if self._library.rig_tick(self._core, inputs, flags, outputs):
            length = self._library.rig_telemetry(self._core, self._buffer)
            self._outgoing.append(bytes(self._buffer[:length]))
        self.torque, self.enabled = outputs[0], bool(outputs[1])

        self._pending.append(self.torque / self.rig.pulley_radius if self.enabled and self.motor_ok else 0.0)
        target = self._pending.pop(0)
        self._force += (target - self._force) * (1.0 - np.exp(-TICK_S / self.truth.motor_lag_s))
        cogging = self.truth.cogging / self.rig.pulley_radius * np.sin(COGS_PER_TURN * turned)
        position, velocity = self.dynamics.step(
            np.append(self.position, self._motor[0]), np.append(self.velocity, self._motor[1]), self._force + cogging, TICK_S,
        )
        self.position, self.velocity, self._motor = position[:-1], velocity[:-1], np.array([position[-1], velocity[-1]])
        if abs(self.position[0]) > self.rig.bumper_position:
            self.bumper_speed = max(self.bumper_speed, abs(float(self.velocity[0])))
            self.position[0] = np.copysign(self.rig.bumper_position, self.position[0])
            self.velocity[0] = 0.0
            self._motor[:] = self.position[0], 0.0
        self.max_cart = max(self.max_cart, abs(float(self.position[0])))
        self.max_speed = max(self.max_speed, abs(float(self.velocity[0])))
        self.peak_power = max(self.peak_power, abs(float(self._force * self.velocity[0])))
        self.time += TICK_S
        self._ticks += 1

    def pass_time(self, seconds: float) -> None:
        for _ in range(round(seconds / TICK_S)):
            self.tick()

    def place_cart(self, position: float) -> None:
        """Put the cart somewhere by hand, at rest."""
        self.position[0] = position
        self.velocity[:] = 0.0
        self._motor[:] = position, 0.0
        turned = position / self.rig.pulley_radius
        self._tracked_angle, self._tracked_speed = turned + self.truth.motor_angle_error * np.sin(turned), 0.0

    def push_to_both_ends(self) -> None:
        """What a person does by hand before a run, so that the firmware finds the center."""
        for target in (-self.rig.trip_position - 0.005, self.rig.trip_position + 0.005, self.truth.start_position):
            self.place_cart(target)
            self.tick()
        self.pass_time(0.05)
        self.max_cart = self.max_speed = 0.0
