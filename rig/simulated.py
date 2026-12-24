"""A stand-in for the physical rig: the real firmware logic driving a simulated machine.

The machine is modelled here from scratch, not with the controller's own model, and it has
what the controller does not know about: dry friction, encoder steps, encoder zero errors, a
motor that lags and belt-side limits.  Bytes go in and out exactly as over USB.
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

from rig.config import Rig

FIRMWARE = Path(__file__).resolve().parent.parent / "hardware" / "firmware"
BUILD = Path(__file__).resolve().parent.parent / "c_generated_code" / "rig_firmware"
TICK_S = 0.001
JOINT_1_COUNTS = 20000        # 5000 lines, four edges each
JOINT_2_COUNTS = 2**14
MOTOR_COUNTS = 2**12
MOTOR_SPEED_BANDWIDTH = 500.0  # rad/s, axis0.config.encoder_bandwidth on the ODrive
GRAVITY = 9.81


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
        ("rig_tick", ctypes.c_int, [pointer, doubles, data, doubles]),
        ("rig_telemetry", ctypes.c_int, [pointer, data]),
        ("rig_state", ctypes.c_int, [pointer]), ("rig_fault", ctypes.c_int, [pointer]),
    ):
        function = getattr(library, name)
        function.restype, function.argtypes = result_type, arguments
    return library


@dataclass
class Truth:
    """What the simulated machine is really like, as opposed to what the rig file says."""

    mass_scale: Tuple[float, ...] = (1.0, 1.0)
    moving_mass_scale: float = 1.0
    dry_friction: Optional[float] = None               # N; None: as in the rig file
    joint_dry_friction: Optional[Tuple[float, ...]] = None  # N m
    joint_zero: Tuple[float, ...] = (0.0, 0.0)         # rad, raw reading while the link hangs
    zero_error: Tuple[float, ...] = (0.0, 0.0)         # rad, encoder nonlinearity near upright
    motor_lag_s: float = 0.001
    force_delay_ticks: int = 1
    start_angles: Tuple[float, ...] = (0.0, 0.0)       # rad away from hanging, absolute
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
        self.total_mass = rig.moving_mass * truth.moving_mass_scale + mass.sum()
        self.cart_damping = rig.viscous_friction
        self.cart_dry = rig.dry_friction if truth.dry_friction is None else truth.dry_friction
        self.joint_damping = rig.link_values("damping")
        self.joint_dry = rig.link_values("dry_friction") if truth.joint_dry_friction is None else np.asarray(truth.joint_dry_friction[:n])

    def acceleration(self, position: np.ndarray, velocity: np.ndarray, force: float) -> np.ndarray:
        n, angle, rate = self.n_links, position[1:], velocity[1:]
        sin, cos = np.sin(angle), np.cos(angle)
        mass = np.empty((n + 1, n + 1))
        mass[0, 0] = self.total_mass
        mass[0, 1:] = mass[1:, 0] = self.first_moment * cos
        difference = angle[:, None] - angle[None, :]
        mass[1:, 1:] = self.coupling * np.cos(difference)
        load = np.empty(n + 1)
        load[0] = force - self.cart_damping * velocity[0] - self.cart_dry * np.tanh(velocity[0] / 0.005)
        load[0] += self.first_moment @ (sin * rate**2)
        load[1:] = GRAVITY * self.first_moment * sin - (self.coupling * np.sin(difference)) @ rate**2
        # Joint friction acts between neighbours, so it pushes back on the link before.
        relative = np.diff(rate, prepend=0.0)
        torque = self.joint_damping * relative + self.joint_dry * np.tanh(relative / 0.05)
        load[1:] -= torque
        load[1:-1] += torque[1:]
        return np.linalg.solve(mass, load)

    def step(self, position: np.ndarray, velocity: np.ndarray, force: float, dt: float) -> Tuple[np.ndarray, np.ndarray]:
        k1v = self.acceleration(position, velocity, force)
        v2 = velocity + 0.5 * dt * k1v
        k2v = self.acceleration(position + 0.5 * dt * velocity, v2, force)
        v3 = velocity + 0.5 * dt * k2v
        k3v = self.acceleration(position + 0.5 * dt * v2, v3, force)
        v4 = velocity + dt * k3v
        k4v = self.acceleration(position + dt * v3, v4, force)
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
        self.time = 0.0
        self.torque = 0.0
        self.enabled = False
        # Faults a test can inject.
        self.emergency_stop_closed = True
        self.motor_ok = True
        self.joint_ok = [True, True]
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
        self._buffer = (ctypes.c_uint8 * 600)()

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

    def _joint_readings(self) -> List[float]:
        relative = np.diff(self.position[1:], prepend=np.pi)
        readings = [0.0, 0.0]
        for i, (angle, counts) in enumerate(zip(relative, (JOINT_1_COUNTS, JOINT_2_COUNTS))):
            # The error of an encoder changes slowly over the turn: none at hanging, full at upright.
            nonlinear = self.truth.zero_error[i] * 0.5 * (1.0 - np.cos(angle)) if i == 0 else self.truth.zero_error[i]
            raw = self.rig.joint_signs[i] * (angle + nonlinear) + self.truth.joint_zero[i]
            readings[i] = 2 * np.pi / counts * np.round(raw * counts / (2 * np.pi))
        return readings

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

        step = 2 * np.pi / MOTOR_COUNTS
        motor_angle = step * np.round(self.position[0] / self.rig.pulley_radius / step)
        inputs = (ctypes.c_double * 4)(motor_angle, self._motor_speed(motor_angle), *self._joint_readings())
        flags = (ctypes.c_uint8 * 6)(
            self.joint_ok[0], self.joint_ok[1], self.emergency_stop_closed,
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
        self.position, self.velocity = self.dynamics.step(self.position, self.velocity, self._force, TICK_S)
        if abs(self.position[0]) > self.rig.bumper_position:
            self.bumper_speed = max(self.bumper_speed, abs(float(self.velocity[0])))
            self.position[0] = np.copysign(self.rig.bumper_position, self.position[0])
            self.velocity[0] = 0.0
        self.max_cart = max(self.max_cart, abs(float(self.position[0])))
        self.max_speed = max(self.max_speed, abs(float(self.velocity[0])))
        self.peak_power = max(self.peak_power, abs(float(self._force * self.velocity[0])))
        self.time += TICK_S

    def pass_time(self, seconds: float) -> None:
        for _ in range(round(seconds / TICK_S)):
            self.tick()

    def push_to_both_ends(self) -> None:
        """What a person does by hand before a run, so that the firmware finds the center."""
        for target in (-self.rig.trip_position - 0.005, self.rig.trip_position + 0.005, self.truth.start_position):
            self.position[0] = target
            self.velocity[:] = 0.0
            self._tracked_angle, self._tracked_speed = target / self.rig.pulley_radius, 0.0
            self.tick()
        self.max_cart = self.max_speed = 0.0
