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
    assert profile["levenberg_marquardt"] == 0.001
    assert prepared == [1]


def test_update_defaults_from_cmaes_accepts_string_horizon(tmp_path, monkeypatch):
    monkeypatch.setattr(defaults_updater, "PROJECT_ROOT", tmp_path)

    prepared = []
    monkeypatch.setattr(defaults_updater, "prepare_runtime_assets", lambda n_links: prepared.append(n_links))

    configs_dir = tmp_path / "configs"
    configs_dir.mkdir(parents=True)
    profiles_path = configs_dir / "profiles.json"
    profiles_path.write_text(json.dumps({"4": {}}, indent=2) + "\n", encoding="utf-8")

    result_dir = tmp_path / "data" / "tuning" / "4 Pendulums" / "cmaes"
    result_dir.mkdir(parents=True)
    (result_dir / "best_result.json").write_text(
        json.dumps(
            {
                "best_trial": {
                    "weight_overrides": {
                        "input_regularization": 0.05,
                        "w_energy_stage": 6.1,
                        "w_upright_stage": 4.0,
                        "w_angular_velocity_stage": 0.09,
                        "w_cart_position_stage": 0.77,
                        "w_cart_velocity_stage": 0.25,
                    }
                },
                "final_results": {
                    "feasible": {
                        "recommended_row": {
                            "horizon": "15",
                            "control_interval_s": "0.07",
                        }
                    }
                },
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )

    defaults_updater.update_defaults_from_cmaes(4, result_directory=result_dir)

    updated_profiles = json.loads(profiles_path.read_text(encoding="utf-8"))
    assert updated_profiles["4"]["n_horizon"] == 15
    assert updated_profiles["4"]["t_step"] == 0.07
    assert prepared == [4]


def test_restore_solver_defaults_resets_solver_keys_only(tmp_path, monkeypatch):
    monkeypatch.setattr(defaults_updater, "PROJECT_ROOT", tmp_path)

    prepared = []
    monkeypatch.setattr(defaults_updater, "prepare_runtime_assets", lambda n_links: prepared.append(n_links))
    monkeypatch.setattr(
        defaults_updater,
        "_solver_profile",
        lambda n_links, apply_overrides=False: {
            "nlp_solver_type": "SQP",
            "nlp_solver_max_iter": 4,
            "globalization": "MERIT_BACKTRACKING",
            "regularize_method": "CONVEXIFY",
            "levenberg_marquardt": 0.01,
            "qp_solver_iter_max": 400,
            "qp_solver_cond_N": 8,
            "tol": 1.0e-4,
            "tol_stat": 1.0e-4,
            "tol_eq": 1.0e-4,
            "tol_ineq": 1.0e-4,
            "tol_comp": 1.0e-4,
            "reset_state_guess_each_step": False,
            "reset_full_guess_on_failure": True,
        },
    )
    monkeypatch.setattr(defaults_updater, "_default_integrator_settings", lambda n_links: (4, 4))
    monkeypatch.setattr(
        defaults_updater,
        "_get_profile_overrides",
        lambda n_links, apply_overrides=False: {
            "input_regularization": 0.005,
            "w_energy_stage": 24.0,
            "include_energy_stage_residual": True,
            "w_upright_stage": 3.5,
            "w_angular_velocity_stage": 0.12,
            "w_cart_position_stage": 0.55,
            "w_cart_velocity_stage": 0.12,
            "w_energy_terminal": 12.0,
            "w_upright_terminal": 46.0,
            "w_angular_velocity_terminal": 2.5,
            "w_cart_position_terminal": 5.5,
            "w_cart_velocity_terminal": 1.2,
            "mass_matrix_regularization": 1.0e-6,
        },
    )

    configs_dir = tmp_path / "configs"
    configs_dir.mkdir(parents=True)
    profiles_path = configs_dir / "profiles.json"
    profiles_path.write_text(
        json.dumps(
            {
                "4": {
                    "n_horizon": 20,
                    "t_step": 0.05,
                    "w_energy_stage": 999.0,
                    "w_upright_terminal": 999.0,
                    "input_regularization": 999.0,
                    "levenberg_marquardt": 0.5,
                    "qp_solver_iter_max": 999,
                    "sim_method_num_steps": 1,
                    "slack_zl": 321.0,
                }
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )

    defaults_updater.restore_solver_defaults(4)

    updated_profiles = json.loads(profiles_path.read_text(encoding="utf-8"))
    profile = updated_profiles["4"]

    assert profile["n_horizon"] == 20
    assert profile["t_step"] == 0.05
    assert profile["w_energy_stage"] == 6.15050485151157
    assert profile["input_regularization"] == 0.05027111088149839
    assert profile["include_energy_stage_residual"] is True
    assert profile["w_upright_terminal"] == 46.0
    assert profile["mass_matrix_regularization"] == 1.0e-6
    assert profile["nlp_solver_type"] == "SQP"
    assert profile["nlp_solver_max_iter"] == 4
    assert profile["levenberg_marquardt"] == 0.01
    assert profile["qp_solver_iter_max"] == 400
    assert profile["qp_solver_cond_N"] == 8
    assert profile["sim_method_num_stages"] == 4
    assert profile["sim_method_num_steps"] == 4
    assert "slack_zl" not in profile
    assert prepared == [4]


def test_restore_solver_defaults_uses_historical_weight_defaults_for_early_links(tmp_path, monkeypatch):
    monkeypatch.setattr(defaults_updater, "PROJECT_ROOT", tmp_path)

    prepared = []
    monkeypatch.setattr(defaults_updater, "prepare_runtime_assets", lambda n_links: prepared.append(n_links))
    monkeypatch.setattr(
        defaults_updater,
        "_solver_profile",
        lambda n_links, apply_overrides=False: {
            "nlp_solver_type": "SQP_RTI",
            "nlp_solver_max_iter": 1,
            "globalization": "FIXED_STEP",
            "regularize_method": "CONVEXIFY",
            "levenberg_marquardt": 0.001,
            "qp_solver_iter_max": 200,
            "qp_solver_cond_N": 10,
            "tol": 1.0e-4,
            "tol_stat": 1.0e-4,
            "tol_eq": 1.0e-4,
            "tol_ineq": 1.0e-4,
            "tol_comp": 1.0e-4,
        },
    )
    monkeypatch.setattr(defaults_updater, "_default_integrator_settings", lambda n_links: (4, 4))
    monkeypatch.setattr(
        defaults_updater,
        "_get_profile_overrides",
        lambda n_links, apply_overrides=False: {
            "input_regularization": 999.0,
            "w_energy_stage": 999.0,
            "include_energy_stage_residual": True,
            "w_upright_stage": 999.0,
            "w_angular_velocity_stage": 999.0,
            "w_cart_position_stage": 999.0,
            "w_cart_velocity_stage": 999.0,
            "w_energy_terminal": 6.0,
            "w_upright_terminal": 20.0,
            "w_angular_velocity_terminal": 1.0,
            "w_cart_position_terminal": 2.0,
            "w_cart_velocity_terminal": 0.5,
            "mass_matrix_regularization": 1.0e-6,
        },
    )

    configs_dir = tmp_path / "configs"
    configs_dir.mkdir(parents=True)
    profiles_path = configs_dir / "profiles.json"
    profiles_path.write_text(
        json.dumps(
            {
                "1": {
                    "n_horizon": 10,
                    "t_step": 0.07,
                    "input_regularization": 123.0,
                    "w_energy_stage": 123.0,
                }
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )

    defaults_updater.restore_solver_defaults(1)

    updated_profiles = json.loads(profiles_path.read_text(encoding="utf-8"))
    profile = updated_profiles["1"]
    assert profile["n_horizon"] == 10
    assert profile["t_step"] == 0.07
    assert profile["input_regularization"] == 0.004315160177721263
    assert profile["w_energy_stage"] == 1.5736192679778604
    assert profile["w_upright_stage"] == 5.93238441494324
    assert profile["w_cart_position_stage"] == 0.052818738404495566
    assert profile["w_energy_terminal"] == 6.0
    assert prepared == [1]
