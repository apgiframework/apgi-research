# APGI Validation Framework Makefile
# ==================================

.PHONY: help clean test test-fast test-full lint install dev-install venv docs protocols-check ci-gates
.PHONY: gui app paper-miner analyze agent system implementation-template prepare train
.PHONY: migration migrate-prepare migrate-runners migrate-runners-v2 verify-experiments
.PHONY: coverage-config mutation-test delete-pycache

PYTHON := .venv/bin/python
ARGS ?=

help:
	@echo "Available targets:"
	@echo "  venv         - Create virtual environment"
	@echo "  clean        - Remove temporary files and cache directories"
	@echo "  gui/app      - Launch the experiment improvement GUI"
	@echo "  paper-miner  - Launch the Paper Miner GUI"
	@echo "  analyze      - Analyze experiment results"
	@echo "  agent        - Run the autonomous agent (ARGS='--experiment masking --iterations 10')"
	@echo "  system       - Run the APGI system"
	@echo "  implementation-template - Run the implementation template demo"
	@echo "  prepare      - Run the main data preparation script"
	@echo "  train        - Run model training"
	@echo "  prepare-<experiment> - Prepare an experiment (ARGS='--help')"
	@echo "  run-<experiment>    - Run an experiment (ARGS='--trials 100')"
	@echo "  migration    - Run experiment migration utilities"
	@echo "  verify-experiments - Verify experiment protocols"
	@echo "  coverage-config - Run the coverage configuration utility"
	@echo "  mutation-test - Run mutation testing (ARGS='--max-mutants 100')"
	@echo "  delete-pycache - Delete Python cache files"
	@echo "  test         - Run test suite"
	@echo "  test-fast    - Run fast test suite (< 5 minutes)"
	@echo "  test-full    - Run full test suite with 100% coverage"
	@echo "  lint         - Run linting checks"
	@echo "  install      - Install package and dependencies"
	@echo "  dev-install  - Install in development mode with development tools"
	@echo "  docs         - Generate documentation"
	@echo "  protocols-check - Validate protocol specification 1.1.0 (protocols/)"
	@echo "  ci-gates     - Run the required research gates (sequencing, locking, timing, form balance)"

gui app: venv
	$(PYTHON) GUI_auto_improve_experiments.py $(ARGS)

paper-miner: venv
	$(PYTHON) paper-miner.py $(ARGS)

analyze: venv
	$(PYTHON) analyze_experiments.py $(ARGS)

agent: venv
	$(PYTHON) autonomous_agent.py $(ARGS)

system: venv
	$(PYTHON) APGI_System.py $(ARGS)

implementation-template: venv
	$(PYTHON) apgi_implementation_template.py $(ARGS)

prepare: venv
	$(PYTHON) prepare.py $(ARGS)

train: venv
	$(PYTHON) train.py $(ARGS)

prepare-%: venv
	$(PYTHON) experiments/prepare_$*.py $(ARGS)

run-%: venv
	$(PYTHON) -m experiments.run_$* $(ARGS)

migrate-prepare: venv
	$(PYTHON) experiments/migrate_prepare_files.py $(ARGS)

migrate-runners: venv
	$(PYTHON) experiments/migrate_runners.py $(ARGS)

migrate-runners-v2: venv
	$(PYTHON) experiments/migrate_runners_v2.py $(ARGS)

migration: migrate-prepare migrate-runners migrate-runners-v2

verify-experiments: venv
	$(PYTHON) experiments/verify_protocols.py $(ARGS)

coverage-config: venv
	$(PYTHON) utils/coverage_config.py $(ARGS)

mutation-test: venv
	$(PYTHON) utils/mutation_testing.py $(ARGS)

delete-pycache: venv
	$(PYTHON) utils/delete_pycache.py $(ARGS)

venv:
	@PYTHON="$${PYTHON:-}"; \
	if [ -z "$$PYTHON" ]; then \
		for candidate in python3.13 python3.12 python3.11 python3.10; do \
			if command -v "$$candidate" >/dev/null 2>&1; then PYTHON="$$candidate"; break; fi; \
		done; \
	fi; \
	if [ -z "$$PYTHON" ]; then \
		echo "Python 3.10-3.13 is required (python3.13 is recommended)." >&2; exit 1; \
	fi; \
	"$$PYTHON" -c 'import sys; raise SystemExit(0 if (3, 10) <= sys.version_info[:2] <= (3, 13) else 1)' || { \
		echo "Unsupported Python interpreter: $$PYTHON. Use Python 3.10-3.13." >&2; exit 1; \
	}; \
	if [ -x .venv/bin/python ] && .venv/bin/python -c 'import sys; raise SystemExit(0 if (3, 10) <= sys.version_info[:2] <= (3, 13) else 1)' 2>/dev/null; then \
		echo "Using existing virtual environment"; \
	else \
		echo "Creating virtual environment with $$PYTHON"; \
		"$$PYTHON" -m venv --clear .venv; \
	fi

clean:
	@echo "Cleaning temporary files and cache directories..."
	$(PYTHON) utils/delete_pycache.py --yes

test:
	$(PYTHON) -m pytest

test-fast:
	@echo "Running fast test suite (< 5 minutes)..."
	$(PYTHON) -m pytest -c pytest-fast.ini --ignore=tests/comprehensive

test-full:
	@echo "Running full test suite with 100% coverage..."
	$(PYTHON) -m pytest tests/ --ignore=tests/comprehensive \
		--cov=. --cov-report=html --cov-report=xml --cov-report=term-missing \
		--cov-fail-under=100

protocols-check:
	$(PYTHON) scripts/validate_protocols.py

ci-gates:
	$(PYTHON) scripts/ci_gates.py

lint:
	@echo "Running black formatting (skipping files with syntax errors)..."
	@$(PYTHON) -m black . 2>/dev/null || true
	@echo "Running flake8 for syntax errors..."
	@$(PYTHON) -m flake8 . --count --select=E9,F63,F7,F82 --show-source --statistics
	@echo "Running flake8 for style issues..."
	@$(PYTHON) -m flake8 . --count --exit-zero --max-complexity=10 --max-line-length=127 --statistics
	@echo "Running mypy..."
	@$(PYTHON) -m mypy . || true

install: venv
	.venv/bin/pip install .

dev-install: venv
	.venv/bin/pip install -e ".[dev]"

docs:
	@echo "Generating documentation..."
	@echo "Converting Markdown to HTML..."
	@command -v pandoc >/dev/null 2>&1 || { echo "pandoc not installed. Install with: brew install pandoc (macOS) or apt install pandoc (Ubuntu)"; exit 1; }
	@set -e; for source in docs/*.md; do \
		name="$${source##*/}"; title="$${name%.md}"; \
		pandoc "$$source" --standalone -o "$${source%.md}.html" --metadata "title=$$title"; \
	done
	@echo "Documentation generated in docs/ directory"
	@echo "Open HTML files in a web browser to view"
