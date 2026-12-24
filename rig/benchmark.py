"""How often the simulated rig swings up when the real machine differs from its description.

    python -m rig benchmark --links 2
"""
from __future__ import annotations

import json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any, Dict, Optional, Tuple

import numpy as np

from rig.config import DEFAULT_RIG, load_rig
from rig.controller import RigController
from rig.protocol import State
from rig.run import Connection, prepare, swing_up
from rig.simulated import SimulatedRig, Truth

RESULTS = Path(__file__).resolve().parent.parent / "data" / "rig"
# As in robustness.py: tune on lower seeds only.
FIRST_HELD_OUT_SEED = 1000
RUN_S = 15.0
FINAL_S = 5.0
UPRIGHT_RAD = 0.1

# Ranges of what the rig file does not know, uniform and independent for every trial.
MASS_ERROR = 0.01              # each link, relative, after weighing
MOVING_MASS_ERROR = 0.10       # cart, rotor and pulleys together
CART_FRICTION_N = (3.0, 8.0)   # the rig file says 5 N
JOINT_FRICTION_FACTOR = (0.5, 1.5)
ZERO_ERROR_RAD = (3.0e-3, 1.0e-3)
MOTOR_LAG_S = (0.0005, 0.002)
FORCE_DELAY_TICKS = (1, 2)
START_ANGLE_RAD = 0.02

_controllers: Dict[Tuple[int, Path], Tuple[Any, RigController]] = {}


def sample_truth(n_links: int, seed: int, rig_file: Path = DEFAULT_RIG) -> Truth:
    rig = load_rig(n_links, rig_file)
    rng = np.random.default_rng([seed, n_links, 7])
    return Truth(
        mass_scale=tuple(1.0 + MASS_ERROR * rng.uniform(-1, 1, 2)),
        moving_mass_scale=1.0 + MOVING_MASS_ERROR * rng.uniform(-1, 1),
        dry_friction=rng.uniform(*CART_FRICTION_N),
        joint_dry_friction=tuple(rig.link_values("dry_friction") * rng.uniform(*JOINT_FRICTION_FACTOR, n_links)),
        joint_zero=tuple(rng.uniform(-3, 3, 2)),
        zero_error=tuple(np.array(ZERO_ERROR_RAD) * rng.uniform(-1, 1, 2)),
        motor_lag_s=rng.uniform(*MOTOR_LAG_S),
        force_delay_ticks=int(rng.integers(FORCE_DELAY_TICKS[0], FORCE_DELAY_TICKS[1] + 1)),
        start_angles=tuple(rng.uniform(-START_ANGLE_RAD, START_ANGLE_RAD, 2)),
    )


def run_trial(job: Tuple[int, int, Path]) -> Dict[str, Any]:
    """Success: no safety stop, and every link within 0.1 rad of upright for the last five seconds."""
    n_links, seed, rig_file = job
    truth = sample_truth(n_links, seed, rig_file)
    if (n_links, rig_file) not in _controllers:
        rig = load_rig(n_links, rig_file)
        _controllers[n_links, rig_file] = rig, RigController(rig, np.zeros(2))
    rig, controller = _controllers[n_links, rig_file]
    controller.joint_zero = np.asarray(truth.joint_zero[:n_links])
    simulated = SimulatedRig(rig, truth, seed)
    connection = Connection(simulated)
    prepare(connection, rig)
    simulated.push_to_both_ends()
    connection.next(newest=True)

    angles = []
    original = simulated.tick

    def tick() -> None:  # judge by the true motion, not by the estimate
        original()
        if simulated.state == State.RUNNING:
            angles.append(np.concatenate(([simulated.position[0]], np.arctan2(np.sin(simulated.position[1:]), np.cos(simulated.position[1:])))))

    simulated.tick = tick  # type: ignore[method-assign]
    result = swing_up(connection, controller, RUN_S)
    history = np.abs(np.array(angles))
    final = history[-round(FINAL_S * 1000) :]
    tilted = np.nonzero(history[:, 1:].max(axis=1) > UPRIGHT_RAD)[0]
    success = bool(not result.fault and not result.problem and final[:, 1:].max() < UPRIGHT_RAD)
    return {
        "seed": seed, "success": success, "fault": result.problem or result.fault.name,
        "upright_after_s": round(float(tilted[-1] + 1) / 1000, 2) if success else None,
        "final_tilt_rad": round(float(final[:, 1:].max()), 4), "final_cart_m": round(float(final[:, 0].max()), 4),
        "max_cart_m": round(simulated.max_cart, 3), "max_speed_m_s": round(simulated.max_speed, 2),
        "peak_power_w": round(simulated.peak_power), "late": result.late,
        "solve_ms_median": round(1e3 * float(np.median([step.solve_time for step in result.steps])), 2),
        "cart_friction_n": round(float(truth.dry_friction or 0.0), 2),
    }


def benchmark(
    n_links: int, trials: int, first_seed: int, workers: int, output: Optional[Path] = RESULTS, rig_file: Path = DEFAULT_RIG
) -> Dict[str, Any]:
    jobs = [(n_links, seed, rig_file) for seed in range(first_seed, first_seed + trials)]
    with ProcessPoolExecutor(max_workers=workers) as pool:
        results = list(pool.map(run_trial, jobs))
    wins = [result for result in results if result["success"]]
    summary: Dict[str, Any] = {"trials": trials, "successes": len(wins), "late_solves": sum(r["late"] for r in results)}
    if wins:
        for name in ("upright_after_s", "final_tilt_rad", "final_cart_m", "max_cart_m", "max_speed_m_s", "peak_power_w"):
            values = [win[name] for win in wins]
            summary[name] = {"median": round(float(np.median(values)), 4), "worst": max(values)}
    payload = {"n_links": n_links, "first_seed": first_seed, "summary": summary, "trials": results}
    if output is not None:
        output.mkdir(parents=True, exist_ok=True)
        (output / f"{n_links}_link.json").write_text(json.dumps(payload, indent=1) + "\n", encoding="utf-8")
    return payload
