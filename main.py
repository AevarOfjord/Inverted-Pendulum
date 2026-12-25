"""Command line of the project: run a swing-up, measure success rates, make the videos."""
from __future__ import annotations

import argparse
from pathlib import Path

from pendulum.runtime_env import configure_project_environment

configure_project_environment()  # before anything imports NumPy or Matplotlib

from pendulum.model import get_default_parameters  # noqa: E402
from pendulum.native_controller import write_runtime_config  # noqa: E402
from pendulum.realistic_plant import FLAW_CASES  # noqa: E402
from pendulum.robustness import (  # noqa: E402
    DEFAULT_TRIALS,
    FIRST_HELD_OUT_SEED,
    MASS_ERRORS,
    REALISM_MASS_ERROR,
    REALISM_SENSOR_NOISE,
    SENSOR_NOISE_LEVELS,
    SENSOR_NOISE_MASS_ERROR,
    run_benchmark,
)
from pendulum.swingup_plan import generate_plan  # noqa: E402

PROJECT_ROOT = Path(__file__).resolve().parent
RESULTS_DIRECTORY = PROJECT_ROOT / "results"
LINK_COUNTS = range(1, 9)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)

    def add(name: str, help_text: str) -> argparse.ArgumentParser:
        command = commands.add_parser(name, help=help_text, description=help_text)
        command.add_argument("links", type=int, choices=LINK_COUNTS, metavar="LINKS", help="number of links, 1 to 8")
        return command

    run = add("run", "Simulate one swing-up and save a video, a plot and the numbers under results/.")
    run.add_argument("--seed", type=int, default=FIRST_HELD_OUT_SEED, help="random start and random errors (default: %(default)s)")
    run.add_argument("--mass-error", type=float, default=0.05, help="largest relative error of the link masses, which the controller is not told (default: %(default)s)")
    run.add_argument("--sensor-noise", type=float, default=None, help="give the controller noisy encoder readings with this standard deviation (rad and m) instead of the exact state")
    run.add_argument("--flaws", choices=tuple(FLAW_CASES), default=None, help="add these flaws of a real machine; sensor noise is then 3e-5 unless given")
    run.add_argument("--no-video", action="store_true", help="skip the video, which needs ffmpeg")
    run.add_argument("--output-dir", type=Path, default=None)

    benchmark = add("benchmark", "Measure how often random starts end balanced. See docs/robustness.md.")
    condition = benchmark.add_mutually_exclusive_group()
    condition.add_argument("--sensor-noise", action="store_true", help="over a range of sensor noise levels")
    condition.add_argument("--realism", action="store_true", help="with friction, encoder offsets, a late motor and pushes")
    benchmark.add_argument("--trials", type=int, default=DEFAULT_TRIALS, help="random starts per condition (default: %(default)s)")
    benchmark.add_argument("--workers", type=int, default=1, help="parallel trials; stay below the core count, or solves come late")
    benchmark.add_argument("--first-seed", type=int, default=FIRST_HELD_OUT_SEED, help="use seeds below 1000 while tuning (default: %(default)s)")
    benchmark.add_argument("--controller", choices=("native", "python"), default="native")
    benchmark.add_argument("--output-dir", type=Path, default=None)

    add("plan", "Recompute the stored swing-up plan, after changing the chain or the weights.")
    add("runtime-config", "Write the settings file of the C++ program in cpp_runtime/.")
    return parser.parse_args()


def run_once(arguments: argparse.Namespace) -> None:
    from pendulum.plots import save_run_plot
    from pendulum.recording import record, save_csv
    from pendulum.videos import save_run_video

    noise = arguments.sensor_noise
    if noise is None and arguments.flaws is not None:
        noise = REALISM_SENSOR_NOISE
    recording = record(arguments.links, arguments.seed, arguments.mass_error, noise, arguments.flaws)
    result = recording.result
    directory = arguments.output_dir or RESULTS_DIRECTORY / f"{arguments.links}_link"
    directory.mkdir(parents=True, exist_ok=True)
    save_csv(recording, directory / "run.csv")
    save_run_plot(recording, directory / "run.png")
    if not arguments.no_video:
        save_run_video(recording, directory / "run.mp4")
    ending = f"balanced after {result.balance_time_s:.2f} s" if result.success else f"did not balance ({result.outcome})"
    print(
        f"{recording.params.system_label}, seed {arguments.seed}: {ending}. "
        f"Computing took {result.solve_ms_p50:.2f} ms per step (longest {result.solve_ms_max:.2f} ms of {1000 * recording.interval_s:.0f} ms).\n"
        f"Saved to {directory}"
    )


def main() -> None:
    arguments = parse_args()
    if arguments.command == "run":
        run_once(arguments)
    elif arguments.command == "benchmark":
        conditions: dict[str, object] = {"mass_errors": MASS_ERRORS}
        if arguments.realism:
            conditions = {
                "mass_errors": (REALISM_MASS_ERROR,), "sensor_noises": (REALISM_SENSOR_NOISE,), "flaw_cases": tuple(FLAW_CASES),
            }
        elif arguments.sensor_noise:
            conditions = {"mass_errors": (SENSOR_NOISE_MASS_ERROR,), "sensor_noises": SENSOR_NOISE_LEVELS}
        run_benchmark(
            arguments.links, trials=arguments.trials, workers=arguments.workers, first_seed=arguments.first_seed,
            backend=arguments.controller, output_directory=arguments.output_dir, **conditions,  # type: ignore[arg-type]
        )
    elif arguments.command == "plan":
        generate_plan(arguments.links)
    else:
        print(f"Wrote {write_runtime_config(get_default_parameters(arguments.links))}")


if __name__ == "__main__":
    main()
