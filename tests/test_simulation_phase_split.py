"""Unit tests for phase split helpers used by the timing benchmark."""
from __future__ import annotations

import numpy as np

from simulation import _phase_name_for_state, _phase_split_time_series, build_initial_state
from template_model import get_default_parameters, pack_state


def test_hanging_initial_state_is_transient():
    params = get_default_parameters(4)
    state = build_initial_state(params)

    assert _phase_name_for_state(state, params) == "transient"


def test_near_upright_state_is_tracking():
    params = get_default_parameters(4)
    state = pack_state(
        pos=0.0,
        theta=np.zeros(params.n_links, dtype=float),
        dpos=0.0,
        dtheta=np.zeros(params.n_links, dtype=float),
    )

    assert _phase_name_for_state(state, params) == "tracking"


def test_phase_split_time_series_groups_by_phase():
    grouped = _phase_split_time_series(
        ["transient", "tracking", "transient"],
        np.asarray([1.0, 2.0, 3.0], dtype=float),
    )

    assert np.allclose(grouped["transient"], np.asarray([1.0, 3.0], dtype=float))
    assert np.allclose(grouped["tracking"], np.asarray([2.0], dtype=float))
