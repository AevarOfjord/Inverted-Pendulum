PYTHON ?= .venv/bin/python
LINKS ?= 3
WORKERS ?= 3

.DEFAULT_GOAL := help
.PHONY: help install run test benchmark benchmark-noise benchmark-realism runtime run-native tables videos clean

help:  ## Show this list
	@grep -hE '^[a-z-]+:.*## ' $(MAKEFILE_LIST) | awk -F ':.*## ' '{printf "  make %-20s %s\n", $$1, $$2}'
	@echo "  Choose the number of links with LINKS=1 to LINKS=8, for example: make run LINKS=5"

install:  ## Create .venv and install the Python packages
	python3 -m venv .venv
	$(PYTHON) -m pip install --quiet --upgrade pip
	$(PYTHON) -m pip install --quiet -r requirements.txt pytest ruff

run:  ## Simulate one swing-up and save a video, a plot and the numbers in results/
	$(PYTHON) main.py run $(LINKS)

test:  ## Run the tests and the linter
	$(PYTHON) -m pytest tests -q
	$(PYTHON) -m ruff check .

benchmark:  ## Success rate over 150 random starts with wrong masses
	$(PYTHON) main.py benchmark $(LINKS) --workers $(WORKERS)

benchmark-noise:  ## Success rate over sensor noise levels
	$(PYTHON) main.py benchmark $(LINKS) --workers $(WORKERS) --sensor-noise

benchmark-realism:  ## Success rate with friction, encoder offsets, a late motor and pushes
	$(PYTHON) main.py benchmark $(LINKS) --workers $(WORKERS) --realism

runtime:  ## Build the C++ program that runs without Python
	cmake -S cpp_runtime -B cpp_runtime/build -DCMAKE_BUILD_TYPE=Release
	cmake --build cpp_runtime/build

run-native: runtime  ## Run a swing-up in that program
	$(PYTHON) main.py runtime-config $(LINKS)
	./cpp_runtime/build/pendulum_runtime --links $(LINKS) --quiet

tables:  ## Refresh the result tables in the docs from data/robustness/
	$(PYTHON) scripts/update_tables.py

videos:  ## Remake everything in media/ (needs ffmpeg)
	$(PYTHON) videos.py

clean:  ## Delete everything that can be made again
	rm -rf build c_generated_code cpp_runtime/build results .mplconfig .cache
	find . -name __pycache__ -not -path './.venv/*' -prune -exec rm -rf {} +
