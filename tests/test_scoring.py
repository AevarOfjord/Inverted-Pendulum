"""Unit tests for scoring.py — hard-gate filtering and percentile-rank scoring."""

import pytest

from scoring import (
    compute_control_interval_score,
    get_no_scored_rows_message,
    get_plot_title_suffix,
    get_top_rows,
)


class TestSingleFeasibleRow:
    def test_single_feasible_row(self, make_row):
        row = make_row()
        metadata = compute_control_interval_score([row])

        assert metadata["scoring_mode"] == "strict"
        assert metadata["strict_candidate_count"] == 1
        assert metadata["recommended_row"] is not None
        assert row["score"] == pytest.approx(0.0)
        assert row["rank"] == 1
        assert row["is_recommended"] == 1


class TestTwoRowsRanking:
    def test_faster_convergence_wins(self, make_row):
        fast = make_row(convergence_time_s=2.0)
        slow = make_row(convergence_time_s=8.0)
        metadata = compute_control_interval_score([fast, slow])

        assert metadata["scoring_mode"] == "strict"
        assert fast["rank"] == 1
        assert slow["rank"] == 2
        assert metadata["recommended_row"]["convergence_time_s"] == pytest.approx(2.0)

    def test_tied_convergence_stays_tied(self, make_row):
        first = make_row(convergence_time_s=3.0, horizon=20)
        second = make_row(convergence_time_s=3.0, horizon=25)
        metadata = compute_control_interval_score([first, second])

        assert metadata["scoring_mode"] == "strict"
        assert first["score"] == pytest.approx(second["score"])
        assert {first["rank"], second["rank"]} == {1, 2}


class TestHardGateFailedRun:
    def test_failed_run_excluded(self, make_row):
        row = make_row(status="failed", convergence_time_s=float("nan"))
        metadata = compute_control_interval_score([row])

        assert row["exclusion_reason"] == "failed_run"
        assert metadata["recommended_row"] is None
        assert metadata["exclusion_counts"]["failed_run"] == 1


class TestHardGateNonfiniteConvergence:
    def test_nonfinite_convergence_excluded(self, make_row):
        row = make_row(convergence_time_s=float("nan"), status="success")
        metadata = compute_control_interval_score([row])

        assert row["exclusion_reason"] == "nonfinite_convergence"
        assert metadata["recommended_row"] is None


class TestHardGateTrackExceeded:
    def test_track_limit_exceeded(self, make_row):
        row = make_row(max_cart_excursion_m=1.5)
        metadata = compute_control_interval_score([row])

        assert row["exclusion_reason"] == "track_limit_exceeded"
        assert metadata["recommended_row"] is None

    def test_track_limit_uses_per_run_override(self, make_row):
        # Cart excursion 1.5 exceeds default 1.0 but not the per-run 2.0 limit
        row = make_row(
            max_cart_excursion_m=1.5,
            cart_position_limit=2.0,
        )
        metadata = compute_control_interval_score([row])
        assert row["exclusion_reason"] == "feasible"
        assert metadata["recommended_row"] is not None


class TestHardGateIncompleteHold:
    def test_short_hold_is_excluded(self, make_row):
        row = make_row(final_hold_duration_s=1.9)
        metadata = compute_control_interval_score([row])

        assert row["exclusion_reason"] == "incomplete_hold"
        assert metadata["recommended_row"] is None

    def test_partial_hold_with_short_final_streak_is_excluded(self, make_row):
        row = make_row(balance_fraction=0.95, final_hold_duration_s=1.5)
        metadata = compute_control_interval_score([row])

        assert row["exclusion_reason"] == "incomplete_hold"
        assert metadata["recommended_row"] is None

    def test_two_second_final_hold_passes_even_with_earlier_exits(self, make_row):
        row = make_row(
            balance_fraction=0.3,
            balance_exit_count=3,
            final_hold_duration_s=2.1,
        )
        metadata = compute_control_interval_score([row])

        assert row["exclusion_reason"] == "feasible"
        assert metadata["recommended_row"] is not None

    def test_two_second_hold_passes(self, make_row):
        row = make_row(final_hold_duration_s=2.0, balance_fraction=1.0, balance_exit_count=0)
        metadata = compute_control_interval_score([row])

        assert row["exclusion_reason"] == "feasible"
        assert metadata["recommended_row"] is not None


class TestHardGateDeadlineMissed:
    def test_deadline_missed_excluded(self, make_row):
        row = make_row(real_time_safe=0, missed_deadlines=1, max_solve_ms=25.0)
        metadata = compute_control_interval_score([row])

        assert row["exclusion_reason"] == "deadline_missed"
        assert metadata["recommended_row"] is None

    def test_unbounded_mode_ignores_deadline_misses(self, make_row):
        row = make_row(
            mode="unbounded",
            real_time_safe=0,
            missed_deadlines=5,
            max_solve_ms=25.0,
        )
        metadata = compute_control_interval_score([row])

        assert row["exclusion_reason"] == "feasible"
        assert metadata["recommended_row"] is not None


class TestNoFallbackTiers:
    def test_no_relaxed_fallback(self, make_row):
        """When hold is incomplete, row is excluded — no fallback."""
        row = make_row(final_hold_duration_s=1.0)
        metadata = compute_control_interval_score([row])

        assert metadata["scoring_mode"] == "no_viable_config"
        assert metadata["recommended_row"] is None


class TestAllRowsExcluded:
    def test_all_failed(self, make_row):
        rows = [
            make_row(status="failed", convergence_time_s=float("nan")),
            make_row(status="failed", convergence_time_s=float("nan")),
        ]
        metadata = compute_control_interval_score(rows)

        assert metadata["scoring_mode"] == "no_viable_config"
        assert metadata["recommended_row"] is None
        assert metadata["exclusion_counts"]["failed_run"] == 2

    def test_all_incomplete_hold(self, make_row):
        rows = [
            make_row(final_hold_duration_s=0.5),
            make_row(final_hold_duration_s=1.5, balance_exit_count=1),
        ]
        metadata = compute_control_interval_score(rows)

        assert metadata["scoring_mode"] == "no_viable_config"
        assert metadata["recommended_row"] is None
        assert metadata["exclusion_counts"]["incomplete_hold"] == 2


class TestPercentileNormalization:
    def test_percentile_scoring(self, make_row):
        rows = [
            make_row(convergence_time_s=2.0, p95_solve_ms=1.0, p95_deadline_ratio=0.01),
            make_row(convergence_time_s=5.0, p95_solve_ms=2.0, p95_deadline_ratio=0.02),
            make_row(convergence_time_s=8.0, p95_solve_ms=3.0, p95_deadline_ratio=0.03),
        ]
        metadata = compute_control_interval_score(rows)

        assert metadata["scoring_mode"] == "strict"
        scored = sorted(rows, key=lambda r: r["convergence_time_s"])
        fastest = scored[0]
        slowest = scored[-1]

        assert fastest["score"] == pytest.approx(0.0)
        assert slowest["score"] == pytest.approx(1.0)

        for row in rows:
            assert 0.0 <= row["score"] <= 1.0


class TestGetTopRowsLimit:
    def test_get_top_rows_limit(self, make_row):
        rows = [
            make_row(convergence_time_s=float(i))
            for i in range(1, 16)
        ]
        compute_control_interval_score(rows)
        top = get_top_rows(rows, limit=5)

        assert len(top) == 5
        scores = [r["score"] for r in top]
        assert scores == sorted(scores)


class TestGetNoScoredRowsMessage:
    def test_all_failed_message(self, make_row):
        metadata = {
            "exclusion_counts": {"failed_run": 5, "nonfinite_convergence": 0,
                                 "incomplete_hold": 0, "track_limit_exceeded": 0,
                                 "deadline_missed": 0,
                                 "feasible": 0},
        }
        msg = get_no_scored_rows_message(metadata)
        assert "5 failed" in msg

    def test_incomplete_hold_message(self, make_row):
        metadata = {
            "exclusion_counts": {"failed_run": 0, "nonfinite_convergence": 0,
                                 "incomplete_hold": 10, "track_limit_exceeded": 0,
                                 "deadline_missed": 0,
                                 "feasible": 0},
        }
        msg = get_no_scored_rows_message(metadata)
        assert "2s" in msg
        assert "10" in msg


class TestGetPlotTitleSuffix:
    def test_strict_mode_empty_suffix(self):
        assert get_plot_title_suffix({"scoring_mode": "strict"}) == ""

    def test_no_viable_config_suffix(self):
        suffix = get_plot_title_suffix({"scoring_mode": "no_viable_config"})
        assert "no config" in suffix


class TestGateOrder:
    """Verify that gates are checked in the documented order."""

    def test_failed_before_convergence(self, make_row):
        row = make_row(status="failed", convergence_time_s=float("nan"), balance_fraction=0.0)
        compute_control_interval_score([row])
        assert row["exclusion_reason"] == "failed_run"

    def test_convergence_before_track(self, make_row):
        row = make_row(
            convergence_time_s=float("nan"),
            max_cart_excursion_m=5.0,
            balance_fraction=0.0,
        )
        compute_control_interval_score([row])
        assert row["exclusion_reason"] == "nonfinite_convergence"

    def test_track_before_balance_fraction(self, make_row):
        row = make_row(
            max_cart_excursion_m=5.0,
            final_hold_duration_s=12.0,
        )
        compute_control_interval_score([row])
        assert row["exclusion_reason"] == "track_limit_exceeded"

    def test_hold_before_track(self, make_row):
        row = make_row(
            final_hold_duration_s=1.0,
            max_cart_excursion_m=5.0,
        )
        compute_control_interval_score([row])
        assert row["exclusion_reason"] == "incomplete_hold"

    def test_deadline_is_last_gate(self, make_row):
        row = make_row(
            real_time_safe=0,
            missed_deadlines=2,
        )
        compute_control_interval_score([row])
        assert row["exclusion_reason"] == "deadline_missed"
