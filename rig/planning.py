"""Find a swing-up that the simulated rig can really follow, and store it beside the rig file.

The controller improves its plan 50 times per second, but it only searches near the plan it
starts from.  With four or five links most plans that look good on paper fail once sensors, belt
and motor are not perfect.  So this makes many different ones and keeps the one that works most
often.  It only uses seeds below those of the benchmark.
"""
from __future__ import annotations

import json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import numpy as np

from pendulum.simulation import build_controller
from pendulum.swingup_plan import compute_plan
from rig.config import load_rig
from rig.controller import RigController, physical_values

FIRST_TRIALS = 6
FINAL_TRIALS = 24
FINALISTS = 4
MAX_END_TILT_RAD = 0.5


def make_plan(n_links: int, seed: int, rig_file: Path) -> Optional[Dict[str, Any]]:
    """Optimize one swing-up from a random start, with a part of the force and track kept in reserve."""
    rng = np.random.default_rng([n_links, seed])
    rig = load_rig(n_links, rig_file)
    params = rig.controller_params().with_overrides(
        force_limit=float(rng.choice([0.7, 0.85, 1.0])) * rig.force_limit,
        cart_position_limit=float(rng.choice([0.8, 0.9, 1.0])) * rig.position_limit,
    )
    phases = rng.uniform(0.0, 2.0 * np.pi, 2)
    guesses = [(f, a, p) for p in phases for a in rng.uniform(5.0, 60.0, 2) for f in rng.uniform(0.4, 2.5, 3)]
    try:
        plan = compute_plan(build_controller(params), params, time_budget_s=8.0, seeds=guesses)
    except RuntimeError:
        return None
    end = np.array(plan["states"])[-1, 1 : 1 + n_links]
    if np.abs(np.arctan2(np.sin(end), np.cos(end))).max() > MAX_END_TILT_RAD:
        return None
    return {**plan, "made_for": physical_values(rig)}


def count_wins(plan: Dict[str, Any], seeds: range, rig_file: Path) -> int:
    """Simulated swing-ups that worked with this plan."""
    from rig import benchmark

    n_links = plan["n_links"]
    rig = load_rig(n_links, rig_file)
    controllers = {(n_links, rig_file): (rig, RigController(rig, np.zeros(n_links), plan))}
    return sum(benchmark.run_trial((n_links, seed, rig_file), controllers)["success"] for seed in seeds)


def _try(job: Tuple[int, int, Path]) -> Tuple[int, Optional[Dict[str, Any]]]:
    plan = make_plan(*job)
    return 0 if plan is None else count_wins(plan, range(100, 100 + FIRST_TRIALS), job[2]), plan


def _confirm(job: Tuple[Dict[str, Any], Path]) -> int:
    return count_wins(job[0], range(200, 200 + FINAL_TRIALS), job[1])


def search(n_links: int, tries: int, workers: int, first_seed: int, rig_file: Path) -> Optional[Dict[str, Any]]:
    """Test ``tries`` plans, store the best one, and return it with its number of successes."""
    with ProcessPoolExecutor(max_workers=workers) as pool:
        tested: List[Tuple[int, Dict[str, Any]]] = []
        for wins, plan in pool.map(_try, [(n_links, seed, rig_file) for seed in range(first_seed, first_seed + tries)]):
            print(f"{'no plan' if plan is None else f'{wins} of {FIRST_TRIALS}'}", flush=True)
            if plan is not None and wins:
                tested.append((wins, plan))
        if not tested:
            return None
        tested.sort(key=lambda entry: (-entry[0], entry[1]["cost"]))
        finalists = [plan for _, plan in tested[:FINALISTS]]
        results = list(pool.map(_confirm, [(plan, rig_file) for plan in finalists]))
    best = int(np.argmax(results))
    path = load_rig(n_links, rig_file).plan_file
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(finalists[best]) + "\n", encoding="utf-8")
    return {**finalists[best], "wins": results[best], "trials": FINAL_TRIALS}
