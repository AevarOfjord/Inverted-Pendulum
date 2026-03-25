"""Tests for skipping intermediate plots/GIFs during full-pipeline stages."""
from __future__ import annotations

import pytest

import sweep
import tuning_cmaes
from io_csv import save_sweep_summary_csv


def test_analyze_single_csv_can_skip_artifacts(tmp_path, monkeypatch, make_row):
    row = make_row(mode="deadline_enforced")
    summary_csv = save_sweep_summary_csv([row], tmp_path)

    monkeypatch.setattr(sweep, "_enrich_sweep_rows", lambda rows, _n_links: None)
    monkeypatch.setattr(sweep, "_revalidate_top_candidates", lambda *args, **kwargs: None)
    monkeypatch.setattr(
        sweep,
        "save_control_interval_sweep_summary_markdown",
        lambda *args, **kwargs: pytest.fail("markdown report should be skipped"),
    )
    monkeypatch.setattr(
        sweep,
        "plot_top3_metrics_vs_horizon",
        lambda *args, **kwargs: pytest.fail("metrics plot should be skipped"),
    )
    monkeypatch.setattr(
        sweep,
        "plot_top3_summary",
        lambda *args, **kwargs: pytest.fail("summary plot should be skipped"),
    )
    monkeypatch.setattr(
        sweep,
        "plot_control_interval_sweep_landscape",
        lambda *args, **kwargs: pytest.fail("landscape plot should be skipped"),
    )
    monkeypatch.setattr(
        sweep,
        "plot_control_interval_sweep_tradeoffs",
        lambda *args, **kwargs: pytest.fail("tradeoff plot should be skipped"),
    )
    monkeypatch.setattr(
        sweep,
        "_ensure_top_row_csvs",
        lambda *args, **kwargs: pytest.fail("top-row CSV generation should be skipped"),
    )
    monkeypatch.setattr(
        sweep,
        "save_top_control_interval_gif",
        lambda *args, **kwargs: pytest.fail("GIF generation should be skipped"),
    )

    metadata = sweep._analyze_single_csv(
        summary_csv,
        tmp_path,
        n_links=1,
        mode_label="deadline_enforced",
        force_deadline=True,
        verbose=False,
        render_artifacts=False,
    )

    assert metadata is not None
    assert metadata["recommended_row"] is not None


def test_run_cmaes_weight_tuning_can_skip_artifacts(monkeypatch, tmp_path):
    from tests.test_tuning_cmaes import _install_fake_tuner_environment

    _install_fake_tuner_environment(monkeypatch, tmp_path)
    monkeypatch.setattr(
        tuning_cmaes,
        "_plot_trial_history",
        lambda *args, **kwargs: pytest.fail("trial-history plots should be skipped"),
    )
    monkeypatch.setattr(
        tuning_cmaes,
        "save_control_interval_sweep_summary_markdown",
        lambda *args, **kwargs: pytest.fail("rerun markdown should be skipped"),
    )
    monkeypatch.setattr(
        tuning_cmaes,
        "plot_top3_metrics_vs_horizon",
        lambda *args, **kwargs: pytest.fail("rerun metrics plot should be skipped"),
    )
    monkeypatch.setattr(
        tuning_cmaes,
        "plot_top3_summary",
        lambda *args, **kwargs: pytest.fail("rerun summary plot should be skipped"),
    )
    monkeypatch.setattr(
        tuning_cmaes,
        "plot_control_interval_sweep_landscape",
        lambda *args, **kwargs: pytest.fail("rerun landscape plot should be skipped"),
    )
    monkeypatch.setattr(
        tuning_cmaes,
        "plot_control_interval_sweep_tradeoffs",
        lambda *args, **kwargs: pytest.fail("rerun tradeoff plot should be skipped"),
    )
    monkeypatch.setattr(
        tuning_cmaes,
        "save_top_control_interval_gif",
        lambda *args, **kwargs: pytest.fail("rerun GIF should be skipped"),
    )
    monkeypatch.setattr(
        tuning_cmaes,
        "save_comparison_gif",
        lambda *args, **kwargs: pytest.fail("comparison GIF should be skipped"),
    )

    result = tuning_cmaes.run_cmaes_weight_tuning(
        1,
        generations=1,
        max_evals=2,
        popsize=2,
        seed=11,
        output_directory=tmp_path / "run",
        progress=False,
        render_artifacts=False,
    )

    assert result["trial_count"] == 2
    assert (tmp_path / "run" / "best_result.json").exists()
    assert not (tmp_path / "run" / "objective_history.png").exists()
