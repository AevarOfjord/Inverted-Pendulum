# Contributing

Thanks for your interest. This project is primarily a personal research/engineering
effort, but bug reports, suggestions, and pull requests are welcome.

## Getting Started

1. Clone with submodules: `git clone --recurse-submodules <repo-url>`
2. Install: `make install && source .venv/bin/activate`
3. Build: `make build-native`
4. Run tests: `python -m pytest tests/ -v`

## Code Style

- Python: formatted and linted with [Ruff](https://docs.astral.sh/ruff/) (`ruff check .`)
- Type checking: `mypy --strict` on core modules
- Line length: 100 characters
- Target Python: 3.9+

## Running Sweeps

```bash
make testN      # run 150-300 configurations
make resultsN   # score and generate reports
make updateN    # update default profiles if winner changed
```

## Adding a New Link Count

See [docs/extending.md](docs/extending.md) for detailed instructions.
