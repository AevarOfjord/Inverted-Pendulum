PYTHON := $(shell if [ -x ./.venv/bin/python ]; then printf '%s' ./.venv/bin/python; else printf '%s' python3; fi)
CPP_RUNTIME_BIN := ./cpp_runtime/build/pendulum_runtime
VENV_PYTHON := ./.venv/bin/python
PIP := $(VENV_PYTHON) -m pip
BREW := $(shell if [ -x /opt/homebrew/bin/brew ]; then printf '%s' /opt/homebrew/bin/brew; else command -v brew 2>/dev/null; fi)
LIBOMP_PREFIX := $(shell if [ -n "$(BREW)" ]; then $(BREW) --prefix libomp 2>/dev/null; fi)
LINK_COUNTS := 1 2 3 4 5 6 7 8
TEST_CONTROL_INTERVAL_START_MS := 10
TEST_CONTROL_INTERVAL_STOP_MS := 100
TEST_CONTROL_INTERVAL_STEP_MS := 10
TEST_HORIZON_START := 5
TEST_HORIZON_STOP := 75
TEST_HORIZON_STEP := 5
TEST_INTERVAL_COUNT := $(shell expr \( $(TEST_CONTROL_INTERVAL_STOP_MS) - $(TEST_CONTROL_INTERVAL_START_MS) \) / $(TEST_CONTROL_INTERVAL_STEP_MS) + 1)
TEST_HORIZON_COUNT := $(shell expr \( $(TEST_HORIZON_STOP) - $(TEST_HORIZON_START) \) / $(TEST_HORIZON_STEP) + 1)
TEST_SWEEP_TOTAL_PER_LINK := $(shell expr $(TEST_INTERVAL_COUNT) \* $(TEST_HORIZON_COUNT) \* 2)
TEST_SWEEP_TOTAL_ALL := $(shell expr $(TEST_SWEEP_TOTAL_PER_LINK) \* $(words $(LINK_COUNTS)))
TEST_PARALLEL_WORKERS := 8
BENCHMARK_STEPS ?= 20
BENCHMARK_WARMUP ?= 3
BENCHMARK_TIMING_SOURCE ?= current_defaults
BENCHMARK_MODE ?= auto
CMAES_GENERATIONS ?= 12
CMAES_POPSIZE ?= 8
CMAES_WORKERS ?= 8
CMAES_MAX_EVALS ?=
CMAES_MODE ?= auto
TEST_SWEEP_ARGS = \
	--sweep-control-intervals \
	--control-interval-start-ms $(TEST_CONTROL_INTERVAL_START_MS) \
	--control-interval-stop-ms $(TEST_CONTROL_INTERVAL_STOP_MS) \
	--control-interval-step-ms $(TEST_CONTROL_INTERVAL_STEP_MS) \
	--sweep-start $(TEST_HORIZON_START) \
	--sweep-stop $(TEST_HORIZON_STOP) \
	--sweep-step $(TEST_HORIZON_STEP) \
	--parallel-sweep $(TEST_PARALLEL_WORKERS)
PROGRESS_TOTAL ?=
PROGRESS_OFFSET ?= 0
PROGRESS_ARGS = $(if $(strip $(PROGRESS_TOTAL)),--progress-total $(PROGRESS_TOTAL),) --progress-offset $(PROGRESS_OFFSET)
CMAES_COMMON_ARGS = \
	--tune-cmaes \
	--cmaes-generations $(CMAES_GENERATIONS) \
	--cmaes-popsize $(CMAES_POPSIZE) \
	--parallel-cmaes $(CMAES_WORKERS) \
	--cmaes-mode $(CMAES_MODE) \
	$(if $(strip $(CMAES_MAX_EVALS)),--cmaes-max-evals $(CMAES_MAX_EVALS),)
CMAKE_CACHE_RESET = \
	@if [ -f $(1)/CMakeCache.txt ]; then \
		current_source="$$(cd $(2) && pwd)"; \
		cached_source="$$(sed -n 's/^CMAKE_HOME_DIRECTORY:INTERNAL=//p' $(1)/CMakeCache.txt)"; \
		if [ -n "$$cached_source" ] && [ "$$cached_source" != "$$current_source" ]; then \
			printf "Removing stale CMake build directory %s (cached source: %s)\n" "$(1)" "$$cached_source"; \
			rm -rf $(1); \
		fi; \
	fi

.PHONY: install venv-shell install-tera-renderer build-acados build-acados-openmp build-acados-no-openmp \
	build-native prepare-runtime-all \
	run run-all benchmark-python benchmark-native postprocess-native \
	test-all results-all cmaes-all \
	update update-all update-docs full-all refine-all \
	sweep cmaes cmaes-study final-results full refine purge \
	clean help \
	$(foreach n,$(LINK_COUNTS),run$(n) run-native$(n) purge$(n) sweep$(n) test$(n) results$(n) update$(n) cmaes$(n) full$(n) refine$(n))

# ── Setup ────────────────────────────────────────────────────────────────────

install:
	@if [ ! -d "acados/interfaces" ]; then git submodule update --init --recursive; fi
	@if [ ! -x $(VENV_PYTHON) ]; then python3 -m venv .venv; fi
	@$(PIP) install -r requirements.txt
	@$(PIP) install -e acados/interfaces/acados_template/
	@$(MAKE) install-tera-renderer
	@$(MAKE) build-acados
	@printf "\nVirtualenv created at .venv\n"
	@printf "Current shell was not modified. Run 'source .venv/bin/activate' or 'make venv-shell'.\n"

venv-shell:
	@if [ ! -x $(VENV_PYTHON) ]; then printf "Missing .venv. Run 'make install' first.\n"; exit 1; fi
	@. .venv/bin/activate && exec $$SHELL -i

install-tera-renderer:
	@mkdir -p acados/bin
	@if [ ! -x acados/bin/t_renderer ]; then \
		TERA_VERSION=0.0.34; \
		case "$$(uname -s)" in \
			Darwin) TERA_PLATFORM=osx ;; \
			Linux)  TERA_PLATFORM=linux ;; \
			*)      printf "Unsupported platform for t_renderer auto-install.\n"; exit 1 ;; \
		esac; \
		printf "Downloading t_renderer v$$TERA_VERSION for $$TERA_PLATFORM...\n"; \
		curl -fsSL "https://github.com/acados/tera_renderer/releases/download/v$$TERA_VERSION/t_renderer-v$$TERA_VERSION-$$TERA_PLATFORM" \
			-o acados/bin/t_renderer; \
		chmod +x acados/bin/t_renderer; \
		printf "t_renderer installed at acados/bin/t_renderer\n"; \
	else \
		printf "t_renderer already installed, skipping.\n"; \
	fi

build-acados:
	@if [ "$(shell uname -s)" = "Darwin" ] && { [ -z "$(LIBOMP_PREFIX)" ] || [ ! -d "$(LIBOMP_PREFIX)" ]; }; then \
		printf "libomp not found; building acados without OpenMP.\n"; \
		$(MAKE) build-acados-no-openmp; \
	else \
		$(MAKE) build-acados-openmp; \
	fi

build-acados-openmp:
	@if [ -z "$(LIBOMP_PREFIX)" ] || [ ! -d "$(LIBOMP_PREFIX)" ]; then \
		printf "Homebrew libomp was not found. Install it with: brew install libomp\n"; \
		exit 1; \
	fi
	$(call CMAKE_CACHE_RESET,acados/build,acados)
	@cmake -S acados -B acados/build \
		-DCMAKE_POLICY_VERSION_MINIMUM=3.5 \
		-DACADOS_WITH_QPOASES=ON \
		-DACADOS_WITH_OPENMP=ON \
		-DBUILD_SHARED_LIBS=ON \
		-DOpenMP_C_FLAGS="-Xpreprocessor -fopenmp" \
		-DOpenMP_CXX_FLAGS="-Xpreprocessor -fopenmp" \
		-DOpenMP_C_LIB_NAMES=omp \
		-DOpenMP_CXX_LIB_NAMES=omp \
		-DOpenMP_omp_LIBRARY="$(LIBOMP_PREFIX)/lib/libomp.dylib" \
		-DOpenMP_C_INCLUDE_DIR="$(LIBOMP_PREFIX)/include" \
		-DOpenMP_CXX_INCLUDE_DIR="$(LIBOMP_PREFIX)/include"
	@cmake --build acados/build -j4
	@cmake --install acados/build

build-acados-no-openmp:
	$(call CMAKE_CACHE_RESET,acados/build,acados)
	@cmake -S acados -B acados/build \
		-DACADOS_WITH_QPOASES=ON \
		-DACADOS_WITH_OPENMP=OFF \
		-DBUILD_SHARED_LIBS=ON
	@cmake --build acados/build -j4
	@cmake --install acados/build

# ── Build ────────────────────────────────────────────────────────────────────

prepare-runtime-all:
	@for n in $(LINK_COUNTS); do \
		$(PYTHON) main.py --prepare-runtime --links $$n; \
	done

build-native: prepare-runtime-all
	$(call CMAKE_CACHE_RESET,cpp_runtime/build,cpp_runtime)
	@cmake -S cpp_runtime -B cpp_runtime/build
	@cmake --build cpp_runtime/build -j4

# ── Update defaults ────────────────────────────────────────────────────────────

update:
	@printf "\033[1;36m>> Refresh markdown tables and cross-system plots\033[0m\n"
	@$(MAKE) update-docs
	@$(PYTHON) main.py --cross-system-plots

update-docs:
	@printf "\033[1;36m>> Updating documentation tables from sweep CSVs\033[0m\n"
	$(VENV_PYTHON) scripts/update_readme.py

# ── Run ──────────────────────────────────────────────────────────────────────

run:
	@printf "\033[1;36m>> Run $(LINKS)-link using current defaults\033[0m\n"
	@$(PYTHON) main.py --links $(LINKS)

define make-run-target
run$(1):
	@$(PYTHON) main.py --links $(1) --run-best-from-sweep

run-native$(1):
	@$(CPP_RUNTIME_BIN) --links $(1)
	@$(PYTHON) main.py --postprocess-only --links $(1)
endef
$(foreach n,$(LINK_COUNTS),$(eval $(call make-run-target,$(n))))

run-all: run1 run2 run3 run4 run5 run6 run7 run8
	@:

# ── Benchmark ────────────────────────────────────────────────────────────────

LINKS ?= 1

benchmark-native:
	@printf "\033[1;36m>> Running C++ benchmark for $(LINKS) link(s)\033[0m\n"
	@if [ ! -f $(CPP_RUNTIME_BIN) ]; then echo "Runtime missing. Run 'make build-native' first."; exit 1; fi
	$(CPP_RUNTIME_BIN) --links $(LINKS) --steps $(BENCHMARK_STEPS) --warmup $(BENCHMARK_WARMUP) --quiet --no-csv --json-timing

benchmark-python:
	@printf "\033[1;36m>> Running Python benchmark for $(LINKS) link(s)\033[0m\n"
	$(PYTHON) main.py --links $(LINKS) --benchmark-timing --benchmark-steps $(BENCHMARK_STEPS) --benchmark-warmup $(BENCHMARK_WARMUP) --benchmark-timing-source $(BENCHMARK_TIMING_SOURCE) --benchmark-mode $(BENCHMARK_MODE)

postprocess-native:
	@printf "\033[1;36m>> Running Python post-processor for $(LINKS) link(s)\033[0m\n"
	$(PYTHON) main.py --postprocess-only --links $(LINKS)

# ── Sweep tests ──────────────────────────────────────────────────────────────

purge:
	@printf "\033[1;36m>> Purge $(LINKS)-link caches and data\033[0m\n"
	@rm -rf ".cache/acados_solver_cache/cart_pendulum_$(LINKS)link"
	@rm -rf "c_generated_code/pendulum_$(LINKS)link_ocp"
	@if [ "$(LINKS)" = "1" ]; then \
		rm -rf "data/1 Pendulum"; \
	else \
		rm -rf "data/$(LINKS) Pendulums"; \
	fi

sweep:
	@printf "\033[1;36m>> Sweep $(LINKS)-link search\033[0m\n"
	@$(PYTHON) main.py --links $(LINKS) $(TEST_SWEEP_ARGS) $(PROGRESS_ARGS) --progress-style full
	@printf "\033[1;36m>> Analyze $(LINKS)-link sweep\033[0m\n"
	@$(PYTHON) main.py --links $(LINKS) --analyze-sweep-results --compact-analysis

cmaes:
	@printf "\033[1;36m>> Run CMA-ES for $(LINKS)-link using sweep-selected timing\033[0m\n"
	@$(PYTHON) main.py --links $(LINKS) $(CMAES_COMMON_ARGS) --cmaes-timing-source sweep_winner
	@printf "\033[1;36m>> Apply $(LINKS)-link CMA-ES best result\033[0m\n"
	@$(PYTHON) main.py --links $(LINKS) --update-defaults-from-cmaes
	@$(MAKE) update LINKS=$(LINKS)

cmaes-study:
	@printf "\033[1;36m>> Run CMA-ES study for $(LINKS)-link using sweep-selected timing\033[0m\n"
	@$(PYTHON) main.py --links $(LINKS) $(CMAES_COMMON_ARGS) --cmaes-timing-source sweep_winner --cmaes-study-only
	@printf "\033[1;36m>> Apply $(LINKS)-link CMA-ES best result\033[0m\n"
	@$(PYTHON) main.py --links $(LINKS) --update-defaults-from-cmaes

final-results:
	@printf "\033[1;36m>> Run final sweep winners for $(LINKS)-link\033[0m\n"
	@$(PYTHON) main.py --links $(LINKS) --run-best-from-sweep --skip-if-no-winner --quiet-run-steps
	@printf "\033[1;36m>> Apply final $(LINKS)-link sweep winner timing\033[0m\n"
	@$(PYTHON) main.py --links $(LINKS) --update-defaults-from-sweep

full:
	@printf "\033[1;36m>> Full search for $(LINKS)-link: sweep + CMA-ES + post-CMA-ES sweep\033[0m\n"
	@$(MAKE) purge LINKS=$(LINKS)
	@$(MAKE) sweep LINKS=$(LINKS) PROGRESS_TOTAL=$(PROGRESS_TOTAL) PROGRESS_OFFSET=$(PROGRESS_OFFSET)
	@$(MAKE) cmaes-study LINKS=$(LINKS)
	@printf "\033[1;36m>> Clear intermediate sweep/results for $(LINKS)-link before post-CMA-ES sweep\033[0m\n"
	@if [ "$(LINKS)" = "1" ]; then \
		base_dir="data/1 Pendulum"; \
	else \
		base_dir="data/$(LINKS) Pendulums"; \
	fi; \
	rm -rf "$$base_dir/Tuning/Sweep" "$$base_dir/Results"
	@printf "\033[1;36m>> Post-CMA-ES sweep for $(LINKS)-link\033[0m\n"
	@$(MAKE) sweep LINKS=$(LINKS) PROGRESS_TOTAL=$(PROGRESS_TOTAL) PROGRESS_OFFSET=$(PROGRESS_OFFSET)
	@$(MAKE) final-results LINKS=$(LINKS)
	@$(MAKE) update LINKS=$(LINKS)

refine:
	@printf "\033[1;36m>> Refine $(LINKS)-link: two full optimization passes\033[0m\n"
	@printf "\033[1;36m>> Refine pass 1/2 for $(LINKS)-link\033[0m\n"
	@$(MAKE) full LINKS=$(LINKS)
	@printf "\033[1;36m>> Refine pass 2/2 for $(LINKS)-link\033[0m\n"
	@$(MAKE) full LINKS=$(LINKS)

define make-test-targets
purge$(1):
	@$(MAKE) purge LINKS=$(1)

sweep$(1):
	@$(MAKE) sweep LINKS=$(1)

test$(1):
	@$(PYTHON) main.py --links $(1) $(TEST_SWEEP_ARGS) $(PROGRESS_ARGS)

results$(1):
	@$(PYTHON) main.py --links $(1) --analyze-sweep-results
	@$(PYTHON) main.py --cross-system-plots

update$(1):
	@$(MAKE) update LINKS=$(1)

cmaes$(1):
	@$(MAKE) cmaes LINKS=$(1)

full$(1):
	@$(MAKE) full LINKS=$(1)

refine$(1):
	@$(MAKE) refine LINKS=$(1)
endef
$(foreach n,$(LINK_COUNTS),$(eval $(call make-test-targets,$(n))))

test-all:
	@printf "Running dual-mode sweep simulations across all pendulum counts\n"
	@for n in $(LINK_COUNTS); do \
		$(MAKE) test$$n; \
	done
	@printf "Sweep simulations complete. Starting result analysis...\n"
	@$(MAKE) results-all

	@:

results-all: results1 results2 results3 results4 results5 results6 results7 results8
	@:

cross-plots:
	$(PYTHON) main.py --cross-system-plots

update-all: update1 update2 update3 update4 update5 update6 update7 update8
	@:

cmaes-all: cmaes1 cmaes2 cmaes3 cmaes4 cmaes5 cmaes6 cmaes7 cmaes8
	@:

full-all: full1 full2 full3 full4 full5 full6 full7 full8
	@:

refine-all: refine1 refine2 refine3 refine4 refine5 refine6 refine7 refine8
	@:

# ── Utility ──────────────────────────────────────────────────────────────────

clean:
	rm -rf acados/build cpp_runtime/build c_generated_code* *.so *.dylib *.dll *.o
	rm -rf __pycache__ .pytest_cache
	rm -f acados/CMakeCache.txt

distclean: clean
	rm -rf .venv acados data

help:
	@printf "Setup:\n"
	@printf "  install                  Set up venv and build acados\n"
	@printf "  venv-shell               Open a new interactive shell with .venv activated\n"
	@printf "  build-acados-openmp      Build acados with OpenMP\n"
	@printf "  build-acados-no-openmp   Build acados without OpenMP\n"
	@printf "  prepare-runtime-all      Generate C++ code for all link counts\n"
	@printf "  build-native             Build C++ runtime (runs prepare-runtime-all)\n"
	@printf "  clean                    Remove temporary build artifacts and generated solver code\n"
	@printf "  distclean                Deep clean: completely remove venv, acados, and data caches\n"
	@printf "\n"
	@printf "Run:\n"
	@printf "  run LINKS=N              Run one link count using current defaults from profiles.json\n"
	@printf "  run1 .. run8             Run scored sweep winner when available\n"
	@printf "  run-native1 .. run-native8 Run native C++ runtime with default runtime config\n"
	@printf "  run-all                  Run all link counts sequentially\n"
	@printf "\n"
	@printf "Benchmark:\n"
	@printf "  benchmark-python LINKS=N Time the Python/acados loop for N links\n"
	@printf "  benchmark-native LINKS=N Time the C++ runtime for N links\n"
	@printf "  postprocess-native LINKS=N Re-run postprocessing only for N links\n"
	@printf "\n"
	@printf "Sweep tests:\n"
	@printf "  purge LINKS=N            Remove link-specific caches and output data\n"
	@printf "  purge1 .. purge8         Remove link-specific caches and output data\n"
	@printf "  sweep LINKS=N            Run sweep + analysis for one link count\n"
	@printf "  sweep1 .. sweep8         Run sweep + analysis for a specific link count\n"
	@printf "  cmaes LINKS=N            Run CMA-ES from the best feasible sweep timing (fallback: nonfeasible)\n"
	@printf "  cmaes1 .. cmaes8         Run CMA-ES for a specific link count\n"
	@printf "  cmaes-all                Run CMA-ES for all link counts\n"
	@printf "  full LINKS=N             Purge old link data, run sweep, tune CMA-ES, then run a second sweep with tuned weights\n"
	@printf "                           CMA-ES worker count is controlled by CMAES_WORKERS (default: $(CMAES_WORKERS))\n"
	@printf "  refine LINKS=N           Run two full optimization passes back-to-back for one link count\n"
	@printf "  test1 .. test8           Run raw sweep only for a specific link count (no analysis)\n"
	@printf "  test-all                 Run sweep for all link counts\n"
	@printf "  results1 .. results8     Analyze sweep results for specific link count\n"
	@printf "  results-all              Analyze sweep results for all link counts\n"
	@printf "  update LINKS=N           Refresh markdown tables and cross-system plots from canonical outputs\n"
	@printf "  update1 .. update8       Refresh markdown tables and cross-system plots\n"
	@printf "  update-all               Refresh markdown tables and cross-system plots for all links\n"
	@printf "  full1 .. full8           Full pipeline: purge -> sweep -> CMA-ES -> second sweep -> final results\n"
	@printf "  full-all                 Full pipeline for all link counts\n"
	@printf "  refine1 .. refine8       Two full passes for a specific link count\n"
	@printf "  refine-all               Two full passes for all link counts\n"
	@printf "\n"
	@printf "Utility:\n"
	@printf "  clean                    Remove build artifacts\n"
	@printf "  help                     Show this message\n"
