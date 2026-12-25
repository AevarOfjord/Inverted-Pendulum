# Contributing

This is a personal project, but bug reports and focused pull requests are welcome.

```bash
make install
make test      # the tests and the linter, about a minute
```

- **Settings** for each link count are in `configs/profiles.json`. After changing the chain or the weights, run `.venv/bin/python main.py plan LINKS` to recompute the stored swing-up plan.
- **Tune only on seeds below 1000** (`main.py benchmark LINKS --first-seed 0`). Published results use seeds from 1000 up.
- **Run benchmarks on an idle computer.** Other work makes solves late, which counts against the controller.
- `pendulum/simulation.py` and `cpp_solver/controller.cpp` hold the same control logic, and the tests compare them. Change them together.
- After a new benchmark, `make tables` refreshes the tables in the README and in `docs/robustness.md`.
- Say what a result is: simulated or measured, with the exact state or from sensor readings.
