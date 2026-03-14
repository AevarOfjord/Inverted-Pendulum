PYTHON := $(shell if [ -x ./.venv/bin/python ]; then printf '%s' ./.venv/bin/python; else printf '%s' python3; fi)
CPP_RUNTIME_BIN := ./cpp_runtime/build/furuta_runtime
VENV_PYTHON := ./.venv/bin/python
BREW := $(shell if [ -x /opt/homebrew/bin/brew ]; then printf '%s' /opt/homebrew/bin/brew; else command -v brew 2>/dev/null; fi)
LIBOMP_PREFIX := $(shell if [ -n "$(BREW)" ]; then $(BREW) --prefix libomp 2>/dev/null; fi)
CMAKE_CACHE_RESET = \
	@if [ -f $(1)/CMakeCache.txt ]; then \
		current_source="$$(cd $(2) && pwd)"; \
		cached_source="$$(sed -n 's/^CMAKE_HOME_DIRECTORY:INTERNAL=//p' $(1)/CMakeCache.txt)"; \
		if [ -n "$$cached_source" ] && [ "$$cached_source" != "$$current_source" ]; then \
			printf "Removing stale CMake build directory %s (cached source: %s)\n" "$(1)" "$$cached_source"; \
			rm -rf $(1); \
		fi; \
	fi

.PHONY: install build-acados-openmp build-acados-no-openmp run run-native run-python benchmark benchmark-native prepare-runtime build-native postprocess-native test test-results

install:
	@if [ ! -x $(VENV_PYTHON) ]; then python3 -m venv .venv; fi
	@$(VENV_PYTHON) -m pip install --upgrade pip
	@$(VENV_PYTHON) -m pip install casadi numpy matplotlib pillow
	@$(VENV_PYTHON) -m pip install -e ../acados/interfaces/acados_template

build-acados-openmp:
	@if [ -z "$(LIBOMP_PREFIX)" ] || [ ! -d "$(LIBOMP_PREFIX)" ]; then \
		printf "Homebrew libomp was not found. Install it with: brew install libomp\n"; \
		exit 1; \
	fi
	$(call CMAKE_CACHE_RESET,../acados/build,../acados)
	@cmake -S ../acados -B ../acados/build \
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
	@cmake --build ../acados/build -j4

build-acados-no-openmp:
	$(call CMAKE_CACHE_RESET,../acados/build,../acados)
	@cmake -S ../acados -B ../acados/build \
		-DACADOS_WITH_QPOASES=ON \
		-DACADOS_WITH_OPENMP=OFF \
		-DBUILD_SHARED_LIBS=ON
	@cmake --build ../acados/build -j4

run:
	@$(PYTHON) main.py --prepare-runtime
	@$(MAKE) build-native
	@$(CPP_RUNTIME_BIN)
	@$(PYTHON) main.py --postprocess-only

run-native: run

run-python:
	@$(PYTHON) main.py

benchmark:
	@$(PYTHON) main.py --benchmark-timing

prepare-runtime:
	@$(PYTHON) main.py --prepare-runtime

build-native:
	@$(PYTHON) main.py --prepare-runtime
	$(call CMAKE_CACHE_RESET,cpp_runtime/build,cpp_runtime)
	@cmake -S cpp_runtime -B cpp_runtime/build
	@cmake --build cpp_runtime/build -j4

benchmark-native:
	@$(PYTHON) main.py --prepare-runtime
	@$(MAKE) build-native
	@$(CPP_RUNTIME_BIN) --steps 20 --warmup 3

postprocess-native:
	@$(PYTHON) main.py --postprocess-only

test:
	@$(PYTHON) main.py --sweep-control-intervals \
		--control-interval-start-ms 10 \
		--control-interval-stop-ms 100 \
		--control-interval-step-ms 10 \
		--sweep-start 5 \
		--sweep-stop 75 \
		--sweep-step 5

test-results:
	@$(PYTHON) main.py --analyze-sweep-results
