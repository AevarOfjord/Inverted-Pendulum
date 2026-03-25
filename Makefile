PYTHON := $(shell if [ -x ./.venv/bin/python ]; then printf '%s' ./.venv/bin/python; else printf '%s' python3; fi)
CPP_RUNTIME_BIN := ./cpp_runtime/build/pendulum_runtime
VENV_PYTHON := ./.venv/bin/python
PIP := $(VENV_PYTHON) -m pip
BREW := $(shell if [ -x /opt/homebrew/bin/brew ]; then printf '%s' /opt/homebrew/bin/brew; else command -v brew 2>/dev/null; fi)
LIBOMP_PREFIX := $(shell if [ -n "$(BREW)" ]; then $(BREW) --prefix libomp 2>/dev/null; fi)
TERA_RENDERER_VERSION := 0.0.34
UNAME_S := $(shell uname -s)
BUILD_JOBS ?= 4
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
CMAES_GENERATIONS ?= 12
CMAES_POPSIZE ?= 12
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
SWEEP_ANALYZE_ARGS ?=
SWEEP_OUTPUT_ARGS ?=
CMAES_COMMON_ARGS = \
	--tune-cmaes \
	--cmaes-generations $(CMAES_GENERATIONS) \
	--cmaes-popsize $(CMAES_POPSIZE) \
	--parallel-cmaes $(CMAES_WORKERS) \
	--cmaes-mode $(CMAES_MODE) \
	$(if $(strip $(CMAES_MAX_EVALS)),--cmaes-max-evals $(CMAES_MAX_EVALS),)
CMAES_TUNE_ARGS ?=
CMAKE_CACHE_RESET = \
	@if [ -f $(1)/CMakeCache.txt ]; then \
		current_source="$$(cd $(2) && pwd)"; \
		cached_source="$$(sed -n 's/^CMAKE_HOME_DIRECTORY:INTERNAL=//p' $(1)/CMakeCache.txt)"; \
		if [ -n "$$cached_source" ] && [ "$$cached_source" != "$$current_source" ]; then \
			printf "Removing stale CMake build directory %s (cached source: %s)\n" "$(1)" "$$cached_source"; \
			rm -rf $(1); \
		fi; \
	fi

.PHONY: install check-install-prereqs venv-shell install-tera-renderer build-acados build-acados-openmp build-acados-no-openmp \
	build-native build-native-fresh prepare-runtime-all \
	run-all sweep-all cmaes-all full-all results-all update-all restore-all \
	purge-all compare-all update-docs benchmark-native postprocess-native cross-plots \
	clean distclean help \
	$(foreach n,$(LINK_COUNTS),run-$(n) sweep-$(n) cmaes-$(n) full-$(n) results-$(n) update-$(n) restore-$(n) purge-$(n) compare-$(n) run-native-$(n))

# ── Setup ────────────────────────────────────────────────────────────────────

check-install-prereqs:
	@command -v python3 >/dev/null 2>&1 || { printf "Missing required tool: python3\n"; exit 1; }
	@command -v git >/dev/null 2>&1 || { printf "Missing required tool: git\n"; exit 1; }
	@command -v cmake >/dev/null 2>&1 || { printf "Missing required tool: cmake\n"; exit 1; }
	@command -v curl >/dev/null 2>&1 || { printf "Missing required tool: curl\n"; exit 1; }
	@command -v make >/dev/null 2>&1 || { printf "Missing required tool: make\n"; exit 1; }
	@command -v cc >/dev/null 2>&1 || command -v clang >/dev/null 2>&1 || command -v gcc >/dev/null 2>&1 || { \
		printf "Missing required C compiler (cc/clang/gcc).\n"; exit 1; }

install:
	@$(MAKE) check-install-prereqs
	@if [ ! -d "acados/interfaces/acados_template" ]; then git submodule update --init --recursive; fi
	@if [ ! -x $(VENV_PYTHON) ]; then python3 -m venv .venv; fi
	@$(PIP) install --upgrade pip setuptools wheel
	@$(PIP) install -r requirements.txt
	@$(PIP) install -e acados/interfaces/acados_template/
	@$(MAKE) install-tera-renderer
	@$(MAKE) build-acados
	@printf "\nVirtualenv created at .venv\n"
	@printf "Current shell was not modified. Run 'source .venv/bin/activate' or 'make venv-shell'.\n"
	@printf "Next steps: 'make run-1' to simulate or 'make build-native' to build the C++ runtime.\n"

venv-shell:
	@if [ ! -x $(VENV_PYTHON) ]; then printf "Missing .venv. Run 'make install' first.\n"; exit 1; fi
	@. .venv/bin/activate && exec $$SHELL -i

install-tera-renderer:
	@mkdir -p acados/bin
	@if [ ! -x acados/bin/t_renderer ] || ! file acados/bin/t_renderer | grep -Eq 'Mach-O|ELF'; then \
		case "$$(uname -s)" in \
			Darwin) TERA_PLATFORM=osx ;; \
			Linux)  TERA_PLATFORM=linux ;; \
			*)      printf "Unsupported platform for t_renderer auto-install.\n"; exit 1 ;; \
		esac; \
		printf "Downloading t_renderer v$(TERA_RENDERER_VERSION) for $$TERA_PLATFORM...\n"; \
		curl -fsSL "https://github.com/acados/tera_renderer/releases/download/v$(TERA_RENDERER_VERSION)/t_renderer-v$(TERA_RENDERER_VERSION)-$$TERA_PLATFORM" \
			-o acados/bin/t_renderer; \
		chmod +x acados/bin/t_renderer; \
		file acados/bin/t_renderer | grep -Eq 'Mach-O|ELF' || { \
			printf "Downloaded t_renderer failed validation.\n"; exit 1; }; \
		printf "t_renderer installed at acados/bin/t_renderer\n"; \
	else \
		printf "t_renderer already installed, skipping.\n"; \
	fi

build-acados:
	@if [ "$(UNAME_S)" = "Darwin" ] && { [ -z "$(LIBOMP_PREFIX)" ] || [ ! -d "$(LIBOMP_PREFIX)" ]; }; then \
		printf "libomp not found; building acados without OpenMP.\n"; \
		$(MAKE) build-acados-no-openmp; \
	else \
		printf "Building acados with OpenMP support.\n"; \
		$(MAKE) build-acados-openmp; \
	fi

build-acados-openmp:
	@if [ -z "$(LIBOMP_PREFIX)" ] || [ ! -d "$(LIBOMP_PREFIX)" ]; then \
		printf "Homebrew libomp was not found. Install it with: brew install libomp\n"; \
		exit 1; \
	fi
	$(call CMAKE_CACHE_RESET,acados/build,acados)
	@printf "Configuring acados OpenMP build...\n"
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
	@printf "Building acados with $(BUILD_JOBS) job(s)...\n"
	@cmake --build acados/build -j$(BUILD_JOBS)
	@printf "Installing acados...\n"
	@cmake --install acados/build

build-acados-no-openmp:
	$(call CMAKE_CACHE_RESET,acados/build,acados)
	@printf "Configuring acados build without OpenMP...\n"
	@cmake -S acados -B acados/build \
		-DACADOS_WITH_QPOASES=ON \
		-DACADOS_WITH_OPENMP=OFF \
		-DBUILD_SHARED_LIBS=ON
	@printf "Building acados with $(BUILD_JOBS) job(s)...\n"
	@cmake --build acados/build -j$(BUILD_JOBS)
	@printf "Installing acados...\n"
	@cmake --install acados/build

# ── Build ────────────────────────────────────────────────────────────────────

prepare-runtime-all:
	@for n in $(LINK_COUNTS); do \
		printf "Preparing runtime for %s-link...\n" "$$n"; \
		$(PYTHON) main.py --prepare-runtime --links $$n; \
	done

build-native:
	$(call CMAKE_CACHE_RESET,cpp_runtime/build,cpp_runtime)
	@printf "Configuring native runtime build...\n"
	@cmake -S cpp_runtime -B cpp_runtime/build
	@printf "Building native runtime with $(BUILD_JOBS) job(s)...\n"
	@cmake --build cpp_runtime/build -j$(BUILD_JOBS)

build-native-fresh: prepare-runtime-all
	@$(MAKE) build-native

# ── Update defaults ────────────────────────────────────────────────────────────

update:
	@printf "\033[1;36m>> Refresh markdown tables and cross-system plots\033[0m\n"
	@$(MAKE) update-docs
	@$(PYTHON) main.py --cross-system-plots

update-docs:
	@printf "\033[1;36m>> Updating documentation tables from sweep CSVs\033[0m\n"
	$(VENV_PYTHON) scripts/update_readme.py

restore:
	@printf "\033[1;36m>> Restore current solver settings and weights for all link counts\033[0m\n"
	@for n in $(LINK_COUNTS); do \
		$(PYTHON) main.py --links $$n --restore-solver-defaults; \
	done

# ── Run ──────────────────────────────────────────────────────────────────────
# run-N  Simulate using current profiles.json settings (both modes)
# ─────────────────────────────────────────────────────────────────────────────

define make-run-target
run-$(1):
	@printf "\033[1;36m>> Run $(1)-link: rebuild solver from current profile\033[0m\n"
	@$(PYTHON) main.py --links $(1) --prepare-runtime
	@printf "\033[1;36m>> Run $(1)-link: simulate (both modes)\033[0m\n"
	@$(PYTHON) main.py --links $(1) --run-all-modes

run-native-$(1):
	@$(CPP_RUNTIME_BIN) --links $(1)
	@$(PYTHON) main.py --postprocess-only --links $(1)
endef
$(foreach n,$(LINK_COUNTS),$(eval $(call make-run-target,$(n))))

run-all: $(foreach n,$(LINK_COUNTS),run-$(n))
	@:

# ── Sweep ─────────────────────────────────────────────────────────────────────
# sweep-N  Parallel grid search + serial revalidation of top 10 per mode
# ─────────────────────────────────────────────────────────────────────────────

define make-sweep-target
sweep-$(1):
	@printf "\033[1;36m>> Sweep $(1)-link: parallel grid search\033[0m\n"
	@$(PYTHON) main.py --links $(1) $(TEST_SWEEP_ARGS) $(PROGRESS_ARGS) $(SWEEP_OUTPUT_ARGS) --progress-style full
	@printf "\033[1;36m>> Sweep $(1)-link: analyze + serial revalidation of top 10 per mode\033[0m\n"
	@$(PYTHON) main.py --links $(1) $(SWEEP_OUTPUT_ARGS) --analyze-sweep-results --compact-analysis $(SWEEP_ANALYZE_ARGS)
endef
$(foreach n,$(LINK_COUNTS),$(eval $(call make-sweep-target,$(n))))

sweep-all: $(foreach n,$(LINK_COUNTS),sweep-$(n))
	@:

# ── CMA-ES ────────────────────────────────────────────────────────────────────
# cmaes-N  Tune weights using timing from current profiles.json
# ─────────────────────────────────────────────────────────────────────────────

define make-cmaes-target
cmaes-$(1):
	@printf "\033[1;36m>> CMA-ES $(1)-link: tune weights at current profile timing\033[0m\n"
	@$(PYTHON) main.py --links $(1) $(CMAES_COMMON_ARGS) $(CMAES_TUNE_ARGS) --cmaes-timing-source current_defaults
	@printf "\033[1;36m>> CMA-ES $(1)-link: apply best result to profiles.json\033[0m\n"
	@$(PYTHON) main.py --links $(1) --update-defaults-from-cmaes
endef
$(foreach n,$(LINK_COUNTS),$(eval $(call make-cmaes-target,$(n))))

cmaes-all: $(foreach n,$(LINK_COUNTS),cmaes-$(n))
	@:

# ── Full pipeline ─────────────────────────────────────────────────────────────
# full-N  purge → pre-sweep → update → cmaes → post-sweep → showdown finalize → results → update-docs
#         Pass 1 and pass 2 sweeps are preserved under PreSweep/PostSweep, then a
#         pass-aware showdown selects the final full-pipeline winner.
# ─────────────────────────────────────────────────────────────────────────────

define make-full-target
full-$(1):
	@printf "\033[1;36m>> Full $(1)-link: purge existing data\033[0m\n"
	@$(MAKE) purge-$(1)
	@printf "\033[1;36m>> Full $(1)-link: snapshot profile for pre-sweep\033[0m\n"
	@$(PYTHON) main.py --links $(1) --output-dir "$(if $(filter 1,$(1)),data/1 Pendulum,data/$(1) Pendulums)/Tuning/Sweep/PreSweep" --snapshot-current-profile
	@printf "\033[1;36m>> Full $(1)-link pass 1/2: pre-sweep\033[0m\n"
	@$(PYTHON) main.py --links $(1) $(TEST_SWEEP_ARGS) $(PROGRESS_ARGS) --output-dir "$(if $(filter 1,$(1)),data/1 Pendulum,data/$(1) Pendulums)/Tuning/Sweep/PreSweep" --progress-style full
	@$(PYTHON) main.py --links $(1) --output-dir "$(if $(filter 1,$(1)),data/1 Pendulum,data/$(1) Pendulums)/Tuning/Sweep/PreSweep" --analyze-sweep-results --compact-analysis --skip-sweep-artifacts
	@printf "\033[1;36m>> Full $(1)-link: update defaults from sweep pass 1\033[0m\n"
	@$(PYTHON) main.py --links $(1) --output-dir "$(if $(filter 1,$(1)),data/1 Pendulum,data/$(1) Pendulums)/Tuning/Sweep/PreSweep" --update-defaults-from-sweep
	@printf "\033[1;36m>> Full $(1)-link: CMA-ES\033[0m\n"
	@$(MAKE) cmaes-$(1) CMAES_TUNE_ARGS=--cmaes-skip-result-artifacts
	@printf "\033[1;36m>> Full $(1)-link: snapshot profile for post-sweep\033[0m\n"
	@$(PYTHON) main.py --links $(1) --output-dir "$(if $(filter 1,$(1)),data/1 Pendulum,data/$(1) Pendulums)/Tuning/Sweep/PostSweep" --snapshot-current-profile
	@printf "\033[1;36m>> Full $(1)-link pass 2/2: post-sweep with tuned weights\033[0m\n"
	@$(PYTHON) main.py --links $(1) $(TEST_SWEEP_ARGS) --output-dir "$(if $(filter 1,$(1)),data/1 Pendulum,data/$(1) Pendulums)/Tuning/Sweep/PostSweep" --progress-style full
	@$(PYTHON) main.py --links $(1) --output-dir "$(if $(filter 1,$(1)),data/1 Pendulum,data/$(1) Pendulums)/Tuning/Sweep/PostSweep" --analyze-sweep-results --compact-analysis --skip-sweep-artifacts
	@printf "\033[1;36m>> Full $(1)-link: showdown finalization\033[0m\n"
	@$(PYTHON) main.py --links $(1) --finalize-full-pipeline-showdown
	@printf "\033[1;36m>> Full $(1)-link: regenerate results\033[0m\n"
	@$(MAKE) results-$(1)
	@printf "\033[1;36m>> Full $(1)-link: update docs\033[0m\n"
	@$(MAKE) update-$(1)
endef
$(foreach n,$(LINK_COUNTS),$(eval $(call make-full-target,$(n))))

full-all: $(foreach n,$(LINK_COUNTS),full-$(n))
	@:

# ── Results ───────────────────────────────────────────────────────────────────
# results-N  Re-render plots, GIFs, metrics from existing run data (no new sim)
# ─────────────────────────────────────────────────────────────────────────────

define make-results-target
results-$(1):
	@printf "\033[1;36m>> Results $(1)-link: re-render artifacts from existing run data\033[0m\n"
	@$(PYTHON) main.py --links $(1) --regenerate-results
	@printf "\033[1;36m>> Results $(1)-link: re-analyze sweep CSVs\033[0m\n"
	@$(PYTHON) main.py --links $(1) --analyze-sweep-results --compact-analysis
endef
$(foreach n,$(LINK_COUNTS),$(eval $(call make-results-target,$(n))))

results-all: $(foreach n,$(LINK_COUNTS),results-$(n))
	@:

# ── Update ────────────────────────────────────────────────────────────────────
# update-N  Regenerate docs and cross-system plots (no sim, no artifact render)
# ─────────────────────────────────────────────────────────────────────────────

define make-update-target
update-$(1):
	@printf "\033[1;36m>> Update $(1)-link: docs and cross-system plots\033[0m\n"
	@$(MAKE) update-docs
	@$(PYTHON) main.py --cross-system-plots
endef
$(foreach n,$(LINK_COUNTS),$(eval $(call make-update-target,$(n))))

update-all: $(foreach n,$(LINK_COUNTS),update-$(n))
	@:

# ── Restore ───────────────────────────────────────────────────────────────────
# restore-N  Reset solver/weight overrides in profiles.json to code defaults
# ─────────────────────────────────────────────────────────────────────────────

define make-restore-target
restore-$(1):
	@printf "\033[1;36m>> Restore $(1)-link solver defaults\033[0m\n"
	@$(PYTHON) main.py --links $(1) --restore-solver-defaults
endef
$(foreach n,$(LINK_COUNTS),$(eval $(call make-restore-target,$(n))))

restore-all:
	@for n in $(LINK_COUNTS); do \
		$(MAKE) restore-$$n; \
	done

# ── Purge ─────────────────────────────────────────────────────────────────────

define make-purge-target
purge-$(1):
	@printf "\033[1;36m>> Purge $(1)-link caches and data\033[0m\n"
	@rm -rf ".cache/acados_solver_cache/cart_pendulum_$(1)link"
	@rm -rf "c_generated_code/pendulum_$(1)link_ocp"
	@if [ "$(1)" = "1" ]; then \
		rm -rf "data/1 Pendulum"; \
	else \
		rm -rf "data/$(1) Pendulums"; \
	fi
endef
$(foreach n,$(LINK_COUNTS),$(eval $(call make-purge-target,$(n))))

purge-all: $(foreach n,$(LINK_COUNTS),purge-$(n))
	@:

# ── Compare ───────────────────────────────────────────────────────────────────
# compare-N  Sweep current (tuned) settings vs restored defaults, rank top-5
#            from each variant together (1-10), declare winner by feasibility.
#            profiles.json is snapshotted before and restored after.
# ─────────────────────────────────────────────────────────────────────────────

define make-compare-target
compare-$(1):
	@printf "\033[1;36m>> Compare $(1)-link: snapshot current settings\033[0m\n"
	@cp configs/profiles.json /tmp/profiles_compare_$(1).json
	@set -e; \
	DATA_DIR="$(if $(filter 1,$(1)),data/1 Pendulum,data/$(1) Pendulums)"; \
	printf "\033[1;36m>> Compare $(1)-link: sweep with current (tuned) settings\033[0m\n"; \
	$(PYTHON) main.py --links $(1) $(TEST_SWEEP_ARGS) --output-dir "$$DATA_DIR/Compare/Updated"; \
	$(PYTHON) main.py --links $(1) --analyze-sweep-results --compact-analysis --skip-sweep-artifacts --output-dir "$$DATA_DIR/Compare/Updated"; \
	printf "\033[1;36m>> Compare $(1)-link: restore solver defaults\033[0m\n"; \
	$(PYTHON) main.py --links $(1) --restore-solver-defaults; \
	printf "\033[1;36m>> Compare $(1)-link: sweep with restored defaults\033[0m\n"; \
	$(PYTHON) main.py --links $(1) $(TEST_SWEEP_ARGS) --output-dir "$$DATA_DIR/Compare/Restore"; \
	$(PYTHON) main.py --links $(1) --analyze-sweep-results --compact-analysis --skip-sweep-artifacts --output-dir "$$DATA_DIR/Compare/Restore"; \
	printf "\033[1;36m>> Compare $(1)-link: generate comparison report\033[0m\n"; \
	$(PYTHON) main.py --links $(1) --compare-sweep-results --compare-dir "$$DATA_DIR/Compare"
	@printf "\033[1;36m>> Compare $(1)-link: restore original settings\033[0m\n"
	@cp /tmp/profiles_compare_$(1).json configs/profiles.json
	@$(PYTHON) main.py --links $(1) --prepare-runtime
endef
$(foreach n,$(LINK_COUNTS),$(eval $(call make-compare-target,$(n))))

compare-all: $(foreach n,$(LINK_COUNTS),compare-$(n))
	@:

# ── Benchmark ────────────────────────────────────────────────────────────────

LINKS ?= 1

benchmark-native:
	@printf "\033[1;36m>> Running C++ benchmark for $(LINKS) link(s)\033[0m\n"
	@if [ ! -f $(CPP_RUNTIME_BIN) ]; then echo "Runtime missing. Run 'make build-native' first."; exit 1; fi
	$(CPP_RUNTIME_BIN) --links $(LINKS) --steps 20 --warmup 3 --quiet --no-csv --json-timing

postprocess-native:
	@printf "\033[1;36m>> Running Python post-processor for $(LINKS) link(s)\033[0m\n"
	$(PYTHON) main.py --postprocess-only --links $(LINKS)

cross-plots:
	$(PYTHON) main.py --cross-system-plots

# ── Utility ──────────────────────────────────────────────────────────────────

clean:
	rm -rf acados/build cpp_runtime/build c_generated_code* *.so *.dylib *.dll *.o
	rm -rf __pycache__ .pytest_cache
	rm -f acados/CMakeCache.txt

distclean: clean
	rm -rf .venv acados data

help:
	@printf "Setup:\n"
	@printf "  install                    Set up venv and build acados\n"
	@printf "  venv-shell                 Open a new interactive shell with .venv activated\n"
	@printf "  build-acados-openmp        Build acados with OpenMP\n"
	@printf "  build-acados-no-openmp     Build acados without OpenMP\n"
	@printf "  prepare-runtime-all        Generate C++ solver code for all link counts\n"
	@printf "  build-native               Build C++ runtime (runs prepare-runtime-all first)\n"
	@printf "  clean                      Remove build artifacts and generated solver code\n"
	@printf "  distclean                  Deep clean: remove venv, acados, and all data\n"
	@printf "\n"
	@printf "Run:\n"
	@printf "  run-N  (run-1 .. run-8)    Simulate with current profiles.json in both modes\n"
	@printf "  run-all                    Run all link counts sequentially\n"
	@printf "  run-native-N               Run C++ binary + Python post-processor\n"
	@printf "\n"
	@printf "Sweep:\n"
	@printf "  sweep-N  (sweep-1 .. sweep-8)\n"
	@printf "                             Parallel grid search then serial revalidation of top 10 per mode\n"
	@printf "  sweep-all                  Sweep all link counts sequentially\n"
	@printf "\n"
	@printf "CMA-ES:\n"
	@printf "  cmaes-N  (cmaes-1 .. cmaes-8)\n"
	@printf "                             Tune weights at timing from current profiles.json, apply result\n"
	@printf "  cmaes-all                  CMA-ES for all link counts\n"
	@printf "                             CMAES_WORKERS=$(CMAES_WORKERS)  CMAES_GENERATIONS=$(CMAES_GENERATIONS)  CMAES_POPSIZE=$(CMAES_POPSIZE)\n"
	@printf "\n"
	@printf "Full pipeline:\n"
	@printf "  full-N  (full-1 .. full-8) sweep → cmaes → sweep → results → update\n"
	@printf "  full-all                   Full pipeline for all link counts\n"
	@printf "\n"
	@printf "Results:\n"
	@printf "  results-N  (results-1 .. results-8)\n"
	@printf "                             Re-render plots/GIFs from existing run data + re-analyze sweep\n"
	@printf "  results-all                Regenerate results for all link counts\n"
	@printf "\n"
	@printf "Update:\n"
	@printf "  update-N  (update-1 .. update-8)\n"
	@printf "                             Regenerate docs and cross-system plots\n"
	@printf "  update-all                 Update docs for all link counts\n"
	@printf "\n"
	@printf "Restore:\n"
	@printf "  restore-N  (restore-1 .. restore-8)\n"
	@printf "                             Reset solver/weight overrides to code defaults\n"
	@printf "  restore-all                Restore all link counts\n"
	@printf "\n"
	@printf "Purge:\n"
	@printf "  purge-N  (purge-1 .. purge-8)\n"
	@printf "                             Delete caches and data for one link count\n"
	@printf "  purge-all                  Delete caches and data for all link counts\n"
	@printf "\n"
	@printf "Compare:\n"
	@printf "  compare-N  (compare-1 .. compare-8)\n"
	@printf "                             Sweep tuned vs defaults, rank top-5 from each (1-10), declare winner\n"
	@printf "  compare-all                Compare all link counts\n"
	@printf "\n"
	@printf "Utility:\n"
	@printf "  benchmark-native LINKS=N   Time the C++ solver for N links\n"
	@printf "  postprocess-native LINKS=N Re-run Python post-processor for N links\n"
	@printf "  cross-plots                Regenerate cross-system comparison plots\n"
	@printf "  help                       Show this message\n"
