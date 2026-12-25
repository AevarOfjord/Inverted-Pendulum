"""Records one benchmark trial, so that plots and videos show exactly what the benchmark counts."""
from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Optional

import numpy as np

from pendulum.parameters import SimulationParams
from pendulum.robustness import FIRST_HELD_OUT_SEED, TrialResult, _build_controller, run_trial


@dataclass(frozen=True)
class Recording:
    """One swing-up, with one row per control interval."""

    params: SimulationParams
    result: TrialResult
    states: np.ndarray  # at the start of every interval
    forces: np.ndarray  # mean commanded force during it, N
    solve_ms: np.ndarray  # time the controller needed during it
    pushes: np.ndarray  # horizontal force on the cart and on the far end of every link, N

    @property
    def interval_s(self) -> float:
        return float(self.params.t_step)

    @property
    def times(self) -> np.ndarray:
        return np.arange(len(self.states)) * self.interval_s

    @property
    def balanced_from(self) -> Optional[int]:
        """Row from which the chain stayed balanced, or None."""
        time = self.result.balance_time_s
        return None if time is None else round(time / self.interval_s)


def record(
    n_links: int, seed: int = FIRST_HELD_OUT_SEED, mass_error: float = 0.05, sensor_noise: Optional[float] = None,
    flaws: Optional[str] = None, hold_time_s: float = 3.0, controller: Any = None,
) -> Recording:
    """Run one benchmark trial with the C++ controller and keep all of it.

    ``controller`` reuses one from ``build``, which must fit the same link count and sensors.
    """
    mpc, params = controller or build(n_links, sensor_noise)
    trace: list[dict[str, Any]] = []
    result = run_trial(mpc, params, seed, mass_error, True, sensor_noise, flaws, hold_time_s, trace)
    nothing = np.zeros(1 + n_links)
    return Recording(
        params, result, np.array([row["state"] for row in trace]), np.array([row["force"] for row in trace]),
        np.array([row["solve_ms"] for row in trace]),
        np.array([nothing if row["push"] is None else row["push"] for row in trace]),
    )


def build(n_links: int, sensor_noise: Optional[float] = None) -> tuple[Any, SimulationParams]:
    """Build the C++ controller for ``record``."""
    return _build_controller(n_links, enforce_deadline=True, sensor_noise=sensor_noise)


def save_csv(recording: Recording, path: Path) -> None:
    """Write the run as a table: time, force, computing time, then the state."""
    links = range(1, recording.params.n_links + 1)
    names = ["time_s", "force_n", "solve_ms", "cart_m", *(f"angle_{i}_rad" for i in links),
             "cart_m_s", *(f"rate_{i}_rad_s" for i in links)]
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(names)
        for row in np.column_stack((recording.times, recording.forces, recording.solve_ms, recording.states)):
            writer.writerow([f"{value:.6g}" for value in row])
