# Contributing

This repo is primarily a personal engineering and research project, but bug reports, issues, and focused pull requests are welcome.

## Getting Started

1. Clone with submodules:
   `git clone --recurse-submodules <repo-url>`
2. Install dependencies and build acados:
   `make install`
3. Activate the environment:
   `source .venv/bin/activate`
4. Build the native runtime if needed:
   `make build-native`

## Useful Commands

```bash
make run-3       # prepare runtime and run both modes for one link count
make sweep-3     # timing sweep + analysis + serial revalidation
make results-3   # regenerate reports from existing outputs
make full-3      # full tuning pipeline
make compare-3   # tuned-vs-default comparison, with profile restore
make update      # refresh docs tables and cross-system plots
```

For the maintained command list, run:

```bash
make help
```

## Tests And Checks

- unit tests: `python -m pytest tests/ -v`
- Ruff: `ruff check .`
- type checks where applicable: `mypy --strict <module>`

## Documentation

If you touch workflows, command names, or output layout, update the maintained docs at the same time:

- `README.md`
- `ARCHITECTURE.md`
- `docs/full_pipeline.md`
- `docs/sweep_methodology.md`
- `docs/hardware_deployment.md`
- `docs/sweep_results.md`

`make update` refreshes the generated winners tables and cross-system plots, but it is not a replacement for manual documentation edits when behavior changes.

## Scope Notes

- avoid editing generated markdown under `data/` unless you are intentionally changing a generator or a published result
- avoid editing vendored code under `acados/` unless the change is clearly required
- keep launch-facing claims conservative:
  - distinguish real-time safe in simulation from hardware-validated deployment
  - do not overstate the status of 6-8 link controllers

## Related Docs

- [Launch overview](docs/launch_overview.md)
- [Full pipeline guide](docs/full_pipeline.md)
- [Extending the controller](docs/extending.md)
