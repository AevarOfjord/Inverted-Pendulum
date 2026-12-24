"""Success-rate benchmark over random starts and plant/model mismatch.

One tuned run shows that a swing-up is possible, not that the controller works.
Each trial here draws a random start around hanging and, optionally, random link
masses that the controller is not told about.  A trial succeeds when the chain
gets upright within the swing-up time and then stays inside the balance band for
an unbroken hold, with the cart on the track throughout.

With ``sensor_noise`` the controller does not get the state.  It gets the cart
position and the joint angles once per physics tick, each with random noise.
``flaws`` adds more of what a real machine has: see ``realistic_plant.FLAW_CASES``.
In a trial with a push the chain has to balance for a second, is then pushed, and must
get back into the balance band and hold it.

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
from realistic_plant import FLAW_CASES, PUSH_DURATION_S, Flaws, RealisticPlant
from template_model import get_default_parameters, pack_state

START_ANGLE_SPREAD_RAD = 0.2
MASS_ERRORS = (0.0, 0.02, 0.05)
# Standard deviation of every position reading, in rad for angles and m for the cart.
# An encoder with 2^b steps per turn has a rounding error of 2 pi / 2^b / sqrt(12):
# 3e-5 is about 16 bits, 1e-4 about 14 bits and 1e-3 about 11 bits.
SENSOR_NOISE_LEVELS = (1.0e-5, 3.0e-5, 1.0e-4, 3.0e-4, 1.0e-3)
SENSOR_NOISE_MASS_ERROR = 0.05
# About a 16-bit encoder.
REALISM_SENSOR_NOISE = 3.0e-5
REALISM_MASS_ERROR = 0.05
HOLD_BEFORE_PUSH_S = 1.0
RECOVERY_TIME_S = 5.0
HOLD_TIME_S = 3.0
# A chain that ends this close to upright did not fall, even if it missed the band.
UPRIGHT_ANGLE_RAD = 0.3
DEFAULT_TRIALS = 50
# Published results use seeds from here up. Tune on lower seeds, so that the
# published success rates come from starts the controller was not tuned on.
FIRST_HELD_OUT_SEED = 1000
SOLVER_CACHE = Path(__file__).resolve().parent / "c_generated_code" / "robustness"
RESULTS_DIRECTORY = Path(__file__).resolve().parent / "data" / "robustness"
NATIVE_RESULTS_DIRECTORY = RESULTS_DIRECTORY / "native"
SENSOR_NOISE_RESULTS_DIRECTORY = RESULTS_DIRECTORY / "sensor_noise"
REALISM_RESULTS_DIRECTORY = RESULTS_DIRECTORY / "realism"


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
    sensor_noise: Optional[float] = None
    flaws: Optional[str] = None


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
    sensor_noise: Optional[float] = None, flaws: Optional[str] = None,
) -> TrialResult:
    """Run one randomized swing-up with an already built controller.

    With ``sensor_noise`` the controller must have been built for sensor readings.  ``flaws``
    names one of ``FLAW_CASES`` and needs sensor readings too.
    """
    from native_controller import NativeController
    from simulation import _resolve_applied_control, compute_control, control_from_readings
    from template_simulator import Rk4Model

    state, plant_params = sample_scenario(params, seed, mass_error)
    if flaws is not None and sensor_noise is None:
        raise ValueError("The flaws of a real chain are only simulated together with sensor noise.")
    size = Flaws() if flaws is None else FLAW_CASES[flaws]
    mpc.start_run()
    native = isinstance(mpc, NativeController)
    if (sensor_noise is None) != ((mpc.sensors if native else mpc.state_estimator) is None):
        raise ValueError("The controller was not built for this kind of measurement.")
    noise_rng = np.random.default_rng([seed, params.n_links, 1])
    flaw_rng = np.random.default_rng([seed, params.n_links, 2])
    if sensor_noise is None:
        plant: Any = Rk4Model(plant_params)
    else:
        mass_scale = np.asarray(plant_params.link_masses) / np.asarray(params.link_masses)
        plant = RealisticPlant.draw(params, mass_scale, size, flaw_rng)
    push = np.zeros(1 + params.n_links)
    push[flaw_rng.integers(1, 1 + params.n_links)] = flaw_rng.choice([-1.0, 1.0]) * size.push_impulse_ns / PUSH_DURATION_S
    push_step: Optional[int] = None  # when the push starts
    readings: Optional[np.ndarray] = None
    forces: Any = 0.0

    dt = float(params.t_step)
    hold_needed = max(1, round(HOLD_TIME_S / dt))
    swingup_steps = round(params.max_swingup_time_s / dt)
    steps_before_push, push_steps = round(HOLD_BEFORE_PUSH_S / dt), round(PUSH_DURATION_S / dt)
    recovery_steps = round(RECOVERY_TIME_S / dt)
    last_start = swingup_steps  # the final hold must begin before this step
    applied = np.zeros((1, 1))
    solve_times: List[float] = []
    late = recovered = held = 0
    max_cart = 0.0
    outcome = "never_balanced"
    balance_time: Optional[float] = None

    for step in range(swingup_steps + steps_before_push + recovery_steps + hold_needed):
        try:
            if native:
                usable = True
                if sensor_noise is None:
                    result = mpc.compute(state, float(applied[0, 0]))
                elif readings is None:
                    result = mpc.begin(plant.readings(state, sensor_noise, noise_rng)[0])
                else:
                    forces, usable = mpc.react(readings, forces, float(applied[0, 0]))
                    result = mpc.plan()
                if result.failed or not usable:
                    raise RuntimeError("The C++ controller found no usable command.")
                solve_time, retried, next_command = result.seconds, result.recovered, np.array([[result.force]])
            elif sensor_noise is None:
                command, solve_time, retried = compute_control(mpc, state, float(applied[0, 0]), params)
            elif readings is None:
                mpc.state_estimator.reset(plant.readings(state, sensor_noise, noise_rng)[0])
                command, solve_time, retried = compute_control(mpc, mpc.state_estimator.state, 0.0, params)
            else:
                forces, command, solve_time, retried = control_from_readings(
                    mpc, readings, forces, float(applied[0, 0]), params,
                )
        except (RuntimeError, FloatingPointError):
            outcome = "solver_failed"
            break
        solve_times.append(solve_time)
        recovered += int(retried)
        if not native:
            next_command, _ = _resolve_applied_control(command, solve_time, dt, applied, enforce_deadline, mpc.planned_command)
        late += int(solve_time > dt)
        if sensor_noise is None:
            force = applied if params.compensate_solve_time else next_command
            state = plant.advance(state, float(force[0, 0]), dt)
        else:
            being_pushed = push_step is not None and push_step <= step < push_step + push_steps
            tick_states = plant.tick_states(state, forces, push if being_pushed else 0.0)
            state = tick_states[-1]
            readings = plant.readings(tick_states, sensor_noise, noise_rng)
        applied = next_command

        if not np.all(np.isfinite(state)):
            outcome = "solver_failed"
            break
        max_cart = max(max_cart, abs(float(state[0])))
        if max_cart > params.cart_position_limit:
            outcome = "left_track"
            break
        held = held + 1 if state_within_balance_thresholds(state, params) else 0
        if size.push_impulse_ns > 0.0 and push_step is None:
            if held >= steps_before_push:
                push_step, held = step + 1, 0
                last_start = push_step + recovery_steps
        elif held >= hold_needed and (push_step is None or step >= push_step + push_steps):
            outcome = "balanced"
            balance_time = round((step + 2 - held) * dt, 4)
            break
        if held == 0 and step + 1 >= last_start:
            break

    if outcome == "never_balanced" and sensor_noise is not None:
        angles = state[1 : 1 + params.n_links]
        if np.max(np.abs(np.arctan2(np.sin(angles), np.cos(angles)))) < UPRIGHT_ANGLE_RAD:
            outcome = "upright_outside_band"
    times_ms = 1000.0 * np.asarray(solve_times or [math.nan])
    return TrialResult(
        seed=seed, mass_error=mass_error, success=outcome == "balanced", outcome=outcome,
        balance_time_s=balance_time, max_cart_m=round(max_cart, 4), solves=len(solve_times),
        late_solves=late, recovered_solves=recovered,
        solve_ms_p50=round(float(np.percentile(times_ms, 50)), 3),
        solve_ms_p99=round(float(np.percentile(times_ms, 99)), 3),
        solve_ms_max=round(float(np.max(times_ms)), 3), sensor_noise=sensor_noise, flaws=flaws,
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
    """Aggregate trials per mass error, sensor noise and flaws."""
    summary = []
    # An exactly measured state (None) sorts before any noise.
    cases = [None, *FLAW_CASES]
    groups: Dict[Tuple[float, Optional[float], Optional[str]], List[TrialResult]] = {}
    for result in results:
        groups.setdefault((result.mass_error, result.sensor_noise, result.flaws), []).append(result)
    for (mass_error, noise, flaws), group in sorted(
        groups.items(), key=lambda item: (item[0][0], -1.0 if item[0][1] is None else item[0][1], cases.index(item[0][2])),
    ):
        wins = [result for result in group if result.success]
        low, high = wilson_interval(len(wins), len(group))
        outcomes = [result.outcome for result in group]
        summary.append({
            "mass_error": mass_error,
            "sensor_noise": noise,
            "flaws": flaws,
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


def _build_controller(
    n_links: int, enforce_deadline: bool, backend: Optional[str] = None, sensor_noise: Optional[float] = None,
) -> Tuple[Any, SimulationParams]:
    from native_controller import NativeController, Sensors
    from simulation import build_controller

    params = get_default_parameters(n_links)
    if backend == "native":
        sensors = None if sensor_noise is None else Sensors(sensor_noise)
        return NativeController(params, enforce_deadline=enforce_deadline, sensors=sensors), params
    if backend is not None:
        params = params.with_overrides(solver_backend=backend)
    mpc = build_controller(
        params, verbose=False, cache_root=SOLVER_CACHE, force_deadline=enforce_deadline, reading_std=sensor_noise,
    )
    return mpc, params


def _worker_trial(job: Tuple[int, int, float, bool, Optional[str], Optional[float], Optional[str]]) -> TrialResult:
    n_links, seed, mass_error, enforce_deadline, backend, sensor_noise, flaws = job
    key = (n_links, enforce_deadline, backend, sensor_noise)
    if _WORKER.get("key") != key:
        _WORKER["controller"] = _build_controller(*key)
        _WORKER["key"] = key
    mpc, params = _WORKER["controller"]
    return run_trial(mpc, params, seed, mass_error, enforce_deadline, sensor_noise, flaws)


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
    sensor_noises: Sequence[Optional[float]] = (None,),
    backend: Optional[str] = None,
    flaw_cases: Sequence[Optional[str]] = (None,),
) -> Dict[str, Any]:
    """Run the benchmark for one link count and save the results as JSON.

    ``backend`` is a solver name, or "native" for the complete C++ controller.
    A sensor noise of None gives the controller the exact state.  ``flaw_cases`` are names from
    ``FLAW_CASES``, or None for a chain without them.
    """
    backend = backend or get_default_parameters(n_links).solver_backend
    real_time_links = DEADLINE_DEFAULT_MAX_LINKS["chain" if backend == "native" else backend]
    enforce = n_links <= real_time_links if enforce_deadline is None else enforce_deadline
    _, params = _build_controller(n_links, enforce, backend)  # compile once before the workers load it
    jobs = [
        (n_links, seed, float(error), enforce, backend, noise, flaws)
        for flaws in flaw_cases for noise in sensor_noises for error in mass_errors for seed in range(first_seed, first_seed + trials)
    ]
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
    default_directory = RESULTS_DIRECTORY if tuple(sensor_noises) == (None,) else SENSOR_NOISE_RESULTS_DIRECTORY
    if tuple(flaw_cases) != (None,):
        default_directory = REALISM_RESULTS_DIRECTORY
    if backend == "native":
        default_directory = NATIVE_RESULTS_DIRECTORY / default_directory.relative_to(RESULTS_DIRECTORY)
    directory = default_directory if output_directory is None else output_directory
    directory.mkdir(parents=True, exist_ok=True)
    path = directory / f"{n_links}_link.json"
    path.write_text(json.dumps(payload, indent=1) + "\n", encoding="utf-8")

    print(f"{params.system_label}: deadline {'enforced' if enforce else 'not enforced'}")
    for row in payload["summary"]:
        noise = "" if row["sensor_noise"] is None else f", sensor noise {row['sensor_noise']:.0e}"
        if row["flaws"] is not None:
            noise += f", {row['flaws']}"
        print(
            f"  mass error ±{100 * row['mass_error']:.0f}%{noise}: {row['successes']}/{row['trials']} balanced "
            f"{row['outcomes']} | solve median {row['median_solve_ms']:.1f} ms, worst {row['worst_solve_ms']:.1f} ms, "
            f"late {row['late_solves']}/{row['solves']}"
        )
    print(f"  saved {path}")
    return payload
