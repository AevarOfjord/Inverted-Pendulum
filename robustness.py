"""Success-rate benchmark over random starts and plant/model mismatch.

One tuned run shows that a swing-up is possible, not that the controller works.
Each trial here draws a random start around hanging and, optionally, random link
masses that the controller is not told about.  A trial succeeds when the chain
gets upright within the swing-up time and then stays inside the balance band for
an unbroken hold, with the cart on the track throughout.

Every trial charges the controller for its solve time in the same way as
``simulation.execute_closed_loop``.
"""
from __future__ import annotations

import json
import math
import os
import platform
from concurrent.futures import ProcessPoolExecutor
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

import numpy as np

from constants import DEADLINE_DEFAULT_MAX_LINKS
from metrics import state_within_balance_thresholds
from params_schema import SimulationParams
from template_model import get_default_parameters, pack_state

START_ANGLE_SPREAD_RAD = 0.2
MASS_ERRORS = (0.0, 0.02, 0.05)
HOLD_TIME_S = 3.0
DEFAULT_TRIALS = 50
# Published results use seeds from here up. Tune on lower seeds, so that the
# published success rates come from starts the controller was not tuned on.
FIRST_HELD_OUT_SEED = 1000
SOLVER_CACHE = Path(__file__).resolve().parent / "c_generated_code" / "robustness"
RESULTS_DIRECTORY = Path(__file__).resolve().parent / "data" / "robustness"
NATIVE_RESULTS_DIRECTORY = RESULTS_DIRECTORY / "native"


@dataclass(frozen=True)
class TrialResult:
    seed: int
    mass_error: float
    success: bool
    outcome: str
    balance_time_s: Optional[float]
    max_cart_m: float
    solves: int
    late_solves: int
    recovered_solves: int
    solve_ms_p50: float
    solve_ms_p99: float
    solve_ms_max: float


def sample_scenario(
    params: SimulationParams, seed: int, mass_error: float, angle_spread: float = START_ANGLE_SPREAD_RAD,
) -> Tuple[np.ndarray, SimulationParams]:
    """Return a random start and a plant whose link masses the controller does not know.

    The start depends only on the seed, so mass errors are compared on the same starts.
    """
    n_links = params.n_links
    rng = np.random.default_rng([seed, n_links])
    theta = np.pi + rng.uniform(-angle_spread, angle_spread, n_links)
    scale = 1.0 + mass_error * rng.uniform(-1.0, 1.0, n_links)
    plant = params.with_overrides(
        link_masses=np.asarray(params.link_masses) * scale,
        link_inertias=np.asarray(params.link_inertias) * scale,
    )
    return pack_state(0.0, theta, 0.0, np.zeros(n_links)).reshape(-1), plant


def run_trial(
    mpc: Any, params: SimulationParams, seed: int, mass_error: float, enforce_deadline: bool,
) -> TrialResult:
    """Run one randomized swing-up with an already built controller."""
    from native_controller import NativeController
    from simulation import _resolve_applied_control, compute_control
    from template_simulator import Rk4Model

    state, plant_params = sample_scenario(params, seed, mass_error)
    plant = Rk4Model(plant_params)
    mpc.start_run()

    dt = float(params.t_step)
    hold_needed = max(1, round(HOLD_TIME_S / dt))
    swingup_steps = round(params.max_swingup_time_s / dt)
    applied = np.zeros((1, 1))
    solve_times: List[float] = []
    late = recovered = held = 0
    max_cart = 0.0
    outcome = "never_balanced"
    balance_time: Optional[float] = None

    for step in range(swingup_steps + hold_needed):
        try:
            if isinstance(mpc, NativeController):
                native = mpc.compute(state, float(applied[0, 0]))
                if native.failed:
                    raise RuntimeError("The C++ controller found no usable command.")
                solve_time, retried, next_command = native.seconds, native.recovered, np.array([[native.force]])
            else:
                command, solve_time, retried = compute_control(mpc, state, float(applied[0, 0]), params)
                next_command, _ = _resolve_applied_control(
                    command, solve_time, dt, applied, enforce_deadline, mpc.planned_command,
                )
        except RuntimeError:
            outcome = "solver_failed"
            break
        solve_times.append(solve_time)
        recovered += int(retried)
        late += int(solve_time > dt)
        force = applied if params.compensate_solve_time else next_command
        state = plant.advance(state, float(force[0, 0]), dt)
        applied = next_command

        if not np.all(np.isfinite(state)):
            outcome = "solver_failed"
            break
        max_cart = max(max_cart, abs(float(state[0])))
        if max_cart > params.cart_position_limit:
            outcome = "left_track"
            break
        held = held + 1 if state_within_balance_thresholds(state, params) else 0
        if held >= hold_needed:
            outcome = "balanced"
            balance_time = round((step + 2 - held) * dt, 4)
            break
        if held == 0 and step + 1 >= swingup_steps:
            break

    times_ms = 1000.0 * np.asarray(solve_times or [math.nan])
    return TrialResult(
        seed=seed, mass_error=mass_error, success=outcome == "balanced", outcome=outcome,
        balance_time_s=balance_time, max_cart_m=round(max_cart, 4), solves=len(solve_times),
        late_solves=late, recovered_solves=recovered,
        solve_ms_p50=round(float(np.percentile(times_ms, 50)), 3),
        solve_ms_p99=round(float(np.percentile(times_ms, 99)), 3),
        solve_ms_max=round(float(np.max(times_ms)), 3),
    )


def wilson_interval(successes: int, trials: int, z: float = 1.96) -> Tuple[float, float]:
    """Return the 95% Wilson confidence interval for a success rate."""
    if trials == 0:
        return 0.0, 1.0
    rate = successes / trials
    denominator = 1.0 + z**2 / trials
    centre = (rate + z**2 / (2 * trials)) / denominator
    margin = z * math.sqrt(rate * (1.0 - rate) / trials + z**2 / (4 * trials**2)) / denominator
    return max(0.0, centre - margin), min(1.0, centre + margin)


def summarize(results: Sequence[TrialResult]) -> List[Dict[str, Any]]:
    """Aggregate trials per mass error."""
    summary = []
    for mass_error in sorted({result.mass_error for result in results}):
        group = [result for result in results if result.mass_error == mass_error]
        wins = [result for result in group if result.success]
        low, high = wilson_interval(len(wins), len(group))
        outcomes = [result.outcome for result in group]
        summary.append({
            "mass_error": mass_error,
            "trials": len(group),
            "successes": len(wins),
            "success_rate": len(wins) / len(group),
            "ci95": [round(low, 4), round(high, 4)],
            "median_balance_time_s": float(np.median([r.balance_time_s for r in wins])) if wins else None,
            "outcomes": {name: outcomes.count(name) for name in sorted(set(outcomes))},
            "late_solves": sum(result.late_solves for result in group),
            "solves": sum(result.solves for result in group),
            "median_solve_ms": round(float(np.median([r.solve_ms_p50 for r in group])), 3),
            "worst_solve_ms": round(max(result.solve_ms_max for result in group), 3),
        })
    return summary


_WORKER: Dict[str, Any] = {}


def _build_controller(n_links: int, enforce_deadline: bool, backend: Optional[str] = None) -> Tuple[Any, SimulationParams]:
    from native_controller import NativeController
    from simulation import build_controller

    params = get_default_parameters(n_links)
    if backend == "native":
        return NativeController(params, enforce_deadline=enforce_deadline), params
    if backend is not None:
        params = params.with_overrides(solver_backend=backend)
    return build_controller(params, verbose=False, cache_root=SOLVER_CACHE, force_deadline=enforce_deadline), params


def _worker_trial(job: Tuple[int, int, float, bool, Optional[str]]) -> TrialResult:
    n_links, seed, mass_error, enforce_deadline, backend = job
    key = (n_links, enforce_deadline, backend)
    if _WORKER.get("key") != key:
        _WORKER["controller"] = _build_controller(*key)
        _WORKER["key"] = key
    mpc, params = _WORKER["controller"]
    return run_trial(mpc, params, seed, mass_error, enforce_deadline)


def _cpu_name() -> str:
    try:
        for line in Path("/proc/cpuinfo").read_text(encoding="utf-8").splitlines():
            if line.startswith("model name"):
                return line.split(":", 1)[1].strip()
    except OSError:
        pass
    return platform.processor() or platform.machine()


def run_benchmark(
    n_links: int,
    trials: int = DEFAULT_TRIALS,
    mass_errors: Sequence[float] = MASS_ERRORS,
    workers: int = 1,
    enforce_deadline: Optional[bool] = None,
    output_directory: Optional[Path] = None,
    first_seed: int = FIRST_HELD_OUT_SEED,
    backend: Optional[str] = None,
) -> Dict[str, Any]:
    """Run the benchmark for one link count and save the results as JSON.

    ``backend`` is a solver name, or "native" for the complete C++ controller.
    """
    backend = backend or get_default_parameters(n_links).solver_backend
    enforce = n_links <= DEADLINE_DEFAULT_MAX_LINKS["chain" if backend == "native" else backend] if enforce_deadline is None else enforce_deadline
    _, params = _build_controller(n_links, enforce, backend)  # compile once before the workers load it
    jobs = [(n_links, seed, float(error), enforce, backend) for error in mass_errors for seed in range(first_seed, first_seed + trials)]
    if workers > 1:
        with ProcessPoolExecutor(max_workers=workers) as pool:
            results = list(pool.map(_worker_trial, jobs))
    else:
        results = [_worker_trial(job) for job in jobs]

    payload = {
        "n_links": n_links,
        "solver": backend,
        "deadline_enforced": enforce,
        "control_interval_s": params.t_step,
        "horizon": params.n_horizon,
        "first_seed": first_seed,
        "start_angle_spread_rad": START_ANGLE_SPREAD_RAD,
        "hold_time_s": HOLD_TIME_S,
        "machine": f"{_cpu_name()} ({os.cpu_count()} cores, {workers} parallel trials)",
        "summary": summarize(results),
        "trials": [asdict(result) for result in results],
    }
    directory = output_directory or (NATIVE_RESULTS_DIRECTORY if backend == "native" else RESULTS_DIRECTORY)
    directory.mkdir(parents=True, exist_ok=True)
    path = directory / f"{n_links}_link.json"
    path.write_text(json.dumps(payload, indent=1) + "\n", encoding="utf-8")

    print(f"{params.system_label}: deadline {'enforced' if enforce else 'not enforced'}")
    for row in payload["summary"]:
        print(
            f"  mass error ±{100 * row['mass_error']:.0f}%: {row['successes']}/{row['trials']} balanced "
            f"{row['outcomes']} | solve median {row['median_solve_ms']:.1f} ms, worst {row['worst_solve_ms']:.1f} ms, "
            f"late {row['late_solves']}/{row['solves']}"
        )
    print(f"  saved {path}")
    return payload
