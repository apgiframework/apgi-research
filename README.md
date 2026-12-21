# APGI Research Platform

[![CI](https://github.com/apgiframework/apgi-research/actions/workflows/ci.yml/badge.svg)](https://github.com/apgiframework/apgi-research/actions/workflows/ci.yml)
[![SSOT 1.2 conformance](https://github.com/apgiframework/apgi-research/actions/workflows/ssot-conformance.yml/badge.svg)](https://github.com/apgiframework/apgi-research/actions/workflows/ssot-conformance.yml)
[![Python](https://img.shields.io/badge/Python-3.10%E2%80%933.13-blue)](pyproject.toml)
[![License](https://img.shields.io/badge/code-MIT-green)](LICENSE)
[![Version](https://img.shields.io/badge/version-1.2.0%20(unreleased)-orange)](CHANGELOG.md)

[Quickstart](#quickstart) · [Status and scope](#status-and-scope) · [Usage guide](docs/APGI-USAGE-GUIDE.md) · [Algorithm](docs/ALGORITHM.md) · [Release status](docs/SSOT-v1.2-IMPLEMENTATION.md) · [APGI family](#how-this-relates-to-the-other-apgi-repositories)

APGI Research is a Python desktop application and research toolkit for the Allostatic Precision-Gated Ignition (APGI) framework. It runs psychological paradigm simulations, exposes APGI dynamics for inspection, and tunes experiment parameters through an autonomous agent that a human researcher supervises. A CustomTkinter dashboard ties together the experiment runners, the optimization agent, hypothesis review, persistent memory, and the security and observability modules.

![APGI Research GUI: experiment list with run, XPR auto-tune and visualise controls, guardrails and hypothesis panels, and live log output](docs/images/gui-auto-improve-experiments.webp)

## What this repository does

- **Simulates 28 psychological paradigms** through 29 experiment runners. Change Blindness has a standard runner and a second runner with full APGI integration.
- **Tunes parameters under human oversight.** The XPR agent proposes a plan, the researcher approves or redirects it, and every accepted change is recorded in Git, checkpoints, and memory.
- **Implements the APGI SSOT 1.2 core kernel** behind the default integration, simulator, and template, with a standalone conformance suite.
- **Ships the APGI protocol specification 1.1.0**, byte-identical to [apgi-framework](https://github.com/apgiframework/apgi-framework) 1.1.0.
- **Provides analysis-side reference code** for the browser battery (`battery/`) and the Layer 1 self-report item bank (`item_bank/`).

Simulated results and internal implementation checks do not establish clinical validity, protocol confirmation, or regulatory certification.

## Status and scope

The application package is **1.2.0 and unreleased**. The bundled protocol export stays at **1.1.0** until its equivalence with SSOT 1.2 is verified.

The SSOT 1.2 core kernel implements:

- centered signed surprise
- independent causal estimators
- exact decay
- hazard sampling
- read-only effective thresholds
- exactly-once event and reset updates

CFG-CORE and CFG-CORE-R have local regression evidence. Historical behaviour remains available only through explicitly named `Legacy*` classes.

Still outstanding before a qualified scientific release:

- upstream registry and reference qualification
- locked OSF Amendment 2 verification
- parameter recovery
- release approval

Local test success does not authorize publication as a qualified scientific release. See [implementation and release status](docs/SSOT-v1.2-IMPLEMENTATION.md) for completed work, remaining gates, and the assessment rubric.

## Quickstart

Requires **Python 3.10–3.13**. Binary dependencies such as `torch` publish wheels only for released Python versions, so a pre-release interpreter (for example 3.15) fails to resolve them. The SSOT conformance workflow runs on Python 3.11 and 3.12.

```bash
python3.13 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
python GUI_auto_improve_experiments.py
```

**macOS with Homebrew.** Install Python and Tk first; `python-tk` provides `tkinter` for the GUI:

```bash
brew install python@3.13 python-tk@3.13
```

Homebrew marks its Python as externally managed (PEP 668), so a bare `pip install` outside a virtual environment is refused. Do not use `--break-system-packages`; use the virtual environment above. If `pip` or `python` prints errors about `__editable__.*.pth` files from other projects, those are stale installs in the system site-packages. The virtual environment avoids them; remove them outside the venv with `pip uninstall apgi apgi-framework`.

**Using uv** instead of pip:

```bash
uv venv
uv pip install -e ".[dev]"
```

### Scientific conformance checks

Run the standalone SSOT checks in a hash-locked environment. They need no display:

```bash
python -m pip install --require-hashes -r requirements-ssot.lock
python scripts/ssot_conformance.py
mkdir -p results
python -m utils.apgi_core_cli --steps 1000 --seed 42 --output results/null.json
```

The CLI (also installed as `apgi-core`) reports its configuration, RNG streams, soft floor, and realized null event rate, and writes a provenance sidecar. `--refractory` enables the declared CFG-CORE-R design. Cost, value, and reset coefficients are explicit unfitted design values, not estimates from data.

## Application workflow

1. Launch `python GUI_auto_improve_experiments.py` from the repository root.
2. Select **RUN** on an experiment card, or **Run All** to execute the discovered runners in sequence. Follow the status labels and the live console; **Stop** cancels running processes.
3. Select **VIZ** after a run to inspect its results and APGI metrics.
4. Select **XPR AUTO** to configure an optimization run and review the proposed plan before execution. Watch confidence, regression, escalation counts, and parameter changes in the sidebar.
5. Create and review hypotheses, save result data, and export a research report from the menus.

> **Before you optimize:** XPR AUTO can change runner files and create Git commits. Start from a clean working tree.

## Desktop application features

### Experiment execution and management

The dashboard discovers `experiments/run_*.py` at startup and can reload the list during a session. Each card shows the experiment name, script path, execution status, and **RUN**, **XPR AUTO**, and **VIZ** controls. Individual runs execute in background subprocesses and stream output to the console; **Run All** queues them in sequence. The default window is 1400×900 pixels with a responsive layout.

The File and Edit menus add an experiment from a template or an existing Python script, open the experiment directory, open a script in an editor, delete an experiment after confirmation, and clear the current session. Templates: **APGI Cognitive**, **Basic Experiment**, **Data Analysis**, and **Model Training**.

### Optimization and human review

XPR AUTO opens a pre-run dialog for maximum iterations, time budget, minimum confidence, and protected-file patterns. Defaults: 3 iterations, 600 seconds, 0.5 minimum confidence, and protection for `prepare_*.py`. A plan-review step lets the researcher approve execution, or change the direction and request a new plan.

The agent runs experiments, compares metrics, proposes parameter changes, and records outcomes. The **XPR Changes** panel lists parameter modifications. The guardrail dashboard shows status, confidence, latest regression, and escalation count, and notifies the researcher when intervention is needed.

XPR constraints accept two rule forms: `protect <file glob>` and `freeze <PARAMETER>`. The agent rejects unsupported free-form rules instead of silently ignoring them. Confirmatory analyses cannot be optimized.

### Hypothesis board

A hypothesis records a title, description, predicted outcome, confidence score, risk level, and success criteria. The sidebar lists active hypotheses; the review dialog approves or rejects them. The approval-board module stores hypotheses and review history for the human control layer.

### Results and visualization

Results parsed from experiment output feed embedded Matplotlib charts and separate visualization windows. Task-specific views sit alongside reusable panels for core dynamics, measurement proxies, neuromodulators, domain metrics, hierarchical processing, state-space trajectories, and the precision–expectation gap. See [visualization helpers](visualization_helpers/README.md) for the plotting API.

Result import loads JSON or CSV and validates provenance when a sidecar is present; legacy files without provenance remain exploratory. Saving writes JSON or CSV. Reports export to Markdown, HTML, or PDF and cover experiment availability, run status, guardrail metrics, and pending hypotheses. The console can be cleared, copied, or saved as a log. The View menu opens, resets, or closes all visualization windows together.

### Monitoring, settings, and support

- The progress dialog shows task progress and completion; the progress module also writes summaries and checkpoints.
- The audit-log viewer searches and refreshes the JSONL audit trail.
- Appearance controls switch themes, show or hide the sidebar, expand the console, adjust zoom, and refresh the interface.
- The dependency panel checks package status and can run a repair.
- Settings restore concurrency, autosave, optimization iterations, debug, and agent controls. Fixed or reserved settings appear disabled.
- Built-in help covers getting started, experiment tutorials, XPR guidance, API documentation, templates, system information, and issue or feedback reports.

Native GUI acceptance and hard-timeout behaviour across platforms still need verification.

## Supported experiments

The dashboard discovers 29 runners for these 28 paradigms. Metric names describe task outcomes; consult each runner for its emitted result schema.

| Category | Experiment | Primary metric |
| -------- | ---------- | -------------- |
| **Decision-making** | Iowa Gambling Task | `net_score` |
| | Go/No-Go | `d_prime` |
| | Stop Signal | `ssrt_ms` |
| | Simon Effect | `simon_effect_ms` |
| **Attention** | Attentional Blink | `blink_magnitude` |
| | Posner Cueing | `cueing_effect_ms` |
| | Visual Search | `conjunction_slope` |
| | Change Blindness (standard and full-APGI runners) | `change_detection_rate` |
| | Inattentional Blindness | `detection_rate` |
| | Navon Task | `global_local_bias` |
| **Memory** | Dual N-Back | `d_prime` |
| | Sternberg Memory | `memory_scan_rate` |
| | Working Memory Span | `span_size` |
| | DRM False Memory | `false_alarm_rate` |
| | Serial Reaction Time | `sequence_learning` |
| | Artificial Grammar Learning | `grammar_accuracy` |
| **Interference** | Stroop Effect | `interference_effect_ms` |
| | Eriksen Flanker | `flanker_effect_ms` |
| | Masking | `backward_masking_effect` |
| **Perception** | Binocular Rivalry | `dominance_duration` |
| | Multisensory Integration | `integration_index` |
| | Time Estimation | `temporal_precision` |
| **Specialized** | Somatic Marker Priming | `priming_effect` |
| | Interoceptive Gating | `gating_ratio` |
| | Metabolic Cost | `metabolic_efficiency` |
| | Virtual Navigation | `navigation_accuracy` |
| | Probabilistic Category Learning | `category_accuracy` |
| | AI Benchmarking | `benchmark_score` |

These are paradigm simulations for autonomous parameter tuning. They are **not** the registered Protocol 0–7 studies, and their "APGI compliance" score is this platform's internal implementation check, not a protocol verdict.

## APGI protocol specification 1.1.0

The protocols in [`protocols/`](protocols/) follow APGI protocol specification 1.1.0, byte-identical to [apgi-framework](https://github.com/apgiframework/apgi-framework) 1.1.0. Validate them with `make protocols-check`; [`protocols/CHANGELOG.md`](protocols/CHANGELOG.md) lists the changes from 1.0.

Under 1.1.0, a failure to confirm a prediction is not falsification: verdicts are `CONFIRMED`, `FALSIFIED`, or `INDETERMINATE`. κ (ATP/bit) is uncalibrated.

`utils/apgi_protocol_spec.py` loads the registered protocols and provides `classify_prediction()` for the three-way verdict. `check_parameter_defaults()` compares the `APGI_System.APGIParameters` defaults with the registered θ₀, γ_sig, and β_SM ranges.

> **Confirmatory fits:** the default somatic gain `beta = 1.5` lies outside the registered β_SM range [0.3, 0.7]. Do not use it for a confirmatory fit.

## Usage

### Command line

Every runner uses the standard CLI wrapper in `apgi_cli.py`. Run them as modules from the repository root:

```bash
python -m experiments.run_iowa_gambling_task --verbose
python -m experiments.run_attentional_blink
python -m experiments.run_stroop_effect --help
```

The standard parser also accepts `--trials`, `--output`, `--operator`, and `--role`. The current runners take trial counts and settings from their own code, so these four flags do not change a run yet.

Autonomous optimization:

```bash
python autonomous_agent.py --experiment masking --iterations 100
python autonomous_agent.py --all-experiments --iterations 50
python autonomous_agent.py --overnight --hours 8
python autonomous_agent.py --auto   # non-interactive defaults, for CI
```

CLI exit codes: `0` success, `77` authorization denied, `78` configuration error, `130` interrupted.

### Python API

#### Agent, memory, and human layer

```python
from autonomous_agent import AutonomousAgent
from human_layer import HumanControlLayer
from memory_store import MemoryStore

agent = AutonomousAgent()
human = HumanControlLayer()
memory = MemoryStore()

human.configure_if_needed()

# Optimization loop with checkpointing
results = agent.optimize_experiment("attentional_blink", iterations=100)

# Single run with parameter modifications, timeout and self-healing retry
result = agent.run_experiment(
    "masking",
    modifications={"BASE_DETECTION_RATE": 0.5},
    timeout_seconds=1800,
    max_retries=1,
)

# Record a successful outcome for later searches
if result.status == "success":
    memory.add_memory_with_embedding(
        experiment_name="masking",
        pattern_type="success_pattern",
        content="Completed masking run with BASE_DETECTION_RATE=0.5",
        context={"primary_metric": str(result.primary_metric)},
    )
```

#### Security, authorization, audit, and configuration

Configuration and authorization live in the `utils` package; import them from there.

```python
from apgi_security_adapters import get_security_factory, SecurityLevel
from apgi_audit import get_audit_sink, AuditEventType
from utils.apgi_authz import get_authz_manager, Role, Permission, AuthorizationContext
from utils.apgi_config import get_config

# Security context
factory = get_security_factory()
context = factory.create_context(
    operator_id="user123",
    security_level=SecurityLevel.STANDARD,
)
secure_popen = factory.get_secure_popen(context)

# Authorization: register_operator returns (identity, secret token)
authz = get_authz_manager()
operator, token = authz.register_operator("john", Role.OPERATOR)
auth_context = AuthorizationContext(
    operator=operator,
    resource_type="experiment",
    resource_id="iowa_gambling",
    action=Permission.RUN_EXPERIMENT,
)
if authz.authorize_action(auth_context):
    print("Permission granted")

# Append-only audit event
audit = get_audit_sink()
audit.record_event(
    event_type=AuditEventType.EXPERIMENT_STARTED,
    operator_id="user123",
    operator_name="Jane Researcher",
    resource_type="experiment",
    resource_id="iowa_gambling",
    action="start",
)

# Typed configuration
config = get_config()
experiment_config = config.get_experiment_config("stroop_effect")
security_config = config.get_security_config()
```

#### Orchestration kernel

```python
from apgi_orchestration_kernel import (
    get_orchestration_kernel,
    ExperimentRunConfig,
    TrialTransformer,
)
from utils.apgi_config import get_config


class MyTrialTransformer(TrialTransformer):
    def transform_trial(self, trial_data):
        return trial_data

    def extract_prediction_error(self, trial_data):
        return trial_data["error"]

    def extract_precision(self, trial_data):
        return trial_data["precision"]


kernel = get_orchestration_kernel()
run_config = ExperimentRunConfig(
    experiment_name="iowa_gambling",
    operator_id="user123",
    operator_name="Jane Researcher",
    apgi_config=get_config().get_experiment_config("iowa_gambling"),
)

run_context = kernel.create_run_context(run_config)
for trial_data in trials:  # your iterable of trial dicts
    kernel.process_trial(run_context, trial_data, MyTrialTransformer())
results = kernel.finalize_run(run_context)
```

The canonical kernel rejects legacy overlays (`enable_hierarchical`, `enable_precision_gap`) with a `ValueError`.

## Configuration

### Environment variables

| Variable | Description | Required | Default |
| -------- | ----------- | -------- | ------- |
| `APGI_AUDIT_KEY` | HMAC signing key for the audit trail | **Yes** | none |
| `APGI_KMS_KEY` | Key for config checksum validation and secret support | **Yes** | none |
| `APGI_CONFIG_SECRET_KEY` | Config validation secret | **Yes** | none |
| `APGI_PSEUDONYM_SALT` | Pseudonymization salt | **Yes** | none |
| `APGI_JWT_SECRET` | Token signing secret; required when `APGI_ENV=production` | Production | ephemeral key |
| `APGI_OPERATOR_TOKEN` | Operator token for authenticated CLI runs | No | none |
| `APGI_OPERATOR_NAME` | Human-readable operator name | No | `cli_user` |
| `APGI_OPERATOR_ROLE` | `admin`, `operator`, `analyst`, `agent`, or `guest`; honoured only in local-trust mode | No | `operator` |
| `APGI_TRUSTED_LOCAL` | Set to `1` to enable local-trust mode outside production | No | unset |
| `APGI_ENV` | Set to `production` to enforce production checks | No | unset |
| `APGI_CONFIG_FILE` | Path to a JSON or YAML config file | No | auto-search |
| `APGI_ENABLE_PROFILING` | Enable the profiling decorators | No | `false` |

Generate local development secrets; never commit them:

```bash
export APGI_AUDIT_KEY="$(openssl rand -hex 32)"
export APGI_KMS_KEY="$(openssl rand -hex 32)"
export APGI_CONFIG_SECRET_KEY="$(openssl rand -hex 32)"
export APGI_PSEUDONYM_SALT="$(openssl rand -hex 16)"
export APGI_JWT_SECRET="$(openssl rand -hex 32)"
```

Without `APGI_JWT_SECRET`, the authorization module signs tokens with an ephemeral key, so every token becomes invalid when the process restarts.

The CLI resolves the operator in this order: a valid `APGI_OPERATOR_TOKEN`; otherwise, with `APGI_TRUSTED_LOCAL=1` outside production, the name and role from the environment; otherwise a least-privilege `guest`. `APGI_OPERATOR_ROLE` alone never grants privileges.

### Config file format

Keys are flat and prefixed by section:

```json
{
  "experiment_iowa_gambling_tau_s": 0.35,
  "experiment_iowa_gambling_beta": 0.5,
  "security_audit_enabled": true,
  "security_authz_enabled": true,
  "metrics_profiling_enabled": false
}
```

The example sets `beta` inside the registered β_SM range [0.3, 0.7]. Without PyYAML installed, YAML config files fall back to JSON or flat `key: value` parsing.

## Repository map

| Path | Contents |
| ---- | -------- |
| `GUI_auto_improve_experiments.py` | CustomTkinter dashboard (`ExperimentRunnerGUI`) |
| `autonomous_agent.py` | `AutonomousAgent`, `ParameterOptimizer`, `GitPerformanceTracker`, async Git operations, checkpoints |
| `xpr_agent_engine.py` | `XPRAgentEngine`, `XPRAgentEngineEnhanced`, multi-provider LLM integration via litellm |
| `human_layer.py`, `hypothesis_approval_board.py` | Human control layer, review decisions, hypothesis board |
| `memory_store.py` | `MemoryStore`: TF-IDF and vector-embedding hybrid search |
| `APGI_System.py` | APGI dynamical system: 51 psychological states, neuromodulators, measurement equations, 5-level hierarchy |
| `apgi_integration.py`, `apgi_orchestration_kernel.py` | Experiment integration and the central trial-processing kernel |
| `apgi_metrics.py` | APGI metrics: ignition probability and dynamics, surprise, metabolic cost |
| `apgi_cli.py`, `apgi_audit.py`, `apgi_security_adapters.py` | CLI wrapper, audit sink, security adapters |
| `experiments/` | 29 `run_*.py` runners, matching `prepare_*.py` files, shared base classes |
| `utils/` | SSOT 1.2 kernel and CLI, config, authorization, consent, compliance, data retention, provenance, protocol spec, timeouts, logging, profiling, errors |
| `protocols/` | APGI protocol specification 1.1.0 and JSON schemas |
| `battery/` | Analysis-side reference code for the browser battery: SDT, meta-d′, staircases, calibration |
| `item_bank/` | Layer 1 self-report item bank: schema, content linter, block-wise renderer, scoring |
| `governance/` | Claim register, task register, parameter provenance, SSOT 1.2 assessment |
| `visualization_helpers/` | Reusable plotting panels |
| `scripts/` | Conformance and maintenance scripts |
| `tests/` | Unit, integration, performance, security, and GUI tests |
| `docs/` | Usage guide, algorithm, playbooks, runbooks, maturity matrix, release records |

## Architecture

The platform layers a human-supervised optimization loop over the APGI simulator.

- **Human control layer.** `HumanControlLayer` runs the configuration and approval workflow, with `TaskPriority` (CRITICAL, HIGH, MEDIUM, LOW) and `ReviewDecision` (APPROVE, MODIFY, REJECT), in interactive, batch, or autonomous mode.
- **Agent harness.** `AutonomousAgent` orchestrates optimization loops; `ParameterOptimizer` applies experiment-specific strategies; `GitPerformanceTracker` and `AsyncGitOperations` commit each step without blocking; checkpoints allow recovery after a crash.
- **Execution engine.** `XPRAgentEngineEnhanced` registers skills and chains them for self-healing (`xpr_job_debug` → `xpr_issue_fix` → `xpr_issue_report`). LLM-generated patches pass syntax validation before use.
- **Memory.** `MemoryStore` keeps patterns, strategies, and failures as `MemoryEntry` records and searches them with TF-IDF plus vector similarity. `update_memory_from_report()` extracts lessons from run reports.
- **Guardrails.** Confidence thresholds, metric-regression detection, and escalation counts stop or flag a run before a change lands.
- **APGI core.** `APGI_System.py` separates precision Π from expected precision Π̂, maps neuromodulators (ACh, NE, DA, 5-HT) to precision parameters, implements measurement equations (HEP, P3b, detection thresholds), and models psychiatric profiles (GAD, MDD, psychosis). `utils/apgi_double_dissociation.py` implements two-stage estimation: Stage 1 anchors Πⁱ_baseline (minimum 3 sessions, ICC ≥ 0.65); Stage 2 fits β.

### Infrastructure modules

- **Configuration** (`utils/apgi_config.py`): Pydantic schemas for experiment, security, and metrics config; singleton `ConfigManager` with `APGI_*` environment loading, JSON/YAML files, LRU caching, and source tracking.
- **Security** (`apgi_security_adapters.py`): `SecurityContext` with `SecurityLevel` PERMISSIVE, STANDARD, or STRICT; deny-by-default subprocess allowlist; explicit serialization controls (JSON, msgpack, protobuf instead of pickle); security telemetry.
- **Authorization** (`utils/apgi_authz.py`): role-based access control with five roles (ADMIN, OPERATOR, ANALYST, AUTONOMOUS_AGENT, GUEST), granular `Permission` values, operator identities, and JWT token pairs. Consent records live in `utils/apgi_consent.py`.
- **Audit** (`apgi_audit.py`): append-only audit sink with HMAC signatures, a tamper-evident hash chain, chain verification, filtering, and JSON export.
- **Data lifecycle** (`utils/apgi_data_retention.py`, `utils/apgi_compliance.py`): retention policies (`PERMANENT`, `GDPR_DEFAULT`, `CCPA_DEFAULT`, `HIPAA_DEFAULT`, `CUSTOM`), erasure and portability exports with verified deletion, and GDPR/CCPA/HIPAA control mapping. These are engineering controls, not a compliance certification.
- **Operations** (`utils/`): cross-platform timeouts (signal- and thread-based, with cooperative cancellation), hot-path profiling decorators gated by `APGI_ENABLE_PROFILING` plus an `@enforce_budget` time limit, structured JSON logging with operator, experiment, and trial context, and an `APGIError` exception taxonomy.

## How this relates to the other APGI repositories

APGI Research is the **application and exploration layer** of the APGI family: it runs paradigm simulations and human-supervised parameter tuning on top of the shared theory, specification, and verification work.

- **[apgi-framework](https://github.com/apgiframework/apgi-framework)**: companion code for the four APGI papers, including figure and simulation scripts (tag `v1.1.0`). This repository ships its protocol specification 1.1.0 byte-for-byte in `protocols/`.
- **[apgi-implementation](https://github.com/apgiframework/apgi-implementation)**: reference implementation of the v1.2 core. Qualifying this repository's SSOT 1.2 kernel against that reference is an open release gate (see [Status and scope](#status-and-scope)).
- **[apgi-validation](https://github.com/apgiframework/apgi-validation)**: application layer for validation against the pre-registration, built around its `apgi_core` package.
- **[apgi-lean](https://github.com/apgiframework/apgi-lean)**: the specification registry, Lean proofs, and verification routines that cross-check the implementations.
- **apgi-research** (this repository): desktop platform, 29 paradigm runners, XPR optimization agent, and analysis-side code for the browser battery and item bank. The browser tasks themselves live at [apgiframework.com](https://apgiframework.com).

The simulations here produce exploratory evidence only. Confirmatory claims about APGI belong to the registered protocols and to the verified implementations above.

## Development

### Testing

```bash
pytest                                  # full suite
make test-fast                          # fast suite, under 5 minutes
pytest --cov=. --cov-report=html        # coverage report in htmlcov/
```

Component and category suites:

```bash
pytest tests/test_autonomous_agent.py tests/test_xpr_agent_engine_comprehensive.py
pytest tests/test_human_layer.py tests/test_memory_store.py tests/test_rl_loop.py
pytest tests/test_integration_experiments.py
pytest tests/test_performance_stress.py
pytest tests/test_security.py
pytest tests/test_gui_playwright.py
```

The suite covers core components, the reinforcement-learning loop, skill chaining and self-healing, review workflow, semantic memory search, timeouts and async operations, input validation and sandboxed execution, and Playwright-driven GUI automation. See [TEST-COVERAGE.md](TEST-COVERAGE.md) and [docs/TESTING.md](docs/TESTING.md).

### Code quality

```bash
ruff check .
black .
mypy autonomous_agent.py
make lint            # black plus flake8 syntax and style passes
make protocols-check # validate protocols/ against specification 1.1.0
```

## Troubleshooting

- **Import errors.** Run commands from the repository root so `utils`, `experiments`, and the root modules resolve. Clear stale bytecode with `python -B -m pytest`.
- **Git errors during optimization.** The agent needs a Git repository with a clean working tree and write access to `.git`.
- **GUI does not start.** Check that `tkinter` imports (`python -c "import tkinter"`), that CustomTkinter is installed, and that a display server is available. On macOS, install `python-tk` for your Python version.
- **Slow runs.** Monitor memory with `htop`; check GPU availability with `nvidia-smi`.
- **Verbose output.** Pass `--verbose` to a runner, or enable debug in the GUI Settings dialog.

## Validation and limitations

- All 29 experiments are simulations. They do not reproduce, replace, or confirm the registered Protocol 0–7 studies.
- The "APGI compliance" score is an internal implementation check, not a scientific verdict.
- Cost, value, and reset coefficients are unfitted design values.
- The default somatic gain (`beta = 1.5`) is outside the registered range and is unsuitable for confirmatory fits.
- Native GUI acceptance and cross-platform hard-timeout behaviour are unverified.
- Security and data-lifecycle modules implement controls; they do not certify GDPR, CCPA, or HIPAA compliance.

## Contributing

1. Fork the repository and create a feature branch.
2. Add tests for new behaviour.
3. Run the test suite, `ruff`, `black`, and `mypy` before opening a pull request.
4. Describe scientific changes against the SSOT and protocol documents they touch.

Code standards: PEP 8, type hints and docstrings on public APIs, and a security review for every change.

## Citation

Version 1.2.0 is an unreleased local implementation with no release DOI. Cite the exact commit you used; [CITATION.cff](CITATION.cff) holds the machine-readable metadata.

```bibtex
@software{pesochin_apgi_research_2026,
  title   = {APGI Research: Allostatic Precision-Gated Ignition --- Autonomous Research Platform},
  author  = {Pesochin, Dimitry},
  year    = {2026},
  version = {1.2.0},
  note    = {Unreleased implementation; cite the exact commit},
  url     = {https://github.com/apgiframework/apgi-research}
}
```

The archived 1.1.0 release is [doi:10.5281/zenodo.21632264](https://doi.org/10.5281/zenodo.21632264); its metadata is preserved in [`docs/releases/CITATION-1.1.0.cff`](docs/releases/CITATION-1.1.0.cff).

## License

Code is released under the [MIT License](LICENSE).
