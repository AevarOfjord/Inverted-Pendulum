"""Messages between the computer and the microcontroller.  Must match rig_core.hpp."""
from __future__ import annotations

import struct
from dataclasses import dataclass
from enum import IntEnum
from typing import List, Sequence

import numpy as np

from rig.config import Rig

TICKS = 20
MAX_LINKS = 6
TELEMETRY = 16
_MAX_PAYLOAD = 1024
_TELEMETRY_FORMAT = f"<I4Bf{TICKS}f{TICKS * MAX_LINKS}f{TICKS}f"


class State(IntEnum):
    IDLE = 0
    RUNNING = 1
    BRAKING = 2
    FAULT = 3
    HOMING = 4


class Fault(IntEnum):
    NONE = 0
    EMERGENCY_STOP = 1
    LIMIT_SWITCH = 2
    POSITION = 3
    SPEED = 4
    JOINT_SENSOR = 5
    MOTOR = 6
    HOST_SILENT = 7
    BAD_COMMAND = 8


class StartReply(IntEnum):
    ACCEPTED = 0
    NOT_CONFIGURED = 1
    NOT_HOMED = 2
    FAULT_ACTIVE = 3
    NOT_CENTERED = 4
    NOT_READY = 5


@dataclass(frozen=True)
class Telemetry:
    interval: int
    state: State
    fault: Fault
    homed: bool
    start_reply: StartReply
    cart_speed: float
    cart: np.ndarray    # [ticks], m
    joint: np.ndarray   # [ticks, MAX_LINKS], rad, as the encoders read
    force: np.ndarray   # [ticks], N


def crc16(data: bytes) -> int:
    crc = 0xFFFF
    for byte in data:
        crc ^= byte << 8
        for _ in range(8):
            crc = ((crc << 1) ^ 0x1021) & 0xFFFF if crc & 0x8000 else (crc << 1) & 0xFFFF
    return crc


def _frame(kind: int, payload: bytes = b"") -> bytes:
    body = struct.pack("<BH", kind, len(payload)) + payload
    return b"\xa5\x5a" + body + struct.pack("<H", crc16(body))


def configure(rig: Rig) -> bytes:
    return _frame(1, struct.pack(
        "<B6f", rig.n_links, rig.pulley_radius, rig.moving_mass, rig.link_values("mass").sum(), rig.force_limit,
        rig.trip_position, rig.trip_speed,
    ))


def start() -> bytes:
    return _frame(2)


def stop() -> bytes:
    return _frame(3)


def correct(interval: int, forces: Sequence[float]) -> bytes:
    """Better forces, one per tick, for the interval that is running."""
    return _frame(4, struct.pack(f"<I{TICKS}f", interval, *forces))


def plan(interval: int, forces: Sequence[float], reserve: float) -> bytes:
    """Forces, one per tick, for this interval, and one for the next in case the next plan is late."""
    return _frame(5, struct.pack(f"<I{TICKS + 1}f", interval, *forces, reserve))


def clear_fault() -> bytes:
    return _frame(6)


def home(begin: bool) -> bytes:
    """Let the cart find its limit switches slowly.  Repeat it without ``begin``, because it stops 0.2 s after the last one."""
    return _frame(7, bytes([begin]))


class Decoder:
    """Turns received bytes into telemetry and skips anything damaged."""

    def __init__(self) -> None:
        self._buffer = bytearray()
        self.damaged = 0

    def feed(self, data: bytes) -> List[Telemetry]:
        self._buffer += data
        found = []
        while True:
            begin = self._buffer.find(b"\xa5\x5a")
            if begin < 0:
                del self._buffer[: max(0, len(self._buffer) - 1)]
                return found
            del self._buffer[:begin]
            if len(self._buffer) < 5:
                return found
            kind, length = struct.unpack_from("<BH", self._buffer, 2)
            if length > _MAX_PAYLOAD:
                del self._buffer[:2]
                self.damaged += 1
                continue
            if len(self._buffer) < 7 + length:
                return found
            body = bytes(self._buffer[2 : 5 + length])
            if struct.unpack_from("<H", self._buffer, 5 + length)[0] != crc16(body):
                del self._buffer[:2]
                self.damaged += 1
                continue
            del self._buffer[: 7 + length]
            if kind == TELEMETRY and length == struct.calcsize(_TELEMETRY_FORMAT):
                found.append(_telemetry(body[3:]))


def _telemetry(payload: bytes) -> Telemetry:
    values = struct.unpack(_TELEMETRY_FORMAT, payload)
    numbers = np.array(values[6:], dtype=float)
    return Telemetry(
        interval=values[0], state=State(values[1]), fault=Fault(values[2]), homed=bool(values[3]),
        start_reply=StartReply(values[4]), cart_speed=values[5], cart=numbers[:TICKS],
        joint=numbers[TICKS : TICKS * (1 + MAX_LINKS)].reshape(TICKS, MAX_LINKS),
        force=numbers[TICKS * (1 + MAX_LINKS) :],
    )
