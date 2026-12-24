"""Measurements that replace the estimates in the rig file.  See docs/hardware/bring_up.md."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, List

import numpy as np
from scipy.optimize import nnls
from scipy.signal import savgol_filter

from rig import protocol
from rig.config import Rig
from rig.protocol import Push, State
from rig.run import Connection, StartRefusedError


@dataclass(frozen=True)
class SwingFit:
    zero: float             # rad, raw encoder reading with the link hanging straight down
    period: float           # s, of small swings
    pivot_inertia: float    # kg m^2, about the joint
    dry_friction: float     # N m
    damping: float          # N m per rad/s


def fit_swing(times: np.ndarray, readings: np.ndarray, gravity_moment: float) -> SwingFit:
    """Analyse a link that was let go from about 20 degrees and swings freely.

    ``gravity_moment`` is mass times center-of-mass distance times g, from a scale and a knife
    edge.  The parts beyond the joint must be fixed or absent, and the cart must not move.
    """
    times, readings = np.asarray(times, dtype=float), np.asarray(readings, dtype=float)
    smooth = savgol_filter(readings, 31, 3)
    turning = np.nonzero(np.diff(np.sign(np.diff(smooth))))[0] + 1
    peaks: List[int] = []
    for index in turning:  # one encoder step can turn back and forth at a peak
        if not peaks or (times[index] - times[peaks[-1]] > 0.15 and abs(smooth[index] - smooth[peaks[-1]]) > 0.01):
            peaks.append(int(index))
    if len(peaks) < 6:
        raise ValueError("Not enough swings: let the link go from about 20 degrees and record for 10 seconds.")
    heights = smooth[peaks]
    # Dry friction shifts every peak towards the middle by the same amount.  Weighting three
    # neighbours 1:2:1 cancels that, which simply waiting for the link to stop would not.
    zero = float(np.median((heights[:-2] + 2.0 * heights[1:-1] + heights[2:]) / 4.0))
    swing = np.abs(heights - zero)
    amplitude = 0.5 * (swing[:-1] + swing[1:])
    half_periods = np.diff(times[peaks]) / (1.0 + amplitude**2 / 16.0)  # large swings take longer
    period = 2.0 * float(np.median(half_periods))
    omega = 2.0 * np.pi / period
    inertia = gravity_moment / omega**2
    # Each half swing loses 2 friction / moment, plus a share of its height through damping.
    loss = swing[:-1] - swing[1:]
    terms = np.column_stack((np.full(len(loss), 2.0 / gravity_moment), amplitude * np.pi / (2.0 * inertia * omega)))
    (dry, damping), _ = nnls(terms, loss)
    return SwingFit(zero=zero, period=period, pivot_inertia=inertia, dry_friction=float(dry), damping=float(damping))


@dataclass(frozen=True)
class CartFit:
    moving_mass: float       # kg, including the motor rotor
    dry_friction: float      # N
    viscous_friction: float  # N per m/s


def fit_cart(cart: np.ndarray, force: np.ndarray, tick_s: float = 1.0e-3) -> CartFit:
    """Find mass and friction from cart positions and the forces that moved it, without links."""
    window = 41
    speed = savgol_filter(cart, window, 3, deriv=1, delta=tick_s)
    acceleration = savgol_filter(cart, window, 3, deriv=2, delta=tick_s)
    push = savgol_filter(force, window, 3)
    moving = np.abs(speed) > 0.05  # friction at standstill can be anything up to its limit
    moving[:window] = moving[-window:] = False
    if moving.sum() < 1000:
        raise ValueError("The cart hardly moved.")
    terms = np.column_stack((acceleration, np.sign(speed), speed))[moving]
    solution, *_ = np.linalg.lstsq(terms, push[moving], rcond=None)
    return CartFit(*(float(value) for value in solution))


def drive_cart(connection: Connection, rig: Rig, seconds: float = 12.0, amplitude: float = 0.25, limit: float = 25.0) -> Any:
    """Move the bare cart back and forth, without friction compensation, and return (cart, force).

    ``rig`` must have been sent with ``tracking_bandwidth`` and ``friction_compensation`` at 0.
    """
    if rig.tracking_bandwidth or rig.friction_compensation:
        raise ValueError("Turn speed tracking and friction compensation off for this measurement.")
    connection.next(newest=True)
    connection.send(protocol.start())
    carts, forces = [], []
    begun = False
    for step in range(round(seconds / 0.02) + 5):
        report = connection.next(newest=True)
        if report.state != State.RUNNING:
            if begun:
                raise RuntimeError(f"Stopped: {report.fault.name}")
            if report.start_reply or step > 3:
                raise StartRefusedError(report.start_reply.name.lower().replace("_", " "))
            continue
        begun = True
        carts.append(report.cart)
        forces.append(report.force)
        # Two frequencies, so that mass and friction show up differently.
        time_s = len(carts) * 0.02
        ramp = min(1.0, time_s, max(0.0, seconds - time_s))
        phase, fast = 2.0 * np.pi * 0.4 * time_s, 2.0 * np.pi * 1.1 * time_s
        target = ramp * amplitude * (0.8 * np.sin(phase) + 0.2 * np.sin(fast))
        speed = ramp * amplitude * 2.0 * np.pi * (0.32 * np.cos(phase) + 0.22 * np.cos(fast))
        force = float(np.clip(120.0 * (target - report.cart[-1]) + 30.0 * (speed - report.cart_speed), -limit, limit))
        push = Push(force, 0.0, 0.0)
        connection.send(protocol.plan(report.interval + 2, push, push))
    connection.send(protocol.stop())
    return np.concatenate(carts), np.concatenate(forces)


def record_joints(connection: Connection, seconds: float = 12.0) -> Any:
    """Return (times, raw joint readings) while nothing is driven."""
    readings = []
    for _ in range(round(seconds / 0.02)):
        readings.append(connection.next().joint)
    joints = np.concatenate(readings)
    return np.arange(len(joints)) * 1.0e-3, joints
