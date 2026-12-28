# SSOT 1.2 implementation and release status

**Current scoped assessment: SSOT implementation compliance 60/100; software
publication/release readiness 47/100. Release decision: BLOCKED.** Per the user's
request, empirical-validation criteria and second-reviewer/sign-off criteria are
excluded from these scores. The full SSOT still has those requirements; excluding
them here does not close them. These are internal engineering estimates, not an
official SSOT score or release certificate. The complete criteria and excluded
IDs are in [the assessment record](../governance/ssot_v12_assessment.json).

Compliance gives equal weight to 21 included criteria after excluding TC-07,
TC-08, TC-14, TC-15 and TC-20 as empirical-validation criteria. Their included
credits total 12.5/21, rounded to 60/100. Local demonstrations remain scoped to
the supported core and do not upgrade external verification layers. Software
readiness uses 15 included delivery gates after excluding registered-methods,
parameter-recovery, comparator, instrument-coverage and release-decision gates:
7/15, rounded to 47/100 (an earlier revision divided by 14 in error). Critical software and provenance blockers still block
release regardless of score. This estimate is agent-produced.

## Implemented locally

- `utils/apgi_kernel.py` owns the causal 15-step core sequence. It implements
  signed `abs(z)-sqrt(2/pi)` drive, separate prior-only reference windows and
  precision EMA, relative precision, clamps after modulation, exact relaxation,
  shared NE clamp, DA error bias, read-only effective threshold, hazard sampling,
  threshold adaptation/event increment, optional refractory and exactly-once
  retention. The strict diagnostic is `S > theta_eff`; equality is subthreshold.
- The kernel configuration is frozen and hashed. OP-V12 is separately named from
  the series default theta0=.35. r_max=10 is a design value. Unfitted cost/value,
  learning and reset coefficients remain explicit design assumptions, not fits.
  Core plus refractory is supported; other local flags get `CFG-LOCAL-*` labels.
  CFG-FULL, multiscale, reservoir, oscillatory and Psi conformance is not claimed.
- Default simulator, integration, batch and template paths share that kernel.
  Batch and scalar paths have a common RNG consumption order. Historical helper,
  template, dynamics, integration and metric behavior is explicitly named Legacy.
  Runner hierarchy/precision-gap overlays are off and unsupported enabled flags
  are rejected. A missing intero channel is a declared zero-error input, not an
  inferred scaled exteroceptive error.
- Complete checkpoints include configuration, state, predictions, estimators,
  reference history, event counters, clock, refractory and PCG64 state. Invalid
  inputs and invalid checkpoint restores fail without changing kernel state/RNG.
- The uploaded SSOT is preserved with its digest, attribution and local source
  manifest. Local configuration and 60-digit independent Decimal regression
  records have generation/drift checks. These are explicitly distinct from the
  unavailable authoritative apgi-lean bundle.
- `utils/apgi_decisions.py` implements the supplied A–F matrix and the special
  Weibull/HDI/delta-AIC rule, with conflicting evidence indeterminate and failed
  admissibility producing no scenario. Recovery diagnostics cannot authorize a
  decisive comparison. Parameter ranges alone cannot grant confirmatory status.
- Result I/O rejects NaN/Inf before saving, verifies source identity, writes
  payload-digest provenance and detects tampering on import. Unversioned old
  files remain legacy/exploratory. Event metrics use actual B events and exposure;
  RT does not become ignition and algorithmic cost does not become physical energy.
- A local synthetic workflow exercises consent-before-scoring/storage/export,
  assessment-to-analysis lineage and withdrawal/deletion of inventoried local
  files. It collects no participant data and verifies neither backups nor the
  external API/database/hardware chain.
- Supported desktop settings now load/apply, including concurrency, autosave,
  iteration limit, debug and agent enablement. Fixed/reserved settings are visibly
  disabled. XPR carries structured protect/freeze constraints, checks proposed
  confidence where configured, protects scientific sources and refuses optimization
  of confirmatory analyses. The time budget is checked between iterations and
  passed to the existing runner; hard process cancellation across platforms is
  still unqualified.
- A hash-locked standalone scientific environment, local CI job, package entry
  point, source/configuration identity and wheel build/smoke checks are available.
  The package is software version 1.2.0; the immutable protocol export remains 1.1.0.
  Scientific source/record licensing is distinguished from MIT software licensing.
  Historical citation metadata is preserved; no new archival DOI is asserted.
- Release certification recomputes supplied payload digests, binds evidence to
  the candidate commit and refuses dirty trees. It also refuses the outstanding
  SSOT evidence groups; summary strings alone cannot qualify a release. A final
  candidate wheel was installed in a clean Python 3.12 environment; bundled
  protocol-lock verification and the `apgi-core --help` entry point passed. A
  byte inventory is available in `/workspace/apgi-ssot-audit/candidate-manifest.json`;
  it accurately records a dirty tree and `release_qualified: false`.

## Conformance pass of 2026-12-23

- The vendored SSOT was replaced by the newer uploaded revision (Amendment 2
  filed, A2.5 registered). `utils/ssot/amendment-2.json` overlays the amendment
  on the protocols; the locked 1.1.0 protocol files are unchanged, and OSF
  registration is recorded as unverified.
- Kernel: the estimators compute window statistics from the retained samples
  (running sums drifted after a large outlier), the somatic path clips once, a
  trial-window draw happens only on the declared decision step, and
  `new_episode()` restarts the episode clock.
- `tests/test_ssot_conformance_v12.py` adds local checks for TC-08 sub-items,
  TC-10, TC-15, TC-20 and the amendment overlay. These do not replace recovery
  or registered control evidence.
- GUI: fixed lost output after "Stop All", experiments dropped by "Run All",
  the interpreter used for child processes, single-line JSON results and "Open
  Experiments Directory". An explicit subprocess policy no longer becomes, or is
  ignored in favour of, the cached default.
- On Linux under Xvfb, all 29 runners succeeded through "Run All". The GUI tests
  need a display and are skipped in CI, which has none.

Open source-text questions for the SSOT owner: §3.1 rank 7 lists
"apgi-implementation" twice; Table 11 still calls `err_gate` a proposed reading
while Table 20 records it as registered (A2.5); and literal EQ-STD-1 yields very
large z values when a reference window holds identical samples.

## Reproduce local evidence

```bash
python -m pip install --require-hashes -r requirements-ssot.lock
python scripts/ssot_conformance.py
mkdir -p results
python -m utils.apgi_core_cli --steps 3000 --seed 42 --output results/null.json
python scripts/validate_protocols.py
python scripts/ci_gates.py
python scripts/governance.py check
```

The conformance command writes JUnit, log and machine-readable identity/evidence
to `test_reports/`. `--release` deliberately returns failure while the documented
critical evidence is missing. Ordinary local tests can pass while release remains
blocked. The native GUI/full repository test matrix and remote workflow results
are separate checks and are not implied by a local conformance result.

The reviewed 3,000-step Gaussian-null run at OP-V12, seed 42 (input seed 43),
reported gamma*theta0=4.65, soft floor .00947104 and 5 events in 30 simulated
seconds (.166667/s). Its mean instantaneous drive was .020400 AU. These are
finite-run diagnostics, not empirical observations or a precise estimate of the
asymptotic null rate. The noise-free hazard is not substituted for the measured
finite-run event rate.

## Remaining gates and next work

| Work | State / required closure |
| --- | --- |
| Authoritative source registry | Obtain/pin the actual apgi-lean registry, source pins, upstream equations/units/configurations and release manifest |
| OSF/amendments | Verify locked registration and actual Amendment 2 artifact/DOI; reconcile P0/P1/P4 and data-admissibility changes before replacing protocol exports |
| Scientific conformance | Consume the authoritative golden-vector/full-trajectory bundle and exact production pins; local fixtures do not close this gate |
| Recovery and model comparison | TC-08a–g recovery, posterior/profile/SBC diagnostics, held-out prediction, qualified observation models and runnable pinned comparators |
| SDT/convergence | Add the canonical sensitivity/criterion intervention and weak/strong refinement reports with prospective tolerances |
| Formal verification | Link pinned Lean build, axiom audit and range-to-precondition evidence for the exact candidate |
| Data/client/hardware | Complete applicable external assessment/scoring/storage/analysis, acquisition, consent/deletion/backup and native GUI acceptance |
| Instruments/pilot | Real reviewed item/form coverage or an approved core-only applicability profile; do not fabricate participant, pilot or reliability results |
| Release engineering | Complete desktop dependency lock/platform matrix, complete test/security/fault/rollback evidence, compatibility and exact final manifest |
| Decisions/publication | Actual named gate decisions, clean immutable candidate tag and archive receipt; preserve the source's disclosed B-07/B-17 waivers without inventing review |

No upstream source is silently replaced and no empirical or human review result
is manufactured to close these tasks. The source conflicts identified in the
original audit (including zero-error versus Gaussian-null centering and stale
blocker/amendment descriptions) still need registry-backed resolution.

## Task traceability

All 142 previous task rows are retained in
[the SSOT migration crosswalk](../governance/ssot_v12_tasks.json), with their
original dispositions, finding links, next action, responsible role and closure
evidence. Existing requirements/discrepancy/profile/claim records have been updated
to reference the new implementation. The 107 previously open rows are not
automatically marked done: many require a qualified artifact, external component,
observed pilot or human decision beyond implementing a helper.

The original audit and its F01–F22 detailed remediation plan remain available in
the task workspace at `/workspace/apgi-ssot-audit/`.
