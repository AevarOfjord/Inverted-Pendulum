"""Tests for defaults updates sourced from CMA-ES tuning results."""
from __future__ import annotations

import json
from pathlib import Path

import defaults_updater
from io_csv import save_sweep_summary_csv


def _make_sweep_row(
    *,
    mode: str,
    horizon: int,
    control_interval_s: float,
    convergence_time_s: float,
    p95_deadline_ratio: float,
    real_time_safe: int = 1,
) -> dict[str, str]:
    return {
        "status": "success",
        "failure_category": "none",
        "converged": "1",
        "convergence_time_s": f"{convergence_time_s:.3f}",
        "balance_hold_time_s": "5.0",
        "final_hold_duration_s": "5.0",
        "cart_position_limit": "0.5",
        "max_cart_excursion_m": "0.1",
        "mode": mode,
        "real_time_safe": str(real_time_safe),
        "missed_deadlines": "0",
        "max_solve_ms": "1.0",
        "p95_solve_ms": f"{p95_deadline_ratio * 40.0:.3f}",
        "p95_deadline_ratio": f"{p95_deadline_ratio:.3f}",
        "control_interval_ms": f"{control_interval_s * 1000.0:.0f}",
        "control_interval_s": f"{control_interval_s:.3f}",
        "horizon": str(horizon),
    }


def _configure_sweep_paths(tmp_path: Path, monkeypatch) -> Path:
    sweep_root = tmp_path / "data" / "1 Pendulum" / "Tuning" / "Sweep"
    monkeypatch.setattr(defaults_updater, "PROJECT_ROOT", tmp_path)
    monkeypatch.setattr(
        defaults_updater,
        "pendulum_tuning_sweep_mode_directory",
        lambda n_links, mode: sweep_root / ("Feasible" if mode == "feasible" else "Nonfeasible"),
    )
    monkeypatch.setattr(
        defaults_updater,
        "get_control_interval_sweep_output_directory",
        lambda n_links: sweep_root,
    )
    return sweep_root


def _configure_full_pipeline_paths(tmp_path: Path, monkeypatch) -> tuple[Path, Path, Path]:
    sweep_root = tmp_path / "data" / "1 Pendulum" / "Tuning" / "Sweep"
    pre_root = sweep_root / "PreSweep"
    post_root = sweep_root / "PostSweep"
    showdown_root = sweep_root / "Showdown"
    monkeypatch.setattr(defaults_updater, "PROJECT_ROOT", tmp_path)
    monkeypatch.setattr(
        defaults_updater,
        "get_full_pipeline_sweep_pass_directory",
        lambda _n_links, pass_name: pre_root if pass_name == "pre" else post_root,
    )
    monkeypatch.setattr(
        defaults_updater,
        "get_full_pipeline_showdown_directory",
        lambda _n_links: showdown_root,
    )
    monkeypatch.setattr(
        defaults_updater,
        "get_mode_sweep_summary_csv_path",
        lambda _n_links, mode, sweep_root=None: (
            (sweep_root / ("Feasible" if mode == "feasible" else "Nonfeasible")) / "control_interval_sweep_summary.csv"
        ),
    )
    monkeypatch.setattr(
        defaults_updater,
        "get_mode_sweep_output_directory",
        lambda _n_links, mode, sweep_root=None: (
            (sweep_root / ("Feasible" if mode == "feasible" else "Nonfeasible"))
        ),
    )
    return pre_root, post_root, showdown_root


def _write_mode_csv(sweep_root: Path, mode: str, rows: list[dict[str, str]]) -> None:
    output_dir = sweep_root / ("Feasible" if mode == "feasible" else "Nonfeasible")
    output_dir.mkdir(parents=True, exist_ok=True)
    save_sweep_summary_csv(rows, output_dir)


def _write_profile_snapshot(output_dir: Path, profile: dict[str, object]) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    snapshot_path = output_dir / defaults_updater.SWEEP_PROFILE_SNAPSHOT_FILENAME
    snapshot_path.write_text(
        json.dumps(
            {
                "n_links": 1,
                "pass_label": output_dir.name,
                "profile": profile,
                "sweep_args": {},
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    return snapshot_path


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
                            "w_energy_terminal": 6.0,
                            "w_upright_terminal": 20.0,
                            "w_angular_velocity_terminal": 1.0,
                            "w_cart_position_terminal": 2.0,
                            "w_cart_velocity_terminal": 0.5,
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


def test_update_defaults_from_best_full_sweep_prefers_pass1_feasible_over_pass2_nonfeasible(tmp_path, monkeypatch):
    sweep_root = _configure_sweep_paths(tmp_path, monkeypatch)

    prepared = []
    monkeypatch.setattr(defaults_updater, "prepare_runtime_assets", lambda n_links: prepared.append(n_links))

    configs_dir = tmp_path / "configs"
    configs_dir.mkdir(parents=True)
    profiles_path = configs_dir / "profiles.json"
    profiles_path.write_text(json.dumps({"1": {"n_horizon": 5, "t_step": 0.1}}, indent=2) + "\n", encoding="utf-8")

    _write_mode_csv(
        sweep_root,
        "feasible",
        [_make_sweep_row(mode="deadline_enforced", horizon=15, control_interval_s=0.04, convergence_time_s=1.0, p95_deadline_ratio=0.05)],
    )
    _write_mode_csv(
        sweep_root,
        "nonfeasible",
        [_make_sweep_row(mode="unbounded", horizon=20, control_interval_s=0.03, convergence_time_s=0.9, p95_deadline_ratio=0.03)],
    )
    defaults_updater.snapshot_current_sweep_winners(1)

    _write_mode_csv(
        sweep_root,
        "feasible",
        [_make_sweep_row(mode="deadline_enforced", horizon=25, control_interval_s=0.05, convergence_time_s=1.4, p95_deadline_ratio=0.06)],
    )
    _write_mode_csv(
        sweep_root,
        "nonfeasible",
        [_make_sweep_row(mode="unbounded", horizon=10, control_interval_s=0.02, convergence_time_s=0.7, p95_deadline_ratio=0.01)],
    )

    defaults_updater.update_defaults_from_best_full_sweep(1)

    updated_profiles = json.loads(profiles_path.read_text(encoding="utf-8"))
    assert updated_profiles["1"]["n_horizon"] == 15
    assert updated_profiles["1"]["t_step"] == 0.04
    assert prepared == [1]
    assert not (sweep_root / defaults_updater.FULL_SWEEP_PASS1_WINNERS_FILENAME).exists()


def test_update_defaults_from_best_full_sweep_falls_back_to_nonfeasible_when_no_feasible_exists(tmp_path, monkeypatch):
    sweep_root = _configure_sweep_paths(tmp_path, monkeypatch)

    prepared = []
    monkeypatch.setattr(defaults_updater, "prepare_runtime_assets", lambda n_links: prepared.append(n_links))

    configs_dir = tmp_path / "configs"
    configs_dir.mkdir(parents=True)
    profiles_path = configs_dir / "profiles.json"
    profiles_path.write_text(json.dumps({"1": {"n_horizon": 5, "t_step": 0.1}}, indent=2) + "\n", encoding="utf-8")

    _write_mode_csv(sweep_root, "feasible", [_make_sweep_row(
        mode="deadline_enforced",
        horizon=30,
        control_interval_s=0.06,
        convergence_time_s=2.0,
        p95_deadline_ratio=0.50,
        real_time_safe=0,
    )])
    _write_mode_csv(
        sweep_root,
        "nonfeasible",
        [_make_sweep_row(mode="unbounded", horizon=18, control_interval_s=0.04, convergence_time_s=1.4, p95_deadline_ratio=0.08)],
    )
    defaults_updater.snapshot_current_sweep_winners(1)

    _write_mode_csv(sweep_root, "feasible", [_make_sweep_row(
        mode="deadline_enforced",
        horizon=40,
        control_interval_s=0.07,
        convergence_time_s=2.5,
        p95_deadline_ratio=0.60,
        real_time_safe=0,
    )])
    _write_mode_csv(
        sweep_root,
        "nonfeasible",
        [_make_sweep_row(mode="unbounded", horizon=12, control_interval_s=0.03, convergence_time_s=1.0, p95_deadline_ratio=0.02)],
    )

    defaults_updater.update_defaults_from_best_full_sweep(1)

    updated_profiles = json.loads(profiles_path.read_text(encoding="utf-8"))
    assert updated_profiles["1"]["n_horizon"] == 12
    assert updated_profiles["1"]["t_step"] == 0.03
    assert prepared == [1]


def test_snapshot_current_profile_saves_full_link_profile(tmp_path, monkeypatch):
    monkeypatch.setattr(defaults_updater, "PROJECT_ROOT", tmp_path)
    configs_dir = tmp_path / "configs"
    configs_dir.mkdir(parents=True)
    (configs_dir / "profiles.json").write_text(
        json.dumps(
            {
                "1": {
                    "n_horizon": 20,
                    "t_step": 0.04,
                    "w_energy_stage": 9.5,
                    "qp_solver_iter_max": 321,
                }
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )

    snapshot_path = defaults_updater.snapshot_current_profile(
        1,
        tmp_path / "PreSweep",
        sweep_args={"sweep_start": 5, "sweep_stop": 75},
        pass_label="PreSweep",
    )

    payload = json.loads(snapshot_path.read_text(encoding="utf-8"))
    assert payload["pass_label"] == "PreSweep"
    assert payload["profile"]["n_horizon"] == 20
    assert payload["profile"]["t_step"] == 0.04
    assert payload["profile"]["w_energy_stage"] == 9.5
    assert payload["profile"]["qp_solver_iter_max"] == 321
    assert payload["sweep_args"]["sweep_start"] == 5


def test_finalize_full_pipeline_showdown_prefers_pre_feasible_and_restores_full_snapshot(tmp_path, monkeypatch):
    pre_root, post_root, showdown_root = _configure_full_pipeline_paths(tmp_path, monkeypatch)

    configs_dir = tmp_path / "configs"
    configs_dir.mkdir(parents=True)
    profiles_path = configs_dir / "profiles.json"
    profiles_path.write_text(json.dumps({"1": {"n_horizon": 5, "t_step": 0.1}}, indent=2) + "\n", encoding="utf-8")

    pre_snapshot = _write_profile_snapshot(
        pre_root,
        {"n_horizon": 30, "t_step": 0.06, "w_energy_stage": 101.0, "qp_solver_iter_max": 777},
    )
    post_snapshot = _write_profile_snapshot(
        post_root,
        {"n_horizon": 18, "t_step": 0.03, "w_energy_stage": 202.0, "qp_solver_iter_max": 888},
    )

    _write_mode_csv(pre_root, "feasible", [_make_sweep_row(mode="deadline_enforced", horizon=15, control_interval_s=0.04, convergence_time_s=1.2, p95_deadline_ratio=0.04)])
    _write_mode_csv(post_root, "feasible", [_make_sweep_row(mode="deadline_enforced", horizon=25, control_interval_s=0.05, convergence_time_s=1.5, p95_deadline_ratio=0.05)])
    _write_mode_csv(pre_root, "nonfeasible", [_make_sweep_row(mode="unbounded", horizon=12, control_interval_s=0.03, convergence_time_s=0.9, p95_deadline_ratio=0.02)])
    _write_mode_csv(post_root, "nonfeasible", [_make_sweep_row(mode="unbounded", horizon=10, control_interval_s=0.02, convergence_time_s=0.7, p95_deadline_ratio=0.01)])

    captured_candidates: list[tuple[str, str, int, Path]] = []

    def fake_run_showdown_candidates(n_links, *, mode, pass_label, sweep_root, snapshot_path, candidates):
        captured_candidates.append((pass_label, mode, len(candidates), Path(snapshot_path)))
        recommended = None
        if mode == "feasible" and pass_label == "pre":
            recommended = {
                "horizon": 14,
                "control_interval_s": 0.041,
                "convergence_time_s": 1.0,
                "p95_deadline_ratio": 0.04,
                "p95_solve_ms": 1.6,
                "control_interval_ms": 41,
                "mode": "deadline_enforced",
                "status": "success",
                "failure_category": "none",
                "converged": 1,
                "final_hold_duration_s": 5.0,
                "cart_position_limit": 0.5,
                "max_cart_excursion_m": 0.1,
                "real_time_safe": 1,
                "missed_deadlines": 0,
                "max_solve_ms": 2.0,
                "score": 0.08,
                "showdown_pass": "pre",
                "showdown_mode": "feasible",
                "snapshot_path": str(pre_snapshot),
            }
        elif mode == "feasible" and pass_label == "post":
            recommended = {
                "horizon": 24,
                "control_interval_s": 0.052,
                "convergence_time_s": 1.4,
                "p95_deadline_ratio": 0.05,
                "p95_solve_ms": 2.1,
                "control_interval_ms": 52,
                "mode": "deadline_enforced",
                "status": "success",
                "failure_category": "none",
                "converged": 1,
                "final_hold_duration_s": 5.0,
                "cart_position_limit": 0.5,
                "max_cart_excursion_m": 0.1,
                "real_time_safe": 1,
                "missed_deadlines": 0,
                "max_solve_ms": 2.5,
                "score": 0.22,
                "showdown_pass": "post",
                "showdown_mode": "feasible",
                "snapshot_path": str(post_snapshot),
            }
        elif mode == "nonfeasible" and pass_label == "pre":
            recommended = {
                "horizon": 12,
                "control_interval_s": 0.03,
                "convergence_time_s": 0.9,
                "p95_deadline_ratio": 0.02,
                "p95_solve_ms": 0.8,
                "control_interval_ms": 30,
                "mode": "unbounded",
                "status": "success",
                "failure_category": "none",
                "converged": 1,
                "final_hold_duration_s": 5.0,
                "cart_position_limit": 0.5,
                "max_cart_excursion_m": 0.1,
                "score": 0.14,
                "showdown_pass": "pre",
                "showdown_mode": "nonfeasible",
                "snapshot_path": str(pre_snapshot),
            }
        else:
            recommended = {
                "horizon": 10,
                "control_interval_s": 0.02,
                "convergence_time_s": 0.7,
                "p95_deadline_ratio": 0.01,
                "p95_solve_ms": 0.4,
                "control_interval_ms": 20,
                "mode": "unbounded",
                "status": "success",
                "failure_category": "none",
                "converged": 1,
                "final_hold_duration_s": 5.0,
                "cart_position_limit": 0.5,
                "max_cart_excursion_m": 0.1,
                "score": 0.05,
                "showdown_pass": "post",
                "showdown_mode": "nonfeasible",
                "snapshot_path": str(post_snapshot),
            }
        return {"recommended_row": recommended}

    rendered: list[str] = []
    published: list[tuple[str, str]] = []
    final_runs: list[int] = []
    prepared: list[int] = []

    monkeypatch.setattr(defaults_updater, "_run_showdown_candidates", fake_run_showdown_candidates)
    monkeypatch.setattr(defaults_updater, "_render_showdown_winner", lambda n_links, winner, *, label, print_steps: rendered.append(label) or (showdown_root / label))
    monkeypatch.setattr(defaults_updater, "_publish_canonical_sweep_mode", lambda n_links, mode, *, pass_label: published.append((pass_label, mode)))
    monkeypatch.setattr(defaults_updater, "run_profile_all_modes", lambda n_links, print_steps=True: final_runs.append(n_links))
    monkeypatch.setattr(defaults_updater, "prepare_runtime_assets", lambda n_links: prepared.append(n_links))

    defaults_updater.finalize_full_pipeline_showdown(1, print_steps=False)

    updated_profiles = json.loads(profiles_path.read_text(encoding="utf-8"))
    profile = updated_profiles["1"]
    assert profile["w_energy_stage"] == 101.0
    assert profile["qp_solver_iter_max"] == 777
    assert profile["n_horizon"] == 14
    assert profile["t_step"] == 0.041
    assert sorted(rendered) == ["FeasibleWinner", "NonfeasibleWinner"]
    assert ("pre", "feasible") in published
    assert ("post", "nonfeasible") in published
    assert final_runs == [1]
    assert prepared == [1]
    assert ("pre", "feasible", 1, pre_snapshot) in captured_candidates
    assert ("post", "feasible", 1, post_snapshot) in captured_candidates
    assert ("pre", "nonfeasible", 1, pre_snapshot) in captured_candidates
    assert ("post", "nonfeasible", 1, post_snapshot) in captured_candidates


def test_finalize_full_pipeline_showdown_falls_back_to_best_nonfeasible(tmp_path, monkeypatch):
    pre_root, post_root, showdown_root = _configure_full_pipeline_paths(tmp_path, monkeypatch)

    configs_dir = tmp_path / "configs"
    configs_dir.mkdir(parents=True)
    profiles_path = configs_dir / "profiles.json"
    profiles_path.write_text(json.dumps({"1": {"n_horizon": 5, "t_step": 0.1}}, indent=2) + "\n", encoding="utf-8")

    pre_snapshot = _write_profile_snapshot(pre_root, {"n_horizon": 16, "t_step": 0.04, "w_energy_stage": 11.0})
    post_snapshot = _write_profile_snapshot(post_root, {"n_horizon": 22, "t_step": 0.03, "w_energy_stage": 22.0})
    _write_mode_csv(pre_root, "feasible", [_make_sweep_row(mode="deadline_enforced", horizon=15, control_interval_s=0.04, convergence_time_s=1.2, p95_deadline_ratio=0.04, real_time_safe=0)])
    _write_mode_csv(post_root, "feasible", [_make_sweep_row(mode="deadline_enforced", horizon=25, control_interval_s=0.05, convergence_time_s=1.5, p95_deadline_ratio=0.05, real_time_safe=0)])
    _write_mode_csv(pre_root, "nonfeasible", [_make_sweep_row(mode="unbounded", horizon=18, control_interval_s=0.04, convergence_time_s=1.2, p95_deadline_ratio=0.04)])
    _write_mode_csv(post_root, "nonfeasible", [_make_sweep_row(mode="unbounded", horizon=12, control_interval_s=0.03, convergence_time_s=0.8, p95_deadline_ratio=0.02)])

    monkeypatch.setattr(
        defaults_updater,
        "_run_showdown_candidates",
        lambda n_links, *, mode, pass_label, sweep_root, snapshot_path, candidates: {
            "recommended_row": (
                None
                if mode == "feasible"
                else {
                    "horizon": 12 if pass_label == "post" else 18,
                    "control_interval_s": 0.03 if pass_label == "post" else 0.04,
                    "convergence_time_s": 0.8 if pass_label == "post" else 1.2,
                    "p95_deadline_ratio": 0.02 if pass_label == "post" else 0.04,
                    "p95_solve_ms": 0.6 if pass_label == "post" else 1.2,
                    "control_interval_ms": 30 if pass_label == "post" else 40,
                    "mode": "unbounded",
                    "status": "success",
                    "failure_category": "none",
                    "converged": 1,
                    "final_hold_duration_s": 5.0,
                    "cart_position_limit": 0.5,
                    "max_cart_excursion_m": 0.1,
                    "score": 0.05 if pass_label == "post" else 0.20,
                    "showdown_pass": pass_label,
                    "showdown_mode": mode,
                    "snapshot_path": str(post_snapshot if pass_label == "post" else pre_snapshot),
                }
            )
        },
    )
    monkeypatch.setattr(defaults_updater, "_render_showdown_winner", lambda n_links, winner, *, label, print_steps: showdown_root / label)
    monkeypatch.setattr(defaults_updater, "_publish_canonical_sweep_mode", lambda *args, **kwargs: None)
    monkeypatch.setattr(defaults_updater, "run_profile_all_modes", lambda *args, **kwargs: None)
    monkeypatch.setattr(defaults_updater, "prepare_runtime_assets", lambda *args, **kwargs: None)

    defaults_updater.finalize_full_pipeline_showdown(1, print_steps=False)

    updated_profiles = json.loads(profiles_path.read_text(encoding="utf-8"))
    assert updated_profiles["1"]["w_energy_stage"] == 22.0
    assert updated_profiles["1"]["n_horizon"] == 12
    assert updated_profiles["1"]["t_step"] == 0.03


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
                            "w_energy_terminal": 12.0,
                            "w_upright_terminal": 46.0,
                            "w_angular_velocity_terminal": 2.5,
                            "w_cart_position_terminal": 5.5,
                            "w_cart_velocity_terminal": 1.2,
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
    assert profile["w_energy_stage"] == 24.0
    assert profile["input_regularization"] == 0.005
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
