"""Unit tests for scoring.py — sweep scoring and feasibility logic."""
import math

import pytest

from scoring import (
    compute_control_interval_score,
    get_no_scored_rows_message,
    get_plot_title_suffix,
    get_top_rows,
)


class TestStrictModeSingleRow:
    def test_strict_mode_single_row(self, make_row):
        row = make_row()
        metadata = compute_control_interval_score([row])

        assert metadata["scoring_mode"] == "strict"
        assert metadata["strict_candidate_count"] == 1
        assert metadata["recommended_row"] is not None
        # Single row gets min-max normalized to 0
        assert row["score"] == pytest.approx(0.0)
        assert row["rank"] == 1
        assert row["is_recommended"] == 1


class TestStrictModeTwoRowsRanking:
    def test_strict_mode_two_rows_ranking(self, make_row):
        fast_row = make_row(convergence_time_s=2.0, p95_solve_ms=12.0)
        slow_row = make_row(convergence_time_s=8.0, p95_solve_ms=12.0)
        metadata = compute_control_interval_score([fast_row, slow_row])

        assert metadata["scoring_mode"] == "strict"
        assert fast_row["ranking_mode"] == "strict"
        assert slow_row["ranking_mode"] == "strict"
        # Faster convergence should be rank 1 (lower score)
        assert fast_row["rank"] == 1
        assert slow_row["rank"] == 2
        assert metadata["recommended_row"]["convergence_time_s"] == pytest.approx(2.0)


class TestFallbackToRelaxedMaxSolve:
    def test_fallback_to_relaxed_max_solve(self, make_row):
        # max_solve_ms > control_interval_ms fails strict, but convergence finite and track OK
        row = make_row(max_solve_ms=25.0, control_interval_ms=20)
        metadata = compute_control_interval_score([row])

        assert metadata["scoring_mode"] == "relaxed_max_solve"
        assert metadata["strict_candidate_count"] == 0
        assert metadata["relaxed_candidate_count"] == 1
        assert metadata["recommended_row"] is not None


class TestFallbackToFullyRelaxed:
    def test_fallback_to_fully_relaxed(self, make_row):
        # Cart excursion exceeds TRACK_HALF_LENGTH_M=1.0 AND max_solve > interval
        row = make_row(
            max_cart_excursion_m=1.5,
            max_solve_ms=25.0,
            control_interval_ms=20,
        )
        metadata = compute_control_interval_score([row])

        assert metadata["scoring_mode"] == "relaxed_max_solve_and_track"
        assert metadata["relaxed_candidate_count"] == 0
        assert metadata["recommended_row"] is not None


class TestAllFailedRuns:
    def test_all_failed_runs(self, make_row):
        row1 = make_row(status="failed", convergence_time_s=float("nan"))
        row2 = make_row(status="failed", convergence_time_s=float("nan"))
        metadata = compute_control_interval_score([row1, row2])

        assert metadata["scoring_mode"] == "unranked"
        assert metadata["recommended_row"] is None
        assert metadata["exclusion_counts"]["failed_run"] == 2


class TestNonfiniteConvergenceExcluded:
    def test_nonfinite_convergence_excluded(self, make_row):
        row = make_row(convergence_time_s=float("nan"), status="success")
        metadata = compute_control_interval_score([row])

        assert row["exclusion_reason"] == "nonfinite_convergence"
        assert metadata["recommended_row"] is None


class TestExclusionReasonForEachCase:
    def test_failed_run_exclusion(self, make_row):
        row = make_row(status="failed", convergence_time_s=float("nan"))
        compute_control_interval_score([row])
        assert row["exclusion_reason"] == "failed_run"

    def test_nonfinite_convergence_exclusion(self, make_row):
        row = make_row(status="success", convergence_time_s=float("nan"))
        compute_control_interval_score([row])
        assert row["exclusion_reason"] == "nonfinite_convergence"

    def test_track_limit_exceeded_exclusion_fallback(self, make_row):
        # Convergence finite but cart > TRACK_HALF_LENGTH_M=1.0, NO cart_position_limit in row
        row = make_row(status="success", convergence_time_s=5.0, max_cart_excursion_m=1.5)
        compute_control_interval_score([row])
        assert row["exclusion_reason"] == "track_limit_exceeded"

    def test_track_limit_exceeded_exclusion_override(self, make_row):
        # Cart excursion = 1.5, which is > 1.0 (fallback) but <= 2.0 (row constraint)
        row1 = make_row(
            status="success",
            convergence_time_s=5.0,
            max_cart_excursion_m=1.5,
            cart_position_limit=2.0,  # e.g., 7-link pendulum
        )
        compute_control_interval_score([row1])
        assert row1["exclusion_reason"] == "strict_feasible"  # 1.5 < 2.0 is allowed

        # Cart excursion = 2.5, which is > 2.0 (row constraint)
        row2 = make_row(
            status="success",
            convergence_time_s=5.0,
            max_cart_excursion_m=2.5,
            cart_position_limit=2.0,
        )
        compute_control_interval_score([row2])
        assert row2["exclusion_reason"] == "track_limit_exceeded"

    def test_max_solve_exceeds_interval_exclusion(self, make_row):
        # Convergence finite, track OK, but max_solve >= interval
        row = make_row(
            status="success",
            convergence_time_s=5.0,
            max_cart_excursion_m=0.5,
            max_solve_ms=25.0,
            control_interval_ms=20,
        )
        compute_control_interval_score([row])
        assert row["exclusion_reason"] == "max_solve_exceeds_interval"

    def test_strict_feasible_exclusion_reason(self, make_row):
        row = make_row()
        compute_control_interval_score([row])
        assert row["exclusion_reason"] == "strict_feasible"


class TestMinMaxNormalization:
    def test_min_max_normalization(self, make_row):
        rows = [
            make_row(convergence_time_s=2.0, p95_solve_ms=10.0),
            make_row(convergence_time_s=5.0, p95_solve_ms=10.0),
            make_row(convergence_time_s=8.0, p95_solve_ms=10.0),
        ]
        metadata = compute_control_interval_score(rows)

        assert metadata["scoring_mode"] == "strict"
        scored = sorted(rows, key=lambda r: r["convergence_time_s"])
        fastest = scored[0]   # convergence_time_s=2.0
        slowest = scored[-1]  # convergence_time_s=8.0

        # Fastest row gets score closest to 0
        assert fastest["score"] == pytest.approx(0.0)
        # Slowest row gets score == 1.0 (p95 is equal, so only conv contributes, normalized to 1)
        assert slowest["score"] == pytest.approx(1.0)

        for row in rows:
            assert 0.0 <= row["score"] <= 1.0


class TestGetTopRowsLimit:
    def test_get_top_rows_limit(self, make_row):
        rows = [make_row(convergence_time_s=float(i), p95_solve_ms=10.0) for i in range(1, 16)]
        compute_control_interval_score(rows)
        top = get_top_rows(rows, limit=5)

        assert len(top) == 5
        # Results should be sorted ascending by score (fastest convergence first)
        scores = [r["score"] for r in top]
        assert scores == sorted(scores)


class TestGetNoScoredRowsMessage:
    def test_strict_candidate_count_zero_full_message(self, make_row):
        metadata = {"strict_candidate_count": 0}
        msg = get_no_scored_rows_message(metadata)
        assert "strict filtering" in msg
        assert "relaxing max-solve" in msg

    def test_strict_candidate_count_nonzero_short_message(self, make_row):
        metadata = {"strict_candidate_count": 3}
        msg = get_no_scored_rows_message(metadata)
        assert msg == "No scoreable rows with a finite score."


class TestGetPlotTitleSuffix:
    def test_strict_mode_empty_suffix(self):
        metadata = {"scoring_mode": "strict"}
        assert get_plot_title_suffix(metadata) == ""

    def test_relaxed_max_solve_suffix(self):
        metadata = {"scoring_mode": "relaxed_max_solve"}
        assert get_plot_title_suffix(metadata) == " (relaxed max-solve scoring)"

    def test_relaxed_max_solve_and_track_suffix(self):
        metadata = {"scoring_mode": "relaxed_max_solve_and_track"}
        assert get_plot_title_suffix(metadata) == " (relaxed max-solve + track scoring)"
