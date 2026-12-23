# **APGI Single Source of Truth**

# **1\. Document control**

## **Table 1\. Project Information**

| Document | APGI Technical Reference and Single Source of Truth (SSOT) |
| :---- | :---- |
| **Framework version** | APGI v1.2 |
| **Release date** | December 9, 2026 |
| **Current archive** | APGI release v1.2 · [https\://doi.org/10.5281/zenodo.25024109](https://doi.org/10.5281/zenodo.25024109) |
| **Registry version** | apgi-lean specification 0.7.0 · registry hash recorded in Apgi/Spec.lean and verification/reports/release-manifest.json (not repeated here: this document is itself a pinned registry source) |
| **Prior release** | APGI series, Zenodo release v1.1, October 22, 2026 · [https\://doi.org/10.5281/zenodo.23551315](https://doi.org/10.5281/zenodo.23551315) (release v1.1) · concept DOI 10.5281/zenodo.21632263 (all versions) |
| **Registration** | OSF [https\://osf.io/yk29g](https://osf.io/yk29g); base registration August 24, 2026; Amendment 1 filed October 22, 2026; Amendment 2 recorded as filed December 9, 2026 · [https\://doi.org/10.17605/OSF.IO/YK29G](https://doi.org/10.17605/OSF.IO/YK29G) |
| **Author** | Dimitry Pesochin · ORCID 0009-0005-0328-2896 · dimitry@apgiframework.com |
| **Licenses** | Text and records: CC BY 4.0. Software: MIT |

## **Changelog**

**Changes for v1.2 (December 9, 2026\)**

The APGI Single Source of Truth (SSOT) consolidates the specification of APGI v1.2. It brings together the consolidated v1.1 specification with its eighteen scientific revisions (R1–R18), the equation and parameter records, the conformance tests, the release-governance records, the proposed Technical Reference (a governance candidate), the APGI Verify platform design and the apgi-lean machine-checked registry. It follows the reconciliation verdict of the comparative assessment: the v1.2 scientific model is the baseline, and the SSOT governance architecture wraps it. The SSOT accompanies the v1.2 document series and does not replace the locked OSF preregistration or its amendments.

**New in APGI release v1.2 (December 9, 2026).** This is the first deposited APGI Master Technical Reference and Single Source of Truth. It consolidates the canonical specification, scientific revisions R1–R18, equation and parameter records, conformance tests and release-governance records. It accompanies the v1.2 document series; it does not replace the locked OSF preregistration or its amendments. Archive DOI: [https\://doi.org/10.5281/zenodo.25024109](https://doi.org/10.5281/zenodo.25024109). No independent review accompanies this release: B-07 second-reader sign-off and B-17 independent review were waived and were not performed.

The SSOT consolidates specification of APGI v1.2: the consolidated v1.1 specification with its eighteen scientific revisions (R1–R18), the proposed Technical Reference (governance candidate), the APGI Verify platform design, and the apgi-lean machine-checked registry. It follows the reconciliation verdict of the comparative assessment: **the v1.2 scientific model is the baseline, and the SSOT governance architecture wraps it.**

Two layers follow from that decision. The **scientific layer** holds the equations, numerical defaults, execution order, extensions, revisions, predictions and protocols. The **governance layer** holds identifiers, source authority, evidence grades, machine-readable records, formal verification, release control and the public verification record. Nothing in the governance layer may change a scientific record except through the change-control flow.

# **2\. Scientific scope and core commitments**

APGI is a computational theory of **access consciousness**: the availability of information for flexible report, decision and deliberate control. It proposes that conscious access occurs when precision-weighted prediction-error signals accumulate past a threshold that changes with metabolic cost, expected information value, bodily state and neuromodulatory context. APGI does not, by itself, establish phenomenal consciousness, subjective experience or a complete theory of consciousness. The phenomenal boundary is not an epistemic tier.

## **2.1 Load-bearing commitments**

## **Table 2\. Load-Bearing Commitments**

|  ID | Commitment | Content |
| :---- | :---- | :---- |
| **C1** | Thresholded access | Access is an event with a steep, probabilistic transition near a decision boundary, not a purely graded increase in processing. |
| **C2** | Allostatic threshold regulation | The decision threshold is a dynamic state. Its level and recovery depend on current metabolic cost and anticipated information value. |

Predictive processing, global workspace, interoceptive inference, somatic markers, recurrent dynamics and reservoir computing are inherited or auxiliary mechanisms. Agreement with them is not evidence for C1 or C2. Each inherited element needs attribution and its own test.

## **2.2 Minimal core and extensions**

The **minimal core** consists of the two-channel precision-weighted excess error, the dynamic threshold and the stochastic ignition rule. Everything else is an **extension** or implementation hypothesis: temporal strata, oscillatory binding, the reservoir/liquid network, the valence transform Ψ, the fast refractory term r(t), urgency, cross-channel normalization, the anticipatory cost term, the thermodynamic bridge and clinical biomarkers. An analysis MUST NOT treat an extension as a necessary ingredient of every APGI test, and every protocol MUST declare whether it tests the core or a named extension.

## **2.3 Claims APGI does not make**

* that the brain literally computes the equations in this notation;  
* that HEP is already a valid measure of interoceptive precision;  
* that a neuromodulator maps exclusively to one computational role in every context;  
* that the five temporal strata are fixed anatomical modules;  
* that spectral slopes or scale-free properties uniquely identify consciousness;  
* that thermodynamic or Landauer calculations directly measure neural efficiency;  
* that a clinical classifier is validated for diagnosis or treatment;  
* that agreement with GNWT, predictive processing, active inference or other theories supports APGI’s distinctive commitments;  
* that a Lean proof, a passing test or a coverage figure is empirical evidence.

Positive empirical claims on these topics require evidence at the relevant level of measurement, model identification and causal inference. Formal verification establishes consequences of definitions; it does not by itself establish empirical correspondence.

# **3\. Governing sources and precedence**

## 

## **3.1 Unified precedence rule**

Each authority governs one kind of content, and a lower authority never overrides a higher one within that scope.

## **Table 3\. Unified Precedence**

|  Rank | Authority | Governs | Notes |
| :---- | :---- | :---- | :---- |
| **1** | **OSF registration osf.io/yk29g and its amendments (SRC-OSF)** | Registered protocol methods, prediction wording, thresholds, severities, scenarios, analysis decisions | Immutable for its own confirmatory analyses. Changes only by prospective amendment. |
| **2** | **Notation Appendix (SRC-NOTATION)** | Symbol names, units, ranges, identifier formats | From v1.2 the Notation Appendix is generated from the registry (rank 3). |
| **3** | **Machine-readable registry, apgi-lean/specification/\*.json (pinned by git commit; registry hash in Apgi/Spec.lean)** | Parameters, equations, units, epistemic status, known conflicts, source pins | Authoritative for v1.2 and later releases, prospectively. It cannot alter rank 1\. |
| **4** | **Mathematical Specification (SRC-MATHSPEC)** | Equation derivations, numerical worked values, execution order (Mathematical Specification §13) | Must match rank 3; a mismatch is a CI failure. |
| **5** | **Dynamical Formulation (SRC-DYN)** | Mechanisms and extensions | Cannot override the registered analysis plan. |
| **6** | **Papers 1–4, Advances, Theoretical Positioning, Thermodynamic Grounding** | Explanation and argument | Never change governing equations or registration. |
| **7** | **Software (apgi-implementation, apgi-validation, apgi-lean, apgi-implementation)** | Implementation of ranks 1–4 | Must identify commit, version, configuration, seeds and deviations. |

* **falsification\_thresholds.py** and **criteria\_registry.py** are generated artifacts of rank 1\. CI MUST fail when any numeric threshold in them differs from the OSF record.  
* Historical publications keep their original definitions. A discrepancy triggers a change request, not silent replacement.

**Reference resolution.** Author-year citations in this technical reference resolve to APGI-References.bib in the same archive release. The archive checksum file (APGI-v1.2-SHA256SUMS.txt) records the digest of that file. SRC identifiers in section 3.2 govern source authority; an author-year citation is not a substitute for a versioned SRC record. A standalone distribution of this document must include the cited reference records.

## **3.2 Source registry**

## **Table 4\. Source Registry**

| Source ID | Title |
| :---- | :---- |
| **SRC-NOTATION** | APGI Notation Appendix |
| **SRC-MATHSPEC** | APGI Mathematical Specification |
| **SRC-DYN** | APGI Dynamical Formulation |
| **SRC-OSF** | APGI OSF Pre-Registration |
| **SRC-PRED-REG** | APGI Protocols and Prediction Registry |
| **SRC-PAPER1** | Thresholds make consciousness selective (Paper 1\) |
| **SRC-ADVANCES** | APGI-Advances |
| **SRC-MATHSPEC-V12D** | APGI Mathematical Specification, v1.2 (December 9, 2026; sha256-pinned) |
| **SRC-SSOT-V12D** | This document, v1.2 (December 9, 2026; sha256-pinned and re-pinned whenever its registry-derived parts are regenerated) |
| **SRC-CODATA** | SI 2019 exact defining constants |

Each source record MUST carry title, version, date, URI, sha256 or commit, section locator, owner and verification status. A source used by a registry entry without a sha256 pin is reported as UNPINNED and blocks release. SRC-CODATA is exempt: it records exact SI defining constants (k\_B, N\_A), which no file version can change. The apgi-lean registry is not a document source: it is pinned by git commit and its own hash.

# **4\. Epistemic architecture and classification**

APGI uses five independent classification axes. A label on one axis never implies a label on another.

## **Table 5\. Classification Axes**

| Axis | Allowed labels | Use |
| :---- | :---- | :---- |
| **Epistemic tier** | Tier 1 thermodynamic (J, W, K, ATP counts) · Tier 2 information (bits, nats, bits/s) · Tier 3 algorithmic (AU, seconds, probabilities; EEG/iEEG and behavior) | Classifies the currency of a claim. Always write the word “Tier”. |
| **Temporal stratum** | L0–L4 only | Analytical sampling points on a continuous gradient (§12). |
| **Falsification severity** | A core commitment · B component or mechanism · C peripheral or exploratory | Fixed by registration; never reclassified after data are seen. |
| **Evidence grade** | E0 unspecified · E1 conjecture · E2 indirect · E3 direct preliminary · E4 independent replication · E5 robust multi-method | Attaches to a specific claim, never to the reputation of an inherited theory. |
| **Record status** | Canonical v1.1 · Canonical v1.2 · Registered · Proposed · Extension · Open · Deprecated · Retired | Every record in the registry carries exactly one. |

## 

## **4.1 Tier boundaries and bridge currencies**

## **Table 6\. Tier Boundaries and Bridge Currencies**

| Tier | Currency and measurement | Boundary |
| :---- | :---- | :---- |
| **1** | J, W, K, ATP counts; calibrated metabolic measurements | BOLD and PET are indirect; temporal resolution and attribution required. |
| **2** | bits, nats, bits/s; bias-corrected mutual information or transfer entropy | Estimator, ensemble, time window and uncertainty required. |
| **3** | AU, seconds, probabilities; EEG/iEEG and behavior | Latent states require measurement models. |

Mapping from Tier-3 surprise (AU) to Tier-2 broadcast information (bits) is unresolved. AU-to-nat scaling alone (λ\_AU) does not supply a bit count. Reverse bridges are unspecified, not logically impossible.

## **4.2 Claim classes**

* **Class I: core commitments:** discreteness (C1) and allostatic regulation (C2). Adjudicated only by their own registered falsifiers.  
* **Class II: implementation and measurement specifications:** the saddle-node/attractor implementation and its three signatures (bistability, susceptibility ratio \> 1.5, autocorrelation-time increase \> 20%). A Class-II failure revises the implementation (Severity B); it does not establish that access is graded.  
* **Class III: explanatory extensions and consistency checks:** a Class-III confirmation is not evidence for Class I; a Class-III null revises or discards only that extension (Severity B or C).

## **4.3 Verification statuses (apgi-lean epistemic levels)**

The registry labels every claim as **proved** (Lean theorem, axiom-audited), **tested** (numerical test passes), **assumed** (model assumption), **empirically-supported** (requires a cited dataset and a registered prediction ID) or **unresolved**. A Lean proof establishes a consequence of a definition. It is never evidence that APGI describes the brain.

# **5\. Canonical symbol registry**

## **5.1 Notation rules**

* Superscript or subscript e denotes the exteroceptive channel; i denotes the interoceptive channel.  
* ε is a signed prediction error. z is a standardized, dimensionless prediction error. The canonical drive uses the excess magnitude \|z\|\_ex \= \|z\| − m₀ with m₀ \= √(2/π) ≈ 0.80.  
* Bₜ is the logistic ignition propensity; B(t) is the sampled binary event. They are never interchangeable.  
* θ₀ is the baseline threshold; θₜ is the dynamic threshold state; θ\_eff is the comparison threshold. θ\_eff is computed each step and never written back to θₜ.  
* r(t) always carries its argument and denotes the fast refractory term. Bare r is a correlation coefficient. r\_max is the maximal ignition rate.  
* A(t) is arousal only. V(t) is information value only. SCR(c,a) is anticipatory skin conductance; BOLD\_vmPFC(c,a) is vmPFC BOLD; ‖a\_t‖ is action cost.  
* ϑ\_gen (variant theta) denotes generative-model parameters; θ is reserved for the threshold family.  
* Φ is reserved for IIT integrated information; φ is an oscillatory phase; H is reserved for the Hurst exponent.  
* β\_spec is an observed EEG aperiodic exponent, not an APGI parameter. β\_DA, β\_SM, β\_somatic and β\_5HT are distinct parameters; β\_SM and β\_somatic ranges are never merged.  
* All model variables are dimensionless arbitrary units (AU) unless a unit is stated. AU is its own base dimension and never converts to a physical unit without a registered calibration map.

## **5.2 State variables**

## **Table 7\. State Variables**

| Symbol | Definition | Unit / range |
| :---- | :---- | :---- |
| **xᵉ\_t, xⁱ\_t** | Observed exteroceptive and interoceptive input | channel units |
| **x̂ᵉ\_t, x̂ⁱ\_t** | Generative-model prediction | channel units |
| **εᵉ\_t, εⁱ\_t** | Signed prediction error x − x̂ | channel units |
| **zᵉ\_t, zⁱ\_t** | Standardized error against reference statistics that exclude the current sample | dimensionless |
| **zⁱ\_eff,t** | Interoceptive error after the dopaminergic bias, zⁱ \+ β\_DA | dimensionless |
| **μ\_t, Σ\_t** | Precision-estimator running mean and variance (two-step EMA) | channel units, units² |
| **μ\_ref, σ\_ref** | Standardization reference statistics (5 s extero, 10 s intero windows) | channel units |
| **Π\_raw, Π, Π\_eff, Π\_rel** | Inverse variance; clamped; clamped after modulation; relative gain Π\_eff/Π̄ | Π, Π\_eff ∈ \[0.1, 10\] AU; Π\_rel dimensionless |
| **S\_inst(t)** | Instantaneous precision-weighted excess drive | AU, signed |
| **Sₜ** | Accumulated excess surprise; stimulus-free mean 0 | AU, signed |
| **θₜ** | Dynamic threshold state | AU, ≥ θ\_floor; not clamped to the θ₀ band |
| **θ\_eff,t** | Comparison threshold (read-out only) | AU |
| **Bₜ** | Ignition propensity σ(γ\_sig\[Sₜ − θ\_eff,t\]) | \[0, 1\] |
| **B(t)** | Sampled broadcast event | {0, 1} |
| **r(t)** | Fast refractory term (extension) | AU, ≥ 0 |
| **u(t)** | Urgency read-out (extension); the only meaning of u(t) in v1.2 | AU, ≥ 0 |
| **zₜ** | Stacked standardized errors \[zᵉₜ, zⁱ\_eff,t\]ᵀ, the reservoir input of EQ-RES-1 | dimensionless |
| **C(t), V(t)** | Metabolic-cost deviation; expected information value | AU |
| **M̂(c,a)** | Pre-session somatic-marker estimate | dimensionless, \[−2, \+2\] |
| **g\_ACh, g\_NE** | Cholinergic and noradrenergic gains | dimensionless, ≥ 0 |
| **S\_met(t), A(t)** | Normalized cerebral glucose availability; arousal | \[0, 1\] |

# 

# **6\. Canonical parameter registry**

The human-readable view of apgi-lean/specification/parameters.json. Every row is registered (B-09; checked by test\_registry\_files.py::test\_every\_ssot\_parameter\_row\_is\_registered). A protocol-specific locked value overrides a general working range. Ranges are model working ranges, not biological measurements. “Fitted” means no value is adopted; the quantity is estimated per study.

## **6.1 Core model**

## **Table 8\. Core Model Parameters**

| Symbol | Meaning | Unit | Default | Range / constraint |
| :---- | :---- | :---- | :---- | :---- |
| **dt (dt₀)** | Integration step; reference step for θ₀ and τ\_σ calibration | s | 0.01 | dt ≤ min(τ\_S, τ\_θ, τ\_Π)/10 |
| **Δt\_res** | Largest step with reservoir active | s | 0.001 | dt ≤ min(τ\_S, τ\_θ, τ\_Π, τ\_res)/10 |
| **ε\_stab** | Numerical stabilizer | — | 10⁻⁸ | fixed |
| **m₀** | Stimulus-free mean of \|z\| | — | √(2/π) ≈ 0.7979 | exact |
| **μ(0), Σ(0)** | EMA initial mean and variance | channel | 0, 1 | fixed |
| **T\_window** | Reference window, extero / intero | s | 5 / 10 | fixed |
| **α\_EMA** | EMA update weight 1 − exp(−dt/T\_window) | — | derived | (0, 1\) |
| **β\_Σ** | EMA retention weight 1 − α\_EMA | — | derived | (0, 1); never mixed with α\_EMA |
| **Π\_min, Π\_max** | Precision clamp | AU | 0.1, 10 | applied after every modulation step |
| **Π̄** | Mean clamped precision (calibration block or declared causal window) | AU | measured | \> 0 |
| **η\_pred,e, η\_pred,i** | Prediction learning rates | — | fitted | η\_pred·Π\_max \< 2 |
| **τ\_S** | Surprise accumulation timescale | s | 0.3 | \[0.2, 0.5\] |
| **λ** | Leak gain 1 − exp(−dt/τ\_S) | — | derived (0.0328 at defaults) | (0, 1\) |
| **θ₀** | Baseline threshold, excess-surprise scale | AU | 0.35 | \[0.25, 0.85\] |
| **θ\_floor** | Positivity floor after decay | AU | 0 | — |
| **θ\_lo, θ\_hi** | θ₀ band edges; regime labels, not invariants | AU | 0.25, 0.85 | θₜ may leave the band |
| **τ\_θ** | Threshold mean-reversion timescale | s | 20 | \[10, 30\] |
| **γ\_θ** | Mean-reversion rate 1/τ\_θ | s⁻¹ | 0.05 | — |
| **η\_θ** | Allostatic learning rate on C − V | — (discrete); s⁻¹ (continuous) | fitted | ≥ 0; η\_θ^disc \= η\_θ^cont·dt |
| **δ\_reset** | Per-event slow threshold increment | AU | fitted | ≥ 0 |
| **ρ\_retain** | Post-ignition signal retention | — | fitted | admissible \[0, 1\]; canonical \[0.1, 0.5\] |
| **γ\_sig** | Sigmoid steepness 1/τ\_σ | 1/AU | fitted | waking band \[2, 7.5\] |
| **τ\_σ** | Sigmoid temperature; not a timescale | AU | fitted | \[0.133, 0.5\] |
| **r\_max** | Maximal ignition rate in the hazard | s⁻¹ | fitted; design value 10 at the declared operating point OP-V12 (B-13) | \> 0 |

## 

## **6.2 Neuromodulation, somatic marker, cost and value**

## **Table 9\. Neuromodulation, Somatic Marker, Cost and Value Parameters**

| Symbol | Meaning | Unit | Default | Range / constraint |
| :---- | :---- | :---- | :---- | :---- |
| **g\_ACh** | Exteroceptive cholinergic gain | — | 1 | ≥ 0 |
| **g\_NE** | Noradrenergic gain (tonic level) | — | 1 | ≥ 0; clamped with γ\_NE |
| **γ\_NE** | Signed NE threshold coupling | — | none (no default sign) | prior symmetric about 0 (R6) |
| **max \|γ\_NE\|·g\_NE** | NE sub-dominance clamp | — | 0.5 | keeps 1 \+ γ\_NE·g\_NE ∈ \[0.5, 1.5\] |
| **β\_DA** | Dopaminergic additive bias on zⁱ | — | 0 | ℝ |
| **β\_5HT** | Serotonergic additive offset in θ\_eff | AU | 0 | ℝ; sign hypothesis β\_5HT \> 0 (R17) |
| **β\_SM** | Somatic-marker exponential gain | — | fitted | \[0.1, 1.2\]; waking \[0.3, 0.8\] |
| **β\_somatic** | Linear somatic weight (continuous form) | — | fitted | \[0.5, 2.5\]; never merged with β\_SM |
| **M̂(c,a)** | Somatic-marker estimate | — | measured | \[−2, \+2\] |
| **γ\_V, γ\_A^M** | BOLD and SCR weights in M̂ | — | fitted | standardized inputs |
| **c₁, c₂, c₃** | Cost weights (S, previous ignition, action) | AU | fitted | c₂ ≥ 0 |
| **v₁, v₂** | Information-value weights | AU | fitted | ≥ 0 |
| **c\_θ** | Metabolic-cost coefficient (composite) | AU | fitted | \[0.001, 0.5\] |
| **γ\_M^θ, γ\_A^θ** | Reduced-form metabolic and arousal coefficients | AU s⁻¹ | fitted | — |
| **T\_ant** | Anticipation horizon | s | 0 (reactive) | ≥ 0; estimated |
| **u\_max, τ\_u** | Urgency amplitude and rise time | AU, s | 0, — | u\_max \= 0 recovers core |
| **τ\_ref** | Refractory decay time | s | 0.3 | \[0.2, 0.5\] |
| **δ\_ref** | Refractory increment per event | AU | 0 (off) | \[0.1, 0.5\] when on (provisional) |
| **τ\_fac** | Biphasic refractory facilitation | s | — | ≈ 0.1 when declared |

## 

## **6.3 Multiscale, reservoir, valence and bridge parameters**

## **Table 10\. Multiscale, Reservoir, Valence and Bridge Parameters**

| Symbol | Meaning | Unit | Default | Range / constraint |
| :---- | :---- | :---- | :---- | :---- |
| **τ₀, k** | Base scale and coarse-graining ratio of τ\_ℓ \= τ₀·k^ℓ | s, — | 0.05, ≈ 133 | analytic sampling only (R9) |
| **τ\_min, τ\_max, h** | Continuous-gradient endpoints and hierarchy coordinate | s, s, — | participant-estimated | h ∈ \[0, 1\] |
| **w\_ℓ, w\_res** | Level and reservoir weights | — | uniform at init | ≥ 0, sum to 1; w\_ℓ ∝ k^−ℓ prohibited |
| **α⁺, α⁻** | Valence amplitude gains in Ψ | — | 1 | \[0.5, 2.0\] |
| **γ⁺, γ⁻** | Valence saturation steepness in Ψ | — | — | \[1.0, 5.0\] |
| **m\_Ψ** | Stimulus-free mean of \|Ψ(z)\| | — | computed | — |
| **γ\_ψ** | Cross-level influence steepness | — | 2 | \[1, 3\] |
| **τ\_Π** | Precision-ODE decay time | s | uncalibrated | ≥ 1 (design bound); per level max(1 s, τ\_ℓ/10) |
| **α\_Π** | Precision-ODE error drive | s⁻¹ | — | ≥ 0 |
| **C\_down, C\_up** | Precision coupling rates | s⁻¹ | — | C\_down·τ\_Π ∈ \[0.1, 0.5\]; C\_up·τ\_Π ∈ \[0.05, 0.2\] |
| **κ\_down, κ\_up** | Cross-level threshold modulation | — | — | \[0.1, 0.5\], \[0.05, 0.2\] |
| **κ\_{k,k+1}** | Nearest-neighbor coupling constant | — | — | \[0, 1\) |
| **K\_ℓ, K\_ℓm** | Kuramoto within- and between-level coupling | — | — | — |
| **N (reservoir)** | Reservoir size | units | ≈ 10³ | ≥ 10³ for quantitative claims |
| **ρ\_res** | Reservoir spectral radius | — | — | \[0.70, 0.95\]; all-or-none needs ≳ 0.85 |
| **ρ\_crit** | Criticality regime label | — | ≈ 1 | not a spectral radius |
| **τ\_res** | Reservoir time constant 1/α\_res | s | — | \[0.01, 2\] |
| **a, u₀** | Cusp splitting factor and scale | —, AU | — | a \< 0 needed for bistability |
| **κ** | ATP per bit of ignition-event information | ATP/bit | none adopted | sensitivity span 3 × 10³ – 10⁹ |
| **κ\_syn, κ\_pop, κ\_beh** | κ at a declared level of description | ATP/bit | uncalibrated | retirement band \[10, 10⁴\] for κ\_syn |
| **R\_L** | Erasure-consistency ratio | — | — | consistency check only |
| **k\_B** | Boltzmann constant | J/K | 1.380649 × 10⁻²³ | exact |
| **T\_env** | Body temperature for Landauer bound | K | 310 | — |
| **E\_L** | Landauer energy per bit at 310 K | J/bit | 2.97 × 10⁻²¹ | rel. tol. 0.005 |

## 

## **6.4 Measurement and decision parameters**

## **Table 11\. Measurement and Decision Parameters**

| Symbol | Meaning | Value | Status |
| :---- | :---- | :---- | :---- |
| **α\_psy** | Registered Weibull shape k on linear contrast (Pred 1.E) | confirm: HDI lower ≥ 10 and ΔAIC \> 10 | Registered |
| **α\_psy,log** | Logistic descriptive slope (≈ 3.19·k at threshold, log₁₀ axis) | no decision weight | Canonical v1.1 |
| **λ\_lapse, g** | Lapse rate; guess rate | λ\_lapse ∈ \[0, 0.05\]; g \= catch-trial false-alarm rate | Registered (Pred 1.E) |
| **BF₁₀\*** | Pred 0.B Bayesian confirmation threshold | ≥ 100 | Registered |
| **r\_HIGH** | HIGH-tier recovery target | Pearson r \> 0.85 | Registered target |
| **err\_gate** | Decisive-comparison gate | median range-scaled error \< 20% | Proposed reading |
| **α\_DFA (H)** | DFA exponent, fGn convention | 0.85–0.95 broadband; falsifier \< 0.70 | Registered (MS-H1) |
| **Seeds** | Protocol RNG seeds | 1 \= 10101 … 7 \= 70707; Protocol 0 registered separately | Proposed |

# 

# **7\. Core mathematical equations**

Equation identifiers follow apgi-lean/specification/equations.json where an entry exists (EQ-IGN-1, EQ-HAZARD-1, EQ-LEAK-1 and so on). New identifiers added in v1.2 carry the same EQ-\<FAMILY\>-\<n\> form and MUST be added to the registry before release (blocker B-09). Time is in seconds throughout.

## **7.1 Prediction errors and learning**

## 

## **εᵉ\_t \= xᵉ\_t − x̂ᵉ\_t, εⁱ\_t \= xⁱ\_t − x̂ⁱ\_t EQ-ERR-1**

## **x̂\_{t+1} \= x̂\_t \+ η\_pred · Π\_t · ε\_t, η\_pred · Π\_max \< 2 EQ-PRED-1**

Channel-specific rates η\_pred,e and η\_pred,i apply. This rule is the minimum executable learning update. A full generative model MAY update ϑ\_gen by a declared objective (for example free-energy descent) as a named extension; the model class, optimizer and learning rate MUST be stated.

## **7.2 Standardization**

## **z\_t \= (ε\_t − μ\_ref,t) / (σ\_ref,t \+ ε\_stab) EQ-STD-1**

μ\_ref and σ\_ref come from modality-specific running windows (5 s exteroceptive, 10 s interoceptive) that **exclude the current sample**. The standardization statistics and the precision variance estimate MUST NOT share an estimator: if they did, Π·\|z\| would scale as \|ε − μ\|/σ³ and count channel reliability three times.

## **7.3 Precision estimation**

## **Σ\_{t+1} \= (1 − α\_EMA) Σ\_t \+ α\_EMA (ε\_t − μ\_t)² EQ-EMA-1**

## **μ\_{t+1} \= (1 − α\_EMA) μ\_t \+ α\_EMA ε\_t, α\_EMA \= 1 − exp(−dt / T\_window) EQ-EMA-2**

## **Π\_raw \= 1 / (Σ \+ ε\_stab), Π \= clip(Π\_raw, Π\_min, Π\_max) EQ-PREC-2**

## **Π\_rel \= Π\_eff / Π̄ EQ-PREC-REL-1**

The variance residual uses the mean **before** ε\_t is incorporated (two-step EMA). Initialize μ(0) \= 0, Σ(0) \= 1\. Π\_raw is the inverse variance; Π is its clamped value; Π\_eff is the clamped value after neuromodulatory gain; Π\_rel divides Π\_eff by Π̄, the mean clamped precision of that channel. Normalization follows clamping and is not re-clamped. Π\_rel enters every accumulation equation.

## **7.4 Neuromodulatory gains and somatic marker**

## 

## **Πᵉ\_eff \= clip(g\_ACh · Πᵉ, Π\_min, Π\_max) EQ-PREC-ACH-1**

## **Πⁱ\_eff \= clip(g\_NE · Πⁱ\_baseline · exp(β\_SM · M̂(c,a)), Π\_min, Π\_max) EQ-PREC-SM-1**

## **M̂(c,a) \= clip(γ\_V · BOLD\_vmPFC(c,a) \+ γ\_A^M · SCR(c,a), −2, \+2) EQ-SM-1**

## **zⁱ\_eff,t \= zⁱ\_t \+ β\_DA(t) EQ-DA-1**

## **if \|γ\_NE\| · g\_NE \> 0.5 then g\_NE ← 0.5 / \|γ\_NE\| ⇒ 1 \+ γ\_NE·g\_NE ∈ \[0.5, 1.5\] EQ-NE-1**

Precision is clipped after every modulation step. The NE clamp is applied once per step **before** either NE pathway reads g\_NE, so Πⁱ\_eff and θ\_eff see the same gain. It is a conservative architectural constraint, not a derived stability boundary. At β\_SM \= 1.2 and M̂ \= \+2 the gain factor is ≈ 11, so the Π\_max clamp binds over much of the range; every run reports the fraction of timesteps on which a precision clamp engages.

The dopamine bias is non-monotonic in salience: for β\_DA \> 0, \|zⁱ \+ β\_DA\| \> \|zⁱ\| only while zⁱ \> −β\_DA/2. Below that point both its salience effect and its threshold effect through V(t) reverse.

## **7.5 Instantaneous drive (minimal core)**

## **S\_inst(t) \= Πᵉ\_rel,eff(t) · \|zᵉ\_t\|\_ex \+ Πⁱ\_rel,eff(t) · \|zⁱ\_eff,t\|\_ex EQ-DRIVE-1**

## **\|z\|\_ex \= \|z\| − m₀, m₀ \= √(2/π) ≈ 0.7979 EQ-EXCESS-1**

The excess correction gives S\_inst and S a stimulus-free mean of zero, so both may be negative and θ₀ is stated on this excess-surprise scale. Without it, the stimulus-free mean of S\_inst at Π\_rel ≈ 1 would be ≈ 1.60 AU, above the entire θ₀ band, and the model would ignite at a stimulus-free rate close to r\_max under the hazard sampler (EQ-HAZARD-1). Equal-magnitude errors of opposite sign contribute equally. The proposed-SSOT rectified form max(\|z\| − z\_ref, 0\) is **not adopted**: it has positive stimulus-free expected drive and removes baseline centering.

R3: channel interaction. The core sums the two channels (additive form). Because each term has stimulus-free mean zero, raising Πⁱ\_rel in an exteroceptive detection task adds variance and no stimulus-locked signal: exteroceptive d′ stays at 1.31, 1.30, 1.24 for Πⁱ\_rel \= 0.7, 1.0, 1.4. A positive interoceptive effect on exteroceptive sensitivity requires a declared coupling assumption (the stimulus evokes an interoceptive error).

## **7.6 Accumulation and integration step**

## 

## **S\_{t+1} \= (1 − λ) S\_t \+ λ S\_inst(t), λ \= 1 − exp(−dt / τ\_S) EQ-LEAK-1**

## **dt ≤ min(τ\_S, τ\_θ, τ\_Π) / 10 EQ-STEP-1**

## **with reservoir: dt ≤ min(τ\_S, τ\_θ, τ\_Π, τ\_res) / 10**

Exponential relaxation is exact for piecewise-constant input and dt-invariant under constant input (Lean: leak\_two\_steps). The proposed-SSOT projected Euler–Maruyama form max(0, S \+ dt(S\_inst − S)/τ\_S \+ σ\_S√dt ξ) is not adopted: it forbids S \< 0, adds σ\_S and changes convergence. A stochastic accumulator MAY be registered separately as an extension with ξ\_S declared and fixed before analysis. Forward-Euler relaxation stays in bounds only when Δt ≤ τ (Lean: euler\_step\_mem\_Icc); the exact decay needs no step bound (decay\_step\_mem\_Icc).

**Operating point.** Under the Gaussian null at dt \= 10 ms and τ\_S \= 300 ms, the accumulated null SD of S is ≈ 0.11 AU, so the θ₀ band lies ≈ 2.3–7.7 SD above the null mean. That distance does **not** set the baseline ignition rate; the softness of the sigmoid does (R1).

# **8\. Allostatic threshold dynamics**

## 

## **8.1 Continuous form**

## 

## **dθ/dt \= −(θ − θ₀)/τ\_θ \+ η\_θ \[C(t) − V(t)\] EQ-ALLO-C1**

## **\+ δ\_reset Σ\_k δ\_D(t − t\_k) \+ ξ\_θ(t)**

t\_k are ignition times; δ\_D is the Dirac delta, so each event adds one jump of δ\_reset. ξ\_θ is zero in the canonical pipeline; a non-zero ξ\_θ is an extension declared and fixed before analysis.

## 

## **8.2 Canonical discrete update**

## **θ′ \= θ\_t \+ η\_θ \[C(t) − V(t)\] \+ δ\_reset · B(t) EQ-ALLO-1**

## **θ\_{t+1} \= max(θ\_floor, θ₀ \+ (θ′ − θ₀) · exp(−dt / τ\_θ))**

B(t) is sampled earlier in the same step. The allostatic step comes first and the exact decay second; the allostatic step alone omits mean reversion. η\_θ^discrete \= η\_θ^continuous · dt. θ\_floor \= 0 unless a study states otherwise; every step on which the floor binds is reported. The θ₀ band is not an invariant: θₜ may leave it transiently after δ\_reset (Lean: operatingRange\_not\_invariant), and it is invariant only when targets lie in the band and 0 ≤ g ≤ 1 (operatingRange\_invariant\_of\_target). With δ\_reset ≥ 0 an ignition never lowers the next threshold, and with η\_θ ≥ 0 a larger C − V never lowers it (thresholdStep\_monotone\_ignition, thresholdStep\_monotone\_drive).

## **8.3 Reduced measurable form and anticipatory form**

## **dθ\_t/dt \= −(θ\_t − θ₀)/τ\_θ \+ γ\_M^θ \[1 − S\_met(t)\] \+ γ\_A^θ A(t) \+ ξ\_θ(t) EQ-ALLO-R1**

S\_met ∈ \[0, 1\] is normalized cerebral glucose availability, so γ\_M^θ multiplies the metabolic deficit; A(t) ∈ \[0, 1\] is arousal. The coefficients parameterize the linear approximation of η\_θ\[C − V\] under stationary inputs. The single-scale τ\_θ (10–30 s) is distinct from the level-specific recovery constants τ\_θ,ℓ.

## **Ĉ(t) \= E\[ C(t \+ T\_ant) \| information at t \] EQ-ANT-1**

## **T\_ant ≥ 0; T\_ant \= 0 recovers EQ-ALLO-1**

**Proposed, Severity B.** The reactive update cannot distinguish C2 from homeostatic regulation. The anticipatory form replaces C(t) with Ĉ(t). Discriminating test: cued versus uncued metabolic load with an arousal-matched control cue.

## **8.4 Cost and information value**

## **C(t) \= c₁ S(t) \+ c₂ B(t−1) \[+ c₃ ‖a\_t‖\] EQ-COST-1**

## **V(t) \= v₁ \|zᵉ\_t\| \+ v₂ \|zⁱ\_eff,t\| EQ-VAL-1**

C is the metabolic-cost deviation from the stimulus-free baseline; because S is centered, C is signed, and the nonnegative ignition cost is the c₂ term. V is expected information value, a first-order proxy for Bayesian information gain. Coefficients and units MUST be commensurate before subtraction. Substituting zⁱ\_eff makes β\_DA active in V. Proposed cost magnitudes and metabolic mappings are hypotheses, not constants. The proposed-SSOT target form θ\_target \= θ₀ \+ c\_θC − Δ\_info V \+ γ\_NE NE \+ β\_5HT is a different dynamical model and is not adopted; it MAY be registered as a separately versioned alternative.

## **8.5 Unified effective threshold**

## 

## **θ\_eff,ℓ,t \= θ\_ℓ,t · (1 \+ γ\_NE·g\_NE(t)) · (1 − κ\_up · 1\[S\_{ℓ−1,t} \> θ\_{ℓ−1,t}\]) EQ-THEFF-1**

## **\+ r(t) \+ β\_5HT(t) − u(t)**

This single form resolves v1.1 open item 2, in which the Notation Appendix carried the κ\_up factor without r(t) and Mathematical Specification Eq. 31 carried r(t) without κ\_up. With the hierarchy off (single scale, κ\_up \= 0), it reduces to Eq. 31 plus urgency; with r \= u \= 0 it reduces to the Notation Appendix form. Defaults: r \= 0, β\_5HT \= 0, u \= 0, κ\_up \= 0, so θ\_eff \= θₜ·(1 \+ γ\_NE·g\_NE) and θ\_eff \= θₜ when all modulators are inactive. The NE factor scales θ (proportional shift); β\_5HT shifts it by a constant. That difference is the discriminating signature between NE and 5-HT effects.

**Read-out rule (MUST).** θ\_eff is used only in the ignition comparison. The NE factor, r(t), β\_5HT, u(t) and the κ\_up factor are never written back to θₜ. Written back, the NE factor would compound every step and the 5-HT offset would accumulate. The proposed-SSOT additive NE term γ\_NE·NE in the threshold state is not adopted.

## **8.6 Two costs with opposite signs (R7, Extension)**

## **u(t) \= u\_max · (1 − exp(−t\_ep / τ\_u)), u(t) ≥ 0 EQ-URG-1**

The cost of igniting (c₂) raises θ across events on the τ\_θ scale. The cost of waiting lowers the comparison threshold within an episode (Drugowitsch et al., 2012; Cisek et al., 2009). t\_ep is time since episode onset (stimulus onset or the last ignition). u\_max \= 0 recovers the canonical model. A derivation of the normative threshold θ\* that maximizes expected value per unit time and energy (Bogacz et al., 2006\) is open; until it exists the form of η\_θ\[C − V\] is a modeling choice. Discriminating prediction: with evidence fixed and the pre-decision interval lengthened, the core predicts a constant criterion; the urgency extension predicts a progressively more liberal criterion and a rising late false-alarm rate.

## **8.7 Qualitative predictions of the threshold dynamics**

* Larger metabolic cost raises the threshold; greater expected information value lowers it.  
* An ignition raises the comparison threshold transiently through r(t) and slowly through δ\_reset; recovery returns θ toward θ₀.  
* NE may affect both interoceptive precision and θ\_eff; the two effects are tested separately.  
* A peripheral metabolic manipulation that leaves cerebral glucose metabolism unchanged is predicted not to shift the threshold as a central manipulation does.

# **9\. Ignition, reset and observation models**

## **9.1 Propensity and dt-invariant hazard**

## 

## **B\_t \= σ(γ\_sig · \[S\_t − θ\_eff,t\]), σ(u) \= 1/(1 \+ e^{−u}), γ\_sig \= 1/τ\_σ EQ-IGN-2**

## **P(B(t) \= 1 \| state at t) \= 1 − exp(−r\_max · B\_t · dt) EQ-HAZARD-1**

## **B(t) \~ Bernoulli(1 − exp(−r\_max · B\_t · dt))**

B\_t \= 0.5 at the effective threshold. B\_t is a **propensity**, not a per-step probability: sampling Bernoulli(B\_t) at every step makes the ignition rate depend on dt. Events follow the hazard r\_max·B\_t; n steps of dt give the same survival probability as one step of n·dt (Lean: hazard\_n\_steps). Where a registered paradigm defines a trial-level decision window, ignition MAY be sampled once per window with probability B\_t. The two sampling models are not interchangeable, and each protocol declares one before fitting. The proposed-SSOT choice of trial-level Bernoulli as primary is not adopted.

A larger γ\_sig sharpens the transition. Operational waking band: \[2, 7.5\] AU⁻¹. τ\_σ is a temperature in units of S, not a time constant. Sedation drives γ\_sig → 0, where B\_t → 0.5 at any margin, so loss of access under sedation must be carried by the margin S − θ\_eff, not by γ\_sig alone.

## 

## **9.2 Hard-threshold limit**

## **Access\_t \= 1\[S\_t \> θ\_eff,t\] (strict; equality is subthreshold) EQ-IGN-1**

The probabilistic and hard-threshold forms are never conflated. Any display of the core rule, including the APGI Verify homepage, MUST render the strict form S\_t \> θ\_eff,t.

## **9.3 Soft-threshold floor and the v1.2 operating point (R1)**

## **B\_t(S \= 0\) \= σ(−γ\_sig · θ\_eff), baseline hazard ≈ r\_max · σ(−γ\_sig · θ\_eff) EQ-FLOOR-1**

Across the documented bands the floor runs from σ(−7.5·0.85) ≈ 0.0017 to σ(−2·0.25) ≈ 0.38. Noise in S raises the realized rate further, because the logistic is convex below its midpoint. A floor ≤ 0.01 requires γ\_sig·θ\_eff ≥ 4.60; a floor ≤ 0.05 requires γ\_sig·θ\_eff ≥ 2.94. The low corner (γ\_sig \= 2, θ₀ \= 0.25) is not a viable waking operating point for any r\_max above ≈ 1 s⁻¹; in the simulation, γ\_sig \= 2, θ \= 0.5 and r\_max \= 20 s⁻¹ (a simulation setting, not a design value) produce a stimulus-free ignition in 93% of 500 ms windows.  
The series default θ₀ \= 0.35 AU combined with the former software placeholder r\_max \= 100 s⁻¹ gives a floor of 0.332, 0.148 and 0.068 at γ\_sig \= 2, 5 and 7.5, that is a stimulus-free hazard of about 33, 15 and 6.8 events per second before noise. No γ\_sig inside \[2, 7.5\] reaches a floor ≤ 0.05 at θ₀ \= 0.35 (that needs γ\_sig ≥ 8.4). A baseline rate ≤ 0.1 s⁻¹ at γ\_sig \= 7.5 requires r\_max ≤ 1.5 s⁻¹, or θ₀ ≥ 0.61 for a floor ≤ 0.01.

**Declared operating point (B-13).** The v1.2 design operating point is OP-V12 (apgi-lean configurations.json): γ\_sig \= 7.5, θ₀ \= 0.62 AU, r\_max \= 10 s⁻¹, so γ\_sig·θ₀ \= 4.65, the floor is σ(−4.65) ≈ 0.0095 and the stimulus-free hazard is ≈ 0.095 s⁻¹ before noise (Lean: opV12\_floor\_le\_one\_percent, opV12\_baseline\_hazard\_le). Every simulation or fit reported as a model prediction runs at OP-V12 or at a fitted point. OP-V12 is a named point: the series default θ₀ \= 0.35 AU is unchanged. r\_max remains a design value until it is fitted to data, and no run at the former placeholder may be reported as a model prediction. Every fit and simulation reports γ\_sig·θ₀, σ(−γ\_sig·θ₀) and the stimulus-free event rate.

## **9.4 Steepness bridge (descriptive)**

In the noise-free, single-window case without lapse or guess correction, matching log-slopes at the midpoint of a Weibull function on linear contrast c and of the logistic propensity gives k ≈ γ\_sig·(dS/d ln c)/(2 ln 2). A Weibull shape k ≥ 10 then requires dS/d ln c ≥ 1.85 AU at γ\_sig \= 7.5 and ≥ 6.9 AU at γ\_sig \= 2\. Trial-to-trial variance in S or θ lowers k. The Mathematical Specification §14.2 expression α\_psy ≈ γ\_sig/√(1 \+ 3γ\_sig²σ\_θ²/π²) cannot reach k ≥ 10 for γ\_sig ≤ 7.5; v1.2 relabels it as a logistic descriptive (α\_psy,log). Both bridges carry **no decision weight**; the registered estimand governs.

## **9.5 Post-ignition reset**

## **on B(t) \= 1: S\_t ← ρ\_retain · S\_t, ρ\_retain ∈ \[0.1, 0.5\] EQ-RESET-1**

The reset is applied **exactly once** per event. If the reservoir is active, the same retention applies to its state. The threshold increment δ\_reset·B(t) is applied exactly once, inside EQ-ALLO-1, and never again in the reset handler. A registered task MAY implement a different reset rule; that rule governs that task.

## **multi-scale mode, on B(t) \= 1: G₁ ← ρ\_retain · G₁, x ← ρ\_retain · x (reservoir active), G\_ℓ unchanged for ℓ ≥ 2 EQ-RESET-2**

In multi-scale mode (EQ-MS-3) S is a read-out of the level integrators and has no state of its own, so the reset acts on states: the Level-1 integrator and, when active, the reservoir state (author decision 2026-11-29). The read-out then falls by (1 − ρ\_retain)·(w₁Π₁^eff Γ₁ G₁ \+ w\_res S\_res) (Lean: msAgg\_resetL1), so S\_t ← ρ\_retain·S\_t holds exactly only in single-level mode, and the Level ℓ ≥ 2 integrators evolve as if no event occurred (Lean: msStepL1\_higher\_indep). Resetting every level would instead multiply every stratum by ρ\_retain at each event (Lean: msResetAll\_iterate): at event rate ν this bounds each level’s memory by about 1/(ν·ln(1/ρ\_retain)), 4.3–14.4 s at ν \= 0.1 s⁻¹ and ρ\_retain ∈ \[0.1, 0.5\], below the Level-2 band (1–30 min) whatever τ\_ℓ is. The refractory window the reset serves (200–500 ms) lies in the Level-1 band. The stimulus-free event rate in multi-scale mode at the declared operating point is reported, because the Level ℓ ≥ 2 share of S survives a reset.

## **9.6 Fast refractory term (Extension, pipeline step, default off)**

## **r(t+1) \= r(t) · exp(−dt / τ\_ref) \+ δ\_ref · B(t) EQ-REF-1**

## **τ\_ref ∈ \[0.2, 0.5\] s, δ\_ref ∈ \[0.1, 0.5\] AU (provisional)**

δ\_reset is slow: with τ\_θ \= 10–30 s, 95–98% of a threshold increment survives 500 ms, so θ cannot carry a 200–500 ms refractory window. ρ\_retain cannot carry it either, because residual S makes a second target easier to ignite. r(t) carries the attentional-blink window and enters θ\_eff additively. In v1.2 its update is step 11 of the canonical pipeline with δ\_ref \= 0 by default, which closes v1.1 open item 1\. No biological substrate is assigned in the canonical model.

**R5: candidate substrate** (Proposed, Severity C). r(t) reads out phasic locus-coeruleus refractoriness (Nieuwenhuis et al., 2005). A biphasic kernel with brief facilitation (τ\_fac ≈ 100 ms) followed by refractory decay brings lag-1 sparing inside the account; the single exponential stays the default and the biphasic form is declared when used. Prediction: the pupil-indexed phasic response to T1 predicts blink depth for T2 across trials (pupil also tracks colliculi and cingulate activity; Joshi et al., 2016). Discriminating test against boost-and-bounce (Olivers & Meeter, 2008): a refractory account predicts a residual blink after a post-T1 blank; boost-and-bounce predicts none.

## **9.7 Observation model**

## **P(hit) \= 1 − exp(−r\_max · Σ\_{t∈W} B\_t · dt) EQ-OBS-1**

## **P(report) \= g \+ (1 − g − λ\_lapse) · P(hit) EQ-OBS-2**

These equations separate latent ignition from the observed report. Each fit states which form it uses. P3b is a report-contingent ignition proxy: in no-report and task-irrelevance designs, consciously perceived stimuli can elicit no P3b (Pitts et al., 2014; Cohen et al., 2020), while trial-wise bifurcation of late sustained activity persists without any task (Sergent et al., 2021). Protocols relying on P3b MUST use explicit report. Under no-report, ignition is assessed from trial-wise bifurcation with an independently justified access criterion. A Severity-A verdict on the precision–ignition link requires replication with a no-report-validated marker. A binary B is an access proxy, not proof of neural broadcast.

## **9.8 Cusp normal form (machine-checked)**

## **V(x) \= x⁴/4 \+ a·x²/2 \+ θ̃·x, dV/dx \= x³ \+ a·x \+ θ̃ EQ-CUSP-1**

## **θ̃ \= (θ\_eff,t − S\_t) / u₀**

x (global activation) and a are dimensionless; u₀ (AU) carries the accumulator’s units, so θ̃ is the dimensionless rescaled threshold (task 44 wording). Machine-checked results (Lean, §25): a \< 0 is **necessary** for bistability (cusp\_unique\_equilibrium), and three distinct equilibria exist **if and only if** 4a³ \+ 27θ̃² \< 0 (cusp\_three\_equilibria\_iff). The folds sit at θ̃ \= ±2(−a/3)^{3/2}. The unignited well vanishes, and the state jumps to the ignited attractor, when

## **ignition: S\_t \> θ\_eff,t \+ 2u₀(−a/3)^{3/2} EQ-CUSP-2**

## **extinction: S\_t \< θ\_eff,t − 2u₀(−a/3)^{3/2}**

The hysteresis width 4u₀(−a/3)^{3/2} is a testable parameter, and the linear gate EQ-IGN-1 is recovered as a → 0⁻. The cusp sign is \+θ̃·x (corpus pattern KC-CUSP-SIGN flags −θ·x). The reduced form of Thermodynamic Grounding §2.2, U \= ¼x⁴ − ½S x² \+ (θ − S)x/u₀, implements discontinuity only by analogy and cannot serve as the gate. None of these results is evidence that humans show hysteresis (claim CL-7, unresolved).

# **10\. Canonical computational pipeline**

The execution order is part of the model: changing it changes results at identical parameters. v1.2 reproduces Mathematical Specification §13 (Table 3\) and adds the refractory step. The proposed-SSOT 17-step pipeline (statistics before standardization, ignition after accumulation, threshold before ignition) is **not adopted**.

## **Table 12\. Canonical Computational Pipeline**

| Step | Operation | Equation |
| :---- | :---- | :---- |
| **1** | Acquire xᵉ\_t, xⁱ\_t | — |
| **2** | Compute signed errors with the previous predictions | EQ-ERR-1 |
| **3** | Standardize against reference statistics that exclude ε\_t | EQ-STD-1 |
| **4** | Compute Π from the separate variance estimate; clamp | EQ-PREC-2 |
| **5** | Apply NE clamp; compute Πᵉ\_eff, Πⁱ\_eff (somatic marker if on); apply β\_DA | EQ-NE-1, EQ-PREC-ACH-1, EQ-PREC-SM-1, EQ-DA-1 |
| **6** | Compute S\_inst from relative gains and excess magnitudes | EQ-DRIVE-1 |
| **7** | Compute θ\_eff (read-out only) | EQ-THEFF-1 |
| **8** | Compute B\_t from the existing S\_t | EQ-IGN-2 |
| **9** | Sample B(t) through the hazard (or the declared trial window) | EQ-HAZARD-1 |
| **10** | Compute C(t), V(t); allostatic step with δ\_reset·B(t); exact decay; floor | EQ-COST-1, EQ-VAL-1, EQ-ALLO-1 |
| **11** | Update r(t) (no-op when δ\_ref \= 0\) | EQ-REF-1 |
| **12** | If B(t) \= 1: broadcast; S ← ρ\_retain·S (and reservoir state); in multi-scale mode G₁ and the reservoir state only | EQ-RESET-1, EQ-RESET-2 |
| **13** | Accumulate S with S\_inst(t) | EQ-LEAK-1 |
| **14** | Update μ, Σ and reference statistics with ε\_t; update predictions | EQ-EMA-1/2, EQ-PRED-1 |
| **15** | B\_prev ← B(t); log inputs, state, parameters, B\_t, B(t), configuration hash | — |

##  **for each timestep t:** **x\_e, x\_i \= acquire()** **eps\_e \= x\_e \- xhat\_e; eps\_i \= x\_i \- xhat\_i** **z\_e, z\_i \= standardize(eps, ref\_stats) \# ref\_stats exclude eps(t)** **Pi\_e \= clip(1/(Sigma\_e \+ eps\_stab)); Pi\_i \= clip(1/(Sigma\_i \+ eps\_stab))** **if abs(gamma\_NE) \* g\_NE \> 0.5: g\_NE \= 0.5 / abs(gamma\_NE)** **Pi\_e\_eff \= clip(g\_ACh \* Pi\_e)** **Pi\_i\_eff \= clip(g\_NE \* Pi\_i \* exp(beta\_SM \* M\_hat)) \# M\_hat \= 0 when off** **z\_i\_eff \= z\_i \+ beta\_DA** **S\_inst \= (Pi\_e\_eff/Pibar\_e)\*(abs(z\_e)-m0) \+ (Pi\_i\_eff/Pibar\_i)\*(abs(z\_i\_eff)-m0)** **theta\_eff \= theta\*(1 \+ gamma\_NE\*g\_NE)\*(1 \- kappa\_up\*lower\_ignited) \+ r \+ beta\_5HT \- u** **B\_prop \= sigmoid(gamma\_sig \* (S \- theta\_eff)) \# uses existing S** **B \= rng.random() \< 1 \- exp(-r\_max \* B\_prop \* dt)** **C \= c1\*S \+ c2\*B\_prev; V \= v1\*abs(z\_e) \+ v2\*abs(z\_i\_eff)** **theta\_new \= theta \+ eta\_theta\*(C \- V) \+ delta\_reset\*B \# only use of delta\_reset** **theta \= max(theta\_floor, theta0 \+ (theta\_new \- theta0)\*exp(-dt/tau\_theta))** **r \= r\*exp(-dt/tau\_ref) \+ delta\_ref\*B \# delta\_ref \= 0 by default** **if B: broadcast(); S \= rho\_retain\*S \# exactly once** **S \= (1 \- lam)\*S \+ lam\*S\_inst** **update\_stats(eps); update\_predictions(eta\_pred, Pi, eps)** **B\_prev \= B; log(state, params, B\_prop, B, config\_hash, seed)** 

The ignition decision at t compares S(t), which integrates errors up to t − 1\. This one-step lag is the price of causal ordering and is negligible for dt ≪ τ\_S. Order: ignition decision, then allostatic update, then decay. A registered protocol that uses another order keeps it and labels the implementation accordingly.

## **10.1 Prohibited implementation shortcuts**

* use the uncentered drive Π\|z\| or a rectified excess;  
* sample Bernoulli(B\_t) per step in place of the hazard;  
* share one estimator between z-scoring and precision, or include ε\_t in its own reference statistics;  
* write θ\_eff, or any of its terms, back into θ;  
* omit threshold mean reversion, or apply δ\_reset, δ\_ref or the retention more than once per event;  
* combine the inverse-variance precision with the hierarchical precision ODE in one simulation;  
* treat a candidate proxy as validated, or report a parameter whose recovery has not passed;  
* clip θ to a floor above θ\_floor \= 0 or to a ceiling presented as a specification quantity (numerical guards are documented as guards).

Results computed under the uncentered drive, per-step Bernoulli sampling, dt \= 0.5 s, τ\_S \= 5 s or a θ floor of 0.1 require a versioned rerun before citation (divergences PD-\* and PV-\*, Appendix C).

# **11\. Model configurations and optional extensions**

Configuration names are reserved; parameter counts are not claimed until the manifest enumerates them (blocker B-05). Each manifest lists every active equation, parameter, default, fit range, initialization, module flag and likelihood, and counts fitted parameters separately from fixed constants, latent states, nuisance parameters and inputs.

## **Table 13\. Model Configurations and Optional Extensions**

| Module | Flag (default) | Equations | Status |
| :---- | :---- | :---- | :---- |
| **Minimal core** | always on | EQ-ERR-1 … EQ-ALLO-1, EQ-RESET-1 | Canonical |
| **Somatic marker** | somatic \= off | EQ-PREC-SM-1 with M̂ ≠ 0, EQ-SM-1 | Canonical |
| **Fast refractory** | δ\_ref \= 0 | EQ-REF-1 | Extension |
| **Biphasic refractory** | off | R5 kernel | Proposed |
| **Urgency** | u\_max \= 0 | EQ-URG-1 | Extension (R7) |
| **Anticipatory cost** | T\_ant \= 0 | EQ-ANT-1 | Proposed |
| **Cross-channel normalization** | additive | EQ-NORM-1 | Extension (R3) |
| **Threshold noise ξ\_θ / stochastic S** | off | EQ-ALLO-C1 with ξ\_θ; stochastic EQ-LEAK-1 | Extension |
| **Valence transform Ψ** | off | EQ-PSI-1, EQ-MS-1 | Extension |
| **Temporal strata** | off | EQ-MS-1 … EQ-MS-4, EQ-PREC-ODE-1 | Extension |
| **Oscillatory gate** | Γ \= 1 | EQ-KUR-1, EQ-KUR-2 | Extension |
| **Reservoir** | w\_res \= 0 | EQ-RES-1, EQ-RES-2 | Extension |
| **Cusp attractor** | off | EQ-CUSP-1, EQ-CUSP-2 | Canonical v1.2 (analysis form) |
| **Free-energy generative update** | off | declared objective | Extension |

## 

## **11.1 Reserved configuration names**

* **CFG-CORE**: minimal core only; hazard sampling; additive channels.  
* **CFG-CORE-R**: CFG-CORE plus the refractory term.  
* **CFG-FULL**: all canonical extensions enabled, each with its frozen parameters.  
* The proposed names CFG-CORE8 and CFG-FULL14 are retired: no configuration claims eight or fourteen free parameters until counted.

## **11.2 Normalized channel interaction (R3, Severity B, default off)**

## **Πᵉ\_norm \= 2·Πᵉ\_rel,eff / (Πᵉ\_rel,eff \+ Πⁱ\_rel,eff) EQ-NORM-1**

## **Πⁱ\_norm \= 2·Πⁱ\_rel,eff / (Πᵉ\_rel,eff \+ Πⁱ\_rel,eff)**

Divisive normalization (Carandini & Heeger, 2012; Ohshiro et al., 2011\) constrains relative gains to a fixed budget; with equal gains it reduces to the core. Under the budget, a rise in interoceptive gain lowers exteroceptive gain: exteroceptive d′ \= 1.61, 1.29, 0.76 for Πⁱ\_norm \= 0.7, 1.0, 1.4. Additive and normalized forms make opposite-signed predictions. Evidence exists on both sides: competition (Al et al., 2020; Salomon et al., 2016\) and facilitation (Park et al., 2014).

**Discriminating test:** within participants, regress exteroceptive d′ and c on pre-stimulus HEP with cardiac phase, alpha power and pupil as covariates. The additive core without coupling predicts a null slope on d′; with coupling, a positive slope only for stimuli with a verified evoked interoceptive response; the normalized form, a negative slope for neutral stimuli. The form is selected before fitting and reported.

# **12\. Multiscale and oscillatory architecture**

## **12.1 Temporal strata**

Five analytical strata ℓ ∈ {0, 1, 2, 3, 4} are sampling points on a continuous cortical timescale gradient, not five discrete compartments. Ignition dynamics are defined for ℓ ≥ 1; Level 0 is reflexive processing outside the access-ignition model.

## **Table 14\. Temporal Strata**

| Level | Approximate domain | Proposed function | Integration / broadcast / recovery |
| :---- | :---- | :---- | :---- |
| **L0** | Brainstem, superior colliculus, spinal cord | Reflexive survival processing | 10–100 ms; outside the ignition model |
| **L1** | Early sensory cortex, pulvinar, posterior parietal | Perceptual access | Integration 100 ms–3 s; broadcast and recovery 300–600 ms |
| **L2** | dlPFC, ACC, frontoparietal networks | Task and working-memory maintenance | Integration 25–30 min (operational band 1–30 min); broadcast 15–25 min; recovery 5–15 min |
| **L3** | mPFC, temporal pole, default-mode systems | Situational, goal and narrative maintenance | Integration hours–days; broadcast hours; recovery 1–4 h |
| **L4** | Hippocampal–PFC and autobiographical systems | Identity and autobiographical continuity | Integration months; broadcast days–weeks; recovery 2–6 weeks |

Level-1 values are anchored to EEG and psychophysics. Values at Levels 2–4 are theoretical commitments with no direct measurement; the Level-2 broadcast band is fixed by the ordering constraint below. These ranges MUST NOT replace individually measured intrinsic timescales.

## **12.2 Geometric spacing and its limitation**

## **τ\_ℓ \= τ₀ · k^ℓ, τ₀ \= 50 ms, k ≈ 133 EQ-GEO-1**

## **Table 15\. Level Timescales Under Geometric Spacing**

| Level | k \= 133 (v1.1, retained) | k \= 126 (proposed SSOT, not adopted) |
| :---- | :---- | :---- |
| **L0** | 50 ms | 50 ms |
| **L1** | 6.65 s | 6.30 s |
| **L2** | 14.74 min | 13.23 min |
| **L3** | 32.68 h | 27.78 h |
| **L4** | 181.1 days | 145.9 days (≈ 19.5% shorter) |

**Known limitation (retained).** Two point values lie outside their bands: 6.65 s exceeds the L1 integration band \[100 ms, 3 s\], and 14.7 min falls below the L2 integration window (though inside its operational band). The level count is boundary-sensitive (k \> 133.3 yields four levels). Neither ratio is empirically validated; the v1.2 resolution is the continuous form below, which keeps the registered H10 test at ℓ \= 2 unchanged.

## **12.3 Continuous gradient (R9)**

## **log τ(h) \= log τ\_min \+ h · log(τ\_max / τ\_min), h ∈ \[0, 1\] EQ-GRAD-1**

τ\_min and τ\_max are estimated from the participant’s own intrinsic-timescale gradient. Empirical anchors: macaque intrinsic spiking timescales 50–350 ms rising from sensory to prefrontal cortex (Murray et al., 2014); human intracranial timescales ≈ 10–50 ms, rising along the sensorimotor-to-association axis, lengthening in working memory and shortening with age (Gao et al., 2020); higher-order regions integrating over seconds or longer (Honey et al., 2012; Raut et al., 2020); a circuit model deriving the gradient from recurrent excitation and inter-areal connectivity (Chaudhuri et al., 2015). These anchor tens of milliseconds to tens of seconds: Level 1 and the lower part of Level 2\. None measures hours, days or months, and none shows discrete levels spaced near 133\. Levels 3–4 are therefore labeled memory-system strata (consolidation and autobiographical continuity; McClelland et al., 1995), Tier 3, until a measurement exists. Timescales are state-dependent, so a fixed τ\_ℓ is an approximation each analysis justifies.

## **12.4 Three timescales per level and the H10 ordering**

* **τ\_int,ℓ**: evidence-integration window;  
* **τ\_ign,ℓ**: broadcast persistence;  
* **τ\_θ,ℓ**: post-ignition threshold recovery (distinct from the single-scale τ\_θ).

Registered ordering (OSF H10, Table 13): τ\_int,ℓ \> τ\_ign,ℓ \> τ\_θ,ℓ for ℓ ≥ 2\. It has a falsifiability asymmetry: testable only by pharmacological dissociation at ℓ ≥ 2 and untestable at Level 1, so it cannot serve as a primary refuter. Committed Level-2 target: the Protocol 4 sustained-vigilance arm, else labeled “deferred: Level 2.” At ℓ \= 3–4 the tabulated bands overlap, so the ordering is a commitment there, not a test.

## **12.5 Hierarchical precision ODE and loop gain**

## **dΠ\_ℓ/dt \= −Π\_ℓ/τ\_Π \+ α\_Π·\|ε\_ℓ\| \+ C\_down·(Π\_{ℓ+1} − Π\_ℓ) \+ C\_up·ψ(z\_{ℓ−1}) EQ-PREC-ODE-1**

## **Π\_ℓ clamped to \[Π\_min, Π\_max\] after each step**

## **ψ(z) \= tanh(γ\_ψ · z), ψ(0) \= 0, monotone, bounded, Lipschitz EQ-PSI-SMALL-1**

## **(C\_down·τ\_Π) · (C\_up·τ\_Π) · γ\_ψ² \< 1 EQ-LOOP-1**

The ODE describes **salience-driven** precision (attentional gain on surprising channels): its drive α\_Π·\|ε\| raises precision with error magnitude, the opposite of the inverse-variance estimate EQ-PREC-2. The two are never combined in one simulation. v1.2 fixes τ\_Π ≥ 1 s (design bound), sets τ\_Π \= max(1 s, τ\_ℓ/10) per level so that dt₀ \= 10 ms meets dt ≤ τ\_Π/10 at every level, and states α\_Π ≥ 0 (α\_Π \= 0 removes the error drive). EQ-LOOP-1 is the only dimensionless form and is canonical; forms without τ\_Π (γ\_ψ² \< 1/(C\_down·C\_up), 1 − C\_down·C\_up·γ\_ψ²) are retired (corpus pattern KC-LOOPGAIN-NO-TAU). Paper 3 v1.2 restates its couplings as dimensionless gains C\_down·τ\_Π ∈ \[0.1, 0.5\] and C\_up·τ\_Π ∈ \[0.05, 0.2\], which keeps γ\_ψ \< 3.16 and so γ\_ψ ∈ \[1, 3\]. The condition remains a **design heuristic** pending a closed-loop linearized derivation: no equation here makes ε\_{ℓ−1} depend on Π\_ℓ.

**Open item PD-LOOP-GAIN (task 35).** Production defaults τ\_Π \= 1000 s, C\_down \= 0.1 s⁻¹, C\_up \= 0.05 s⁻¹, γ\_ψ \= 2 give a loop gain of 2 × 10⁴. Either set τ\_Π in \[1, 7.07) s at the current couplings (for example 5 s, gain 0.5), or keep τ\_Π and scale the couplings to the Paper 3 gains (C\_down \= 0.1/τ\_Π, C\_up \= 0.05/τ\_Π, gain 0.02). Then resolve PD-LOOP-GAIN and move the production pin.

**Conjecture (not proved):** for the autonomous part of the system, a quadratic Lyapunov function V \= Σ\_ℓ\[(Π\_ℓ − Π\_ℓ\*)² \+ (θ\_ℓ − θ\_ℓ\*)²\] satisfies V̇ ≤ −λV with λ ≥ min(1/τ\_Π, 1/τ\_θ)·(1 − loop gain) \> 0, which would give local exponential stability, and input-to-state stability holds under bounded forcing.

## **12.6 Cross-level salience, valence transform and aggregation**

## 

## **S\_inst,ℓ(t) \= Π\_rel,ℓ(t) · \|Ψ(z\_ℓ(t))\|\_ex · Γ\_ℓ(t) EQ-MS-1**

## **S\_global(t) \= Σ\_{ℓ=1}^{4} w\_ℓ S\_inst,ℓ(t) \+ w\_res S\_res(t) EQ-MS-2**

## **Σ w\_ℓ \+ w\_res \= 1, w\_ℓ, w\_res ≥ 0**

## **Ψ(z) \= α⁺ tanh(γ⁺ z) for z ≥ 0; α⁻ tanh(γ⁻ z) for z \< 0 EQ-PSI-1**

## **\|Ψ(z)\|\_ex \= \|Ψ(z)\| − m\_Ψ**

## **S(t) \= Σ\_{ℓ=1}^{4} w\_ℓ · Π\_ℓ^eff(t) · Γ\_ℓ(t) · G\_ℓ(t) \+ w\_res · S\_res(t) EQ-MS-3**

## **(integrate-then-weight)**

## **G\_ℓ(t+1) \= e^{−dt/τ\_ℓ} · G\_ℓ(t) \+ (1 − e^{−dt/τ\_ℓ}) · a\_ℓ(t), a\_ℓ \= \|Ψ(z\_ℓ)\|\_ex (Ψ on), \|z\_ℓ\|\_ex (Ψ off) EQ-MS-5**

Magnitude, not direction, drives ignition: opposite-signed errors do not cancel and threat errors do not suppress ignition; the sign of Ψ is routed to an approach/avoidance read-out that v1.2 does not formalize. \|Ψ(z)\| \< max(α⁺, α⁻) and, with α⁺ \= α⁻ and γ⁺ \= γ⁻, Ψ is odd (Lean: psi\_abs\_lt, psi\_odd\_of\_symmetric). The core \|z\|\_ex is recovered only in the linear regime with equal gains (αγ \= 1, γ\|z\| ≪ 1); an analysis selects one form before fitting. When Ψ is active, the comparison uses the compressed read-out S\_c \= log(1 \+ max(S, 0)) with thresholds on the compressed scale; the integrator state is never overwritten. G\_ℓ is the exact-exponential integrator of the level input a\_ℓ (EQ-MS-5), the excess magnitude that EQ-MS-1 weights: Ψ enters the integrated drive whenever it enters the level salience (author decision 2026-11-29). With Π\_ℓ^eff and Γ\_ℓ held constant, EQ-MS-3 at the integrators’ stationary point equals EQ-MS-2, and it does so only when the integrated input is the input EQ-MS-1 weights (Lean: ms\_stationary\_agree, ms\_stationary\_agree\_iff); otherwise the two coincide only approximately, when Π\_ℓ^eff and Γ\_ℓ vary slowly relative to τ\_ℓ. No second leaky step is applied. m\_Ψ is the stimulus-free mean of \|Ψ(z)\| for standardized errors, the same at every level, so a\_ℓ has a zero null mean at every level, as \|z\_ℓ\|\_ex has with Ψ off. Weights start uniform, are estimated on calibration data by a declared method and are frozen before confirmatory testing; w\_ℓ ∝ k^−ℓ is prohibited. Strata ℓ ≥ 2 act within a trial as a slowly varying θ offset, so all trial-level predictions concern ℓ \= 1\. The multiscale claim is tested out of sample (removing Levels 3–4 must worsen prediction) and through the ordering and long-range-correlation tests.

## **12.7 Hierarchical threshold coupling**

## **θ₀,ℓ(t) \= θ₀,ℓ · \[1 \+ κ\_down · (Π\_{ℓ+1}(t)/Π\_max) · cos(φ̄\_{ℓ+1}(t))\] EQ-MS-4**

## **bounded in \[0.5, 1.5\]·θ₀,ℓ**

κ\_down modulates the **relaxation target** of θ\_ℓ; top-down precision lowers it during the higher level’s excitable phase (cos φ̄ \< 0). κ\_up enters only θ\_eff (EQ-THEFF-1) as bottom-up cascade gating when the lower level has ignited; it is never an assignment to θ\_ℓ. Coupling-constant separation is binding: κ\_down, κ\_up modulate threshold; C\_down, C\_up couple precision; ψ enters precision only. Effective multi-step influences α\_{i,j} \= ∏\_{k=j}^{i−1} κ\_{k,k+1} are descriptive summaries, not free parameters.

## **12.8 Oscillatory synchrony gate**

## **R\_ℓ(t) \= \|Σ\_i exp(iφ\_{ℓ,i}(t))\| / N\_ℓ, Γ\_ℓ(t) \= R\_ℓ(t)² ∈ \[0, 1\] EQ-KUR-1**

## **dφ\_{ℓ,i}/dt \= ω\_{ℓ,i} \+ (K\_ℓ/N\_ℓ) Σ\_j sin(φ\_{ℓ,j} − φ\_{ℓ,i}) EQ-KUR-2**

## **\+ Σ\_{m=ℓ±1} K\_ℓm R\_m sin(φ̄\_m − φ\_{ℓ,i}) \+ ξ\_{ℓ,i}(t)**

Γ\_ℓ \= 1 recovers salience without synchrony gating. R and Γ are not interchangeable (R ≈ 0.7 gives Γ ≈ 0.5). A single phase per level gives Γ ≡ 1 trivially. Post-ignition phase reset: Δφ\_reset \= φ\_pref − φ̄\_ℓ(t) as a common rotation, φ\_pref \= 0 by default. Band-to-level map: theta–gamma PAC indexes gating within Level 1; infraslow (0.01–0.1 Hz) phase modulating theta–alpha amplitude indexes κ₁₂; ultradian modulation of infraslow power indexes κ₂₃. Delta–theta PAC is a Level-1 dynamic marker, not a cross-level index.

# **13\. Reservoir and liquid-network architecture**

## **x(t+1) \= f(W\_res x(t) \+ W\_in zₜ \+ ξ\_t) EQ-RES-1**

## **S\_res(t) \= \[W\_outᵀ x(t)\]₊ EQ-RES-2**

zₜ \= \[zᵉₜ, zⁱ\_eff,t\]ᵀ stacks the standardized errors (Mathematical Specification §10); the observations are xᵉₜ and xⁱₜ, and u(t) denotes urgency only (EQ-URG-1). W\_in and sparse recurrent W\_res are fixed; W\_out is trained by ridge regression on a calibration set and frozen before confirmatory testing, with its training target preregistered. Proposed N ≈ 10³; ρ\_res ∈ \[0.70, 0.95\]; fading-memory timescales ≈ 10 ms to 2 s; τ\_res \= 1/α\_res, with time-varying τ\_res(t) implementing liquid time-constant dynamics. Implementations use heterogeneous time constants; homogeneous-τ results are labeled approximate. Rectification keeps the reservoir from subtracting from S. The effective gain ρ\_eff may transiently approach criticality (ρ\_crit ≈ 1\) around ignition while the fixed spectral radius stays subcritical. A generic reservoir is not automatically a liquid neural network.

Paper 2 proof-of-concept (N \= 500, homogeneous τ; provisional pending N ≥ 1,000): the all-or-none transition is present across ρ\_res ∈ \[0.85, 0.95\] and sharpest at 0.95; sharpness falls monotonically below 0.90; access becomes graded below ρ\_res ≈ 0.80; 0.80–0.85 is unresolved. All-or-none ignition in this model needs ρ\_res ≳ 0.85, and \[0.70, 0.80) is treated as the low-arousal regime pending validation. Prediction: manipulations that shorten fading memory should flatten single-trial ignition statistics. Hysteresis was not observed for ρ\_res ≤ 0.99.

w\_res is optional. If preregistered comparison supports a practically negligible w\_res, the readout leaves the ignition equation and the reservoir stays as substrate (framework falsifier F\_res, Severity B, conditional until its dataset, model and criterion are registered by amendment). Reservoir dynamics cover Levels 0–1 only; Levels 2–4 need machinery beyond its fading-memory ceiling. The proposed-SSOT generic interface EQ-14 (r \= R(r, u; W, τ\_r)) is retained only as a software abstraction over EQ-RES-1/2.

# **14\. Biological and neuromodulatory mapping**

Every association below is a hypothesis, not an exclusive assignment, and requires independent validation with receptor, dose, timing and specificity information.

## **Table 16\. Biological and Neuromodulatory Mapping**

| Modulator | APGI role | Rule | Notes |
| :---- | :---- | :---- | :---- |
| **Acetylcholine (ACh)** | Exteroceptive precision | Πᵉ\_eff \= g\_ACh·Πᵉ | Basal forebrain; Levels 1–2; sharpens sensory SNR under expected uncertainty (Yu & Dayan, 2005). See R4. |
| **Norepinephrine (NE)** | Interoceptive precision and multiplicative threshold scaling | Πⁱ\_eff \= g\_NE·Πⁱ…; θ\_eff \= θ·(1 \+ γ\_NE·g\_NE)… | Both pathways share one clamped g\_NE. No default sign for γ\_NE (R6). Tonic level enters γ\_NE·g\_NE; phasic response enters r(t). |
| **Dopamine (DA)** | Additive bias on interoceptive error | zⁱ\_eff \= zⁱ \+ β\_DA | Never a precision multiplier; non-monotonic salience effect. |
| **Serotonin (5-HT)** | Additive threshold offset, read-out only | θ\_eff \= … \+ β\_5HT | Default 0; sign hypothesis β\_5HT \> 0 (R17, Tier 3). |
| **vmPFC–insula marker** | Somatic-marker gain on Πⁱ | exp(β\_SM·M̂(c,a)) | Measurement EQ-SM-1; awareness rule R15. |

**R4:** Pred 0.B and the ACh assignment (registered in Amendment 2, A2.2, filed December 9, 2026; the noradrenergic arm, option (i), is adopted). OSF Pred 0.B treats a physostigmine-induced HEP increase (≥ 15%, BF₁₀ ≥ 100\) as evidence that HEP indexes interoceptive precision, but the role table routes ACh to exteroceptive precision only, so physostigmine has no route to Πⁱ\_eff. Reconcile by one of: (i) add a noradrenergic arm as the channel-consistent manipulation (atomoxetine is already the Tier-3 fallback of Protocol 5; Bymaster et al., 2002); (ii) restate Pred 0.B as a test of HEP sensitivity to cholinergic gain in general, in which case passing it does not support channel specificity; or (iii) revise the role table so that ACh also modulates the interoceptive channel, with that route stated and tested.

**R6:** NE sign (reporting rule, adopted). v1.1 gave γ\_NE a positive default. During elevated tonic LC discharge, monkeys’ d′ and response threshold both fell, with more responses to non-targets (Aston-Jones & Cohen, 2005). A go/no-go response threshold is not the access threshold, so this does not refute γ\_NE \> 0; it removes the grounds for assuming it. v1.2 sets no default sign, requires a prior symmetric about zero, separates tonic from phasic NE in any protocol that manipulates or indexes NE, and names the adaptive-gain inverted U as a comparator.

**R17:** serotonin sign (Proposed extension, Tier 3). Optogenetic activation of dorsal raphe 5-HT neurons increased mice’s ability to withhold a premature response while waiting several seconds, without appetitive or aversive effect (Fonseca et al., 2015; Miyazaki et al., 2014). Mapped onto the model this is β\_5HT \> 0: a constant criterion shift toward conservative reports that does not scale with θ. The mapping is an analogy from response withholding to access. The proposed-SSOT placement of β\_5HT inside the threshold state is not adopted.

**R15:** somatic marker and awareness (reporting rule). Iowa Gambling Task participants report knowledge of the advantageous strategy at least as reliably as behavior shows it (Maia & McClelland, 2004), so anticipatory autonomic signals there do not establish a nonconscious marker. Any protocol interpreting M̂ as preceding access (Pred 2.C) collects a trial-level knowledge probe and reports whether M̂ leads reportable knowledge. Without the probe, M̂ is an anticipatory autonomic-valuation estimate with no claim about its conscious status.

# **15\. Thermodynamic and information-theoretic bridges**

The bridges link Tier-3 model quantities to Tier-1 energy and Tier-2 information. They are calibration targets, not derivations of APGI, and no framework prediction depends on the value of κ.

## **15.1 Definitions**

## **e\_bit \= E\_event / N\_b \[J/bit\] EQ-BR-1**

## **κ \= e\_bit / \|ΔG\_ATP\| \= N\_ATP,event / N\_event \[ATP/bit\] EQ-BR-2**

## **R\_L \= E\_event / (N\_erase · k\_B · T\_env · ln 2\) \[dimensionless\] EQ-BR-3**

## **E\_L \= k\_B · T\_env · ln 2 \= 2.97 × 10⁻²¹ J at T\_env \= 310 K EQ-LAND-1**

E\_event is incremental energy in a specified region and interval; N\_b is a specified broadcast information count; N\_erase is a count of logically irreversible erasures. These counts are not interchangeable. ΔG\_ATP is energy per molecule (≈ 8.3 × 10⁻²⁰ J at ≈ 50 kJ/mol). R\_L is a consistency check only when an erasure mapping is justified; it is never a falsifier and never a measured neural efficiency. 2.87 × 10⁻²¹ J is the 300 K value and is flagged by corpus pattern KC-LANDAUER-287. κ is a molecule count per bit, never mol ATP/bit (KC-KAPPA-UNITS). The dimensionless “overhead ≈ 1.7 × 10³” is R\_L under a deprecated meaning of κ (corpus pattern KC-KAPPA-OVERHEAD).

## **15.2 Calibration and retirement (Registered, OSF Table 13 H7 and Table 17\)**

* κ has no registered point estimate and no canonical value. The published sensitivity span is 3 × 10³ ATP/bit (whole-neocortex synaptic storage) to 10⁹ ATP/bit (spike coding).  
* Calibration requires event energy and event information under one pre-specified event definition, matched spatiotemporal scope (same network, same window), a registered information estimator and a registered coding convention.  
* A replicated calibrated estimate wholly inside \[10, 10⁴\] ATP/bit is recorded as bridge-consistent; it confirms no APGI claim. κ in (10³, 10⁴\] triggers the requires-explanation review.  
* Calibrated 95% intervals wholly outside \[10, 10⁴\] ATP/bit in ≥ 2 independent datasets or paradigms retire the per-bit bridge, and C\_metabolic is re-specified without a per-bit interpretation.  
* Straddling intervals, single-dataset results and mismatched energy and information legs are indeterminate. Energy measurement alone (PET, ³¹P-MRS, calorimetry) cannot trigger retirement; no BOLD-only value may be reported as calibrated.  
* The rule is inert until both legs exist: ³¹P-MRS or calorimetry at ≤ 300 ms resolution and large-scale multi-electrode event-information estimates are beyond current capacity. Protocol 4 stays the operational Tier-1 metabolic test.

## **15.3 Level of description (R12)**

“Bit” has no fixed meaning until the estimator names its level. Behavioral throughput is ≈ 10 bits/s against ≈ 10⁹ bits/s gathered by the senses (Zheng & Meister, 2025), so a 300 ms ignition window carries ≈ 3 behavioral bits. Whole-brain power is ≈ 20 W. If one ignition claimed only 0.1% of that for 300 ms (6 × 10⁻³ J), it would consume ≈ 7 × 10¹⁶ ATP, so κ\_beh ≈ 2 × 10¹⁶ ATP/bit, more than twelve orders of magnitude above the retirement band under an assumption that favors the band. The band \[10, 10⁴\] matches synapse- and sensory-neuron-level estimates (Laughlin et al., 1998). v1.2 therefore requires:

1. The estimator level (synaptic, population code or behavioral) is fixed and justified before calibration, and κ carries it as a subscript: κ\_syn, κ\_pop, κ\_beh.  
2. The registered retirement band applies to κ\_syn. A separate band for κ\_pop or κ\_beh needs a prospective amendment.  
3. The gap between κ\_syn and κ\_beh is reported as a quantity of interest: the energy a broadcast spends per bit of behaviorally expressed information. It links the bridge to the selectivity argument (energy limits the fraction of neurons active at once; Lennie, 2003; Attwell & Laughlin, 2001).

## **Table 17\. Illustrative Information Denominators**

| Illustrative denominator | Interpretation |
| :---- | :---- |
| **≈ 3 bits per 300 ms window** | Behavioral throughput, ≈ 10 bits/s |
| **20 bits/event** | 40 bits/s × 0.5 s behavioral-bandwidth hypothesis |
| **10⁶ bits** | Scene-content estimate; not erasures |
| **10⁷ operations** | Candidate reset count; irreversibility must be shown |
| **2 × 10¹⁶ bits** | Network-state estimate; not a measured broadcast count |

Thermodynamic normalization of cost, C \= E/E\_ref with E\_ref \> 0 and c\_θ mapping C into threshold modulation (c\_θ \= κ·Δb·λ\_c is an interpretive factorization only), is retained as a proposed empirical coefficient for future calibration. It does not replace EQ-COST-1.

# **16\. Measurement and operationalization**

## **Table 18\. Measurement and Operationalization of Constructs**

| Construct | Candidate observable | Limitation |
| :---- | :---- | :---- |
| **S** | Latent; stimulus evidence and model-derived error | No direct EEG equivalent |
| **θ** | Latent; criterion c and psychometric threshold | Conditional on gain, noise and criterion |
| **B** | Explicit report or a validated no-report bifurcation marker | Report and access can dissociate |
| **Πᵉ** | Stimulus-reliability manipulation; d′ | Separate sensory gain from criterion |
| **Πⁱ** | Heartbeat discrimination d′; HEP as secondary index | HEP is not a direct precision meter (P0 gate) |
| **C** | Incremental metabolic measure or calibrated proxy | Arousal confound |
| **V** | Task-defined expected information value | Separate reward from surprise |
| **NE, ACh, DA, 5-HT** | Pharmacology or proxies (pupil for phasic NE) | Receptor, dose, timing, specificity |
| **M̂(c,a)** | vmPFC BOLD and anticipatory SCR | Knowledge probe needed for awareness claims |
| **Criticality** | Branching ratio, autocorrelation, susceptibility | Nonstationarity; R11 safeguards |
| **Arousal** | HRV/RMSSD, pupil | Nuisance covariate; never a Πⁱ index |

## 

## **16.1 Signal-detection signature of the core (R2)**

The Appendix-A simulation of the canonical loop (trial-window read-out, per-step hazard, τ\_S \= 300 ms, γ\_sig \= 5 (a simulation setting) and r\_max \= 10 s⁻¹ (the OP-V12 design value; γ\_sig \= 7.5 at OP-V12); three further settings give the same pattern) gives three results that fix dependent-variable assignments:

* **Threshold:** raising θ from 0.35 to 0.80 moves criterion c from −0.71 to \+0.70 while d′ stays between 1.17 and 1.30.  
* **Exteroceptive precision:** raising Πᵉ\_rel from 0.7 to 1.4 raises d′ from 0.91 to 1.69; the false-alarm rate stays at 0.33–0.35.  
* **Interoceptive precision (additive core):** raising Πⁱ\_rel from 0.7 to 1.4 leaves exteroceptive d′ (1.31 → 1.24) and c unchanged.

Independent support exists for “θ moves the criterion”: lower pre-stimulus alpha yields a more liberal criterion (Iemi et al., 2017); pre-stimulus power predicts awareness ratings but not accuracy (Benwell et al., 2017\) and biases confidence but not accuracy (Samaha et al., 2017). In one data set, cardiac phase changed d′ (1.59 diastole vs. 1.48 systole) without a criterion difference, while HEP tracked the criterion (Al et al., 2020).

## **Table 19\. Signal-Detection Signatures of the Core Model**

| Claim type | Registered dependent variable |
| :---- | :---- |
| **Exteroceptive precision Πᵉ** | d′ |
| **Interoceptive precision Πⁱ** | d′, under a declared coupling assumption |
| **Threshold θ₀, allostatic shifts, γ\_NE, β\_5HT, r(t), u(t)** | criterion c, or hit and false-alarm rates jointly |

A criterion effect counts toward a threshold claim only with a control that separates perceptual from decisional bias: a criterion-free 2AFC condition, awareness ratings alongside accuracy, or a no-report neural marker. The Protocol 1 rule that demotes a criterion shift without a d′ shift to exploratory is correct for Protocol 1’s precision claims and wrong as a general reading. Changing a registered dependent variable requires a prospective amendment.

## **16.2 Candidate behavioral benchmark: bistable perception (R18)**

ρ\_retain, δ\_reset, τ\_θ and r(t) are weakly constrained by detection data. With two competing contents, each ignition followed by threshold fatigue and recovery yields a sequence of dominance durations. A conforming implementation SHOULD reproduce, with one parameter set, the right-skewed dominance-duration distribution, Levelt’s propositions as revised by Brascamp et al. (2015) and an alternation rate that peaks at equal dominance (Moreno-Bote et al., 2010). Noise-driven attractor models (Moreno-Bote et al., 2007\) are the comparator. The benchmark is exploratory and carries no decision weight; failure means the reset and fatigue terms need revision, not that C1 or C2 fail.

# **17\. Parameter recovery and identifiability**

Before fitting participant data, implementations MUST demonstrate practical recovery on synthetic data generated across the intended parameter range and publish the code and results. Recovery failure is never falsification.

## **Table 20\. Parameter Recovery Standards**

| Standard | Role | Status |
| :---- | :---- | :---- |
| **Pearson r \> 0.85 (recovered vs. true)** | OSF target for the HIGH recovery tier; not yet established for the registered parameters | Registered target |
| **Median range-scaled error \< 20%** | Gates the validity of the decisive model comparison; an ungated comparison is not run. Not a falsifier at any severity. | Registered in Amendment 2 (A2.5) |
| **Failed recovery disposition** | Before data collection, exactly one of: fixed from external measurement; constrained by a stated informative prior; redesignated as requiring auxiliary measurement. Never retained as freely fitted. | Registered in Amendment 2 (A2.5) |

## 

## **17.1 Structural degeneracies and their recovery tests**

## **Table 21\. Structural Degeneracies and Recovery Tests**

| Relationship | Problem | Required handling / test |
| :---- | :---- | :---- |
| **S, θ\_eff** | Only the margin enters the sigmoid; a common offset is unidentified | Anchor S \= 0 at zero prediction error; TC-08a |
| **g\_NE, Πⁱ, exp(β\_SM·M̂)** | Enter only as a product | Manipulate separately or estimate Πⁱ\_eff as a composite; TC-08b |
| **S, θ, τ\_σ** | Joint scale degeneracy: S′ \= aS \+ b, θ′ \= aθ \+ b, γ′ \= γ/a preserve the likelihood | Fix the precision reference numerically; transform every dependent bound; TC-08c |
| **g\_NE × γ\_NE** | NE gain vs. threshold coupling | Declared posterior trade-off; TC-08d |
| **η\_θ × τ\_θ** | Adaptation vs. recovery | Declared posterior trade-off; TC-08e |
| **γ\_sig × Π scale** | Sigmoid vs. precision scaling | Declared posterior trade-off; TC-08f |
| **c₁, v₁, v₂, η\_θ** | C and V both scale with error magnitude; η\_θ\[C − V\] weakly constrained by behavior | Named in the recovery report; TC-08g |
| **c₂ × δ\_reset** | c₂·B(t−1) in C(t) (EQ-COST-1) and δ\_reset·B(t) in EQ-ALLO-1 are the same per-event threshold increment one step apart | Declared trade-off; TC-08g (block c2\_reset of the recovery report) |

**Required diagnostics:** posterior correlations, profile likelihood, simulation-based calibration and out-of-sample prediction. Report failure to identify; do not interpret unidentified parameters biologically.

# **18\. Competing model registry (R13)**

A “serious comparator” is a published, runnable model whose version is locked before fitting, compared on shared observables, data splits and likelihoods, with matched or penalized complexity. Comparison against broad theory labels (GNWT, IIT 4.0, PP/FEP, RPT, graded access) is insufficient, and one proxy implementation cannot falsify a broad theory. Each protocol selects the comparators that apply and reports the rest as not applicable.

## **Table 22\. Competing Model Registry**

| ID | Comparator | Tests |
| :---- | :---- | :---- |
| **CMP-01** | **Predictive global workspace, active inference (Whyte & Smith, 2021\)** | Four-way GNW taxonomy from sensory-likelihood precision; closest formal neighbor |
| **CMP-02** | **Working-memory gating (Whyte et al., 2022\)** | P3b-like responses from report demands |
| **CMP-03** | **Fixed-threshold leaky stochastic accumulator (Schurger et al., 2012\)** | Whether a dynamic threshold earns its parameters |
| **CMP-04** | **Urgency gating (Cisek et al., 2009\)** | Vigilance- and time-modulated comparator |
| **CMP-05** | **Baseline excitability (Iemi et al., 2017\)** | Criterion shift without sensitivity change |
| **CMP-06** | **Adaptive-gain LC model (Nieuwenhuis et al., 2005\)** | Attentional blink and lag-1 sparing |
| **CMP-07** | **Drift diffusion (Ratcliff & McKoon, 2008\)** | Graded evidence accumulation |
| **CMP-08** | **Collapsing decision bounds (Drugowitsch et al., 2012\)** | Normative time-dependent bound |
| **CMP-09** | **Noise-driven attractor model (Moreno-Bote et al., 2007\)** | Bistable perception benchmark (R18) |
| **CMP-10** | **Standard PP and GNWT-only agents (Protocol 2\)** | Framework falsifier F2 (ΔBIC) |
| **CMP-11** | **Graded-accumulation psychometric model (Pred 1.E)** | Weibull k ≈ 2–6 comparator |

Competitor predictions come only from published proponent statements or proponent confirmation, following the Cogitate adversarial-collaboration model.

# **19\. Hypothesis and prediction registry**

This section reproduces the locked registration (osf.io/yk29g, Amendment 1, SRC-OSF Tables 12, 13 and 15). It supersedes the proposed-SSOT hypothesis table, whose protocol assignments were incorrect (it mapped H4 to TMS, H6 to cholinergic pharmacology and H7 to criticality). Wording here is summarized; the OSF text governs every word. Every code Pred \[Protocol\].\[Letter\] denotes exactly one estimand with one decision rule and is never reused.

## 

## **19.1 Falsifiable hypothesis register (OSF Table 12\)**

## **Table 23\. Falsifiable Hypothesis Register**

| H | Pred-ID | Hypothesis | Benchmark | Falsifier | Min n | Severity |
| :---- | :---- | :---- | :---- | :---- | :---- | :---- |
| **H1** | **1.C** | Interoceptive accuracy (continuous) moderates 1.A/1.B | IA × condition on P3b, β\_std ≥ 0.30, α \= 0.0125 | β\_std \< 0.10 with BF₀₁ ≥ 6 | 62 / 48 | B |
| **H2** | **0.A–0.C** | HEP indexes Πⁱ (proxy-validity gate) | r \> 0.35 behavioral; HEP ↑ ≥ 15% cholinergic; aINS r \> 0.30 | ≥ 2 retention criteria unmet → suspend HEP-dependent claims | 115 | A gate |
| **H3** | **1.E** | Psychometric steepness α\_psy ≥ 10 | Sharper than graded comparator (Weibull k ≈ 2–6) | Group α\_psy 95% upper bound \< 5, or graded model wins (ΔAIC \> 10\) | 62 / 48 | A |
| **H4** | **1.F** | Πⁱ predicts detection independent of Πᵉ | Interoceptive d′ predicts visual d′ beyond Πᵉ; HRV covariate | Pooled 95% interval inside \[−√0.02, \+√0.02\] | 62 / 48 | A |
| **H5** | **3.A–3.D** | M̂(c,a) adds incremental ignition variance | vmPFC–insula PPI in foreperiod; collapses without it | Registered EV/PPI and regional-dissociation estimands | 40 / 36 | A |
| **H6** | **4.A** | Metabolic state shifts the threshold | 16-h fast vs. fed: ηₚ² ≥ 0.06, BF₁₀ ≥ 100 | No change, arousal-matched, two labs (Δηₚ² \< 0.02) | 64 / 55 / 48 | A T1-op. |
| **H8** | **MS-H1** | 1/f threshold dynamics; \~3.2 Hz crossover | α\_DFA ≈ 0.85–0.95 (fGn) | α\_DFA \< 0.70 in two datasets (≥ 400 s each), or no crossover | 2 datasets | A must-pass |
| **H9** | **MS-H2** | Discrete spectral shoulders | Shoulders at predicted f\_c | Featureless power law | as H8 | B |
| **H11** | **5.B** | aINS vs. dlPFC TMS double dissociation | aINS ↓ PCI & HEP; dlPFC ↓ PCI only (15–25%) | No dissociation, or HEP-suppressing dlPFC effect (HDI outside ±0.15) | 44 / 36 | A |
| **H12** | **6.A–6.C** | Saddle-node ignition triad | Bistability \+ critical slowing \+ minimal dwell co-occur | Unimodality; AC1 flat (Kendall τ \< 0.20, BF₀₁ ≥ 3\) | 20 / 12 | B (CE) |
| **H13** | **Math Spec §3** | Valence asymmetry α⁺/α⁻ ≠ 1 (Protocol 2 IGT, N \= 80\) | BF₁₀ \> 10 for asymmetric | α⁺/α⁻ in ROPE \[0.95, 1.05\], BF₀₁ ≥ 6 | ≥ 40 | B |
| **H14** | **7.A; 7.G** | DoC joint biomarker; HEP prognosis | ΔR² ≥ 0.05, BCa CI \> 0 (four-group and patient-only) | Joint R² ≤ best univariate with BF₀₁ ≥ 6 | 110 total; 7.G: 80 | B |

## 

## **19.2 Non-falsifiable, conditional or asymmetric commitments (OSF Table 13\)**

## **Table 24\. Non-Falsifiable, Conditional and Asymmetric Commitments**

| H | ID | Commitment | Status |
| :---- | :---- | :---- | :---- |
| **H7** | **Bridge-T1 (κ)** | Energy–information bridge | Conditional calibration target (§15.2) |
| **H10** | **P3 §2** | τ\_int,ℓ \> τ\_ign,ℓ \> τ\_θ,ℓ at ℓ ≥ 2 | Falsifiability asymmetry (§12.4) |
| **H15** | **n/a** | Tier-1 evolutionary / metabolic-selection claim | Non-falsifiable (author-acknowledged); background only |

## 

## **19.3 Master prediction register (OSF Table 15\)**

## **Table 25\. Master Prediction Register**

| Pred | Protocol | Construct | Standard | Severity | HEP-dep. |
| :---- | :---- | :---- | :---- | :---- | :---- |
| **0.A–0.C** | **P0** | HEP proxy validity | r \> 0.35; \+15% cholinergic (BF₁₀ ≥ 100 for 0.B); aINS r \> 0.30 | A gate | defines |
| **1.A–1.B** | **P1** | Attention (1.A) and cardiac-phase (1.B) modulation of detection | A-standard; α \= 0.0125 | A | Yes |
| **1.C** | **P1** | Continuous IA × condition moderation | β\_std ≥ 0.30 | B | Yes |
| **1.D** | **P1** | HEP–P3b coupling beyond arousal | partial r \> 0.40, α \= 0.0125 | A | Yes |
| **1.E** | **P1** | Psychometric steepness | α\_psy ≥ 10 (interval/ΔAIC rule) | A | No |
| **1.F** | **P1** | Trait Πⁱ\_baseline moderates sensitivity | β\_std ≥ 0.36, α \= 0.05 | B | Yes |
| **2.A** | **P2** | Human-matching convergence | 50–80 trials; Mann–Whitney p \< 0.01 | B (CE) | No |
| **2.B** | **P2** | Interoceptive trigger composition | 70–85% interoceptively dominant | B | No |
| **2.C** | **P2** | Marker retrieval leads crossing | negative-lag peak; Kendall τ \> 0.3 | B | No |
| **2.D** | **P2** | β\_SM lesion specificity | permutation p \< 0.01 | B | No |
| **2.E** | **P2** | Parsimony on human IGT (F2) | ΔBIC ≥ 10 vs. each alternative | A framework | No |
| **2.F** | **P2** | Ignition-linked strategy change | descriptive | Exploratory | No |
| **2.G** | **P2** | AC1 computational proxy for 6.C | cannot adjudicate 6.C | Exploratory | No |
| **3.A** | **P3** | Marker incremental ignition variance | ΔR² \> 0.02; vmPFC–insula PPI | A | via 0.C |
| **3.B** | **P3** | vmPFC→aINS vs. vmPFC→pIC PPI | Δr ≥ 0.30 FWE; pIC null BF₀₁ ≥ 6 | A | via 0.C |
| **3.C** | **P3** | Valence- not contrast-specific anticipation | EV p \< 0.05 FWE; contrast p \> 0.20 | B | via 0.C |
| **3.D** | **P3** | No-foreperiod control collapses coupling | p \< 0.05, d \> 0.4 | B | via 0.C |
| **4.A, 4.C** | **P4** | Metabolic threshold shift | ηₚ² ≥ 0.06, α \= 0.0167, BF₁₀ ≥ 100 | A T1-op. | secondary |
| **4.B** | **P4** | Selective P3b suppression | p \< 0.0167; ΔP3b ≥ 1.5 µV | A T1-op. | secondary |
| **5.A–5.C** | **P5** | Causal aINS/dlPFC dissociation | 15–25% PCI reduction | A | Yes (5.B) |
| **5.D** | **P5** | IA × site simple effect at aINS | p \< 0.05, η² \> 0.10 | B | Yes |
| **5.E** | **P5** | dlPFC null-on-HEP equivalence | ROPE d \= ±0.15, BF₀₁ ≥ 6 | B | Yes |
| **6.A–6.C** | **P6** | Saddle-node triad | co-occur near θ | B (CE) | No |
| **6.D** | **P6** | Beta/gamma coherence predicts detection | r\_pb \> 0.40, 200–400 ms | B (CE) | No |
| **6.E** | **P6** | Multi-timescale clustering under Πⁱ | ≥ 3 timescales; BF₁₀ ≥ 100 | B (CE) | No |
| **7.A** | **P7** | Joint PCI \+ HEP incremental prediction | ΔR² ≥ 0.05, CI \> 0, both analyses | B theoretical primary | Yes |
| **7.B** | **P7** | DMN↔PCI vs. DMN↔HEP dissociation | r \> 0.50 and negligible | B secondary | Yes |
| **7.C** | **P7** | Carrier-controlled CO₂ perturbation of PCI | conjunction, one-sided α \= 0.025 each | B secondary | Yes |
| **7.D** | **P7** | Six-month prognosis | ΔR² ≥ 0.05 over clinical baseline | B secondary | Yes |
| **7.E** | **P7** | Infraslow→theta PAC across DoC gradient | J–T p \< 0.05; r ≥ 0.30 | Exploratory | No |
| **7.F** | **P7** | β\_SM modulates workspace content | d \> 0.45 | Exploratory | No |
| **7.G** | **P7** | Baseline HEP → 3-month CRS-R beyond age \+ etiology | LRT p \< 0.048; SESOI ΔR² \= 0.05 | B confirmatory primary (Amendment 1\) | Yes |
| **MS-H1** | **MS** | 1/f dynamics; \~3.2 Hz crossover | α\_DFA 0.85–0.95 | A must-pass | No |
| **MS-H2** | **MS** | Discrete shoulders | count-robust (4 or 6 levels → revise) | B speculative | No |

Any code absent from this register by omission is exploratory; a code carrying a tier in Table 12 or 13 but missing here is an erratum corrected by amendment, not a reclassification. Identity on APGI Verify uses these Prediction Codes and EP protocol IDs; no parallel scheme is introduced.

# **20\. Experimental protocol registry**

All protocols were pre-collection at registration. At registration, ethics approval was pending wherever it is required, and the sponsoring institution and reference number are to be added by a timestamped OSF amendment before enrollment (OSF section 3.4.1). This specification does not establish that any approval, submission or institution record exists. Do not imply approvals, recruitment or results without later dated records. Each protocol declares its model form (core or named extension) and its sampling model (hazard or trial window) before fitting.

## **Table 26\. Experimental Protocol Registry**

| Protocol | Name | Design | Primary purpose |
| :---- | :---- | :---- | :---- |
| **P0** | **HEP Proxy Validation** | Double-blind placebo-controlled pharmacological crossover with concurrent fMRI-EEG | Gate: HEP vs. interoceptive accuracy, pharmacological manipulation with target engagement, and aINS BOLD |
| **P1** | **Cardiac-EEG / Interoceptive Precision Gating** | Within-subject crossover; Bayesian sequential (interims N \= 30, 50, 60; efficacy BF₁₀ ≥ 100; futility BF₁₀ ≤ 1/10 at N \= 50\) | Interoceptive attention, cardiac phase, HEP–P3b, psychometric steepness |
| **P2** | **Somatic-AgentSim** | In-silico factorial simulation with in-vivo IGT calibration | APGI agent vs. registered comparators; F2 |
| **P3** | **Anticipation-fMRI** | Within-subject event-related fMRI | Anticipatory somatic-marker retrieval vs. experienced prediction error (vmPFC, insula) |
| **P4** | **Metabolic-State Crossover** | Block-randomized depletion/repletion; two labs | Metabolic × interoceptive-load effect on threshold |
| **P5** | **Insula-TMS / causal neuromodulation** | Within-subject; Latin-square four-site sessions; ultrasound ranked first; atomoxetine Tier-3 fallback | Insular vs. dlPFC/frontoparietal causal dissociation |
| **P6** | **Ignition-iEEG** | Single-subject intracranial observational | Bimodality, dwell time, critical slowing |
| **P7** | **DoC-Biomarker** | Prospective four-group cohort with follow-up; CCRC vs. auditory vs. sham-gas perturbation | HEP, PCI and joint model vs. consciousness level and recovery |

## 

## **20.1 Registered decision rules**

* **P0:** α \= 0.01 for Pred 0.A; α \= 0.05 and BF₁₀ ≥ 100 for Pred 0.B; α \= 0.05 for 0.C. One failure triggers the targeted decision tree; ≥ 2 failures reclassify all HEP-dependent confirmatory claims (Protocols 1, 5, 7), the 0.C-dependent insula interpretations (P3, P5) and P4 secondary HEP analyses as exploratory. Blocked on R4.  
* **P1:** prespecified thresholds and controls for 1.A–1.F. The interoceptive-gating framework falsifier (R² \< 0.02 under Scenario E on a Fisher-z pool with Σ(nᵢ − 3\) ≥ 190\) is replication-scale and cannot be triggered by P1 alone.  
* **P2:** a small or absent advantage, a missed trial window or a missing interoceptive contribution counts against the computational claim; F2 if ΔBIC ≤ 0\.  
* **P3:** vmPFC anticipation and posterior-insula prediction-error measures must stay dissociable under the specified controls.  
* **P4:** Metabolic × Interoceptive Load interaction; null and arousal-absorption rules decide falsification vs. indeterminacy. Blocked on R8 (below).  
* **P5:** null effects interpreted through target engagement and equivalence rules; feasibility changes need an amendment. Anterior-specificity claims need a posterior-insula control site (R16).  
* **P6:** bimodality, limited intermediate dwell, rising pre-ignition autocorrelation. Failure rejects the bifurcation interpretation, not the minimal threshold account. R11 safeguards apply.  
* **P7:** Pred 7.G is the confirmatory primary after Amendment 1: baseline HEP (250–400 ms post-R, Cz) predicts 3-month CRS-R beyond age and four-level etiology in N \= 80 patients; patients with \< 300 artifact-free heartbeat epochs are excluded; no LOCF; MICE (m \= 50\) sensitivity analysis.

**R8:** scalar threshold vs. selective metabolic prediction (registered in Amendment 2, A2.4, filed December 9, 2026: Pred 4.A re-registered as a uniform conservative criterion shift). Pred 4.A predicts selective threshold elevation for high-interoceptive-load stimuli and counts uniform suppression as a falsifier. A scalar θ cannot produce that selectivity: raising θ from 0.50 to 0.70 changes d′ by −2% (strong stream) and −6% (weak stream) while hit rates fall 16 and 26 points (Appendix A). The core predicts the pattern the registration counts against APGI. Further problems: direction (a larger v₂ under homeostatic deficit lowers θ, as Pred 2.B implies); operationalization (load defined partly by systolic onset confounds Pred 1.B); manipulation strength (ketones replace glucose during prolonged fasting, Owen et al., 1967; short-term fasting has equivocal cognitive effects, Benau et al., 2014; a 16-h fast may not move S\_met). Required: (1) derive the registered direction and selectivity, or re-register a uniform conservative criterion shift with any selectivity carried by written channel-specific terms; (2) add criterion c as a registered DV; (3) turn the glucose and β-hydroxybutyrate check into a gate (failed check → indeterminate) and record β-hydroxybutyrate as a covariate; (4) replace or fully cross cardiac-phase synchronization with load; (5) treat the vigilance arm as fatigue (Wylie et al., 2021; Hagger et al., 2016).

**R11:** critical-slowing safeguards (amendment required to change Pred 6.C). Critical-slowing indicators precede many non-catastrophic transitions (Kéfi et al., 2013); trend statistics have severe error rates (Boettiger & Hastings, 2012); cortex sits slightly subcritical with high baseline autocorrelation (Priesemann et al., 2014; Wilting & Priesemann, 2018), and power laws arise without criticality (Touboul & Destexhe, 2017); time-locking to a leaky accumulator’s crossing creates apparent build-up from noise (Schurger et al., 2012). Safeguards: (1) before unblinding, simulate Pred 6.C under the canonical core (no saddle-node) with the registered window, sampling rate and trial counts; if Kendall τ ≥ 0.40 arises in \> 5% of simulated data sets, report 6.C as exploratory; (2) add the Boettiger–Hastings likelihood comparison of a stationary Ornstein–Uhlenbeck model against a declining-return-rate model, with simulated error rates; (3) report effective independent samples in the 500 ms window after high-gamma smoothing; (4) estimate distance to criticality with the subsampling-invariant estimator (Wilting & Priesemann, 2018\) for baseline and pre-ignition epochs.

**R14:** stimulus offset (Proposed, exploratory). Cogitate reported a general lack of offset ignition against GNWT’s registered prediction (Cogitate Consortium, 2025); proponents reply that offset ignition requires attended offsets (Naccache et al., 2025). APGI’s drive is a prediction error, so an unexpected offset is one. Prediction: offset-locked S and offset-ignition probability rise with offset surprise (precision of the duration expectation) and with the exteroceptive precision of the stream, falling toward zero for predictable durations or task-irrelevant streams. The open Cogitate data (0.5, 1.0, 1.5 s durations) allow a reanalysis, registered as exploratory before the data are examined.

# **21\. Statistical adjudication and falsification**

## **21.1 Discordance scenarios (Registered, OSF Table 14\)**

## **Table 27\. Statistical Discordance Scenarios**

|  | BF₁₀ ≥ 100 | 3 ≤ BF₁₀ \< 100 | 1/6 \< BF₁₀ \< 3 | BF₀₁ ≥ 6 |
| :---- | :---- | :---- | :---- | :---- |
| **p \< α** | A Confirmed | B Tentative (one registered replication) | C Discordant (replication at ≥ 90% power) | C Discordant |
| **p ≥ α** | D Bayesian positive (original \+ one replication) | F Indeterminate | F Indeterminate | E Bayesian falsification (replication at ≥ 90% power) |

* Data failing a protocol’s Data-Admissibility Gate are exploratory and receive no scenario; missing, invalid or failed-quality results are never null evidence.  
* Scenario classification is fixed before unblinding and cannot be revised. Severity is never reclassified after data are seen.  
* The A–F matrix governs only tests with explicit frequentist and Bayesian hypotheses. Pred 1.E follows its interval/model-comparison rule, Pred 5.E its equivalence rule and Pred 7.A its cross-validated incremental rule.  
* Family-wise error: Bonferroni within each protocol. Framework evidence: hierarchical Bayesian meta-analysis with a Benjamini–Yekutieli FDR cross-check at q \= 0.05 over the five protocol-level inputs (P1, P3, P4, P5, P7; P7 input \= Pred 7.G).  
* Sample size is not expanded unless a sequential design and N\_max were registered.

**Status of the SSOT-candidate matrix.** The candidate matrix (A at BF₁₀ ≥ 100, B at 10 ≤ BF₁₀ \< 100, E at BF₁₀ ≤ 1/6) differs from the registered thresholds and is not adopted for any registered prediction. It is retained only as a proposed standard for future registrations.

## **21.2 Framework-level falsifiers (Registered, OSF Table 16\)**

## **Table 28\. Framework-Level Falsifiers**

| ID | Source | Trigger |
| :---- | :---- | :---- |
| **F1** | Scenario E aggregation | Two or more primary protocols independently produce Scenario E results. |
| **F2** | Protocol 2 model comparison | APGI-full achieves no lower BIC than the best alternative (GNWT-only or Standard PP) across all registered P2 datasets: ΔBIC \= BIC\_best alt − BIC\_APGI ≤ 0\. |
| **F\_res** | Reservoir readout | w\_res practically negligible under the registered criterion; readout dropped, substrate retained. Conditional until registered by amendment. |

The SSOT-candidate F1/F2 proposals (replicated core failure; matched-comparator inferiority) and the requirement of independent direct support for C1 and C2 are recorded as **Proposed** for a future amendment. A failure of an auxiliary mechanism does not alone falsify the core. All other valid outcomes are indeterminate; negative findings and deviations are preserved.

## **21.3 Registered psychometric estimand (Pred 1.E)**

* **Estimand**: α\_psy \= shape k of a Weibull psychometric function on linear contrast; lapse free in \[0, 0.05\]; guess fixed at the participant’s catch-trial false-alarm rate.  
* **Confirmed:** population 95% HDI lower bound ≥ 10 and ΔAIC \= AIC\_graded − AIC\_Weibull \> 10\.  
* **Evidence against:** HDI upper bound \< 5, or ΔAIC \< −10.  
* **Indeterminate**: everything else, including conflicting interval and model-comparison results (5 ≤ α\_psy \< 10 triggers replication).  
* Classical contrast-detection fits give k ≈ 3–4, inside the evidence-against region, so this is a strong commitment. α\_psy,log carries no decision weight.

**R10: status of the steepness test (registered in Amendment 2, A2.3, filed December 9, 2026).** Three problems: task level (graded findings come from low-level tasks, dichotomous ones from high-level tasks; Windey et al., 2013; contrast detection is low-level); transducer (k on linear contrast confounds the early nonlinear transducer with any access transition; Nachmias, 1981; Strasburger, 2001); severity (H3 is Severity A while the γ\_sig-to-k bridge carries no decision weight). Amendment options in order of preference: (1) keep Pred 1.E as registered at Severity B and name as the Severity-A test a no-report bifurcation measure (bimodal late sustained activity at ≈ 250–300 ms without a task; Sergent et al., 2021); (2) add a level-of-processing factor on identical stimuli and register the interaction; (3) estimate the transducer from criterion-free 2AFC on the same stimuli and register the excess steepness of yes/no visibility. Amendment 2 (A2.3) adopts option (1): Pred 1.E moves to Severity B and the no-report neural bifurcation test Pred 1.G becomes the Severity-A test.

# **22\. Scientific revisions R1–R18**

The eighteen revisions define the v1.2 specification. Amendment 2 was filed on OSF on December 9, 2026 as an update to registration osf.io/yk29g, which keeps its DOI 10.17605/OSF.IO/YK29G. The registered changes (A2.1 to A2.6, including R4, R8 and R10) govern from that filing; proposed extensions outside it remain unregistered.

## **Table 29\. Scientific Revisions R1–R18**

| ID | Revision | Type | Status |
| :---- | :---- | :---- | :---- |
| **R1** | **Soft-threshold propensity floor** | Derived; reporting rule | Adopted; operating point open (B-13) |
| **R2** | **Signal-detection signature of the core** | Reporting rule | Adopted; conformance fixture TC-15 |
| **R3** | **Additive vs. normalized channel interaction** | Extension (Severity B) | Adopted; additive default |
| **R4** | **Pred 0.B and ACh assignment contradiction** | Registered in Amendment 2 | Open (B-14) |
| **R5** | **Refractory substrate and discriminating test** | Proposed (Severity C) | Recorded |
| **R6** | **NE sign; tonic vs. phasic** | Reporting rule | Adopted |
| **R7** | **Urgency and competing cost mechanisms** | Extension, default off | Adopted; θ\* derivation open |
| **R8** | **Scalar threshold vs. selective metabolic prediction** | Registered in Amendment 2 | Open (B-14) |
| **R9** | **Continuous timescale gradient and anchors** | Reporting rule | Adopted |
| **R10** | **Registered steepness test limitations** | Registered in Amendment 2 | Open (B-14) |
| **R11** | **Critical-slowing safeguards** | Amendment required for 6.C changes | Safeguard 1 MUST run before unblinding |
| **R12** | **Level-dependent thermodynamic cost** | Reporting rule | Adopted |
| **R13** | **Named computational comparators** | Reporting rule | Adopted |
| **R14** | **Stimulus-offset ignition** | Proposed, exploratory | Recorded |
| **R15** | **Somatic-marker estimate and awareness** | Reporting rule | Adopted |
| **R16** | **HEP measurement constraints** | Reporting rule | Adopted |
| **R17** | **Serotonin sign hypothesis** | Proposed extension (Tier 3\) | Recorded; read-out placement retained |
| **R18** | **Bistable perception benchmark** | Exploratory benchmark | Recorded |

# 

# **23\. Disorders-of-consciousness extension**

DoC tests whether interoceptive precision and ignition capacity jointly predict clinical state or recovery. The joint biomarker is the theoretical primary test because APGI asserts both are jointly required; reduction to one biomarker does not test that claim.

## **Table 30\. Disorders-of-Consciousness Extension Components**

| Component | Role | Constraint |
| :---- | :---- | :---- |
| **HEP** | Candidate Πⁱ proxy | Conditional on P0; exploratory under proxy failure |
| **PCI** | Perturbation-evoked complexity / ignition capacity | Registered in Pred 7.A–7.C |
| **CRS-R** | Classification and longitudinal outcome | Pred 7.G primary endpoint at 3 months; 7.D at 6 months |
| **Age and etiology** | Required covariate baseline | Four etiology levels: traumatic, hypoxic-ischemic, vascular, other |
| **Single-marker baselines** | Required comparators | Joint model must beat best univariate model |
| **Aperiodic exponent** | Non-specific candidate | Not an APGI-specific marker alone |
| **Crossover, theta–infraslow coupling** | Multiscale profile extension | Separate validation required (Pred 7.E exploratory) |
| **Anterior/posterior insula control** | Specificity | Required for anterior-specific claims (R16) |
| **Attention control** | Reporting | HEP rises under interoceptive attention (Petzschner et al., 2019\) |

**R16: HEP measurement constraints (adopted).** Low-intensity focused ultrasound to the anterior and to the posterior insula each decreased HEP (Strohman et al., 2024), while low-frequency deep TMS of the anterior insula failed to engage the target (Spagnolo et al., 2019); the registration ranks ultrasound first, and Pred 5.B needs a posterior-insula control site. DoC recordings state how attention was or could not be controlled. In 127 patients, global auditory regularity violations shifted cardiac-cycle phase only in the minimally conscious group, and cardiac markers improved EEG classification (Raimondo et al., 2017); resting-state HEP separated unresponsive wakefulness from minimally conscious patients (n \= 68; 87% validation accuracy, 50% specificity; Candia-Rivera et al., 2021). These support brain–heart measures as markers of residual consciousness and do not test the precision interpretation.

Clinical prediction does not independently prove APGI’s mechanism, and no clinical classifier is validated for diagnosis or treatment. Pred 7.G interpretation is fixed in advance: if the HEP coefficient stays positive with a 95% CI excluding zero after adding baseline severity, it is reported as prognostic beyond baseline severity; otherwise a confirmed 7.G is reported as information shared with the bedside examination.

# **24\. Computational verification and golden vectors**

A release candidate conforms only if every test below passes. Tests merge the v1.1 acceptance criteria with the SSOT-candidate test identifiers. The candidate bound test “S ≥ 0” is replaced by the null-operating-point test, because S is signed in APGI.

## **Table 31\. Computational Verification Tests**

| Test | Requirement |
| :---- | :---- |
| **TC-01 Schema** | All registry records have required fields, unique IDs, valid references and a status. |
| **TC-02 Units** | Every additive term is dimensionally compatible (units.json; AU is its own dimension); time conversions are explicit. |
| **TC-03 Symbols** | Every symbol is defined once with its canonical meaning; no retired symbol appears (§5.1; reserved and retired symbols are listed in symbols.json). |
| **TC-04 Equations** | All implementations compute the same S, θ, θ\_eff, B\_t and state updates within tolerance. |
| **TC-05 Boundary** | B\_t \= 0.5 at S \= θ\_eff; propensity → 0/1 at large margins; the hard-threshold limit is strict. |
| **TC-06 Timestep invariance** | P(≥ 1 ignition in a fixed window) is equal within tolerance across at least two step sizes; per-step Bernoulli(B\_t) is shown not to be dt-invariant. |
| **TC-07 Null operating point** | Under stimulus-free Gaussian input the mean of S\_inst is zero within tolerance; the baseline event rate is reported. |
| **TC-08 Recovery** | Synthetic recovery passes the §17 gate before participant fitting; sub-tests TC-08a–g cover each degeneracy. |
| **TC-09 Sign symmetry** | Equal-magnitude errors of opposite sign contribute equally in the core; Ψ has separate fixtures. |
| **TC-10 Clamps** | Precision never leaves \[Π\_min, Π\_max\] after any modulation; \|γ\_NE\|·g\_NE ≤ 0.5 at every step; the fraction of clamped steps is reported. |
| **TC-11 Read-out** | θ\_eff and each of its terms are never written back to θ. |
| **TC-12 Exactly once** | One ignition applies exactly one δ\_reset, one δ\_ref (if enabled) and one retention. |
| **TC-13 Stability** | dt obeys EQ-STEP-1; overflow, NaN and division-by-zero have defined handling; NaN/Inf rejected. |
| **TC-14 Soft floor (R1)** | γ\_sig·θ₀, σ(−γ\_sig·θ₀) and the stimulus-free event rate are reported for every configuration. |
| **TC-15 SDT signature (R2)** | A θ shift moves c with d′ stable; a Πᵉ shift moves d′ with the false-alarm rate stable (Appendix A pattern). |
| **TC-16 Channel declaration (R3)** | The configuration states additive or normalized form and any coupling assumption. |
| **TC-17 Estimator ordering** | Reference statistics exclude ε\_t; the EMA residual uses the pre-update mean; standardization and precision use separate estimators. |
| **TC-18 Golden vectors** | All vectors pass at rel. tol. 10⁻⁹ and abs. tol. 10⁻¹²; references computed at 50 significant digits (mpmath). |
| **TC-19 Stochastic reproducibility** | Fixed RNG algorithm, streams and seeds; distributional tests across implementations. Seeds alone do not guarantee cross-platform equality. |
| **TC-20 Convergence** | Timestep refinement with weak/strong error as appropriate; hazard invariance. |
| **TC-21 Cross-document drift** | Generated tables match the registry; every threshold, symbol and namespaced criterion code in papers, protocols and code matches its authority; corpus patterns (Appendix C) report zero hits in the release corpus. |
| **TC-22 Lean** | lake build \--wfail passes; every theorem’s axiom list is pinned with \#guard\_msgs; no sorry; no custom axiom. |
| **TC-23 Precondition coverage** | Every registry range lies inside the hypotheses of the theorem that covers it; an unverifiable precondition is an open conflict, not a pass. |
| **TC-24 Production pins** | Pinned apgi-implementation and apgi-validation commits pass test\_production\*.py; every divergence is resolved or strictly xfailed. |
| **TC-25 End-to-end** | Assessment → scoring → storage → analysis with schema and consent checks. |
| **TC-26 Registered fidelity** | Methods, exclusions, thresholds and outcome classifications match the locked OSF record. |

## 

## **24.1 Golden vectors**

verification/python/golden\_vectors.json, generated by make\_golden.py at 50-digit precision, holds 57 vectors in 14 families: ignition\_prob (6), cusp\_V (4), cusp\_equilibria (5), landauer (3), euler\_step (3), decay\_step (4), hazard\_prob (5), leak\_step (4), ne\_clamp (6), threshold\_step (4), psi (4), prec\_eff (4), ema\_update (3), trajectory (2). Each vector records input, configuration, expected output, units, tolerance and source; test\_golden\_vectors.py checks apgi\_ref.py against every one. 

**Required before release (B-10):** add families for hazardProb, leakStep, neClamp, thresholdStep (EQ-ALLO-1), Ψ, precEff, the EMA estimator ordering, and at least one seeded full-pipeline trajectory per configuration (CFG-CORE, CFG-CORE-R), each with its sha256. The golden-vector count is frozen by coverage, not by a fixed minimum.

## **24.2 Reproducibility deliverables**

1. Exact APGI source version and every registered amendment identifier.  
2. Repository URL, immutable release tag, full commit SHA and software license.  
3. Configuration: all parameter values and units, initialization, timestep, clipping rules, optimizer, stopping rules, missing-data behavior.  
4. RNG algorithm and seed for each stochastic run (candidate protocol seeds 10101–70707; Protocol 0 registered separately).  
5. Input schema, transformations, modality windows, preprocessing pipeline and feature definitions.  
6. Synthetic recovery data, code, metrics and pass/fail gate before participant fitting.  
7. Frozen analysis manifest, comparators, held-out split, primary outcomes, exclusions and multiplicity policy.  
8. Data provenance and consent/ethics status; de-identified data or an access plan.  
9. Unit and conformance tests plus golden vectors.  
10. SHA-256 checksums for release payload files and a machine-readable release manifest.

**Reference environment:** Python 3.11 with requirements.lock for apgi-validation CI; Python 3.12 MUST also be tested. Platform matrix and environment lock are recorded in the release manifest.

# **25\. Lean 4 formal verification**

## **Table 32\. Lean 4 Formal Verification Summary**

| Item | Value |
| :---- | :---- |
| **Repository** | [https\://github.com/apgiframework/apgi-lean](https://github.com/apgiframework/apgi-lean) , branch main |
| **Toolchain** | leanprover/lean4:v4.36.0; Mathlib v4.36.0 (lake-manifest pin) |
| **Specification** | version 0.7.0; Apgi/Spec.lean generated from the registry (specification/\*.json) and hash-pinned |
| **Modules** | 10 modules with theorems: Apgi/Core.lean (23); Apgi/Coverage.lean (82); Apgi/Dynamics.lean (27); Apgi/Epistemic.lean (11); Apgi/Extensions.lean (25); Apgi/Identifiability.lean (24); Apgi/Pilot.lean (14); Apgi/Pipeline.lean (27); Apgi/Stability.lean (7); Apgi/Strata.lean (13) |
| **Build** | lake build \--wfail must pass (any sorry or warning fails the build); CI job “Lean” |
| **Axiom audit** | 253 of 253 theorems pinned with \#guard\_msgs; allowed axioms \[propext, Classical.choice, Quot.sound\] or a subset; no sorry, no admit, no axiom declaration |
| **Equations** | 61 of 61 registered equations have at least one Lean theorem |
| **Claims** | 48 (CL-1…CL-48): 1 assumed, 44 proved, 3 unresolved |
| **Requirements** | 44: 1 not-implemented, 3 open, 1 partial, 39 pass |
| **Conformance tests** | TC-01…TC-26: 24 pass, 1 partial, 1 not-implemented |
| **Golden vectors** | 57 in 14 families |
| **Results per run** | verification/reports/verification-report.md (CI artifact) and docs/VERIFICATION-REPORT.md; not frozen in this document |

## 

## **25.1 Design rules**

* generate\_lean.py writes definitions and constants only, never proofs. Hand-written proofs import them, so a specification change breaks a proof loudly.  
* Each theorem links to an equation ID and the registry hash it was proved against, and has a twin Hypothesis property test (test\_twins.py) checking the same statement against apgi\_ref.py at float64 tolerance.  
* CI checks precondition coverage: every registry range must satisfy the hypotheses of the theorem covering it.  
* Traceability: source → parameters.json → Spec.lean → theorem → twin test → apgi\_ref.py → empirical evidence (epistemic-claims.json).

## **25.2 Theorem register**

## **Table 33\. Lean 4 Theorem Register**

| Equation | Theorems | Claim |
| :---- | :---- | :---- |
| **EQ-IGN-1** | ignites\_antitone\_threshold | CL-1, CL-19 |
| **EQ-PREC-1** (D6: deprecated single-channel reduction; superseded by EQ-DRIVE-1 (SSOT prohibits it as a drive)) | ignites\_monotone\_precision | — |
| **EQ-IGN-2** | ignitionProb\_antitone\_threshold; ignitionProb\_at\_threshold; ignitionProb\_tendsto\_one; ignitionProb\_tendsto\_zero; ignitionProb\_shift; ignitionProb\_rescale; propensity\_path\_rescale | CL-1, CL-11, CL-19, CL-43 |
| **EQ-THR-1** (D6: component of EQ-ALLO-1: its outer clamp max(θ\_floor, ·) applied after the update) | clampedUpdate\_floor; operatingRange\_not\_invariant; operatingRange\_invariant\_of\_target | CL-2, CL-3 |
| **EQ-DECAY-1** (D6: component of EQ-ALLO-1: the exact relaxation factor e^{−Δt/τ\_θ}, i.e. EQ-ALLO-1 with zero drive, no reset and the floor not binding) | decayGain\_mem\_Icc; decay\_step\_mem\_Icc | CL-9 |
| **EQ-CUSP-1** | cuspV\_hasDerivAt; cusp\_unique\_equilibrium; cusp\_two\_equilibria\_witness; cusp\_three\_equilibria; cusp\_three\_equilibria\_converse; cusp\_three\_equilibria\_iff; reducedCuspU\_eq\_cuspV; reduced\_cusp\_bistable\_iff; reduced\_cusp\_negative\_equilibrium; reduced\_cusp\_tilt | CL-4, CL-5, CL-7 |
| **EQ-UPD-1** (D6: general convex step x \+ g(u − x) behind EQ-LEAK-1 (g \= λ) and EQ-EMA-1/2 (g \= α\_EMA)) | convex\_update\_mem\_Icc | — |
| **EQ-EULER-1** (D6: forward-Euler discretization of EQ-ALLO-C1 under the step rule EQ-STEP-1; the canonical discrete update uses the exact form EQ-ALLO-1 instead) | euler\_step\_mem\_Icc | CL-6 |
| **EQ-LAND-1** | landauerE\_pos; landauer\_310K\_within\_tolerance; landauer\_300K\_below | CL-8, CL-31 |
| **EQ-LEAK-1** | leakGain\_mem\_Ioo; leak\_step\_mem\_Icc; leak\_two\_steps; retain\_leak\_ge; traj\_S\_le | CL-12, CL-32, CL-42 |
| **EQ-HAZARD-1** | hazardProb\_mem\_Icc; hazard\_survival\_add; hazard\_two\_steps; hazard\_n\_steps; hazardProb\_monotone\_propensity; hazard\_antitone\_threshold; pipeLog\_B\_cases; pipeLog\_B\_eq\_one\_iff; sampler\_volume; pipeLog\_ignition\_measure; hazardLik\_shift; hazardLik\_rescale; hazardLik\_not\_injective | CL-10, CL-11, CL-34, CL-43, CL-46 |
| **EQ-NE-1** | neClamp\_nonneg; neClamp\_bound; neClamp\_of\_le; neFactor\_mem\_Icc; neFactor\_band; neThreshold\_pos; pipeLog\_ne\_bound; traj\_ne\_bound; neClamp\_zero; osf\_ne\_stationary\_shift; osf\_ne\_stationary\_agree\_iff; osf\_ne\_transient\_gap; osf\_ne\_transient\_ne | CL-13, CL-32, CL-47 |
| **EQ-ALLO-1** | decayStep\_monotone; thresholdStep\_floor; thresholdStep\_monotone\_ignition; thresholdStep\_monotone\_drive; decay\_allostatic\_exactly\_once; thresholdStep\_scale; thresholdStep\_eta\_zero; pipeStep\_scaleAllo; traj\_scaleAllo; scaleAllo\_not\_injective; pipeStep\_weights\_eta\_zero; traj\_weights\_eta\_zero | CL-14, CL-20, CL-45 |
| **EQ-PSI-1** | psi\_abs\_lt; psi\_symmetric; psi\_odd\_of\_symmetric | CL-15 |
| **EQ-PREC-SM-1** | precEff\_nonneg; precEff\_monotone\_marker; precClamp\_mem\_Icc; pipeStep\_gain\_product; traj\_gain\_product; gain\_product\_not\_injective; precEff\_one\_eq\_osfSomatic; precEff\_eq\_osfSomatic\_product; precClamp\_eq\_self; a2e53\_agree\_inside\_clamp; a2e53\_product\_inside\_clamp | CL-16, CL-44 |
| **EQ-EXCESS-1** | integral\_Ioi\_mul\_exp\_neg\_half\_sq; integral\_abs\_mul\_exp\_neg\_half\_sq; meanAbsStdNormal\_eq | CL-17, CL-18 |
| **EQ-PREC-REL-1** | precRel\_self; precRel\_mem\_Icc | CL-27 |
| **EQ-DRIVE-1** | driveTerm\_monotone\_iff; driveTerm\_strictAnti\_of\_lt; ignites\_drive\_monotone\_precision; drive\_sign\_symmetric; drive\_zero\_at\_m0; driveTerm\_ge; pipeLog\_Sinst\_ge; driveLower\_nonpos; driveTerm\_le; pipeLog\_Sinst\_le; traj\_S\_mem\_Icc | CL-17, CL-32, CL-41 |
| **EQ-STD-1** | standardize\_at\_mean; standardize\_odd; standardize\_monotone; pipeStep\_reference\_excludes\_current; pipeLog\_estimators\_separate; standardize\_after\_update\_shrinks; traj\_denoms\_pos; standardize\_abs\_le | CL-27, CL-33, CL-40, CL-41 |
| **EQ-EMA-1** | emaVar\_nonneg; emaVar\_at\_mean; pipeStep\_variance\_uses\_preupdate\_mean | CL-27 |
| **EQ-EMA-2** | emaAlpha\_mem\_Ioo; emaMean\_mem\_Icc | CL-27, CL-42 |
| **EQ-PREC-2** | pipeLog\_prec\_mem\_Icc; traj\_prec\_mem\_Icc; precRaw\_le | CL-32, CL-40 |
| **EQ-THEFF-1** | pipeStep\_readout\_noninterference; pipeStep\_theta\_from\_state | CL-20, CL-47 |
| **EQ-RESET-1** | coreStep\_retention\_exactly\_once; pipeStep\_exactly\_once | CL-20 |
| **EQ-REF-1** | coreStep\_refractory\_exactly\_once | CL-20 |
| **EQ-FLOOR-1** | floor\_le\_iff; floor\_le\_one\_percent\_iff; opV12\_floor\_le\_one\_percent; opV12\_baseline\_hazard\_le | CL-28 |
| **EQ-STEP-1** | euler\_step\_mem\_Icc\_of\_stepRule; tauPiLevel\_ge\_one; tauPiLevel\_step\_rule; stepRule\_gain\_le; precStep\_condition\_of\_ssot | CL-28, CL-35, CL-42, CL-48 |
| **EQ-PIPE-1** (D6: the canonical 15-step pipeline of SSOT §10 (a step order, not an equation heading)) | coreStep\_readout\_noninterference; coreStep\_theta\_from\_state; pipeInv\_step; traj\_inv; pipeStep\_decision\_input\_independent; pipeStep\_core; ignitionProb\_strictMono\_S; decideAfterAccumulation\_strictMono\_drive; orders\_differ | CL-20, CL-32, CL-33, CL-41 |
| **EQ-ERR-1** | predError\_self; predError\_antisymm | CL-27 |
| **EQ-PRED-1** | pred\_error\_update; pred\_contraction | CL-22 |
| **EQ-PREC-ACH-1** | precClamp\_mem\_Icc | — |
| **EQ-SM-1** | precClamp\_mem\_Icc | — |
| **EQ-DA-1** | da\_salience\_iff | CL-22 |
| **EQ-ALLO-C1** | alloPath\_hasDerivAt; osfThetaRate\_eq\_allo; osfPath\_hasDerivAt; osfThetaRate\_eq\_zero\_iff; alloPath\_tendsto; allostatic\_two\_step\_event; reset\_cost\_two\_step; reset\_cost\_two\_step\_eq; osf\_cost\_matches\_v12\_iff | CL-29, CL-47 |
| **EQ-ALLO-R1** | alloReduced\_hasDerivAt | CL-29 |
| **EQ-ANT-1** | anticipated\_zero | CL-29 |
| **EQ-COST-1** | costC\_monotone\_ignition; costC\_div | CL-29, CL-45, CL-47 |
| **EQ-VAL-1** | valueV\_nonneg; thresholdStep\_antitone\_value; valueV\_div | CL-29, CL-45, CL-47 |
| **EQ-URG-1** | urgency\_nonneg; urgency\_off; urgency\_monotone | CL-25 |
| **EQ-OBS-1** | hazardProb\_mem\_Icc; hazard\_survival\_add | CL-46 |
| **EQ-OBS-2** | pReport\_mem\_Icc; pReport\_monotone; fisherFin\_nonneg; pushK\_hasDerivAt; fisher\_dpi\_fin; fisher\_dpi\_quad; fisher\_dpi\_unidentified | CL-25, CL-46 |
| **EQ-CUSP-2** | cusp\_discriminant\_iff\_fold; cusp\_monostable\_of\_ignition; cusp\_monostable\_of\_extinction | CL-21 |
| **EQ-NORM-1** | normGain\_budget; normGain\_equal; normGain\_antitone\_other | CL-23 |
| **EQ-GEO-1** | geoTau\_succ; ignition\_levels; L0\_outside\_ignition\_model; idx\_injective; levelTau\_strictMono; levelTau\_values; L1\_point\_outside\_band; L2\_point\_vs\_bands; five\_levels\_boundary; H10Ordering.recovery\_lt\_integration; H10Ordering.silent\_below\_two | CL-25, CL-35, CL-36 |
| **EQ-GRAD-1** | gradTau\_zero; gradTau\_one; gradTau\_monotone | CL-25 |
| **EQ-PREC-ODE-1** | precOdeRate\_strictAnti; precOdeRate\_pure\_decay; osfPrecRate\_decompose; osfPrecRate\_eq\_precOdeRate\_iff; osfPrecRate\_strictAnti; osfPrecRate\_equilibrium; osfPrecEq\_between; precField\_eq\_precOdeRate; precUp\_sub; precField\_contract; precField\_contract\_traj; precPi\_equilibrium\_decay; clampPi\_lipschitz; precStepClamp\_contract; precStep\_condition\_of\_ssot; precUp\_weighted\_sq\_sum; precLevel\_uniform; precLevel\_bounded | CL-26, CL-30, CL-48 |
| **EQ-PSI-SMALL-1** | psiSmall\_zero; psiSmall\_abs\_lt; psiSmall\_odd | CL-25 |
| **EQ-LOOP-1** | loopGain\_lt\_one\_of\_paper3; loopGain\_production\_defaults; loopGain\_scaled\_couplings; lyapunov\_decoupled; precPi\_meets\_conjectured\_rate; precPi\_meets\_conjectured\_rate\_topFree | CL-24, CL-26, CL-37, CL-48 |
| **EQ-MS-1** | msDrive\_sign\_symmetric; msDrive\_gate\_one; msDrive\_gate\_monotone | CL-30 |
| **EQ-MS-2** | msGlobal\_le; msGlobal\_ge | CL-25 |
| **EQ-MS-3** | msGlobal\_le; msGlobal\_ge; msLevelStep\_agg\_of\_common\_rate; msLevelStep\_ne\_singleLeak | — |
| **EQ-MS-4** | msTarget\_band | CL-25 |
| **EQ-MS-5** | msLevelInput\_off; msLevelInput\_on; msLevelStep\_fixed; ms\_stationary\_agree; ms\_stationary\_agree\_iff | — |
| **EQ-RESET-2** | msResetL1\_higher; msAgg\_resetL1; msStepL1\_higher\_indep; msResetAll\_iterate | — |
| **EQ-KUR-1** | kuramotoGate\_mem\_Icc | CL-25 |
| **EQ-KUR-2** | kurRate\_synchronized | CL-30 |
| **EQ-RES-1** | resStep\_abs\_lt | CL-30 |
| **EQ-RES-2** | resReadout\_nonneg | CL-30 |
| **EQ-BR-1** | kappa\_of\_energy; tier\_examples; bridge\_quantities\_cross\_tiers; au\_quantity\_tier3\_only; tier\_exit\_needs\_au\_inverse; calibration\_constant\_au | CL-31, CL-38 |
| **EQ-BR-2** | kappaATP\_nonneg; kappa\_of\_energy; kappa\_dimension; kappa\_single\_never\_retires; kappa\_inert; kappa\_inside\_not\_outside; kappa\_straddle\_not\_outside; kappa\_consistent\_not\_retires | CL-31, CL-39 |
| **EQ-BR-3** | erasureRatio\_ge\_one\_iff | CL-31 |

## 

## **25.3 Claim register**

## **Table 34\. Claim Register**

| Claim | Statement | Status |
| :---- | :---- | :---- |
| **CL-1** | Raising θ cannot make ignition easier at fixed S. | proved |
| **CL-2** | The clamped update preserves the positivity floor θ\_floor (0 AU by default). | proved |
| **CL-3** | The θ₀ band \[0.25, 0.85\] AU is not an invariant of the clamped update for unrestricted targets; it is invariant when targets lie in the band and 0 ≤ g ≤ 1\. Consistent with the Notation Appendix: θₜ may leave the band transiently. | proved |
| **CL-4** | a \< 0 is necessary for cusp bistability (and hence hysteresis). | proved |
| **CL-5** | Three distinct cusp equilibria exist if and only if 4a³ \+ 27θ² \< 0 (which forces a \< 0). | proved |
| **CL-6** | Forward-Euler relaxation stays in bounds when Δt ≤ τ. | proved |
| **CL-7** | APGI’s hysteresis prediction (Innovation 4\) holds in human data. | unresolved |
| **CL-8** | κ (ATP per bit of ignition-event information) has no canonical value; published sensitivity calculations span 3 × 10³ to 10⁹ ATP/bit. | assumed |
| **CL-9** | The exact exponential decay (Math Spec Eq. 32\) keeps θ inside any interval that contains θ and θ₀, for every step dt ≥ 0, with no step-size condition. | proved |
| **CL-10** | The hazard sampler is dt-invariant: n steps of dt have the same survival probability as one step of n·dt, and the per-step probability lies in \[0, 1\] and rises with the propensity Bₜ. | proved |
| **CL-11** | Raising θ cannot raise the per-step ignition probability under the hazard with logistic propensity. | proved |
| **CL-12** | The exact leaky-integrator gain λ \= 1 − exp(−dt/τ\_S) lies in (0, 1\) for dt \> 0; the integrator stays inside any interval containing S and S\_inst and is dt-invariant under constant input. | proved |
| **CL-13** | The NE clamp enforces \|γ\_NE\|·g\_NE ≤ 0.5 for either sign of γ\_NE, keeps 1 \+ γ\_NE·g\_NE in \[0.5, 1.5\], and so never drives a positive threshold to zero. | proved |
| **CL-14** | The canonical threshold step (Eq. 26, exact decay, floor) respects θ\_floor; with δ\_reset ≥ 0 an ignition never lowers the next threshold, and with η\_θ ≥ 0 a larger C − V never lowers it. | proved |
| **CL-15** | Ψ(z) is strictly bounded by max(α⁺, α⁻); with α⁺ \= α⁻ and γ⁺ \= γ⁻ it reduces to α·tanh(γ·z), which is odd. | proved |
| **CL-16** | With β\_SM ≥ 0, Πⁱ\_eff is non-negative and non-decreasing in M̂(c,a); the hard clamp keeps it in \[Π\_min, Π\_max\]. | proved |
| **CL-17** | The canonical drive Π\_rel·(\|z\| − m₀) is monotone in Π\_rel if and only if \|z\| ≥ m₀; below m₀ it is strictly decreasing, so more precision on a smaller-than-expected error makes ignition harder. Equal-magnitude errors of opposite sign contribute equally. | proved |
| **CL-18** | m₀ \= E\|z\| \= √(2/π) for a standard normal z (∫\|x\|e^{−x²/2}dx \= 2). | proved |
| **CL-19** | Bₜ \= 1/2 at S \= θ\_eff for every γ\_sig; as γ\_sig → ∞ the propensity tends to 1 above and 0 below threshold, recovering the strict hard threshold. | proved |
| **CL-20** | In the canonical step, θ\_eff enters the successor state only through the sampled event B(t); the next θ is computed from the state θ; one ignition adds exactly one δ\_reset (decayed once), one δ\_ref and one retention. | proved |
| **CL-21** | For a \< 0, three cusp equilibria exist iff \|θ̃\| \< 2(−a/3)^{3/2}; past the ignition or extinction fold the system is monostable. | proved |
| **CL-22** | The learning rule contracts the prediction error for 0 \< η\_pred·Π \< 2; the dopamine bias raises salience exactly while zⁱ \> −β\_DA/2. | proved |
| **CL-23** | Divisive normalization keeps a budget of 2, reduces to the core at equal gains, and lowers exteroceptive gain when interoceptive gain rises. | proved |
| **CL-24** | Inside the Paper 3 dimensionless gains (C\_down·τ\_Π ≤ 0.5, C\_up·τ\_Π ≤ 0.2) and γ\_ψ ≤ 3 the loop gain is below 1; the former production defaults give 2 × 10⁴ and the adopted scaled couplings give 0.02. This is a design heuristic, not a stability proof. | proved |
| **CL-25** | Urgency is non-negative, non-decreasing and vanishes at u\_max \= 0; P(report) lies in \[g, 1 − λ\_lapse\] and rises with P(hit); the geometric and continuous timescale forms hit their endpoints and are monotone; ψ is bounded and odd; Γ \= R² ∈ \[0, 1\]; aggregation stays between the extreme level drives; the hierarchical target stays in \[0.5, 1.5\]·θ₀,ℓ. | proved |
| **CL-26** | Lyapunov conjecture (SSOT §12.5): V \= Σ\_ℓ\[(Π\_ℓ − Π\_ℓ*)² \+ (θ\_ℓ − θ\_ℓ*)²\] satisfies V̇ ≤ −λV with λ ≥ min(1/τ\_Π, 1/τ\_θ)·(1 − loop gain). Not proved; needs the closed-loop linearization. | unresolved |
| **CL-27** | Estimator rules: ε is antisymmetric and vanishes at x̂ \= x; z vanishes at μ\_ref, is odd about it and monotone in ε; α\_EMA ∈ (0, 1); the EMA mean stays between μ and ε; the variance stays non-negative and only shrinks for a sample at the mean (mean-centered, not E\[ε²\]); Π\_rel \= 1 at Π̄ and inherits the clamp scaled by 1/Π̄. | proved |
| **CL-28** | The soft floor σ(−γ\_sig·θ\_eff) is ≤ ε iff γ\_sig·θ\_eff ≥ log(1/ε − 1), so a floor ≤ 0.01 needs γ\_sig·θ\_eff ≥ log 99; the step rule dt ≤ τ/10 implies the forward-Euler bound. | proved |
| **CL-29** | Between events the continuous threshold form (and its reduced measurable form) is solved by θ\* \+ (θ(0) − θ*)e^{−t/τ} with θ* \= θ₀ \+ τ·D; T\_ant \= 0 recovers the reactive cost; V ≥ 0, C is monotone in the previous ignition, and more information value never raises the next threshold. | proved |
| **CL-30** | The precision-ODE rate is strictly decreasing in Π\_ℓ and reduces to pure decay without drive or coupling; level salience is sign-symmetric under the symmetric Ψ and monotone in the gate; a synchronized Kuramoto level drifts at ω; the tanh reservoir state is bounded and its readout is non-negative. | proved |
| **CL-31** | E\_L(310 K) \= k\_B·310·ln 2 lies within 0.5% of 2.97 × 10⁻²¹ J, and the 300 K value is below 2.88 × 10⁻²¹ J; κ \= E\_event/(N\_b·\|ΔG\_ATP\|) ≥ 0; R\_L ≥ 1 iff E\_event ≥ N\_erase·E\_L. These are unit and arithmetic facts, not measurements of neural efficiency. | proved |
| **CL-32** | Along every trajectory of the canonical 15-step pipeline, for every input sequence and every sequence of uniform draws, Σ ≥ 0 in both channels, θ ≥ θ\_floor, r ≥ 0, B\_prev ∈ {0, 1}, S ≥ −m₀·(Π\_max/Π̄ᵉ \+ Π\_max/Π̄ⁱ), every precision stays in \[Π\_min, Π\_max\] and \|γ\_NE\|·g\_NE ≤ 0.5 (any reference estimator; admissible parameters). An upper bound on S holds only under an explicit bound on S\_inst. | proved |
| **CL-33** | The ignition decision at t (B\_t and B(t)) does not depend on the inputs at t; under the rejected 17-step order ‘ignition after accumulation’ it depends strictly on the current drive, and ‘statistics before standardization’ shrinks z by (1 − α). The canonical and rejected orders are therefore not equivalent. | proved |
| **CL-34** | With a uniform draw on \[0, 1\], the pipeline’s sampled event has probability 1 − exp(−r\_max·B\_t·dt) (EQ-HAZARD-1). | proved |
| **CL-35** | Level 0 lies outside the ignition model; at τ₀ \= 50 ms and k \= 133 the L1 point value 6.65 s lies above the L1 band \[0.1, 3\] s and the L2 point value 14.74 min lies below the L2 integration window \[25, 30\] min but inside the operational band \[1, 30\] min; five levels fit the 50 ms – 6 month span at k \= 133 and not at k \= 134; τ\_Π \= max(1 s, τ\_ℓ/10) meets dt₀ \= 10 ms ≤ τ\_Π/10 on every level. | proved |
| **CL-36** | OSF H10: τ\_int,ℓ \> τ\_ign,ℓ \> τ\_θ,ℓ for ℓ ≥ 2\. A registered empirical hypothesis, stated in Lean as the hypothesis Apgi.H10Ordering and never proved; it constrains nothing at L0–L1 (Apgi.H10Ordering.silent\_below\_two). | unresolved |
| **CL-37** | The §12.5 Lyapunov bound V̇ ≤ −min(1/τ\_Π, 1/τ\_θ)·(1 − loop gain)·V holds in the decoupled limit (zero coupling, zero forcing, loop gain 0). The coupled conjecture remains CL-26. | proved |
| **CL-38** | A quantity that carries AU is Tier 3 only; multiplying it by any constant free of AU⁻¹ keeps it out of Tiers 1–2, so a Tier-3 bridge needs a registered calibration constant with an AU⁻¹ factor (units.json registers none). κ and e\_bit are bridge quantities that belong to no single tier. | proved |
| **CL-39** | The registered κ calibration rule never retires the bridge on one dataset, is inert with no calibrated estimate, never counts a straddling interval, and cannot return both bridge-consistent and retired on the same data. | proved |
| **CL-40** | Division by zero cannot occur in the canonical step: with ε\_stab \> 0 and a nonnegative reference spread, every denominator (σ\_ref \+ ε\_stab, Σ \+ ε\_stab, both channels) is positive along every trajectory, for every input and draw sequence. | proved |
| **CL-41** | The drive is bounded above by Π\_max/Π̄ᵉ·\|εᵉ − μᵉ\_ref\|/ε\_stab \+ Π\_max/Π̄ⁱ·(\|εⁱ − μⁱ\_ref\|/ε\_stab \+ \|β\_DA\|); with the unconditional floor, S stays in \[L, U\] on every trajectory whose errors keep that bound at most U. | proved |
| **CL-42** | EQ-STEP-1 (dt ≤ τ/10) bounds every per-step gain 1 − exp(−dt/τ), the leak λ and α\_EMA alike, by 1/10. | proved |
| **CL-43** | TC-08a and TC-08c: a common offset of S and θ\_eff, and the joint rescaling S′ \= aS \+ b, θ′ \= aθ \+ b, γ′ \= γ/a (a ≠ 0), leave the event-sequence likelihood unchanged; (γ\_sig, S, θ) is not identifiable from event data unless the scale is fixed. | proved |
| **CL-44** | TC-08b: with γ\_NE \= 0, g\_NE, β\_SM and M̂ enter the whole pipeline only through g\_NE·exp(β\_SM·M̂); distinct settings with the same product give identical trajectories for every input and draw sequence. | proved |
| **CL-45** | TC-08g: EQ-ALLO-1 sees η\_θ and the cost and value weights c₁, c₂, v₁, v₂ only through the products η\_θ·c₁, η\_θ·c₂, η\_θ·v₁, η\_θ·v₂: scaling η\_θ by a ≠ 0 and the four weights by 1/a gives the identical trajectory for every input and draw sequence, and with η\_θ \= 0 the weights do not enter at all. | proved |
| **CL-46** | Recovery bound used by the full-pipeline study (task 62b): a behavioral report (EQ-OBS-1/2) is a parameter-free randomized function of the every-step event sequence B(t), so the Fisher information it carries about any pipeline parameter is at most that of B(t) (data-processing inequality for Fisher information). A parameter unidentified from B(t) is therefore unidentified from reports. Proved for finite outcome sets (every finite-horizon B(t) sequence; the binary report of EQ-OBS-2), for a kernel that does not depend on the parameter (r\_max, g and λ\_lapse held fixed) and a family in which every sequence has probability \> 0, in every direction of parameter space (Loewner order). | proved |
| **CL-47** | A2-E52: between events with NE off, the registered OSF §1.5 threshold rate is EQ-ALLO-C1 under c\_θ·C \= η\_θ·c₂·B(t−1) and Δ\_info·V\_info \= η\_θ·V; with the floor inactive, the registered per-event increment c\_θ reproduces the v1.2 pair δ\_reset·B(t), η\_θ·c₂·B(t−1) from the second step after the event exactly when c\_θ \= e^{−dt/τ\_θ}·δ\_reset \+ η\_θ·c₂; the additive NE rate and the multiplicative read-out give the same stationary threshold exactly when τ\_θ·γ\_NE^θ·NE \= θ\*·γ\_NE·g\_NE and then differ at every finite time after NE onset by τ\_θ·k·e^{−t/τ\_θ}. Mathematics of the mapping only; it says nothing about which form describes the brain. | proved |
| **CL-48** | EQ-PREC-ODE-1 as the SSOT states it is open loop: no SSOT equation makes ε\_ℓ or z\_{ℓ−1} depend on Π (SSOT §12.5; EQ-STD-1), so α\_Π\|ε\_ℓ\| \+ C\_up·ψ(z\_{ℓ−1}) is an input. Unclamped, with per-level τ\_Π,ℓ and C\_down,ℓ ≥ 0 and the top level coupled to an exogenous input or uncoupled (the SSOT does not say which), two solutions driven by the same inputs satisfy W(t) ≤ W(0)·e^{−2λt}, W \= Σ\_ℓ(Π\_ℓ − Π′\_ℓ)², whenever λ ≤ 1/τ\_Π,ℓ \+ (C\_down,ℓ − C\_down,ℓ−1)/2 at every level (C\_down,−1 \= 0); with constant inputs a solution approaches an equilibrium Π\* at that rate. With one τ\_Π and one C\_down this gives λ \= 1/τ\_Π for every C\_down ≥ 0 when the top input is exogenous, so the precision part of the §12.5 bound holds at every loop gain G ≥ 0 and EQ-LOOP-1 plays no role in it, and λ \= 1/τ\_Π − C\_down/2 when the top level is uncoupled, which meets the §12.5 rate when C\_down·τ\_Π ≤ 1/2. One forward-Euler step followed by the clamp brings each level’s difference within (1 − dt/τ\_Π,ℓ)·max\_k\|Π\_k − Π′\_k\| whenever dt·(1/τ\_Π,ℓ \+ C\_down,ℓ) ≤ 1, which dt ≤ τ\_Π,ℓ/10 and C\_down,ℓ·τ\_Π,ℓ ≤ 1/2 give at every level, the registered per-level setting included (the SSOT fixes the step rule and the clamp, not the integrator). Says nothing about θ or a closed loop (CL-26). | proved |

## 

## **25.4 Scope and next targets**

Formal verification establishes bounds, monotonicity, invariance and conditional properties of definitions. It cannot establish a physical bridge, empirical validity, or full L0–L4 stability without explicit assumptions and proofs.

**Open targets (from the claim register):** CL-7 (unresolved); CL-8 (assumed); CL-26 (unresolved); CL-36 (unresolved). Every other claim is proved in Lean; a proved claim establishes a consequence of the definitions, never that APGI describes the brain. 

# 

# **26\. APGI Verify: the public verification record**

APGI Verify (verify.apgiframework.com; repository apgi-verify; records CC BY 4.0) publishes every claim, prediction and verification result as a versioned public record. Central principle: do not ask researchers to believe APGI; give them the instruments to test it. The site displays canonical content but never owns it: every equation, threshold, identifier and prediction is generated at build time from the authorities, and a hand-edited copy is a build failure.

## 

## **26.1 Six verification layers**

## **Table 35\. APGI Verification Layers**

| Layer | Question | Checked by |
| :---- | :---- | :---- |
| **1 Mathematical** | Do conclusions follow from assumptions? | Lean 4 build |
| **2 Computational** | Does code implement the equations? | Tests and golden vectors (§24) |
| **3 Measurement (bridge)** | Can Π, zⁱ, θ and other model quantities be operationalized and estimated? | Bridge-assumption claims with falsifiers; identifiability (§16–§17) |
| **4 Scientific** | Does published evidence support each mechanism? | Structured evidence review with a second coder |
| **5 Empirical** | Do registered observations match predictions? | Protocols against OSF-registered predictions |
| **6 Comparative** | Does APGI predict any outcome that differs from a competitor? | Divergent predictions confirmed by proponents |

A pass on one layer never upgrades another. The measurement layer carries the most weight: if a parameter cannot be pinned down from observations, any failed prediction can be rescued by refitting it. Coverage is not correctness, and the dashboard says so beside every coverage figure.

## 

## **26.2 Statuses and independence rules**

* Machine-checked: set by CI only (Lean build or test suite), with commit hash and \#print axioms output.  
* Unresolved: default for every new claim or challenge; anyone, including an agent, may set it.  
* Supported / Contradicted / Inconclusive: evidence and empirical results only; requires a named reviewer who is not the record’s author.  
* Confirmed / Rejected counterexample: named reviewer plus a reproducible artifact.  
* Revision required and Retired (research graveyard; never deleted).  
* An LLM agent never reviews another agent’s output; agent output stays Unresolved until a human signs it off.  
* A citation enters review only after its DOI resolves through Crossref and its title matches.  
* Evidence classification uses two independent coders, with Cohen’s κ published per batch.  
* OSF-frozen predictions are never edited; a change creates a linked new version with its reason.  
* The homepage states that the framework’s author runs the platform and lists external reviewers.

## 

## **26.3 MVP (ship gate: OSF registration DOI in the repository)**

* Prediction registry: one page per Prediction Code (§19.3) with wording, EP ID, mechanism, falsifier, thresholds rendered from falsification\_thresholds.py, statistical test, OSF link and timestamp, status (all “untested” at launch).  
* Claims registry: one page per claim from Papers 1–4, typed as axiom, definition, derived proposition, bridge assumption, empirical hypothesis or observation, with dependencies and scope language copied verbatim.  
* Consistency and drift CI: thresholds, symbols and namespaced criterion codes (VP4.P5, never P5) across papers, protocols and code; publishes the discrepancy list seeded from the 17 catalogued items and the corpus patterns of Appendix C.  
* Formal status panel: per theorem, statement, linked claim, build result, sorry count, \#print axioms output and commit; any theorem depending on an APGI-added axiom is flagged.  
* Definition of done: every Prediction Code has a page; every threshold traces to falsification\_thresholds.py; CI fails on an injected drift; the site builds from a clean clone with one command; a Zenodo DOI is minted. Estimated effort 60–90 hours. No aggregate score, no “% verified”, no percentage without numerator and denominator, no synthetic numbers at launch.

Later phases open only at scientific gates, not calendar dates; identifiability analysis moves to Phase B; agents wait for Phase D. Deferred until the first dataset: MCP server and agent API, live feed, generated digests, clinical and artificial-system integrations, ablation laboratory, educational modules and leaderboards.

# **27\. Evidence, citation and empirical data governance**

## 

## **27.1 Claim-level evidence records**

Each claim record holds the exact claim, citation DOI (Crossref-verified), study design, population, endpoint, effect and uncertainty, directness, limitations, evidence grade (E0–E5), inclusion decision, coder A and coder B classifications, adjudicated class and retraction-check date. Established background does not validate APGI predictions: Landauer (1961, doi:10.1147/rd.53.0183), Dehaene and Changeux (2011, doi:10.1016/j.neuron.2011.03.018) and Friston (2010, doi:10.1038/nrn2787) are background references, not APGI evidence. The full claim-level bibliography is generated from APGI-References.bib; Naccache et al. (2025) is in APGI-References.bib (B-18 closed).

## **27.2 Study and data records**

Each study record holds registration ID, ethics approval, consent version, dataset hash, access permissions, analysis commit, exclusions, deviations, results and replication status. Identifiers are kept separate from research data; only permitted de-identified data are published; retention and deletion policies are recorded. Deviations are logged within 72 hours on the GitHub issue tracker with labels \[protocol-ID\], \[severity: minor/major/critical\] and \[classification-impact: yes/no\]; later entries require notification of the ethics committee (and the DSMB for Protocol 7). The pre-existing internal pilot Cardiac-EEG dataset (OSF Appendix C) serves only its prespecified calibration purposes and enters no confirmatory test.

**Licensing**: manuscripts and records CC BY 4.0; software under its repository license; data under its consent-compatible access terms. The three are recorded separately in the release manifest.

# **28\. Machine-readable registry architecture**

The registry lives in apgi-lean/specification as JSON validated by schema; this document and the Notation Appendix tables are generated views. The SSOT candidate’s YAML layout maps onto JSON files as follows.

## **Table 36\. Machine-Readable Registry Files**

| File | Content | Status |
| :---- | :---- | :---- |
| **parameters.json** | Values, units, ranges, roles, source IDs, evidence quotes | Exists (schema apgi-parameters/2) |
| **equations.json** | Equation IDs → Lean theorems → Python functions → tests; preconditions | Exists |
| **units.json** | Base dimensions time, energy, bit, au, temperature, amount, atp | Exists |
| **epistemic-claims.json** | CL-\* claims with proved/tested/assumed/empirical/unresolved status | Exists |
| **source-manifest.json** | Sources, sha256 pins, precedence, retired sources | Exists |
| **known-conflicts.json** | KC-\* conflicts, corpus patterns, production divergences | Exists |
| **symbols.json** | Symbol registry, reserved and retired symbols (§5) | To add (B-09) |
| **configurations.json** | CFG-\* manifests with counted parameters | To add (B-05) |
| **revisions.json** | R1–R18 records with status and required action | To add |
| **hypotheses.json, protocols.json** | Generated from the OSF record; never hand-edited | To add |
| **observables.json, bridges.json** | Measurement and bridge assumptions with falsifiers | To add |
| **evidence.json, dependencies.json, validation.json** | Claim evidence, dependency graph, test IDs | To add |

Each record carries: id, revision, status, definition, units, value or expression, scope, source\_id and locator, dependencies, evidence\_status, validation\_ids, owner, approval\_date, supersedes and change\_reason. A null value requires an explicit unresolved reason. CI enforces typed units and referential integrity and rejects a release build with an unresolved required record.

Generation flow: registry → Spec.lean, Notation tables, this SSOT view, falsification\_thresholds.py checks, APGI Verify pages and implementation configs.

# 

# **29\. Release management and change control**

## 

## **29.1 Change flow**

Propose change → impact analysis → scientific review → implementation and tests → regenerate documents → cross-document audit → approve manifest → immutable Git tag → archive DOI → prospective OSF amendment where needed. 

SHA-256 is recorded for every generated file. Patch releases fix non-semantic defects; minor releases add compatible features; major releases change scientific or API contracts. Any change to a registered analysis needs separate prospective handling regardless of version number. After any registry edit: re-extract sources, regenerate Spec.lean, lake build \--wfail, check\_consistency.py, pytest against the pinned production commits, then commit.

# **30\. Known limitations, open questions and release blockers**

## 

## **30.1 Release-blocker register**

## **Table 37\. Release-Blocker Register**

| ID | Blocker | Closure evidence | Status |
| :---- | :---- | :---- | :---- |
| **B-01** | **θ scale, bounds, baseline, normalization** | Band \[0.25, 0.85\] AU, default 0.35, floor 0 (KC-THETA-ROLE) | Closed |
| **B-02** | **κ units and bridge definitions** | units.json atp dimension; no canonical value | Closed (calibration inert by design) |
| **B-03** | **Equation definitions, excess operator, relative precision** | forms restored; Appendix B | Closed |
| **B-04** | **Ignition semantics and timestep behavior** | EQ-HAZARD-1; CL-10 | Closed |
| **B-05** | **Configuration manifests with counted parameters** | configurations.json | Closed |
| **B-06** | **L1 scale/range conflict** | Continuous gradient (R9) | Closed |
| **B-07** | **Hypothesis register verified against locked OSF PDF** | Second-reader sign-off | Open (author: second-reader sign-off waived 2026-12-09; not performed) |
| **B-08** | **C1/C2 adjudication; F1/F2** | Registered rules govern | Closed |
| **B-09** | **Registry completeness** | Add “add to registry” parameters and new EQ IDs | Closed |
| **B-10** | **Golden-vector coverage** | New families | Closed |
| **B-11** | **Administrative records** | v1.2 DOI, release tag, software licenses, manifest | Open (author: v1.2 tag v1.2; Zenodo version [https\://doi.org/10.5281/zenodo.25024109](https://doi.org/10.5281/zenodo.25024109) assigned) |
| **B-12** | **PD-LOOP-GAIN** | Author choice of τ\_Π or couplings (task 35\) | Closed |
| **B-13** | **Operating point and r\_max** | Declared θ₀, γ\_sig and r\_max design value with reported floor and baseline rate (single-level and multi-scale); the r\_max fit is an estimation task for the first data that identify the stimulus-free event rate, not a release condition | Closed (declared operating point; r\_max stays a design value until fitted to data) |
| **B-14** | **OSF Amendment 2** | R4 (before P0), R10 (before P1 steepness), R8 (before P4), the A2.6 data-admissibility errata (before P4 and P6), recovery readings | Open (author: filed on OSF, osf.io/yk29g, 2026-12-09; closes when the Amendment 2 filing record and digest are entered in the release manifest) |
| **B-15** | **Reproducible CI report** | apgi-lean main shows 4 jobs green and 7 of 7 criteria (task 43\) | Closed |
| **B-16** | **Corpus hygiene for publication** | Tasks 22 (κ overhead), 23 (file names), 44 (θ̃ wording), 25 (re-hash and re-source) | Open (author: task 25 at the v1.2 release, by release\_repin.py; tasks 22, 23 and 44 done) |
| **B-17** | **Independent review** | Scientific, mathematical, implementation, statistical reviewers | Open (author: independent review waived 2026-12-09; not performed) |
| **B-18** | **Bibliography** | Bibliography and DOI verification: record the completed check, its corpus version, date, evidence report and unresolved exceptions | Closed |

13 of 18 blockers closed. Gate records: §32. 

## 

## **30.2 Open scientific questions**

* Normative derivation of θ\* under value per unit time and energy (R7).  
* Closed-loop derivation of the loop-gain condition and the Lyapunov conjecture (§12.5).  
* Whether the anticipatory form separates C2 from homeostatic regulation (EQ-ANT-1).  
* Level-specific timescales at L2–L4 are priors fixed by ordering constraints, not established neurobiology.  
* The valence read-out of sign(Ψ) is not formalized.  
* Reservoir results at N \= 500 are provisional pending N ≥ 1,000 with heterogeneous τ.  
* HEP validity as a Πⁱ proxy depends on Protocol 0\.  
* No method yet resolves ATP turnover at single-ignition scale, so the κ bridge stays inert.

# **31\. Release acceptance criteria**

1. Every blocker in §30.1 is closed with a linked artifact.  
2. All tests TC-01 to TC-26 pass, and the CI run produces the verification report reproducibly.  
3. Generated documents match the registry; no unapproved parameter conflict remains; corpus patterns report zero hits in the v1.2 publication corpus.  
4. Every empirical claim carries an evidence status; no proof or coverage figure is described as empirical confirmation.  
5. Every preregistration change is traceable to a prospective amendment.  
6. A reviewer, date, commit and decision are recorded for each gate (§32).

**Waiver for release v1.2 (2026-12-09).** Blockers B-07 (second-reader sign-off of the hypothesis register against the locked OSF PDF) and B-17 (independent scientific, mathematical, implementation and statistical review) are not pursued for v1.2. They were not performed, are excluded from criteria 1 and 6 for this release, and remain open in the blocker table (§30.1) and the gate records (§32), which are generated from the registry. Release v1.2 therefore carries no independent review, and no statement in this corpus should be read as one.

A perfect specification-quality score is not a claim of scientific truth.

# **32\. Gate records**

One record per release blocker: reviewer or decision owner, date, commit and decision (acceptance criterion 6). Generated from apgi-lean/specification/blockers.json; never edited by hand.

## **Table 38\. Release Gate Records**

| Blocker | Date | Commit | Decision | Independent reviewer |
| :---- | :---- | :---- | :---- | :---- |
| **B-01** | 2026-11-24 | 850c627 | θ clip floor set to 0 (= θ\_floor); band and default from the published corpus | pending (B-17) |
| **B-02** | 2026-11-24 | 1c5e03d | κ in ATP/bit; no value until matched calibration (OSF H7) | pending (B-17) |
| **B-03** | 2026-11-25 | 5fb2487 | SSOT minimal-core forms registered | pending (B-17) |
| **B-04** | 2026-11-24 | c86d4b5 | dt-invariant hazard sampling | pending (B-17) |
| **B-05** | 2026-11-26 | bba9f0f | CFG-CORE, CFG-CORE-R, CFG-FULL counted | pending (B-17) |
| **B-06** | 2026-11-26 | bba9f0f | levels are sampling points on a continuous gradient | pending (B-17) |
| **B-07** | — | — | Machine half done for OSF Tables 12, 13 and 15; the OSF tier conflicts decided 2026-11-27, erratum in Amendment 2; second-reader sign-off waived by the author on 2026-12-09 and not performed | pending (B-17) |
| **B-08** | 2026-11-26 | bba9f0f | the registered rules govern | pending (B-17) |
| **B-09** | 2026-11-27 | 351cad2 | 53 of 53 SSOT equation IDs and every SSOT parameter row registered; no row flagged ‘add to registry’ | pending (B-17) |
| **B-10** | 2026-11-26 | bba9f0f | 57 vectors in 14 families, generated at 50-digit precision | pending (B-17) |
| **B-11** | — | — | Licenses (MIT) and the release manifest done; SSOT prior-release DOIs corrected (D13: 23551315 is the v1.1 release, 21632263 the concept DOI); the v1.2 tag (v1.2) and version DOI 10.5281/zenodo.25024109 are recorded for the release | pending (B-17) |
| **B-12** | 2026-11-25 | bba9f0f | couplings scaled to the Paper 3 gains (C\_down \= 0.1/τ\_Π, C\_up \= 0.05/τ\_Π); loop gain 0.02 | pending (B-17) |
| **B-13** | 2026-11-30 | dde6cf3 | Declared design operating point OP-V12: γ\_sig \= 7.5, θ₀ \= 0.62 AU, r\_max \= 10 s⁻¹ (floor 0.0095, stimulus-free hazard 0.095 s⁻¹ before noise); canonical default θ₀ \= 0.35 unchanged; r\_max to be fitted when data exist. Closed 2026-11-30 at the author’s instruction to decide B-13 to fit the series: the v1.2 release is a specification released before any protocol collects data (OSF, Amendment 2 filing), so a fitted r\_max cannot be a release condition; the release states OP-V12 with its floor (0.0095) and stimulus-free rates (single level 0.130 s⁻¹, multi-scale 0.092 s⁻¹, ms-event-rate.json, commit dde6cf3), and every prediction reported at OP-V12 names r\_max \= 10 s⁻¹ as a design value (configurations.json fit\_status). The fit remains an open estimation task, recorded in docs/REMAINING-TASKS.md | pending (B-17) |
| **B-14** | 2026-11-27 | — | R4, R8, R10, the OSF tier errata and the §17 gate and dispositions decided 2026-11-27 and drafted; the A2.6 errata A2-E1 to A2-E41 adopted at the author’s instruction 2026-11-29 (A2-E3, the Protocol 4 rule, confirmed by the author 2026-11-29); the four A2.1-A2.4 values accepted by the author 2026-11-29 (the A2.2 atomoxetine values stay subject to the study physician and the IND/CTA). Author, 2026-12-09: Amendment 2 filed on OSF as an update to [https\://osf.io/yk29g](https://osf.io/yk29g), which keeps its [https\://doi.org/10.17605/OSF.IO/YK29G](https://doi.org/10.17605/OSF.IO/YK29G); no Protocol 0, 1 or 4 data had been collected before filing. No separate amendment DOI exists. B-14 closes when the verified filing record (the OSF page for Amendment 2\) and its source digest are entered in the release manifest | pending (B-17) |
| **B-15** | 2026-11-26 | fb0ad00 | the CI report job reproduces the verification report | pending (B-17) |
| **B-16** | 2026-11-30 | — | Task 44 applied; task 22 decided (remove the κ overhead sentence in the next APGI-Advances release) and satisfied: author confirmation 2026-11-29 that the v1.1 deposit APGI-Advances.pdf, which lacks the sentence, meets it; task 23 decided and done 2026-11-30: the v1.2 deposit keeps the v1.1 deposit names (APGI-.pdf, no version in the name; the version is in each file’s version line and the Zenodo record), and every source pin that is byte-identical to a deposit file now names it (older corpus names kept as corpus\_file); task 25 decided 2026-11-30 and planned by release\_repin.py: at the release every pin is re-hashed to the v1.2 file of the same name, the 34 SSOT-only parameter rows whose symbol the v1.2 Notation Appendix or Mathematical Specification writes are re-sourced after their value and range are read in the published file, and the 10 rows neither document states keep the SSOT, published at v1.2 (B-11) | pending (B-17) |
| **B-17** | — | — | Review packet prepared 2026-11-27; the author waived independent review for release v1.2 on 2026-12-09 and it was not performed | pending (B-17) |
| **B-18** | 2026-11-27 | 351cad2 | Naccache et al. (2025) added to APGI-References.bib (with four other works the v1.2 drafts cite); every DOI of the bibliography (504) and of the v1.2 drafts resolves at Crossref or DataCite: 490 verified, 6 accepted with stated reasons, 3 draft-only archive or work-level DOIs | pending (B-17) |

