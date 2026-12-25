"""One swing-up on the simulated or the physical rig."""
from __future__ import annotations

import csv
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, List, Optional, Protocol

import numpy as np

from rig import protocol
from rig.config import Rig
from rig.controller import USB_DELAY_S, RigController, Step
from rig.protocol import Decoder, Fault, StartReply, State, Telemetry


class Port(Protocol):
    """What a run needs from a rig, real or simulated."""

    def send(self, data: bytes, delay_s: float = 0.0) -> None: ...
    def receive(self) -> bytes: ...
    def pass_time(self, seconds: float) -> None: ...


class SerialPort:
    """The USB connection to the microcontroller."""

    simulated = False

    def __init__(self, device: str):
        import serial  # pyserial, needed only here

        self._port = serial.Serial(device, 2_000_000, timeout=0, write_timeout=0.1)
        self._port.reset_input_buffer()

    def send(self, data: bytes, delay_s: float = 0.0) -> None:
        self._port.write(data)

    def receive(self) -> bytes:
        return bytes(self._port.read(4096))

    def pass_time(self, seconds: float) -> None:
        time.sleep(min(seconds, 0.0002))

    def close(self) -> None:
        self._port.close()


class Connection:
    """Sends messages and waits for telemetry."""

    def __init__(self, port: Any, timeout_s: float = 0.5):
        self.port = port
        self.simulated = not isinstance(port, SerialPort)
        self._decoder = Decoder()
        self._waiting: List[Telemetry] = []
        self._timeout_s = timeout_s

    def send(self, data: bytes, delay_s: float = 0.0) -> None:
        self.port.send(data, delay_s)

    def next(self, newest: bool = False) -> Telemetry:
        """Return the next telemetry, or only the newest one when several have piled up."""
        return self.next_all()[-1] if newest else self._pop()

    def next_all(self) -> List[Telemetry]:
        """Return everything that has arrived, at least one telemetry, oldest first."""
        reports = [self._pop()]
        reports += self._waiting
        self._waiting = []
        return reports

    def _pop(self) -> Telemetry:
        waited, began = 0.0, time.monotonic()
        while True:
            self._waiting += self._decoder.feed(self.port.receive())
            if self._waiting:
                return self._waiting.pop(0)
            if waited > self._timeout_s:
                raise TimeoutError("The microcontroller sends nothing.")
            self.port.pass_time(0.001)
            waited = waited + 0.001 if self.simulated else time.monotonic() - began


@dataclass
class RunResult:
    fault: Fault
    problem: str                         # empty, or why the computer itself ended the run
    balance_time_s: Optional[float]      # when the final unbroken balance began
    balanced_at_end: bool
    late: int
    recovered: int
    telemetry: List[Telemetry] = field(repr=False)
    steps: List[Step] = field(repr=False)


class StartRefusedError(RuntimeError):
    pass


def prepare(connection: Connection, rig: Rig) -> Telemetry:
    """Send the rig's limits and return the first report after that."""
    connection.send(protocol.clear_fault())
    connection.send(protocol.configure(rig))
    connection.next()
    return connection.next(newest=True)


def find_center(connection: Connection) -> Telemetry:
    """Let the cart touch both limit switches at 0.1 m/s and return to the center.  Takes about a minute."""
    begun = False
    for _ in range(100):  # until the message has arrived
        connection.send(protocol.home(begin=True))
        report = connection.next(newest=True)
        while report.state == State.HOMING:
            begun = True
            connection.send(protocol.home(begin=False))
            report = connection.next(newest=True)
        if begun or report.fault:
            break
    if not begun:
        raise StartRefusedError("the emergency stop or the door is open, or the motor reports an error")
    if report.fault or not report.homed:
        raise StartRefusedError(f"the cart did not find both limit switches: {report.fault.name.lower().replace('_', ' ')}")
    return report


def swing_up(connection: Connection, controller: RigController, seconds: float) -> RunResult:
    """Swing up and balance for ``seconds`` in total, then stop the cart."""
    positions = controller.positions(connection.next(newest=True))
    complete = positions[np.isfinite(positions).all(axis=1)]
    while not len(complete):  # the radio can lose a message, and without the last joint there is none
        positions = controller.positions(connection.next(newest=True))
        complete = positions[np.isfinite(positions).all(axis=1)]
    controller.start(complete[-1])
    connection.send(protocol.start())
    interval_s = float(controller.params.t_step)
    reports: List[Telemetry] = []
    steps: List[Step] = []
    fault, problem = Fault.NONE, ""
    begun = False
    balanced_since: Optional[float] = None
    late = recovered = 0

    for _ in range(round(seconds / interval_s) + 5):
        arrived = connection.next_all()
        report = arrived[-1]
        if not begun:
            if report.state != State.RUNNING:
                if len(reports) == 0 and report.start_reply == StartReply.ACCEPTED and report.state == State.IDLE:
                    continue  # the start message is still on its way
                if report.state == State.FAULT:
                    raise StartRefusedError(report.fault.name.lower().replace("_", " "))
                raise StartRefusedError(report.start_reply.name.lower().replace("_", " "))
            begun = True
            arrived = [report]
        if report.state != State.RUNNING:
            fault = report.fault
            break
        intervals = [one.interval for one in arrived]
        if intervals != list(range(intervals[0], intervals[-1] + 1)) or (reports and intervals[0] != reports[-1].interval + 1):
            problem = "a report from the microcontroller was lost"
            break
        for missed in arrived[:-1]:  # the computer was late: catch up on the readings, answer only the newest
            controller.absorb(missed)
        began = time.perf_counter()

        def send_correction(forces: np.ndarray, interval: int = report.interval + 1, began: float = began) -> None:
            connection.send(protocol.correct(interval, forces), time.perf_counter() - began + USB_DELAY_S)

        try:
            step = controller.step(report, send_correction)
        except (RuntimeError, FloatingPointError, np.linalg.LinAlgError) as error:
            problem = f"the controller failed: {error}"
            break
        reports.append(report)
        connection.send(
            protocol.plan(report.interval + 2, step.forces, step.reserve), time.perf_counter() - began + USB_DELAY_S,
        )
        steps.append(step)
        late += int(step.late)
        recovered += int(step.recovered)
        now = len(steps) * interval_s
        balanced_since = (now if balanced_since is None else balanced_since) if step.balanced else None
        if now >= seconds:
            break
    connection.send(protocol.stop())
    return RunResult(
        fault=fault, problem=problem, balance_time_s=balanced_since,
        balanced_at_end=balanced_since is not None and not fault and not problem,
        late=late, recovered=recovered, telemetry=reports, steps=steps,
    )


def save_log(result: RunResult, controller: RigController, path: Path) -> None:
    """Write one row per millisecond with the readings, and the estimate at each interval's end."""
    n = controller.rig.n_links
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        names = ["cart", *(f"theta_{i + 1}" for i in range(n)), "cart_speed", *(f"rate_{i + 1}" for i in range(n))]
        writer.writerow(["time_s", "force_N", *(f"read_{name}" for name in names[: n + 1]), *(f"estimated_{name}" for name in names), "solve_ms"])
        for index, (report, step) in enumerate(zip(result.telemetry, result.steps)):
            positions = controller.positions(report)
            for tick, (force, reading) in enumerate(zip(report.force, positions)):
                last = tick == len(positions) - 1
                estimate = [f"{value:.6f}" for value in step.state] if last else [""] * len(names)
                writer.writerow([
                    f"{(index * len(positions) + tick + 1) * 1e-3:.3f}", f"{force:.4f}", *(f"{value:.6f}" for value in reading),
                    *estimate, f"{1e3 * step.solve_time:.3f}" if last else "",
                ])
