"""Regression tests for pendulum animation panels."""
from __future__ import annotations

import matplotlib
import numpy as np

matplotlib.use("Agg", force=True)
import matplotlib.pyplot as plt
from matplotlib.colors import to_rgba

from template_model import get_default_parameters, pack_state
from visualization.animation import create_pendulum_panel, panel_artists, update_pendulum_panel
from visualization.plots import animation_stride
from visualization.theme import link_color


def test_create_pendulum_panel_builds_colored_trails_for_each_link_end():
    params = get_default_parameters(3)
    states = np.vstack(
        [
            pack_state(
                pos=0.03 * step,
                theta=np.array(
                    [
                        np.pi - 0.10 - 0.03 * step,
                        np.pi + 0.06 + 0.02 * step,
                        np.pi - 0.04 + 0.015 * step,
                    ],
                    dtype=float,
                ),
                dpos=0.0,
                dtheta=np.zeros(params.n_links, dtype=float),
            ).reshape(-1)
            for step in range(6)
        ]
    )

    figure, axis = plt.subplots(figsize=(8, 4.5))
    try:
        panel = create_pendulum_panel(axis, params, "Test Panel", states)
        update_pendulum_panel(panel, states.shape[0] - 1)

        assert len(panel["trails"]) == params.n_links
        assert len(panel["track_end_markers"]) == 6
        assert panel["link_end_positions"].shape == (states.shape[0], params.n_links, 2)
        assert all(trail in panel_artists(panel) for trail in panel["trails"])
        assert all(marker in panel_artists(panel) for marker in panel["track_end_markers"])
        track_labels = {text.get_text() for text in panel["motion_axis"].texts}
        assert {"-1.5 m", "+1.5 m"} <= track_labels

        for index, trail in enumerate(panel["trails"]):
            x_data = np.asarray(trail.get_xdata(), dtype=float)
            y_data = np.asarray(trail.get_ydata(), dtype=float)
            expected_rgb = np.array(to_rgba(link_color(index))[:3])
            actual_rgb = np.array(to_rgba(trail.get_color())[:3])

            assert x_data.shape == y_data.shape
            assert x_data.size > states.shape[0] - 1
            assert np.allclose(actual_rgb, expected_rgb)
            assert trail.get_alpha() is not None and float(trail.get_alpha()) > 0.0
    finally:
        plt.close(figure)


def test_animation_stride_limits_the_frame_rate():
    assert animation_stride(0.02) == 3
    assert animation_stride(0.05) == 1
    assert animation_stride(0.07) == 1
