"""Entry point for the N-link inverted pendulum MPC project.

This file is intentionally thin. All business logic lives in:
  simulation.py      — closed-loop execution, solver management, postprocessing
  sweep.py           — control-interval × horizon sweep and analysis
  defaults_updater.py — patching template_model.py with sweep winners

Kept here: matplotlib env setup (must run before any import of matplotlib),
           CLI parsing, config loading, and the __main__ dispatch block.
"""
from __future__ import annotations

import argparse
import warnings

try:
    import tomllib  # Python 3.11+
except ImportError:
    try:
        import tomli as tomllib  # type: ignore[no-redef]
    except ImportError:
        tomllib = None  # type: ignore[assignment]
from pathlib import Path
from typing import Any, Dict, Optional, cast

from runtime_env import configure_project_environment

# --- Environment setup (must run before matplotlib-heavy imports) ---
configure_project_environment()
PROJECT_ROOT = Path(__file__).resolve().parent

# --- Public API re-exports (kept for backwards compatibility) ----------------
from defaults_updater import (  # noqa: E402
    finalize_full_pipeline_showdown,
    restore_solver_defaults,
    snapshot_current_profile,
    snapshot_current_sweep_winners,
    update_defaults_from_best_full_sweep,
    update_defaults_from_cmaes,
    update_defaults_from_sweep,
)
from simulation import (  # noqa: E402
    benchmark_solver_timing,
    build_runtime_parameters,
    execute_closed_loop,
    get_output_directory,
    postprocess_saved_csv,
    prepare_runtime_assets,
)
from sweep import (  # noqa: E402
    analyze_control_interval_sweep,
    run_best_from_sweep,
    run_best_from_sweep_all_modes,
    run_profile_all_modes,
    sweep_control_intervals,
)
from tuning_cmaes import run_cmaes_weight_tuning  # noqa: E402

# ---------------------------------------------------------------------------
# Config loading
# ---------------------------------------------------------------------------

def _load_config_defaults() -> Dict[str, Any]:
    """Load sweep defaults from configs/default.toml."""
    config_path = PROJECT_ROOT / "configs" / "default.toml"
    if not config_path.exists():
        return {}
    if tomllib is None:
        warnings.warn(
            "configs/default.toml exists but no TOML parser is available. "
            "Install 'tomli' for Python < 3.11 to enable config defaults.",
            RuntimeWarning,
            stacklevel=2,
        )
        return {}
    try:
        with config_path.open("rb") as fh:
            return cast(Dict[str, Any], tomllib.load(fh))
    except Exception as exc:
        warnings.warn(
            f"Failed to read {config_path}: {exc}. Falling back to built-in CLI defaults.",
            RuntimeWarning,
            stacklevel=2,
        )
        return {}


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def parse_args() -> argparse.Namespace:
    """Parse command-line arguments, using configs/default.toml for sweep defaults."""
    cfg = _load_config_defaults()
    sweep_cfg = cfg.get("sweep", {})

    parser = argparse.ArgumentParser(
        description="Run nonlinear MPC swing-up and stabilization for a cart-pendulum system.",
    )
    parser.add_argument(
        "--links",
        type=int,
        choices=(1, 2, 3, 4, 5, 6, 7, 8),
        default=3,
        help="Number of pendulum links to simulate (default: 3).",
    )
    parser.add_argument(
        "--benchmark-timing",
        action="store_true",
        help="Measure wall-clock MPC solve time instead of plotting and animation.",
    )
    parser.add_argument(
        "--benchmark-steps",
        type=int,
        default=20,
        help="Number of MPC solves to measure in timing benchmark mode (default: 20).",
    )
    parser.add_argument(
        "--benchmark-warmup",
        type=int,
        default=3,
        help="Number of initial solves to exclude from steady-state timing stats (default: 3).",
    )
    parser.add_argument(
        "--postprocess-only",
        action="store_true",
        help="Read an existing CSV trajectory and only generate plots/GIF outputs.",
    )
    parser.add_argument(
        "--csv",
        type=Path,
        default=None,
        help="CSV file to use with --postprocess-only.",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=None,
        help="Override the output directory.",
    )
    parser.add_argument(
        "--prepare-runtime",
        action="store_true",
        help="Write the settings file of the native C++ runtime (and generate acados code with PENDULUM_SOLVER=acados).",
    )
    parser.add_argument(
        "--horizon-override",
        type=int,
        default=None,
        help="Override the default NMPC horizon for the current run.",
    )
    parser.add_argument(
        "--sweep-control-intervals",
        action="store_true",
        help="Run a control-interval-by-horizon matrix sweep.",
    )
    parser.add_argument(
        "--analyze-sweep-results",
        action="store_true",
        help="Score and report on an existing control-interval sweep.",
    )
    parser.add_argument(
        "--update-defaults-from-sweep",
        action="store_true",
        help="Update configs/profiles.json defaults with the best sweep result.",
    )
    parser.add_argument(
        "--snapshot-current-profile",
        action="store_true",
        help="Save the current link-specific profiles.json entry to the selected sweep directory.",
    )
    parser.add_argument(
        "--snapshot-current-sweep-winners",
        action="store_true",
        help="Save the current sweep winners so full-* can compare pass 1 vs pass 2.",
    )
    parser.add_argument(
        "--update-defaults-from-best-full-sweep",
        action="store_true",
        help="Update configs/profiles.json using the better of pass-1 vs pass-2 sweep winners.",
    )
    parser.add_argument(
        "--finalize-full-pipeline-showdown",
        action="store_true",
        help="Compare pre/post sweep top candidates, restore the winning settings, and publish final results.",
    )
    parser.add_argument(
        "--update-defaults-from-cmaes",
        action="store_true",
        help="Update configs/profiles.json defaults with the best saved CMA-ES result.",
    )
    parser.add_argument(
        "--restore-solver-defaults",
        action="store_true",
        help="Restore solver/integrator/weight-related profile overrides to the current code defaults.",
    )
    parser.add_argument(
        "--compare-dir",
        type=Path,
        default=None,
        help="Root directory containing Updated/ and Restore/ sweep subdirectories for comparison.",
    )
    parser.add_argument(
        "--compare-sweep-results",
        action="store_true",
        help="Merge and rank sweep results from Updated/ and Restore/ in --compare-dir.",
    )
    parser.add_argument(
        "--run-best-from-sweep",
        action="store_true",
        help="Run a single simulation using the scored sweep winner.",
    )
    parser.add_argument(
        "--skip-if-no-winner",
        action="store_true",
        help="When used with --run-best-from-sweep, skip instead of failing if no viable winner exists.",
    )
    parser.add_argument(
        "--run-all-modes",
        action="store_true",
        help="Run the current profiles.json configuration in both deadline-enforced and unbounded modes.",
    )
    parser.add_argument(
        "--regenerate-results",
        action="store_true",
        help="Re-render plots, GIFs, and metrics from existing time_series.csv files in Results/ subdirectories.",
    )
    parser.add_argument(
        "--sweep-start",
        type=int,
        default=int(sweep_cfg.get("horizon_start", 5)),
        help="Starting horizon stage count (default from config: %(default)s).",
    )
    parser.add_argument(
        "--sweep-stop",
        type=int,
        default=int(sweep_cfg.get("horizon_stop", 75)),
        help="Final horizon stage count (default from config: %(default)s).",
    )
    parser.add_argument(
        "--sweep-step",
        type=int,
        default=int(sweep_cfg.get("horizon_step", 5)),
        help="Horizon stage increment (default from config: %(default)s).",
    )
    parser.add_argument(
        "--control-interval-start-ms",
        type=int,
        default=int(sweep_cfg.get("interval_start_ms", 10)),
        help="Starting control interval in ms (default from config: %(default)s).",
    )
    parser.add_argument(
        "--control-interval-stop-ms",
        type=int,
        default=int(sweep_cfg.get("interval_stop_ms", 100)),
        help="Final control interval in ms (default from config: %(default)s).",
    )
    parser.add_argument(
        "--control-interval-step-ms",
        type=int,
        default=int(sweep_cfg.get("interval_step_ms", 10)),
        help="Control interval increment in ms (default from config: %(default)s).",
    )
    parser.add_argument(
        "--progress-total",
        type=int,
        default=None,
        help="Override the displayed total number of sweep runs.",
    )
    parser.add_argument(
        "--progress-offset",
        type=int,
        default=0,
        help="Zero-based offset added to the displayed sweep run index.",
    )
    parser.add_argument(
        "--parallel-sweep",
        type=int,
        default=1,
        metavar="N",
        help="Number of worker processes for --sweep-control-intervals (default: 1).",
    )
    parser.add_argument(
        "--progress-style",
        choices=("full", "compact"),
        default="full",
        help="Sweep progress display style for --sweep-control-intervals (default: %(default)s).",
    )
    parser.add_argument(
        "--compact-analysis",
        action="store_true",
        help="Reduce per-artifact chatter during --analyze-sweep-results.",
    )
    parser.add_argument(
        "--skip-sweep-artifacts",
        action="store_true",
        help="When analyzing a sweep, update scored CSVs only and skip plots/GIFs.",
    )
    parser.add_argument(
        "--skip-sweep-revalidation",
        action="store_true",
        help="When analyzing a sweep, reuse the current analyzed rows and skip serial top-candidate reruns.",
    )
    parser.add_argument(
        "--quiet-run-steps",
        action="store_true",
        help="Suppress per-step logs during --run-best-from-sweep or a normal run.",
    )
    parser.add_argument(
        "--cross-system-plots",
        action="store_true",
        help="Generate cross-system comparison and scaling analysis plots from existing run data.",
    )
    parser.add_argument(
        "--showcase-gif",
        action="store_true",
        help="Generate the all-pendulums showcase GIF from existing run data.",
    )
    parser.add_argument(
        "--tune-cmaes",
        action="store_true",
        help="Tune the selected MPC stage weights with CMA-ES using the saved sweep winner timing pair.",
    )
    parser.add_argument(
        "--cmaes-mode",
        choices=("auto", "deadline_enforced", "unbounded"),
        default="auto",
        help="Which sweep winner mode to freeze for CMA-ES timing selection (default: %(default)s).",
    )
    parser.add_argument(
        "--robustness",
        action="store_true",
        help="Measure the success rate over random starts and unknown link-mass errors.",
    )
    parser.add_argument(
        "--robustness-trials",
        type=int,
        default=50,
        help="Random starts per mass-error level for --robustness (default: %(default)s).",
    )
    parser.add_argument(
        "--robustness-workers",
        type=int,
        default=1,
        metavar="N",
        help="Parallel trials for --robustness. Stay below the core count: contention makes solves late.",
    )
    parser.add_argument(
        "--robustness-controller",
        choices=("chain", "acados", "native"),
        default=None,
        help="What --robustness tests: a solver under the Python controller, or the complete C++ controller (native).",
    )
    parser.add_argument(
        "--robustness-first-seed",
        type=int,
        default=1000,
        help="First random seed (default: %(default)s). Use seeds below 1000 while tuning.",
    )
    parser.add_argument(
        "--robustness-sensor-noise",
        action="store_true",
        help="Run --robustness at a range of sensor noise levels instead of a range of mass errors.",
    )
    parser.add_argument(
        "--robustness-realism",
        action="store_true",
        help="Run --robustness with friction errors, encoder offsets, a late motor and pushes.",
    )
    parser.add_argument(
        "--generate-plan",
        action="store_true",
        help="Recompute the stored swing-up plan that warm-starts the controller.",
    )
    parser.add_argument(
        "--cmaes-timing-source",
        choices=("sweep_winner", "current_defaults"),
        default="sweep_winner",
        help="Whether CMA-ES should freeze timing from the saved sweep winner or the current configured defaults.",
    )
    parser.add_argument(
        "--cmaes-generations",
        type=int,
        default=12,
        help="Maximum CMA-ES generations to evaluate (default: %(default)s).",
    )
    parser.add_argument(
        "--cmaes-max-evals",
        type=int,
        default=None,
        help="Optional cap on total CMA-ES candidate evaluations.",
    )
    parser.add_argument(
        "--cmaes-popsize",
        type=int,
        default=8,
        help="CMA-ES population size per generation (default: %(default)s).",
    )
    parser.add_argument(
        "--parallel-cmaes",
        type=int,
        default=1,
        metavar="N",
        help="Number of worker processes for per-generation CMA-ES candidate evaluation (default: 1).",
    )
    parser.add_argument(
        "--cmaes-seed",
        type=int,
        default=7,
        help="Deterministic seed for CMA-ES (default: %(default)s).",
    )
    parser.add_argument(
        "--cmaes-restarts",
        type=int,
        default=1,
        help="Number of independent CMA-ES runs from different seeds; best result is kept (default: %(default)s).",
    )
    parser.add_argument(
        "--cmaes-result-dir",
        type=Path,
        default=None,
        help="Optional directory containing a saved CMA-ES best_result.json to apply.",
    )
    parser.add_argument(
        "--cmaes-skip-result-artifacts",
        action="store_true",
        help="During CMA-ES postprocessing, skip plots/GIFs and final rendered runs.",
    )

    return parser.parse_args()


# ---------------------------------------------------------------------------
# Convenience wrapper (public API)
# ---------------------------------------------------------------------------

def run_closed_loop(
    n_links: int = 3,
    horizon_override: Optional[int] = None,
    output_directory: Optional[Path] = None,
) -> None:
    """Instantiate the project components and execute the closed-loop simulation."""
    params = build_runtime_parameters(n_links, horizon_override=horizon_override)
    resolved_output_directory = (
        output_directory if output_directory is not None else get_output_directory(params)
    )
    execute_closed_loop(
        params=params,
        output_directory=resolved_output_directory,
        save_visuals=True,
        print_steps=True,
        print_summary=True,
    )


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    arguments = parse_args()

    if arguments.prepare_runtime:
        prepare_runtime_assets(arguments.links)
    elif arguments.robustness:
        from robustness import (
            FLAW_CASES,
            MASS_ERRORS,
            REALISM_MASS_ERROR,
            REALISM_SENSOR_NOISE,
            SENSOR_NOISE_LEVELS,
            SENSOR_NOISE_MASS_ERROR,
            run_benchmark,
        )

        conditions: dict[str, Any] = {"mass_errors": MASS_ERRORS}
        if arguments.robustness_realism:
            conditions = {
                "mass_errors": (REALISM_MASS_ERROR,), "sensor_noises": (REALISM_SENSOR_NOISE,), "flaw_cases": tuple(FLAW_CASES),
            }
        elif arguments.robustness_sensor_noise:
            conditions = {"mass_errors": (SENSOR_NOISE_MASS_ERROR,), "sensor_noises": SENSOR_NOISE_LEVELS}
        run_benchmark(
            arguments.links,
            trials=arguments.robustness_trials,
            workers=arguments.robustness_workers,
            first_seed=arguments.robustness_first_seed,
            backend=arguments.robustness_controller,
            output_directory=arguments.output_dir,
            **conditions,
        )
    elif arguments.generate_plan:
        from swingup_plan import generate_plan

        generate_plan(arguments.links)
    elif arguments.tune_cmaes:
        run_cmaes_weight_tuning(
            arguments.links,
            mode=arguments.cmaes_mode,
            timing_source=arguments.cmaes_timing_source,
            seed=arguments.cmaes_seed,
            generations=arguments.cmaes_generations,
            max_evals=arguments.cmaes_max_evals,
            popsize=arguments.cmaes_popsize,
            workers=arguments.parallel_cmaes,
            output_directory=arguments.output_dir,
            n_restarts=arguments.cmaes_restarts,
            render_artifacts=not arguments.cmaes_skip_result_artifacts,
        )
    elif arguments.run_all_modes:
        run_profile_all_modes(
            arguments.links,
            print_steps=not arguments.quiet_run_steps,
        )
    elif arguments.regenerate_results:
        from utils import pendulum_results_mode_directory
        for label in ("feasible", "nonfeasible"):
            results_dir = pendulum_results_mode_directory(arguments.links, label)
            csv_path = results_dir / "time_series.csv"
            if csv_path.exists():
                print(f"  [{label}] rendering artifacts...")
                postprocess_saved_csv(
                    arguments.links,
                    csv_path=csv_path,
                    output_directory=results_dir,
                    print_summary=False,
                    quiet=True,
                )
                print(f"  [{label}] done")
            else:
                print(f"  [{label}] skipped (no time_series.csv)")
        from visualization.cross_system import plot_cross_system_comparison, plot_scaling_analysis
        from visualization.sweep_plots import save_all_pendulums_grid_gif
        data_dir = Path("data")
        print("  [cross-system] rendering comparison plots...")
        comparison_path = plot_cross_system_comparison(data_dir)
        scaling_path = plot_scaling_analysis(data_dir)
        print("  [cross-system] done")
        print("  [showcase] rendering all-pendulums GIF...")
        showcase_path = save_all_pendulums_grid_gif(arguments.links, data_dir)
        print("  [showcase] done")
    elif arguments.run_best_from_sweep:
        if arguments.output_dir is not None:
            # Explicit output directory: run the single best (default mode selection)
            run_best_from_sweep(
                arguments.links,
                output_directory=arguments.output_dir,
                print_steps=not arguments.quiet_run_steps,
                allow_missing_winner=arguments.skip_if_no_winner,
            )
        else:
            # No explicit directory: run all modes (auto-subdirectory for 4+ links)
            run_best_from_sweep_all_modes(
                arguments.links,
                print_steps=not arguments.quiet_run_steps,
                allow_missing_winner=arguments.skip_if_no_winner,
            )
    elif arguments.postprocess_only:
        postprocess_saved_csv(
            arguments.links,
            csv_path=arguments.csv,
            output_directory=arguments.output_dir,
        )
    elif arguments.update_defaults_from_sweep:
        update_defaults_from_sweep(
            n_links=arguments.links,
            sweep_root=arguments.output_dir,
        )
    elif arguments.snapshot_current_profile:
        if arguments.output_dir is None:
            raise ValueError("--snapshot-current-profile requires --output-dir.")
        snapshot_current_profile(
            n_links=arguments.links,
            output_directory=arguments.output_dir,
            pass_label=arguments.output_dir.name,
            sweep_args={
                "sweep_start": arguments.sweep_start,
                "sweep_stop": arguments.sweep_stop,
                "sweep_step": arguments.sweep_step,
                "control_interval_start_ms": arguments.control_interval_start_ms,
                "control_interval_stop_ms": arguments.control_interval_stop_ms,
                "control_interval_step_ms": arguments.control_interval_step_ms,
                "parallel_sweep": arguments.parallel_sweep,
                "progress_style": arguments.progress_style,
            },
        )
    elif arguments.snapshot_current_sweep_winners:
        snapshot_current_sweep_winners(n_links=arguments.links)
    elif arguments.update_defaults_from_best_full_sweep:
        update_defaults_from_best_full_sweep(n_links=arguments.links)
    elif arguments.finalize_full_pipeline_showdown:
        finalize_full_pipeline_showdown(
            n_links=arguments.links,
            print_steps=not arguments.quiet_run_steps,
        )
    elif arguments.update_defaults_from_cmaes:
        update_defaults_from_cmaes(
            n_links=arguments.links,
            result_directory=arguments.cmaes_result_dir,
        )
    elif arguments.restore_solver_defaults:
        restore_solver_defaults(n_links=arguments.links)
    elif arguments.analyze_sweep_results:
        analyze_control_interval_sweep(
            n_links=arguments.links,
            output_directory=arguments.output_dir,
            verbose=not arguments.compact_analysis,
            render_artifacts=not arguments.skip_sweep_artifacts,
            revalidate=not arguments.skip_sweep_revalidation,
        )
    elif arguments.sweep_control_intervals:
        sweep_control_intervals(
            n_links=arguments.links,
            control_interval_start_ms=arguments.control_interval_start_ms,
            control_interval_stop_ms=arguments.control_interval_stop_ms,
            control_interval_step_ms=arguments.control_interval_step_ms,
            horizon_start=arguments.sweep_start,
            horizon_stop=arguments.sweep_stop,
            horizon_step=arguments.sweep_step,
            workers=arguments.parallel_sweep,
            progress_total=arguments.progress_total,
            progress_offset=arguments.progress_offset,
            progress_style=arguments.progress_style,
            output_directory=arguments.output_dir,
        )
    elif arguments.benchmark_timing:
        benchmark_solver_timing(
            n_links=arguments.links,
            benchmark_steps=arguments.benchmark_steps,
            benchmark_warmup=arguments.benchmark_warmup,
        )
    elif arguments.cross_system_plots:
        from visualization.cross_system import plot_cross_system_comparison, plot_scaling_analysis

        data_dir = Path("data")
        comparison_path = plot_cross_system_comparison(data_dir)
        scaling_path = plot_scaling_analysis(data_dir)
        saved = [path for path in (comparison_path, scaling_path) if path is not None]
        if saved:
            print("Cross-system plots saved to data/")
        else:
            print("No cross-system plots were generated.")
    elif arguments.showcase_gif:
        from visualization.sweep_plots import save_all_pendulums_grid_gif

        data_dir = Path("data")
        showcase_path = save_all_pendulums_grid_gif(arguments.links, data_dir)
        if showcase_path:
            print(f"Showcase GIF saved to {showcase_path}")
        else:
            print("No showcase GIF generated.")
    elif arguments.compare_sweep_results:
        if arguments.compare_dir is None:
            raise ValueError("--compare-sweep-results requires --compare-dir.")
        from comparison import compare_sweep_results

        compare_sweep_results(n_links=arguments.links, compare_dir=arguments.compare_dir)
    else:
        run_closed_loop(
            arguments.links,
            horizon_override=arguments.horizon_override,
            output_directory=arguments.output_dir,
        )
