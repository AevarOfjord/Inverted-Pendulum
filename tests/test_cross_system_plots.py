"""Tests for cross-system plot generation with partial data availability."""
from __future__ import annotations

import json

from visualization.cross_system import plot_cross_system_comparison, plot_scaling_analysis


def test_cross_system_plots_work_with_single_available_link_count(tmp_path):
    run_dir = tmp_path / "1 Pendulum" / "Results" / "Feasible"
    run_dir.mkdir(parents=True)
    (run_dir / "run_metrics.json").write_text(
        json.dumps(
            {
                "control_interval_s": 0.05,
                "horizon": 20,
                "horizon_time_s": 1.0,
                "convergence_metrics": {
                    "converged": 1,
                    "convergence_time_s": 2.5,
                },
                "timing_metrics": {
                    "avg_ms": 1.2,
                    "p95_ms": 2.1,
                    "max_ms": 2.8,
                },
                "trajectory_metrics": {
                    "max_cart_excursion_m": 0.4,
                },
                "control_metrics": {
                    "peak_force_N": 12.0,
                },
            }
        ),
        encoding="utf-8",
    )

    comparison_path = plot_cross_system_comparison(tmp_path)
    scaling_path = plot_scaling_analysis(tmp_path)

    assert comparison_path is not None
    assert comparison_path.exists()
    assert scaling_path is not None
    assert scaling_path.exists()
