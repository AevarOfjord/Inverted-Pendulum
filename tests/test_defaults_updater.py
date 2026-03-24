"""Tests for defaults updates sourced from CMA-ES tuning results."""
from __future__ import annotations

import json
from pathlib import Path

import defaults_updater


def test_update_defaults_from_cmaes_updates_timing_and_weights(tmp_path, monkeypatch):
    monkeypatch.setattr(defaults_updater, "PROJECT_ROOT", tmp_path)

    prepared = []
    monkeypatch.setattr(defaults_updater, "prepare_runtime_assets", lambda n_links: prepared.append(n_links))

    configs_dir = tmp_path / "configs"
    configs_dir.mkdir(parents=True)
    profiles_path = configs_dir / "profiles.json"
    profiles_path.write_text(
        json.dumps(
            {
                "1": {
                    "n_horizon": 5,
                    "t_step": 0.1,
                    "levenberg_marquardt": 0.001,
                }
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )

    result_dir = tmp_path / "data" / "tuning" / "1 Pendulum" / "cmaes"
    result_dir.mkdir(parents=True)
    (result_dir / "best_result.json").write_text(
        json.dumps(
            {
                "best_trial": {
                    "weight_overrides": {
                        "input_regularization": 0.0012,
                        "w_energy_stage": 11.5,
                        "w_upright_stage": 1.8,
                        "w_angular_velocity_stage": 0.045,
                        "w_cart_position_stage": 0.21,
                        "w_cart_velocity_stage": 0.031,
                        "w_energy_terminal": 18.0,
                        "w_upright_terminal": 42.0,
                        "w_angular_velocity_terminal": 1.6,
                        "w_cart_position_terminal": 4.2,
                        "w_cart_velocity_terminal": 0.9,
                    }
                },
                "final_results": {
                    "feasible": {
                        "recommended_row": {
                            "horizon": 15,
                            "control_interval_s": 0.07,
                        }
                    }
                },
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )

    defaults_updater.update_defaults_from_cmaes(1, result_directory=result_dir)

    updated_profiles = json.loads(profiles_path.read_text(encoding="utf-8"))
    profile = updated_profiles["1"]

    assert profile["n_horizon"] == 15
    assert profile["t_step"] == 0.07
    assert profile["input_regularization"] == 0.0012
    assert profile["w_energy_stage"] == 11.5
    assert profile["w_upright_stage"] == 1.8
    assert profile["w_angular_velocity_stage"] == 0.045
    assert profile["w_cart_position_stage"] == 0.21
    assert profile["w_cart_velocity_stage"] == 0.031
    assert profile["w_energy_terminal"] == 18.0
    assert profile["w_upright_terminal"] == 42.0
    assert profile["w_angular_velocity_terminal"] == 1.6
    assert profile["w_cart_position_terminal"] == 4.2
    assert profile["w_cart_velocity_terminal"] == 0.9
    assert profile["levenberg_marquardt"] == 0.001
    assert prepared == [1]
