# APGI Research Platform

APGI Research is the application and exploration layer of the [APGI family](#how-this-relates-to-the-other-apgi-repositories), built on the shared theory, specification and verification work. It is a Python desktop application and toolkit for running psychological paradigm simulations, inspecting APGI dynamics, and tuning experiment parameters under human supervision. It combines an experiment dashboard, an autonomous optimization agent, hypothesis review, persistent memory, and security and observability modules.

The repository contains 29 experiment runners covering 28 paradigms, including a second Change Blindness implementation with full APGI integration. Internal implementation checks and simulated results do not establish clinical validity or regulatory certification.

[![CI](https://github.com/apgiframework/apgi-research/actions/workflows/ci.yml/badge.svg)](https://github.com/apgiframework/apgi-research/actions/workflows/ci.yml)
[![SSOT 1.2 conformance](https://github.com/apgiframework/apgi-research/actions/workflows/ssot-conformance.yml/badge.svg)](https://github.com/apgiframework/apgi-research/actions/workflows/ssot-conformance.yml)
[![Python](https://img.shields.io/badge/Python-3.10%E2%80%933.13-blue)](pyproject.toml)
[![License](https://img.shields.io/badge/code-MIT-green)](LICENSE)
[![Version](https://img.shields.io/badge/version-1.2.0-orange)](CHANGELOG.md)

[Install](#install) · [Usage guide](docs/APGI-USAGE-GUIDE.md) · [Algorithm](docs/ALGORITHM.md) · [Release status](docs/SSOT-v1.2-IMPLEMENTATION.md) · [APGI family](#how-this-relates-to-the-other-apgi-repositories)

## How this relates to the other APGI repositories

- **[apgi-framework](https://github.com/apgiframework/apgi-framework):** the companion code for the four APGI papers, including their figure and simulation scripts.
- **[apgi-implementation](https://github.com/apgiframework/apgi-implementation):** the reference implementation of the APGI v1.2 core, with the computation engine and the identifiability and recovery gates.
- **[apgi-lean](https://github.com/apgiframework/apgi-lean):** the registry, the Lean proofs and the verification routines.
- **[apgi-validation](https://github.com/apgiframework/apgi-validation):** the application layer: the registered protocol bundle, the validation and falsification protocols and the K-gate pipeline.
- **[apgi-api](https://github.com/apgiframework/apgi-api):** the hosted REST API at `api.apgiframework.com` for the research pilot: consent, battery ingestion, scoring and norms.
- **[apgi-system](https://github.com/apgiframework/apgi-system):** the testing, simulation and analysis platform, with a desktop GUI, a REST API server and a Python API.
- **[apgi-hardware](https://github.com/apgiframework/apgi-hardware):** the v1.2 core on an Arduino UNO Q, with hardware-in-the-loop apps and a verification bench.
- **[APGI-Appendix](https://github.com/apgiframework/APGI-Appendix):** an iOS and macOS reference and learning app with a glossary, a bibliography and an illustrative simulator.
- **[APGI-Explorer](https://github.com/apgiframework/APGI-Explorer):** an iOS and macOS self-report questionnaire app.
- **apgi-research (this repository):** the desktop platform for paradigm simulations and human-supervised parameter tuning.

![APGI Research GUI: experiment list with run, XPR auto-tune and visualize controls, guardrails and hypothesis panels, and live log output](docs/images/gui-auto-improve-experiments.webp)

## Requirements

- Python 3.10–3.13
- See `pyproject.toml` for runtime dependencies and the `dev` extra for development dependencies

Further documentation:

- [`docs/APGI-USAGE-GUIDE.md`](docs/APGI-USAGE-GUIDE.md) - Complete usage guide
- [`docs/ALGORITHM.md`](docs/ALGORITHM.md) - Algorithm documentation
- [`docs/APGI-COMPLIANCE.md`](docs/APGI-COMPLIANCE.md) - Compliance framework
- [`docs/QUICK-START.md`](docs/QUICK-START.md) - Quick start guide

## Install

Requires Python 3.10–3.13. On macOS with Homebrew, first run `brew install python@3.13 python-tk@3.13` (`python-tk` provides `tkinter` for the GUI).

```bash
python3.13 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
python GUI_auto_improve_experiments.py
```

See [Installation](#installation) for notes on Homebrew's externally managed Python and on stale editable installs.

## Quick Start

```bash
# Install dependencies (inside a virtual environment, see Install above)
pip install -e ".[dev]"

# Set required environment variables
export APGI_AUDIT_KEY="$(openssl rand -hex 32)"
export APGI_KMS_KEY="$(openssl rand -hex 32)"
export APGI_CONFIG_SECRET_KEY="$(openssl rand -hex 32)"
export APGI_PSEUDONYM_SALT="$(openssl rand -hex 16)"
export APGI_JWT_SECRET="$(openssl rand -hex 32)"

# Run experiments
python GUI_auto_improve_experiments.py

# Or use the CLI
python -m experiments.run_stroop_effect --help
```

## Application workflow

1. Launch `python GUI_auto_improve_experiments.py` from the repository root.
2. Select **RUN** on an experiment card, or **Run All** to execute the discovered runners sequentially. Follow status labels and the live console; use **Stop** to cancel running processes.
3. Select **VIZ** after a run to inspect its results and APGI metrics.
4. Select **XPR AUTO** to configure an optimization run and review the proposed plan before execution. Monitor confidence, regression, escalation counts, and parameter changes in the sidebar.
5. Create and review hypotheses, save result data, and export a research report from the menus.

## Desktop application features

### Experiment execution and management

The dashboard discovers `experiments/run_*.py` files at startup and can reload the list during a session. Each card shows the experiment name, script path, execution status, and RUN, XPR AUTO, and VIZ controls. Individual runs execute in background subprocesses and stream output to the console. **Run All** queues experiments sequentially.

The File and Edit menus support adding an experiment from a template or an existing Python script, opening the experiment directory, opening a script in an editor, deleting an experiment with confirmation, and clearing the current session. Available templates are **APGI Cognitive**, **Basic Experiment**, **Data Analysis**, and **Model Training**.

### Optimization and human review

XPR AUTO opens a pre-run configuration dialog for maximum iterations, time budget, minimum confidence, and protected-file patterns. Defaults are 3 iterations, 600 seconds, 0.5 minimum confidence, and `prepare_*.py` protection. A plan review step lets the researcher approve execution or modify the direction and request a new plan.

The agent runs experiments, compares metrics, proposes parameter changes, and records outcomes through Git, checkpoints, and memory. The XPR Changes panel displays parameter modifications. The guardrail dashboard displays status, confidence, latest regression, and escalation count, with notifications when intervention is needed. Optimization can change runner files and create Git history; use a clean working tree before starting.

### Hypothesis board

Create a hypothesis with a title, description, predicted outcome, confidence score, risk level, and success criteria. The sidebar lists active hypotheses, while the review dialog provides approval and rejection controls. The underlying approval-board module stores hypotheses and review information for use by the human control layer.

### Results and visualization

Results parsed from experiment output feed embedded Matplotlib charts and separate visualization windows. Task-specific views are supplemented by reusable panels for core dynamics, measurement proxies, neuromodulators, domain metrics, hierarchical processing, state-space trajectories, and the precision–expectation gap. See [visualization helpers](visualization_helpers/README.md) for the plotting API.

Save current results as JSON and export a research report containing experiment availability, run status, guardrail metrics, and pending hypotheses. The console can be cleared, copied to the clipboard, or saved as a log. Visualization windows can be opened together, reset, or closed from the View menu.

### Monitoring, appearance, and support

- View task progress and completion status in the progress dialog; the progress module also supports summaries and checkpoint persistence.
- Search and refresh the JSONL audit trail in the audit-log viewer.
- Switch appearance modes, show or hide the sidebar, expand the console, adjust zoom, and refresh the interface.
- Check dependency status and invoke dependency repair from the application.
- Open built-in getting-started instructions, experiment tutorials, XPR guidance, API documentation, templates, system information, and issue/feedback dialogs.

### Current interface scope

Result import loads JSON/CSV and validates provenance when a sidecar is present. Saving writes the selected JSON/CSV format; reports support Markdown, HTML, and PDF. Legacy files without provenance remain exploratory.

Settings restore the supported concurrency, autosave, optimization-iteration, debug, and agent controls; fixed or reserved settings appear disabled. XPR constraints use `protect <file glob>` and `freeze <PARAMETER>` rules, and the agent rejects unsupported free-form rules instead of silently ignoring them. Confirmatory analyses cannot be optimized.

Native GUI acceptance and hard-timeout behavior across platforms still need verification; the scientific conformance suite runs without a display.

## APGI Protocol Specification

The experimental protocols in [`protocols/`](protocols/) follow APGI protocol specification 1.1.0, byte-identical to [apgi-framework](https://github.com/apgiframework/apgi-framework) 1.1.0. Validate them with `make protocols-check`; see [`protocols/CHANGELOG.md`](protocols/CHANGELOG.md) for what changed from 1.0. Under 1.1.0 a failure to confirm a prediction is not falsification (verdicts are CONFIRMED, FALSIFIED or INDETERMINATE), and κ (ATP/bit) is uncalibrated.

`utils/apgi_protocol_spec.py` loads the registered protocols and provides `classify_prediction()` for the three-way verdict. `check_parameter_defaults()` compares the `APGI_System.APGIParameters` defaults with the registered θ₀, γ_sig and β_SM ranges. The default somatic gain `beta = 1.5` lies outside the registered β_SM range [0.3, 0.7], so it must not be used for a confirmatory fit.

The 29 experiments below are paradigm simulations for autonomous parameter tuning. They are not the registered Protocol 0–7 studies, and their "APGI compliance" score is this platform's internal implementation check, not a protocol verdict.

## Supported Experiments

The dashboard discovers 29 runners for the following 28 paradigms. Change Blindness has both standard and full-APGI runners. Metric names below describe task outcomes; consult each runner for its emitted result schema.

| Category | Experiment | Primary Metric |
| -------- | ---------- | -------------- |
| **Decision-Making** | Iowa Gambling Task | `net_score` |
| | Go/No-Go | `d_prime` |
| | Stop Signal | `ssrt_ms` |
| | Simon Effect | `simon_effect_ms` |
| **Attention** | Attentional Blink | `blink_magnitude` |
| | Posner Cueing | `cueing_effect_ms` |
| | Visual Search | `conjunction_slope` |
| | Change Blindness | `change_detection_rate` |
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

## Usage

### Environment Setup

```bash
# Required secrets (generate fresh values; never commit them)
export APGI_AUDIT_KEY="$(openssl rand -hex 32)"
export APGI_KMS_KEY="$(openssl rand -hex 32)"
export APGI_CONFIG_SECRET_KEY="$(openssl rand -hex 32)"
export APGI_PSEUDONYM_SALT="$(openssl rand -hex 16)"
export APGI_JWT_SECRET="$(openssl rand -hex 32)"

# Operator identity (role is honored only in local-trust mode)
export APGI_OPERATOR_NAME="Researcher Name"
export APGI_OPERATOR_ROLE="operator"   # admin, operator, analyst, agent, guest
export APGI_TRUSTED_LOCAL=1

# Optional settings
export APGI_ENABLE_PROFILING=false
export APGI_CONFIG_FILE="config/apgi.json"
```

The CLI resolves the operator in this order: a valid `APGI_OPERATOR_TOKEN`; otherwise, with `APGI_TRUSTED_LOCAL=1` outside production, the name and role from the environment; otherwise a least-privilege `guest`. `APGI_OPERATOR_ROLE` alone never grants privileges.

### GUI Interface

```bash
# Launch the graphical interface
python GUI_auto_improve_experiments.py
```

The GUI starts directly; configure it through its menus. It provides:

- Real-time experiment execution with a CustomTkinter interface
- Guardrail dashboard with live metrics (confidence, regression, escalation count)
- Hypothesis approval board integration
- Individual background runs and a sequential Run All queue
- Results visualization with embedded Matplotlib
- 1400×900 pixel default window, responsive layout

### Command Line Interface

#### Standard CLI Entry Point (Recommended)

```bash
# Run an experiment with the standardized CLI
python -m experiments.run_iowa_gambling_task --verbose
python -m experiments.run_stroop_effect --help

# Run autonomous optimization
python autonomous_agent.py --experiment masking --iterations 100
python autonomous_agent.py --all-experiments --iterations 50
python autonomous_agent.py --overnight --hours 8
python autonomous_agent.py --auto   # non-interactive defaults for CI
```

Every runner uses the standard parser, which also accepts `--trials`, `--output`, `--operator` and `--role`. The current runners take trial counts and settings from their own code, so these four flags do not change a run yet.

#### Legacy Entry Points

```bash
# Direct experiment execution (for backward compatibility)
python -m experiments.run_attentional_blink
python -m experiments.run_visual_search
python -m experiments.run_change_blindness

# Data preparation
python prepare.py

# Training script
python train.py
```

### API Integration

#### Core Components

```python
from autonomous_agent import AutonomousAgent
from human_layer import HumanControlLayer
from memory_store import MemoryStore
from xpr_agent_engine import XPRAgentEngineEnhanced

# Initialize components
agent = AutonomousAgent()
human = HumanControlLayer()
memory = MemoryStore()
engine = XPRAgentEngineEnhanced()

# Configure human interaction layer
human.configure_if_needed()

# Run optimization with human oversight
results = agent.optimize_experiment("attentional_blink", iterations=100)

# Run single experiment with modifications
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

#### Security & Authorization

Configuration and authorization live in the `utils` package.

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

# Audit logging
audit = get_audit_sink()
audit.record_event(
    event_type=AuditEventType.EXPERIMENT_STARTED,
    operator_id="user123",
    operator_name="John Doe",
    resource_type="experiment",
    resource_id="iowa_gambling",
    action="start",
)

# Configuration
config = get_config()
experiment_config = config.get_experiment_config("stroop_effect")
security_config = config.get_security_config()
```

#### Orchestration Kernel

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

# Run experiment through kernel
kernel = get_orchestration_kernel()
config = get_config()
apgi_config = config.get_experiment_config("iowa_gambling")

run_config = ExperimentRunConfig(
    experiment_name="iowa_gambling",
    operator_id="user123",
    operator_name="John Doe",
    apgi_config=apgi_config,
)

run_context = kernel.create_run_context(run_config)
for trial_data in trials:  # your iterable of trial dicts
    metrics = kernel.process_trial(run_context, trial_data, MyTrialTransformer())
results = kernel.finalize_run(run_context)
```

## Additional research tools

| Tool | Existing functionality |
| ---- | ---------------------- |
| `progress_tracking.py` | Task states, elapsed time, progress summaries, JSON export, checkpoint save/load, and restoration of task state. |
| `validation.py` and `utils/apgi_validation.py` | Experiment, modification, import and subprocess validation; see the protocol section for registered-study checks. |
| `analyze_experiments.py` | Analysis and report generation from a bundled results dictionary; this is a snapshot analysis, not an automatic reader of the latest GUI session. |
| `battery/` | Analysis-side reference code for the browser battery (SDT, meta-d′, staircases, calibration, timing). The browser tasks live at [apgiframework.com](https://apgiframework.com). |
| `item_bank/` | Layer 1 self-report item bank: schema, content linter, block-wise renderer, and subscale scoring. |
| `governance/` | Claim register, task register, parameter provenance, and the SSOT 1.2 assessment. |
| `prepare.py` | Download training-data shards and train a BPE tokenizer. Use `python prepare.py --num-shards 8` for a smaller preparation run. |
| `paper-miner.py` | Standalone literature-search GUI for PubMed, arXiv, bioRxiv, and OpenAlex; method/entity/effect-size extraction, editable search configuration, and CSV/JSON export. Requires the additional `arxiv` and `biopython` packages and a configured contact email for PubMed. Launch with `python paper-miner.py`. |

For full workflows, see the [usage guide](docs/APGI-USAGE-GUIDE.md), [algorithm description](docs/ALGORITHM.md), [operational playbooks](docs/Operational-Playbooks.md), and [maturity matrix](docs/Maturity-Matrix.md).

## System Configuration

### Installation

1. **Core Requirements** (Python 3.10–3.13)

   ```bash
   # Using pip (always inside a virtual environment, see below)
   pip install -e ".[dev]"

   # Or using uv
   uv venv
   uv pip install -e ".[dev]"
   ```

   **macOS / Homebrew Python.** Homebrew marks its Python as externally managed (PEP 668), so a bare `pip install` is refused. Do not use `--break-system-packages`; create a virtual environment instead:

   ```bash
   brew install python@3.13 python-tk@3.13   # python-tk provides tkinter for the GUI
   python3.13 -m venv .venv
   source .venv/bin/activate
   pip install -e ".[dev]"
   ```

   Use Python 3.10–3.13: `torch` and other binary dependencies usually publish wheels only for released Python versions, so a pre-release interpreter (for example 3.15) will fail to resolve them. If `pip` or `python` prints errors about `__editable__.*.pth` files from other projects, those are stale installs in the system site-packages; the virtual environment above avoids them (remove them with `pip uninstall apgi apgi-framework` outside the venv).

2. **Development Dependencies**

   The `dev` extra installs pytest, coverage, ruff, black, mypy and the other test tools. Runtime dependencies are listed in `pyproject.toml` and `requirements.txt`.

### Environment Variables

| Variable | Description | Required | Default |
| -------- | ----------- | -------- | ------- |
| `APGI_AUDIT_KEY` | HMAC signing key for audit trail | **Yes** | none |
| `APGI_KMS_KEY` | KMS key for config checksum validation | **Yes** | none |
| `APGI_CONFIG_SECRET_KEY` | Config validation secret | **Yes** | none |
| `APGI_PSEUDONYM_SALT` | Pseudonymization salt | **Yes** | none |
| `APGI_JWT_SECRET` | Token signing secret; required when `APGI_ENV=production` | Production | ephemeral key |
| `APGI_OPERATOR_TOKEN` | Operator token for authenticated CLI runs | No | none |
| `APGI_OPERATOR_NAME` | Human-readable operator name | No | "cli_user" |
| `APGI_OPERATOR_ROLE` | Role (admin, operator, analyst, agent, guest); honored only in local-trust mode | No | "operator" |
| `APGI_TRUSTED_LOCAL` | Set to `1` to enable local-trust mode outside production | No | unset |
| `APGI_ENV` | Set to `production` to enforce production checks | No | unset |
| `APGI_CONFIG_FILE` | Path to config file | No | auto-search |
| `APGI_ENABLE_PROFILING` | Enable the profiling decorators | No | false |

Without `APGI_JWT_SECRET`, the authorization module signs tokens with an ephemeral key, so every token becomes invalid when the process restarts.

### Config File Format

```json
{
  "experiment_iowa_gambling_tau_s": 0.35,
  "experiment_iowa_gambling_beta": 0.5,
  "security_audit_enabled": true,
  "security_authz_enabled": true,
  "metrics_profiling_enabled": false
}
```

The example keeps `beta` inside the registered β_SM range [0.3, 0.7].

### Performance Tuning

- **GPU Acceleration**: `train.py` selects CUDA, Apple MPS, or CPU automatically
- **Memory Optimization**: Ring-buffered deques for bounded history
- **Concurrent Runs**: Individual GUI runs execute in parallel up to the Settings limit (default 3); Run All stays sequential
- **Timeout Management**: Cross-platform configurable timeouts
- **Caching**: LRU cache for config access

## System Components and Infrastructure Modules

The APGI Research Application implements an autonomous, human-supervised learning loop across several integrated layers.

### Core System Components

#### 1. Human Control Layer (`human_layer.py`)

- `HumanControlLayer` - Interactive configuration and approval workflow
- Task prioritization with `TaskPriority` enum (CRITICAL, HIGH, MEDIUM, LOW)
- Review and decision system with `ReviewDecision` enum (APPROVE, MODIFY, REJECT)
- Three interaction modes: interactive, batch, autonomous
- Integration with `hypothesis_approval_board.py` for hypothesis management

#### 2. Agent Harness (`autonomous_agent.py`)

- `AutonomousAgent` - Main controller orchestrating optimization loops
- `GitPerformanceTracker` - Version-control-based performance tracking
- `ParameterOptimizer` - Parameter modification with experiment-specific strategies
- `AsyncGitOperations` - Non-blocking Git commits for continuous optimization
- Checkpoint system for crash recovery

#### 3. Agent Execution Engine (`xpr_agent_engine.py`)

- `XPRAgentEngine` - Core engine with skill registration and execution
- `XPRAgentEngineEnhanced` - Advanced engine with LLM integration via litellm
- `LLMIntegration` - Multi-provider LLM support (OpenAI, Anthropic, local models)
- Self-healing skill chain: `xpr_job_debug` → `xpr_issue_fix` → `xpr_issue_report`
- LLM-generated code patches with syntax validation

#### 4. Memory System (`memory_store.py`)

- `MemoryStore` - Indexed knowledge base with TF-IDF semantic search
- `MemoryEntry` - Structured storage for patterns, strategies, and failures
- `VectorEmbedding` - Vector embeddings for semantic similarity, using sentence-transformers when installed
- Hybrid search combining TF-IDF and vector similarity
- `update_memory_from_report()` - Automatic extraction of lessons learned

#### 5. Experiment GUI (`GUI_auto_improve_experiments.py`)

- `ExperimentRunnerGUI` - CustomTkinter interface
- Real-time experiment execution and visualization
- Hypothesis approval board integration
- Results visualization with Matplotlib
- Guardrail dashboard with live metrics
- 1400×900 pixel default window, responsive layout

#### 6. APGI Core (`APGI_System.py`)

- Complete dynamical system implementation
- 51 psychological states with Π vs Π̂ distinction
- Neuromodulator mapping (ACh, NE, DA, 5-HT)
- Measurement equations (HEP, P3b, detection thresholds)
- Hierarchical 5-level processing
- Psychiatric profile modeling (GAD, MDD, psychosis)

### Production Infrastructure Modules

#### 7. Config Management (`utils/apgi_config.py`)

- `APGIExperimentConfigSchema` - Pydantic schema for experiment config
- `APGISecurityConfigSchema` - Security configuration validation
- `APGIMetricsConfigSchema` - Metrics and monitoring config
- `ConfigManager` - Singleton configuration manager with:
  - Environment variable loading (`APGI_*` prefix)
  - JSON/YAML config file support, with a JSON or flat `key: value` fallback when PyYAML is absent
  - LRU caching for performance
  - Source tracking for debugging

#### 8. CLI Framework (`apgi_cli.py`)

- Standardized CLI entry point with `cli_entrypoint()`
- `@require_auth` decorator for authorization enforcement
- `create_standard_parser()` for consistent argument handling
- Exit codes: 0 (success), 77 (auth denied), 78 (config error), 130 (interrupted)
- Legacy compatibility via `standardized_main()`

#### 9. Security Adapters (`apgi_security_adapters.py`)

- `SecurityContext` - Per-context security configuration
- `SecurityLevel` enum: PERMISSIVE (log only), STANDARD (enforce with audit), STRICT (enforce with denial)
- Deny-by-default subprocess allowlist
- Explicit serialization controls (JSON, msgpack, protobuf in place of pickle)
- Security metrics and telemetry
- KMS-backed secret support

#### 10. Orchestration Kernel (`apgi_orchestration_kernel.py`)

- `APGIOrchestrationKernel` - Central runner framework
- `TrialTransformer` - Abstract base for experiment-specific transformations
- `ExperimentRunConfig` - Typed configuration for runs
- `TrialMetrics` - Standardized metrics across all experiments
- Unified trial processing pipeline; legacy overlays are rejected

#### 11. Authorization (`utils/apgi_authz.py`)

- Role-based access control (RBAC)
- `Role` enum: ADMIN, OPERATOR, ANALYST, AUTONOMOUS_AGENT, GUEST
- `Permission` enum for granular access control
- `AuthorizationContext` for permission checks
- `OperatorIdentity` for user tracking, with JWT access and refresh tokens
- Consent records in `utils/apgi_consent.py`

#### 12. Audit System (`apgi_audit.py`)

- `ImmutableAuditSink` - Append-only audit logging with HMAC signatures
- `AuditEventType` enum covering system events
- Tamper-evident hash chain with `verify_integrity()`
- Export to JSON for compliance reviews with `export_audit_trail()`
- Event filtering and querying with `get_events()`

#### 13. Data Retention (`utils/apgi_data_retention.py`)

- `RetentionJobScheduler` - Automated data lifecycle management
- `RetentionPolicy` enum: PERMANENT, GDPR_DEFAULT, CCPA_DEFAULT, HIPAA_DEFAULT, CUSTOM
- Deletion requests (right to erasure) and per-subject data export (data portability)
- `DeletionExecutor` - Real deletion of experiment and config data, including KMS key destruction
- Zero-residual deletion verification with an audit trail

#### 14. Timeout Abstraction (`utils/apgi_timeout_abstraction.py`)

- Cross-platform timeout management (Windows, macOS, Linux)
- `TimeoutManager` with a `timeout()` context manager, plus the `with_timeout()` helper
- `CancellationToken` and `CancellableOperation` for cooperative cancellation
- `SignalBasedTimeout` for Unix signal-based timeouts
- `ThreadBasedTimeout` for cross-platform thread-based timeouts

#### 15. Profiling (`utils/apgi_profiler.py`)

- `@profile_hot_path`, `@profile_hot_path_line`, and `@profile_hot_path_combined` decorators
- Function-level and line-level profiling, active only when `APGI_ENABLE_PROFILING` is set
- `@enforce_budget(max_time_ms)` raises `PerformanceBudgetExceeded` when a call overruns its time budget

#### 16. Error Handling (`utils/apgi_errors.py`)

- Error taxonomy rooted in `APGIError`
- `APGIConfigurationError` - Configuration failures
- `APGIRuntimeError` - Runtime failures
- `APGIDataValidationError` - Data and parameter validation failures
- `APGIIntegrationError` - Integration failures
- `APGITimeoutError` - Timeout violations

#### 17. Structured Logging (`utils/apgi_logging.py`)

- `APGIContextLogger` - Contextual logging with correlation and trial IDs
- `JSONFormatter` - JSON log output
- `get_logger()` - Shared logger factory
- Log levels: DEBUG, INFO, WARNING, ERROR, CRITICAL
- Integration with the audit sink

#### 18. Metrics (`apgi_metrics.py`)

- `EnhancedAPGIMetrics` - APGI metrics calculation
- `IgnitionMetrics` - Ignition probability and dynamics
- `SurpriseMetrics` - Information-theoretic and Bayesian surprise
- `MetabolicMetrics` - Metabolic cost analysis
- `APGIMetricsSummary` - Combined summary, with historical behavior in `LegacyEnhancedAPGIMetrics`

#### 19. Integration (`apgi_integration.py`)

- `APGIIntegration` - Main integration class for experiments, backed by the SSOT 1.2 kernel
- `APGIParameters` - Parameter validation and storage
- `NeuromodulatorSystem` - Neuromodulator mappings to precision parameters
- `get_apgi_config_for_experiment()` - Per-experiment parameter defaults
- Historical behavior only through `Legacy*` classes; `HierarchicalProcessor` and `PrecisionExpectationState` live in `experiments/ultimate_apgi_template.py`

#### 20. Validation (`utils/apgi_validation.py`)

- `ModificationValidator` - Validation of agent-proposed file modifications
- `ImportValidator` and `SubprocessValidator` - Import and command safety checks
- `RollbackManager` with the `validated_modifications()` and `git_operation_guard()` context managers
- `PerformanceMonitor` and `ExperimentProgressTracker` for run monitoring

#### 21. Double Dissociation (`utils/apgi_double_dissociation.py`)

- `DoubleDissociationProtocol` - Two-stage estimation protocol
- Stage 1: Anchor Πⁱ_baseline (minimum 3 sessions, ICC ≥ 0.65)
- Stage 2: Fit β parameter
- Physiological anchoring with EEG alpha/gamma power
- Stability fallback to composite Π_eff

#### 22. Compliance (`utils/apgi_compliance.py`)

- `ComplianceManager` - Central compliance checking
- GDPR, CCPA, HIPAA control mapping
- `DataClassification` enum (PUBLIC, INTERNAL, CONFIDENTIAL, RESTRICTED)
- `pseudonymize_participant()` with `APGI_PSEUDONYM_SALT`
- Policy enforcement validation and compliance reporting

### Key Features

- **Human-in-the-Loop Control**: Interactive approval workflow with APPROVE/MODIFY/REJECT decisions
- **Self-Healing Experiments**: Automatic error detection, debugging, and retry with skill chaining
- **Skill Chaining System**: Modular agent skills (debug → fix → report) for autonomous recovery
- **Cognitive Memory**: TF-IDF and vector embeddings for pattern recognition across iterations
- **Continuous Autonomous Optimization**: Parameter optimization with async Git operations and overnight runs
- **Comprehensive Guardrails**: Confidence thresholds, metric regression detection, safety violations
- **Git-Based Learning**: Version control tracking with automatic rollback on failures
- **Multi-Experiment Support**: 29 dynamically discovered runners covering 28 psychological paradigms
- **LLM Integration**: Multi-provider support (OpenAI, Anthropic, local) via litellm
- **Real-Time Monitoring**: GUI with live experiment execution and embedded Matplotlib visualization
- **Crash Recovery**: Checkpoint system for resuming after interruptions

### Security & Compliance Features

- **Deny-by-Default Security**: Subprocess allowlist and serialization controls
- **Role-Based Access Control**: 5 roles (ADMIN, OPERATOR, ANALYST, AUTONOMOUS_AGENT, GUEST)
- **Immutable Audit Logging**: HMAC-signed audit trail with hash-chain verification
- **GDPR/CCPA/HIPAA Controls**: Data retention, right to erasure, and data portability. These are engineering controls, not a compliance certification.
- **Cross-Platform Timeouts**: Windows, macOS, Linux timeout abstraction
- **Structured Logging**: JSON logging with correlation and trial context
- **Security Metrics**: Security telemetry and deny metrics

## Development

### Testing

The test suite covers experiment runners, agent behavior, infrastructure, and GUI helpers:

```bash
# Run all tests
pytest

# Run the fast suite (under 5 minutes)
make test-fast

# Run with coverage
pytest --cov=. --cov-report=html

# Run specific component tests
pytest tests/test_autonomous_agent.py
pytest tests/test_xpr_agent_engine_comprehensive.py
pytest tests/test_human_layer.py
pytest tests/test_memory_store.py
pytest tests/test_rl_loop.py

# Run integration tests
pytest tests/test_integration_experiments.py

# Run performance and stress tests
pytest tests/test_performance_stress.py

# Run security tests
pytest tests/test_security.py

# GUI tests with Playwright
pytest tests/test_gui_playwright.py
```

### Test Coverage Areas

- **Unit Tests**: Core components (autonomous_agent, xpr_agent_engine, human_layer, memory_store)
- **Integration Tests**: Full RL loop, experiment execution, end-to-end workflows
- **XPR Engine Tests**: Skill chaining, LLM integration, self-healing mechanisms
- **Human Layer Tests**: Review workflow, approval decisions, configuration
- **Memory Tests**: Semantic search, vector embeddings, pattern extraction
- **Performance Tests**: Stress testing, timeout handling, async operations
- **Security Tests**: Input validation, module loading, sandboxed execution
- **GUI Tests**: Playwright-based UI automation and visualization

See [docs/TESTING.md](docs/TESTING.md) for details.

### Code Quality

```bash
# Linting
ruff check .
make lint            # black plus flake8 syntax and style passes

# Formatting
black .

# Type checking
mypy autonomous_agent.py

# Protocol specification
make protocols-check
```

## Troubleshooting

1. **Module Import Errors**
   - Run commands from the repository root so `utils`, `experiments`, and the root modules resolve
   - Clear Python cache: `python -B -m pytest`
   - Verify experiment file structure

2. **Git Repository Issues**
   - Initialize git repo: `git init`
   - Check permissions on the `.git` directory
   - Start optimization from a clean working tree

3. **Performance Issues**
   - Monitor memory usage with `htop`
   - Check GPU availability: `nvidia-smi`
   - Optimize experiment parameters

4. **GUI Issues**
   - Check that `tkinter` imports: `python -c "import tkinter"`
   - Check CustomTkinter installation
   - Verify display server configuration

### Debug Mode

```bash
# Verbose output from a single runner
python -m experiments.run_masking --verbose

# Single optimization iteration
python autonomous_agent.py --experiment masking --iterations 1

# Open the GUI, enable debug in Settings, and inspect its live console
python GUI_auto_improve_experiments.py
```

## Acknowledgments

### Core Frameworks

- **Upstream code:** `train.py` is simplified from [nanochat](https://github.com/karpathy/nanochat) (MIT, © 2025 Andrej Karpathy). The optimization loop adapts [autoresearch](https://github.com/karpathy/autoresearch) (MIT).
- **APGI** - Allostatic Precision-Gated Ignition framework
- **ALGORITHM** - Autonomous learning algorithm with human-in-the-loop
- **CustomTkinter** - GUI framework
- **Pydantic** - Data validation and settings management
- **litellm** - Multi-provider LLM API integration

### Production Infrastructure

- **utils/apgi_config** - Typed configuration management
- **apgi_cli** - Standardized CLI framework
- **apgi_security_adapters** - Injectable security controls
- **apgi_orchestration_kernel** - Central experiment runner
- **utils/apgi_authz** - Role-based access control
- **apgi_audit** - Immutable audit logging
- **utils/apgi_data_retention** - Data lifecycle management
- **utils/apgi_timeout_abstraction** - Cross-platform timeouts

### Infrastructure & Security

- **GitPython** - Git integration for version-control learning
- **sentence-transformers** - Optional semantic embeddings for the memory system
- **PyTorch** - Deep learning backend
- **NumPy** - Numerical computing foundation
- **Matplotlib** - Visualization and plotting

### Testing & Quality

- **pytest** - Testing framework
- **utils/mutation_testing** - Test effectiveness verification
- **Playwright** - Browser automation for GUI testing
- **ruff** and **flake8** - Code linting
- **mypy** - Static type checking
- **black** - Code formatting

## Citation

Version 1.2.0 is a software release, not a qualified scientific release, and has no DOI of its own. Cite the version tag or the exact commit you used; [CITATION.cff](CITATION.cff) holds the machine-readable metadata.

```bibtex
@software{pesochin_apgi_research_2026,
  title   = {APGI Research: Allostatic Precision-Gated Ignition --- Autonomous Research Platform},
  author  = {Pesochin, Dimitry},
  year    = {2026},
  version = {1.2.0},
  doi     = {10.5281/zenodo.25024109},
  url     = {https://github.com/apgiframework/apgi-research}
}
```

apgi-research has no DOI of its own. The DOI above is the APGI corpus v1.2: [doi:10.5281/zenodo.25024109](https://doi.org/10.5281/zenodo.25024109) (all versions: [doi:10.5281/zenodo.21632263](https://doi.org/10.5281/zenodo.21632263)). The metadata of the 1.1.0 release is preserved in [`docs/releases/CITATION-1.1.0.cff`](docs/releases/CITATION-1.1.0.cff).

## APGI SSOT v1.2

- **Specification:** the APGI Single Source of Truth (SSOT) v1.2, published in the [APGI v1.2 archive](https://doi.org/10.5281/zenodo.25024109).
- **Canonical core:** `utils/apgi_kernel.py` owns the 15-step core. The multiscale, reservoir and oscillatory extensions are not claimed as conformant.
- **Protocol versions:** the software is 1.2.0 and the bundled protocol export is 1.1.0. For the registered v1.2 protocols, use [apgi-framework](https://github.com/apgiframework/apgi-framework) or [apgi-validation](https://github.com/apgiframework/apgi-validation).
- **Exploratory simulations:** the 29 experiment runners are simulations for parameter tuning. No participant data have been collected, and recovery diagnostics from this platform cannot authorize a decisive model comparison.
- **Parameter provenance and human review:** `governance/` holds the claim register, the parameter provenance and the [SSOT assessment](governance/ssot_v12_assessment.json). Its release decision is **blocked** until the outstanding gates below are closed.

### Implementation status

The default integration, simulator and template use one SSOT 1.2 core kernel:

- centered signed surprise
- independent causal estimators
- exact decay
- hazard sampling
- read-only effective thresholds
- exactly-once event/reset updates

CFG-CORE and CFG-CORE-R have local regression evidence. Historical behavior is available only through explicitly named `Legacy*` classes.

This is an exploratory software implementation. Upstream registry/reference qualification, locked OSF Amendment 2 verification, parameter recovery and release approval remain outstanding. The bundled protocol export stays at 1.1.0 until its equivalence is verified; the application package is 1.2.0.

Run the standalone scientific checks with a hash-locked environment:

```bash
python -m pip install --require-hashes -r requirements-ssot.lock
python scripts/ssot_conformance.py
mkdir -p results
python -m utils.apgi_core_cli --steps 1000 --seed 42 --output results/null.json
```

The command (also installed as `apgi-core`) reports its configuration, RNG streams, soft floor and realized null event rate, and writes a provenance sidecar. `--refractory` enables the declared CFG-CORE-R design. Cost/value/reset coefficients are explicit unfitted design values, not estimates from data. The SSOT conformance workflow runs on Python 3.11 and 3.12.

See [implementation and release status](docs/SSOT-v1.2-IMPLEMENTATION.md) for completed work, remaining gates and the assessment rubric. Local test success does not authorize publication as a qualified scientific release.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.
