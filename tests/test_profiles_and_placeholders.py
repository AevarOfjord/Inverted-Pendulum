"""Tests for profile overrides and placeholder artifact generation."""
from __future__ import annotations

import json

from PIL import Image

import template_model
import template_mpc
from visualization.sweep_plots import save_placeholder_artifact


def test_profile_overrides_are_loaded_from_json(tmp_path, monkeypatch):
    profiles_path = tmp_path / "profiles.json"
    profiles_path.write_text(
        json.dumps({"3": {"n_horizon": 17, "t_step": 0.123}}, indent=2),
        encoding="utf-8",
    )
    monkeypatch.setattr(template_model, "PROFILES_PATH", profiles_path)

    params = template_model.get_default_parameters(3)

    assert params.n_horizon == 17
    assert params.t_step == 0.123


def test_placeholder_artifact_respects_png_suffix(tmp_path):
    output_path = tmp_path / "placeholder.png"

    save_placeholder_artifact("No data", output_path)

    with Image.open(output_path) as image:
        assert image.format == "PNG"


def test_placeholder_artifact_respects_gif_suffix(tmp_path):
    output_path = tmp_path / "placeholder.gif"

    save_placeholder_artifact("No data", output_path)

    with Image.open(output_path) as image:
        assert image.format == "GIF"


def test_every_link_count_uses_line_search_sqp():
    for n_links in range(1, 9):
        profile = template_mpc._solver_profile(n_links, apply_overrides=False)
        assert profile["nlp_solver_type"] == "SQP"
        assert profile["nlp_solver_max_iter"] == 3
        assert profile["globalization"] == "MERIT_BACKTRACKING"


def test_explicit_integrator_is_used_up_to_five_links():
    integrators = [template_mpc._solver_profile(n, apply_overrides=False)["integrator_type"] for n in range(1, 9)]
    assert integrators == ["ERK"] * 5 + ["IRK"] * 3
