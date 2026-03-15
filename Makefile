PYTHON := $(shell if [ -x ./.venv/bin/python ]; then printf '%s' ./.venv/bin/python; else printf '%s' python3; fi)
CPP_RUNTIME_BIN := ./cpp_runtime/build/pendulum_runtime
VENV_PYTHON := ./.venv/bin/python
BREW := $(shell if [ -x /opt/homebrew/bin/brew ]; then printf '%s' /opt/homebrew/bin/brew; else command -v brew 2>/dev/null; fi)
LIBOMP_PREFIX := $(shell if [ -n "$(BREW)" ]; then $(BREW) --prefix libomp 2>/dev/null; fi)
TEST_LINKS := 1 2 3 4 5 6 7
TEST_CONTROL_INTERVAL_START_MS := 10
TEST_CONTROL_INTERVAL_STOP_MS := 100
TEST_CONTROL_INTERVAL_STEP_MS := 10
TEST_HORIZON_START := 5
TEST_HORIZON_STOP := 75
TEST_HORIZON_STEP := 5
TEST_INTERVAL_COUNT := $(shell expr \( $(TEST_CONTROL_INTERVAL_STOP_MS) - $(TEST_CONTROL_INTERVAL_START_MS) \) / $(TEST_CONTROL_INTERVAL_STEP_MS) + 1)
TEST_HORIZON_COUNT := $(shell expr \( $(TEST_HORIZON_STOP) - $(TEST_HORIZON_START) \) / $(TEST_HORIZON_STEP) + 1)
TEST_SWEEP_TOTAL_PER_LINK := $(shell expr $(TEST_INTERVAL_COUNT) \* $(TEST_HORIZON_COUNT))
TEST_SWEEP_TOTAL_ALL := $(shell expr $(TEST_SWEEP_TOTAL_PER_LINK) \* 7)
TEST_SWEEP_ARGS = \
	--sweep-control-intervals \
	--control-interval-start-ms $(TEST_CONTROL_INTERVAL_START_MS) \
	--control-interval-stop-ms $(TEST_CONTROL_INTERVAL_STOP_MS) \
	--control-interval-step-ms $(TEST_CONTROL_INTERVAL_STEP_MS) \
	--sweep-start $(TEST_HORIZON_START) \
	--sweep-stop $(TEST_HORIZON_STOP) \
	--sweep-step $(TEST_HORIZON_STEP)
PROGRESS_TOTAL ?=
PROGRESS_OFFSET ?= 0
PROGRESS_ARGS = $(if $(strip $(PROGRESS_TOTAL)),--progress-total $(PROGRESS_TOTAL),) --progress-offset $(PROGRESS_OFFSET)
CMAKE_CACHE_RESET = \
	@if [ -f $(1)/CMakeCache.txt ]; then \
		current_source="$$(cd $(2) && pwd)"; \
		cached_source="$$(sed -n 's/^CMAKE_HOME_DIRECTORY:INTERNAL=//p' $(1)/CMakeCache.txt)"; \
		if [ -n "$$cached_source" ] && [ "$$cached_source" != "$$current_source" ]; then \
			printf "Removing stale CMake build directory %s (cached source: %s)\n" "$(1)" "$$cached_source"; \
			rm -rf $(1); \
		fi; \
	fi

.PHONY: install build-acados-openmp build-acados-no-openmp run run-native run-single run-double run-triple run-quadruple run-quintuple run-sextuple run-septuple run-python benchmark benchmark-native prepare-runtime prepare-runtime-all build-native postprocess-native test1 test2 test3 test4 test5 test6 test7 test-results1 test-results2 test-results3 test-results4 test-results5 test-results6 test-results7 test-all test-results-all run-all

install:
	@if [ ! -x $(VENV_PYTHON) ]; then python3 -m venv .venv; fi
	@$(VENV_PYTHON) -m pip install --upgrade pip
	@$(VENV_PYTHON) -m pip install -r requirements.txt
	@$(MAKE) build-acados-openmp

build-acados-openmp:
	@if [ -z "$(LIBOMP_PREFIX)" ] || [ ! -d "$(LIBOMP_PREFIX)" ]; then \
		printf "Homebrew libomp was not found. Install it with: brew install libomp\n"; \
		exit 1; \
	fi
	$(call CMAKE_CACHE_RESET,acados/build,acados)
	@cmake -S acados -B acados/build \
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

build-acados-no-openmp:
	$(call CMAKE_CACHE_RESET,acados/build,acados)
	@cmake -S acados -B acados/build \
		-DACADOS_WITH_QPOASES=ON \
		-DACADOS_WITH_OPENMP=OFF \
		-DBUILD_SHARED_LIBS=ON
	@cmake --build acados/build -j4

run:
	@printf "Choose pendulum count [1/2/3/4/5/6/7]: "; \
	read choice; \
	case "$$choice" in \
		1|one|single) $(PYTHON) main.py --prepare-runtime --links 1 && $(MAKE) build-native && $(CPP_RUNTIME_BIN) --links 1 && $(PYTHON) main.py --postprocess-only --links 1 ;; \
		2|two|double) $(PYTHON) main.py --prepare-runtime --links 2 && $(MAKE) build-native && $(CPP_RUNTIME_BIN) --links 2 && $(PYTHON) main.py --postprocess-only --links 2 ;; \
		3|three|triple|"") $(PYTHON) main.py --prepare-runtime --links 3 && $(MAKE) build-native && $(CPP_RUNTIME_BIN) --links 3 && $(PYTHON) main.py --postprocess-only --links 3 ;; \
		4|four|quad|quadruple) $(PYTHON) main.py --prepare-runtime --links 4 && $(MAKE) build-native && $(CPP_RUNTIME_BIN) --links 4 && $(PYTHON) main.py --postprocess-only --links 4 ;; \
		5|five|quint|quintuple) $(PYTHON) main.py --prepare-runtime --links 5 && $(MAKE) build-native && $(CPP_RUNTIME_BIN) --links 5 && $(PYTHON) main.py --postprocess-only --links 5 ;; \
		6|six|sext|sextuple) $(PYTHON) main.py --prepare-runtime --links 6 && $(MAKE) build-native && $(CPP_RUNTIME_BIN) --links 6 && $(PYTHON) main.py --postprocess-only --links 6 ;; \
		7|seven|sept|septuple) $(PYTHON) main.py --prepare-runtime --links 7 && $(MAKE) build-native && $(CPP_RUNTIME_BIN) --links 7 && $(PYTHON) main.py --postprocess-only --links 7 ;; \
		*) printf "Invalid choice: %s\n" "$$choice"; exit 1 ;; \
	esac

run-native: run

run-single:
	@$(PYTHON) main.py --prepare-runtime --links 1
	@$(MAKE) build-native
	@$(CPP_RUNTIME_BIN) --links 1
	@$(PYTHON) main.py --postprocess-only --links 1

run-double:
	@$(PYTHON) main.py --prepare-runtime --links 2
	@$(MAKE) build-native
	@$(CPP_RUNTIME_BIN) --links 2
	@$(PYTHON) main.py --postprocess-only --links 2

run-triple:
	@$(PYTHON) main.py --prepare-runtime --links 3
	@$(MAKE) build-native
	@$(CPP_RUNTIME_BIN) --links 3
	@$(PYTHON) main.py --postprocess-only --links 3

run-quadruple:
	@$(PYTHON) main.py --prepare-runtime --links 4
	@$(MAKE) build-native
	@$(CPP_RUNTIME_BIN) --links 4
	@$(PYTHON) main.py --postprocess-only --links 4

run-quintuple:
	@$(PYTHON) main.py --prepare-runtime --links 5
	@$(MAKE) build-native
	@$(CPP_RUNTIME_BIN) --links 5
	@$(PYTHON) main.py --postprocess-only --links 5

run-sextuple:
	@$(PYTHON) main.py --prepare-runtime --links 6
	@$(MAKE) build-native
	@$(CPP_RUNTIME_BIN) --links 6
	@$(PYTHON) main.py --postprocess-only --links 6

run-septuple:
	@$(PYTHON) main.py --prepare-runtime --links 7
	@$(MAKE) build-native
	@$(CPP_RUNTIME_BIN) --links 7
	@$(PYTHON) main.py --postprocess-only --links 7

run-python:
	@printf "Choose pendulum count [1/2/3/4/5/6/7]: "; \
	read choice; \
	case "$$choice" in \
		1|one|single) $(PYTHON) main.py --links 1 ;; \
		2|two|double) $(PYTHON) main.py --links 2 ;; \
		3|three|triple|"") $(PYTHON) main.py --links 3 ;; \
		4|four|quad|quadruple) $(PYTHON) main.py --links 4 ;; \
		5|five|quint|quintuple) $(PYTHON) main.py --links 5 ;; \
		6|six|sext|sextuple) $(PYTHON) main.py --links 6 ;; \
		7|seven|sept|septuple) $(PYTHON) main.py --links 7 ;; \
		*) printf "Invalid choice: %s\n" "$$choice"; exit 1 ;; \
	esac

benchmark:
	@printf "Choose pendulum count for benchmark [1/2/3/4/5/6/7]: "; \
	read choice; \
	case "$$choice" in \
		1|one|single) $(PYTHON) main.py --links 1 --benchmark-timing ;; \
		2|two|double) $(PYTHON) main.py --links 2 --benchmark-timing ;; \
		3|three|triple|"") $(PYTHON) main.py --links 3 --benchmark-timing ;; \
		4|four|quad|quadruple) $(PYTHON) main.py --links 4 --benchmark-timing ;; \
		5|five|quint|quintuple) $(PYTHON) main.py --links 5 --benchmark-timing ;; \
		6|six|sext|sextuple) $(PYTHON) main.py --links 6 --benchmark-timing ;; \
		7|seven|sept|septuple) $(PYTHON) main.py --links 7 --benchmark-timing ;; \
		*) printf "Invalid choice: %s\n" "$$choice"; exit 1 ;; \
	esac

prepare-runtime:
	@printf "Choose pendulum count to prepare [1/2/3/4/5/6/7]: "; \
	read choice; \
	case "$$choice" in \
		1|one|single) $(PYTHON) main.py --prepare-runtime --links 1 ;; \
		2|two|double) $(PYTHON) main.py --prepare-runtime --links 2 ;; \
		3|three|triple|"") $(PYTHON) main.py --prepare-runtime --links 3 ;; \
		4|four|quad|quadruple) $(PYTHON) main.py --prepare-runtime --links 4 ;; \
		5|five|quint|quintuple) $(PYTHON) main.py --prepare-runtime --links 5 ;; \
		6|six|sext|sextuple) $(PYTHON) main.py --prepare-runtime --links 6 ;; \
		7|seven|sept|septuple) $(PYTHON) main.py --prepare-runtime --links 7 ;; \
		*) printf "Invalid choice: %s\n" "$$choice"; exit 1 ;; \
	esac

prepare-runtime-all:
	@for choice in $(TEST_LINKS); do \
		$(PYTHON) main.py --prepare-runtime --links $$choice; \
	done

build-native:
	@for choice in $(TEST_LINKS); do \
		$(PYTHON) main.py --prepare-runtime --links $$choice; \
	done
	$(call CMAKE_CACHE_RESET,cpp_runtime/build,cpp_runtime)
	@cmake -S cpp_runtime -B cpp_runtime/build
	@cmake --build cpp_runtime/build -j4

benchmark-native:
	@printf "Choose pendulum count for native benchmark [1/2/3/4/5/6/7]: "; \
	read choice; \
	case "$$choice" in \
		1|one|single) $(PYTHON) main.py --prepare-runtime --links 1 && $(MAKE) build-native && $(CPP_RUNTIME_BIN) --links 1 --steps 20 --warmup 3 ;; \
		2|two|double) $(PYTHON) main.py --prepare-runtime --links 2 && $(MAKE) build-native && $(CPP_RUNTIME_BIN) --links 2 --steps 20 --warmup 3 ;; \
		3|three|triple|"") $(PYTHON) main.py --prepare-runtime --links 3 && $(MAKE) build-native && $(CPP_RUNTIME_BIN) --links 3 --steps 20 --warmup 3 ;; \
		4|four|quad|quadruple) $(PYTHON) main.py --prepare-runtime --links 4 && $(MAKE) build-native && $(CPP_RUNTIME_BIN) --links 4 --steps 20 --warmup 3 ;; \
		5|five|quint|quintuple) $(PYTHON) main.py --prepare-runtime --links 5 && $(MAKE) build-native && $(CPP_RUNTIME_BIN) --links 5 --steps 20 --warmup 3 ;; \
		6|six|sext|sextuple) $(PYTHON) main.py --prepare-runtime --links 6 && $(MAKE) build-native && $(CPP_RUNTIME_BIN) --links 6 --steps 20 --warmup 3 ;; \
		7|seven|sept|septuple) $(PYTHON) main.py --prepare-runtime --links 7 && $(MAKE) build-native && $(CPP_RUNTIME_BIN) --links 7 --steps 20 --warmup 3 ;; \
		*) printf "Invalid choice: %s\n" "$$choice"; exit 1 ;; \
	esac

postprocess-native:
	@printf "Choose pendulum count to postprocess [1/2/3/4/5/6/7]: "; \
	read choice; \
	case "$$choice" in \
		1|one|single) $(PYTHON) main.py --postprocess-only --links 1 ;; \
		2|two|double) $(PYTHON) main.py --postprocess-only --links 2 ;; \
		3|three|triple|"") $(PYTHON) main.py --postprocess-only --links 3 ;; \
		4|four|quad|quadruple) $(PYTHON) main.py --postprocess-only --links 4 ;; \
		5|five|quint|quintuple) $(PYTHON) main.py --postprocess-only --links 5 ;; \
		6|six|sext|sextuple) $(PYTHON) main.py --postprocess-only --links 6 ;; \
		7|seven|sept|septuple) $(PYTHON) main.py --postprocess-only --links 7 ;; \
		*) printf "Invalid choice: %s\n" "$$choice"; exit 1 ;; \
	esac

test1:
	@$(PYTHON) main.py --links 1 $(TEST_SWEEP_ARGS) $(PROGRESS_ARGS)

test2:
	@$(PYTHON) main.py --links 2 $(TEST_SWEEP_ARGS) $(PROGRESS_ARGS)

test3:
	@$(PYTHON) main.py --links 3 $(TEST_SWEEP_ARGS) $(PROGRESS_ARGS)

test4:
	@$(PYTHON) main.py --links 4 $(TEST_SWEEP_ARGS) $(PROGRESS_ARGS)

test5:
	@$(PYTHON) main.py --links 5 $(TEST_SWEEP_ARGS) $(PROGRESS_ARGS)

test6:
	@$(PYTHON) main.py --links 6 $(TEST_SWEEP_ARGS) $(PROGRESS_ARGS)

test7:
	@$(PYTHON) main.py --links 7 $(TEST_SWEEP_ARGS) $(PROGRESS_ARGS)

test-results1:
	@$(PYTHON) main.py --links 1 --analyze-sweep-results

test-results2:
	@$(PYTHON) main.py --links 2 --analyze-sweep-results

test-results3:
	@$(PYTHON) main.py --links 3 --analyze-sweep-results

test-results4:
	@$(PYTHON) main.py --links 4 --analyze-sweep-results

test-results5:
	@$(PYTHON) main.py --links 5 --analyze-sweep-results

test-results6:
	@$(PYTHON) main.py --links 6 --analyze-sweep-results

test-results7:
	@$(PYTHON) main.py --links 7 --analyze-sweep-results

run-all:
	@$(MAKE) run-single
	@$(MAKE) run-double
	@$(MAKE) run-triple
	@$(MAKE) run-quadruple
	@$(MAKE) run-quintuple
	@$(MAKE) run-sextuple
	@$(MAKE) run-septuple

test-results-all:
	@printf "Analyzing sweep results [1/7] links=1\n"
	@$(MAKE) test-results1
	@printf "Analyzing sweep results [2/7] links=2\n"
	@$(MAKE) test-results2
	@printf "Analyzing sweep results [3/7] links=3\n"
	@$(MAKE) test-results3
	@printf "Analyzing sweep results [4/7] links=4\n"
	@$(MAKE) test-results4
	@printf "Analyzing sweep results [5/7] links=5\n"
	@$(MAKE) test-results5
	@printf "Analyzing sweep results [6/7] links=6\n"
	@$(MAKE) test-results6
	@printf "Analyzing sweep results [7/7] links=7\n"
	@$(MAKE) test-results7

test-all:
	@printf "Running sweep simulations across all pendulum counts: %s total runs\n" "$(TEST_SWEEP_TOTAL_ALL)"
	@$(MAKE) test1 PROGRESS_TOTAL=$(TEST_SWEEP_TOTAL_ALL) PROGRESS_OFFSET=0
	@$(MAKE) test2 PROGRESS_TOTAL=$(TEST_SWEEP_TOTAL_ALL) PROGRESS_OFFSET=$(TEST_SWEEP_TOTAL_PER_LINK)
	@$(MAKE) test3 PROGRESS_TOTAL=$(TEST_SWEEP_TOTAL_ALL) PROGRESS_OFFSET=$(shell expr $(TEST_SWEEP_TOTAL_PER_LINK) \* 2)
	@$(MAKE) test4 PROGRESS_TOTAL=$(TEST_SWEEP_TOTAL_ALL) PROGRESS_OFFSET=$(shell expr $(TEST_SWEEP_TOTAL_PER_LINK) \* 3)
	@$(MAKE) test5 PROGRESS_TOTAL=$(TEST_SWEEP_TOTAL_ALL) PROGRESS_OFFSET=$(shell expr $(TEST_SWEEP_TOTAL_PER_LINK) \* 4)
	@$(MAKE) test6 PROGRESS_TOTAL=$(TEST_SWEEP_TOTAL_ALL) PROGRESS_OFFSET=$(shell expr $(TEST_SWEEP_TOTAL_PER_LINK) \* 5)
	@$(MAKE) test7 PROGRESS_TOTAL=$(TEST_SWEEP_TOTAL_ALL) PROGRESS_OFFSET=$(shell expr $(TEST_SWEEP_TOTAL_PER_LINK) \* 6)
	@printf "Sweep simulations complete. Starting result analysis...\n"
	@printf "Analyzing sweep results [1/7] links=1\n"
	@$(MAKE) test-results1
	@printf "Analyzing sweep results [2/7] links=2\n"
	@$(MAKE) test-results2
	@printf "Analyzing sweep results [3/7] links=3\n"
	@$(MAKE) test-results3
	@printf "Analyzing sweep results [4/7] links=4\n"
	@$(MAKE) test-results4
	@printf "Analyzing sweep results [5/7] links=5\n"
	@$(MAKE) test-results5
	@printf "Analyzing sweep results [6/7] links=6\n"
	@$(MAKE) test-results6
	@printf "Analyzing sweep results [7/7] links=7\n"
	@$(MAKE) test-results7
