"""Offline swing-up plans used to warm-start the first MPC solve.

From the hanging position the MPC problem has a poor local minimum: do nothing.
Longer chains fall into it often when the solver starts from an empty guess.  A
plan computed once per link count, by solving the same problem from many
different starting guesses and keeping the cheapest answer, avoids that.  It is
only a guess: the controller re-optimizes it from the measured state every step.

Plans live in ``configs/swingup_plans/<N>.json`` and are resampled in time, so
one plan serves every control interval and horizon.
"""
from __future__ import annotations

import json
import time
from pathlib import Path
from typing import Any, List, Optional, Tuple

import numpy as np

from pendulum.parameters import SimulationParams

PLANS_DIRECTORY = Path(__file__).resolve().parent.parent / "configs" / "swingup_plans"

# Starting guesses: sinusoidal cart forces with these frequencies and amplitudes.
SEED_FREQUENCIES_HZ = (0.5, 1.0, 1.5, 2.0, 3.0, 0.7)
SEED_AMPLITUDES_N = (8.0, 20.0, 40.0, 4.0)
SEED_PHASES = 8
MAX_SOLVES_PER_SEED = 20
MAX_DYNAMICS_RESIDUAL = 1.0e-2

# The plan starts hanging at rest, so it is only a sensible guess near there.
HANGING_START_MAX_ANGLE_RAD = 0.6
# The check sees the state predicted one control interval ahead, when a chain
# released from a bent start already moves at a few rad/s.
HANGING_START_MAX_RATE_RAD_S = 6.0

InitialGuess = Tuple[np.ndarray, np.ndarray]


def plan_path(n_links: int) -> Path:
    """Return the storage location of the plan for one link count."""
    return PLANS_DIRECTORY / f"{int(n_links)}.json"


def resample_plan(
    states: np.ndarray, inputs: np.ndarray, source_dt: float, target_dt: float, target_horizon: int,
) -> InitialGuess:
    """Resample a plan onto another shooting grid, holding its end state beyond its horizon."""
    if np.isclose(source_dt, target_dt) and len(inputs) == target_horizon:
        return states.copy(), inputs.copy()
    source_times = np.arange(len(states)) * source_dt
    state_times = np.arange(target_horizon + 1) * target_dt
    new_states = np.column_stack(
        [np.interp(state_times, source_times, states[:, column]) for column in range(states.shape[1])]
    )
    midpoints = (np.arange(target_horizon) + 0.5) * target_dt
    indices = np.floor(midpoints / source_dt + 1.0e-9).astype(int)
    new_inputs = np.where(indices < len(inputs), inputs[np.minimum(indices, len(inputs) - 1)], 0.0)
    return new_states, new_inputs


def load_initial_guess(params: SimulationParams) -> Optional[InitialGuess]:
    """Return (states [N+1, nx], inputs [N]) for the solver grid, or None if no plan is stored."""
    path = plan_path(params.n_links)
    if not path.exists():
        return None
    payload = json.loads(path.read_text(encoding="utf-8"))
    states = np.asarray(payload["states"], dtype=float)
    inputs = np.asarray(payload["inputs"], dtype=float)
    if states.ndim != 2 or states.shape != (len(inputs) + 1, params.state_size):
        raise ValueError(f"Swing-up plan {path} does not match a {params.n_links}-link system.")
    return resample_plan(states, inputs, float(payload["t_step"]), float(params.t_step), int(params.n_horizon))


def is_hanging_start(state: np.ndarray, n_links: int) -> bool:
    """Return True when the plan is a sensible first guess for this state."""
    vector = np.asarray(state, dtype=float).reshape(-1)
    offset = np.arctan2(np.sin(vector[1 : 1 + n_links] - np.pi), np.cos(vector[1 : 1 + n_links] - np.pi))
    return bool(
        np.max(np.abs(offset)) <= HANGING_START_MAX_ANGLE_RAD
        and np.max(np.abs(vector[2 + n_links :])) <= HANGING_START_MAX_RATE_RAD_S
    )


def compute_plan(
    mpc: Any, params: SimulationParams, time_budget_s: float = 60.0, seeds: Optional[List[Tuple[float, float, float]]] = None,
    guesses: Optional[List[InitialGuess]] = None,
) -> dict[str, Any]:
    """Solve the swing-up problem from many starting guesses and return the cheapest solution.

    ``seeds`` replaces the usual guesses: frequency in Hz, amplitude in N and phase of a cart force.
    ``guesses`` replaces them all by whole plans, (states, forces), on the grid of ``mpc``.
    """
    from pendulum.model import pack_state
    from pendulum.simulator import Rk4Model

    model = Rk4Model(params)
    horizon = mpc.N
    n_links = params.n_links
    start = pack_state(0.0, np.pi * np.ones(n_links), 0.0, np.zeros(n_links)).reshape(-1)
    began = time.monotonic()
    best: Optional[dict[str, Any]] = None

    if seeds is None:
        phases = np.random.default_rng(0).uniform(0.0, 2.0 * np.pi, SEED_PHASES)
        seeds = [(f, a, phase) for phase in phases for a in SEED_AMPLITUDES_N for f in SEED_FREQUENCIES_HZ]
    def from_seed(seed: Tuple[float, float, float]) -> InitialGuess:
        frequency, amplitude, phase = seed
        inputs = amplitude * np.sin(2.0 * np.pi * frequency * np.arange(horizon) * params.t_step + phase)
        return np.asarray(model.rollout(start, inputs, params.t_step)), inputs

    for states_guess, inputs in guesses if guesses is not None else map(from_seed, seeds):
        if best is not None and time.monotonic() - began > time_budget_s:
            break
        mpc.reset()
        for stage, state in enumerate(states_guess):
            mpc.set(stage, "x", state)
            if stage < horizon:
                mpc.set(stage, "u", inputs[stage : stage + 1])
        mpc.set(0, "lbx", start)
        mpc.set(0, "ubx", start)

        cost = float("inf")
        for _ in range(MAX_SOLVES_PER_SEED):
            status = mpc.solve()
            if status not in (0, 2):
                break
            previous, cost = cost, mpc.get_cost()
            if status == 0 or abs(previous - cost) < 1.0e-3 * abs(cost):
                break
        if status not in (0, 2) or mpc.dynamics_residual() > MAX_DYNAMICS_RESIDUAL:
            continue
        if best is None or cost < best["cost"]:
            states = [np.asarray(mpc.get(stage, "x")).round(6).tolist() for stage in range(horizon + 1)]
            forces: List[float] = [round(float(mpc.get(stage, "u")[0]), 6) for stage in range(horizon)]
            best = {"n_links": n_links, "t_step": params.t_step, "cost": cost, "inputs": forces, "states": states}
    mpc.reset()
    if best is None:
        raise RuntimeError(f"No swing-up plan found for {params.system_label}.")
    return best


def generate_plan(n_links: int, time_budget_s: float = 60.0) -> Path:
    """Compute and store the swing-up plan for one link count."""
    from pendulum.chain_solver import build_chain_solver
    from pendulum.model import get_default_parameters

    params = get_default_parameters(n_links)
    mpc = build_chain_solver(params, force_deadline=False)
    plan = compute_plan(mpc, params, time_budget_s)
    path = plan_path(n_links)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(plan) + "\n", encoding="utf-8")
    print(f"Saved {params.system_label} swing-up plan (cost {plan['cost']:.2f}) to {path}")
    return path
