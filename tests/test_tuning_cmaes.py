"""Tests for the CMA-ES tuning workflow."""
from __future__ import annotations

import concurrent.futures
import json
from pathlib import Path

import numpy as np
import pytest

import tuning_cmaes
from template_model import get_default_parameters


def test_encode_decode_weight_vector_round_trip():
    params = get_default_parameters(1)
    encoded = tuning_cmaes.encode_weight_vector(params)
    decoded = tuning_cmaes.decode_weight_vector(encoded)

    for name in tuning_cmaes.TUNABLE_WEIGHT_NAMES:
        assert decoded[name] == pytest.approx(getattr(params, name))


def test_generate_initial_theta_variants_is_deterministic():
    params = get_default_parameters(3)
    first = tuning_cmaes.generate_initial_theta_variants(params)
    second = tuning_cmaes.generate_initial_theta_variants(params)

    assert len(first) == 5
    assert len(second) == 5
    for lhs, rhs in zip(first, second):
        assert np.allclose(lhs, rhs)
    assert np.allclose(first[0], params.initial_theta)
    assert not np.allclose(first[1], params.initial_theta)


def test_load_frozen_timing_configuration_from_current_defaults():
    resolved = tuning_cmaes.load_frozen_timing_configuration(1, timing_source="current_defaults")

    assert resolved["timing_source"] == "current_defaults"
    assert resolved["winner_mode"] == "current_defaults"
    assert resolved["force_deadline"] is False
    assert resolved["winner_row"]["horizon"] == resolved["params"].n_horizon
    assert resolved["winner_row"]["control_interval_s"] == pytest.approx(resolved["params"].t_step)


def test_load_frozen_timing_configuration_auto_prefers_feasible_then_falls_back(monkeypatch):
    params = get_default_parameters(4).with_overrides(n_horizon=15, t_step=0.08)
    calls = []

    def fake_get_best_sweep_parameters(n_links, mode="deadline_enforced", strict=False):
        calls.append((n_links, mode, strict))
        if mode == "deadline_enforced":
            raise RuntimeError("No feasible winner")
        return params, {
            "control_interval_ms": 80,
            "control_interval_s": 0.08,
            "horizon": 15,
            "mode": "unbounded",
        }

    monkeypatch.setattr(tuning_cmaes, "get_best_sweep_parameters", fake_get_best_sweep_parameters)

    resolved = tuning_cmaes.load_frozen_timing_configuration(4, mode="auto", timing_source="sweep_winner")

    assert calls == [
        (4, "deadline_enforced", True),
        (4, "unbounded", True),
    ]
    assert resolved["requested_mode"] == "unbounded"
    assert resolved["winner_mode"] == "unbounded"
    assert resolved["force_deadline"] is False
    assert resolved["params"].n_horizon == 15
    assert resolved["params"].t_step == pytest.approx(0.08)


def test_load_frozen_timing_configuration_explicit_mode_stays_strict(monkeypatch):
    params = get_default_parameters(4).with_overrides(n_horizon=10, t_step=0.09)
    calls = []

    def fake_get_best_sweep_parameters(n_links, mode="deadline_enforced", strict=False):
        calls.append((n_links, mode, strict))
        return params, {
            "control_interval_ms": 90,
            "control_interval_s": 0.09,
            "horizon": 10,
            "mode": mode,
        }

    monkeypatch.setattr(tuning_cmaes, "get_best_sweep_parameters", fake_get_best_sweep_parameters)

    resolved = tuning_cmaes.load_frozen_timing_configuration(
        4,
        mode="deadline_enforced",
        timing_source="sweep_winner",
    )

    assert calls == [(4, "deadline_enforced", True)]
    assert resolved["requested_mode"] == "deadline_enforced"
    assert resolved["winner_mode"] == "deadline_enforced"
    assert resolved["force_deadline"] is True


def test_single_variant_objective_applies_hard_penalties():
    params = get_default_parameters(1)
    run_result = {
        "convergence_metrics": {
            "converged": 0,
            "convergence_time_s": float("nan"),
            "final_hold_duration_s": 0.25,
        },
        "trajectory_metrics": {
            "max_cart_excursion_m": params.cart_position_limit + 0.2,
        },
        "timing_metrics": {
            "missed_deadlines": 2,
            "max_deadline_ratio": 1.25,
            "real_time_safe": 0,
        },
        "early_abort_reason": "test_abort",
    }

    score, details = tuning_cmaes._single_variant_objective(
        run_result,
        params,
        force_deadline=True,
    )

    assert score > 0.0
    assert details["feasible"] == 0
    assert "failed_run" in details["failure_reasons"]
    assert "track_limit_exceeded" in details["failure_reasons"]
    assert "incomplete_hold" in details["failure_reasons"]
    assert "deadline_missed" in details["failure_reasons"]


class _FakeCmaStrategy:
    def __init__(self, mean, sigma, options):
        self.mean = np.asarray(mean, dtype=float)
        self.sigma = float(sigma)
        self.options = dict(options)

    def ask(self):
        return [
            self.mean.copy(),
            self.mean + 0.02,
        ]

    def tell(self, _vectors, _scores):
        return None

    def stop(self):
        return False


def _install_fake_tuner_environment(monkeypatch, tmp_path: Path):
    monkeypatch.setattr(tuning_cmaes, "PROJECT_ROOT", tmp_path)
    monkeypatch.setattr(
        tuning_cmaes,
        "_get_cma_module",
        lambda: type("FakeCmaModule", (), {"CMAEvolutionStrategy": _FakeCmaStrategy}),
    )

    base_params = get_default_parameters(1).with_overrides(
        n_horizon=15,
        t_step=0.04,
    )
    winner_row = {
        "control_interval_ms": 40,
        "control_interval_s": 0.04,
        "horizon": 15,
        "mode": "deadline_enforced",
    }
    monkeypatch.setattr(
        tuning_cmaes,
        "get_best_sweep_parameters",
        lambda *args, **kwargs: (base_params, winner_row),
    )

    target_weights = {
        "input_regularization": 0.01,
        "w_energy_stage": 14.0,
        "w_upright_stage": 2.2,
        "w_angular_velocity_stage": 0.08,
        "w_cart_position_stage": 0.3,
        "w_cart_velocity_stage": 0.06,
        "w_energy_terminal": 10.0,
        "w_upright_terminal": 24.0,
        "w_angular_velocity_terminal": 1.1,
        "w_cart_position_terminal": 2.5,
        "w_cart_velocity_terminal": 0.65,
    }

    def fake_execute_closed_loop(*, params, output_directory, **kwargs):
        output_directory.mkdir(parents=True, exist_ok=True)
        distance = 0.0
        for name, target in target_weights.items():
            value = float(getattr(params, name))
            distance += abs(value - target) / max(target, 1.0e-6)
        distance += float(np.linalg.norm(np.asarray(params.initial_theta) - np.asarray(base_params.initial_theta)))
        convergence_time_s = 1.0 + distance
        return {
            "convergence_metrics": {
                "converged": 1,
                "convergence_time_s": convergence_time_s,
                "final_hold_duration_s": params.balance_hold_time_s,
            },
            "trajectory_metrics": {
                "max_cart_excursion_m": 0.4,
            },
            "timing_metrics": {
                "missed_deadlines": 0,
                "max_deadline_ratio": 0.6,
                "real_time_safe": 1,
            },
            "early_abort_reason": None,
        }

    monkeypatch.setattr(tuning_cmaes, "execute_closed_loop", fake_execute_closed_loop)


def test_run_cmaes_weight_tuning_is_report_only_and_reproducible(monkeypatch, tmp_path):
    _install_fake_tuner_environment(monkeypatch, tmp_path)
    profiles_path = Path("configs/profiles.json")
    profiles_before = profiles_path.read_text(encoding="utf-8")

    first = tuning_cmaes.run_cmaes_weight_tuning(
        1,
        generations=1,
        max_evals=2,
        popsize=2,
        seed=11,
        output_directory=tmp_path / "run1",
    )
    second = tuning_cmaes.run_cmaes_weight_tuning(
        1,
        generations=1,
        max_evals=2,
        popsize=2,
        seed=11,
        output_directory=tmp_path / "run2",
    )

    assert first["trial_count"] == 2
    assert second["trial_count"] == 2
    assert first["best_trial"]["objective_score"] == pytest.approx(second["best_trial"]["objective_score"])
    assert first["best_trial"]["weight_overrides"] == second["best_trial"]["weight_overrides"]

    for run_name in ("run1", "run2"):
        run_dir = tmp_path / run_name
        assert (run_dir / "study_config.json").exists()
        assert (run_dir / "trial_history.csv").exists()
        assert (run_dir / "best_result.json").exists()
        assert (run_dir / "best_result.md").exists()
        payload = json.loads((run_dir / "best_result.json").read_text(encoding="utf-8"))
        assert payload["best_trial"]["feasible_count"] == 5

    assert profiles_path.read_text(encoding="utf-8") == profiles_before


def test_run_cmaes_weight_tuning_supports_parallel_candidate_evaluation(monkeypatch, tmp_path):
    _install_fake_tuner_environment(monkeypatch, tmp_path)
    monkeypatch.setattr(tuning_cmaes.concurrent.futures, "ProcessPoolExecutor", concurrent.futures.ThreadPoolExecutor)

    result = tuning_cmaes.run_cmaes_weight_tuning(
        1,
        generations=1,
        max_evals=2,
        popsize=2,
        workers=2,
        seed=17,
        output_directory=tmp_path / "parallel_run",
        progress=False,
    )

    assert result["trial_count"] == 2
    assert result["best_trial"]["feasible_count"] == 5
    assert (tmp_path / "parallel_run" / "best_result.json").exists()
