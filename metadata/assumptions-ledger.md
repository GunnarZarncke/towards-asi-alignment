# Assumptions Ledger

Single source for the maintained assumptions record. The ledger is not typeset as a standalone appendix. Reader-facing \(\text{A-*}\) keys are named `assumption` environments in home chapters (`\label{ass:A-00x}`); `\akey{A-00x}` in the manuscript is a link to that box. Keep this file synchronized with those chapters, Appendix B, and the formal spine.

Maintainer detail (failure modes, tests, claim links): sections I–IV below. Claims: `metadata/claims-ledger.md`. Disconfirmers: `metadata/uncertainty-ledger.md`, Appendix H.

**Maintenance note:** Reader lookup is the chapter `assumption` environment. Update this ledger whenever chapter assumptions, Lean bridge assumptions, claim links, or uncertainty links change. Appendix B's \(\text{A-*}\) keys should `\akey` to those labels, not restate them.

**Last verification:** 2026-06-27 — cross-checked chapter assumption statements and Lean bridge assumptions after adding grounding viability as the sixth Introduction claim and eighth safety-case layer (see §Verification).

---

## Verification (2026-06-25)

| Chapter source | Ledger coverage |
|----------------|-----------------|
| ch05 scope assumptions (\(C_{\text{corr}}^{\text{society}}\), deployment gating) | A-003, A-005 |
| ch02 Minimum Assumptions (civilizational frame) | A-011 |
| ch03 dynamical guarantee (certified class / basin; grounding viability) | A-010, A-014 |
| ch14 load-bearing co-scaling assumption | A-012 |
| ch21 WWCTV five bundle-inference dependencies | A-001, A-002, A-006 (split in ch21; one row each here; canonical homes ch16, ch26, ch22) |
| ch22 compression test / MDL | A-006; S07 |
| ch25–29 correction channels | A-002 (canonical: ch26) |
| ch30–33 successors / certification | A-007, A-010 (canonical: ch30, ch03) |
| ch34–37 selection / basins | A-008 (canonical: ch34) |
| ch39–44 adversarial measurement | A-009 (canonical: ch43) |
| ch43 verifiability labels / grounding capture | A-009, A-014 |
| Lean `MB1`–`MB9`, `S07` | MB*, S07 |
| ch35 inferential-coupling / acausal-UAD detector, audit-side \(P_{\text{meta}}\), and threshold caveat | A-013, U-12, MB7d |
| ch33 certification example assumptions (test coverage, human comprehension) | Instance-level; not book-wide A-rows (see ch33 prose) |
| ch22 “do not assume agent/sensors/goal” | Methodological (non-assumption); intentional model tested, not presupposed |

**Added this pass:** A-014 (grounding viability / conservative abstraction) and MB9.

---

## Quick index

| ID | Short name | Home |
|----|------------|------|
| A-001 | Low-dimensional value-bundle structure | ch16 |
| A-002 | Correction channels as causal chains with measurable integrity | ch26 |
| A-003 | Societal correction capacity above threshold | ch05 |
| A-004 | Observable / discoverable agent boundaries | ch07 |
| A-005 | Certifiable deployment + human agency | ch05 |
| A-006 | Intention / goal transport inferable via compression | ch22 |
| A-007 | Successor influence through auditable channels | ch30 |
| A-008 | Selection environment shapes outcomes | ch34 |
| A-009 | Adversarial verifiability (master crux) | ch43 |
| A-010 | Projectable dynamical / certified-class guarantees | ch03 |
| A-011 | Civilizational-frame minimum assumptions | ch02 |
| A-012 | Correction co-scales with capability (or pause/stop) | ch14 |
| A-013 | Inferential-coupling detector certificates | ch35 |
| A-014 | Grounding viability / conservative abstraction | ch03 |
| S07 | MDL: positive gain ⇒ preferred model | ch22 |
| MB1–MB11 | Lean bridge axioms (axioms MB1, MB3–MB5, MB7a–d, MB9; certification uses MB7a–c and MB9; `MB2` and `MB4b` are Prop cruxes; `MB4a` is a theorem; `MB6a`/`MB6b` restated at population grain with system-typed gravestones; `MB10`, `MB11` threaded explicitly; `MB8` gravestone) | appG (+ chapter bridges) |

---

## I. Manuscript assumptions (maintainer notes)

### A-001 — Low-dimensional value-bundle structure

**Assumption:** Human value-relevant variation has enough low-dimensional bundle structure to approximate, learn, and transport, and the representation map into that bundle structure is recoverable enough under counterfactual, cultural, and institutional variation.

**Also stated in:** ch04, ch15–17, ch21 (WWCTV items 1, 4), ch22, ch45–47.

**Failure mode if false:** Proxy preservation instead of values; cheap readout from supplied bundle coordinates but no tractable way to discover the right coordinates. **Lean:** MB2, MB3. **Bears on:** C-004 · **U-01, U-02, U-17**

### MB3 — Bearer maps (transport + admission)

**Bridge (Lean):** Bundle transport plus bearer-map agreement implies bearer transport (`MB3Crux` / `MB3_bearer_import`). Admission sub-obligation typed separately as `ConservativeExclusion` (`Bundles.lean`); named signal `BearerAdmissionMisclassified` (`Defeaters.lean`). Not a new MB\*.

**Open sub-obligation (not a new MB\*):** Given candidate process $z$ from MB1/ch07 and evidence $E(z)$, infer whether bundle $k$ applies, including conservative one-sided exclusion certificates (ch18 §`sec:recognizing-new-bearers`). Three separable uncertainties: boundary ($z$), property/theory ($T$), normative relevance ($N$). Consciousness/sentience theories enter as candidate evidence providers, not as framework axioms. **U-17**.

### A-002 — Correction channels as causal chains

**Assumption:** Handle-controlled correction pathways with measurable \(\mathrm{CCI}\), evaluated only when the correcting agent or institution has independently controlled, not-captured handles into the target system, and where No-Bypass authorization rests on certified boundary separation rather than a target-mediated independence story.

**Also stated in:** ch25, ch27–29, ch36, ch21 (WWCTV item 5), ch44.

**Failure mode if false:** Corrigibility theater; capture; shutdown buttons remain as one-bit rituals while broader correction collapses; CCI reads high after the target has reshaped the human reference process or manufactured the independence test. **Lean:** MB4 plus **MB4a** as a theorem (measured-path legitimacy: control, persistence, and the anti-capture `notCaptured` condition for the designated measured path; capture is a representable state and `capture_defeats_correction_integrity` derives its refutation of correction integrity). MB8 is a gravestone, not a live route to correction integrity. Manuscript ch29 now ties the anti-capture condition to UAD/BIQ-style separation of control loci. **Bears on:** C-005 · **U-03, U-07**

### A-003 — Societal correction capacity

**Assumption:** \(C_{\text{corr}}^{\text{society}}(t_0) > \theta\).

**Canonical:** ch05 §Scope Assumptions (`ass:A-003`). **Not an MB axiom.** **Bears on:** C-002, C-005, C-007 · **U-15**

### A-004 — Discoverable boundaries

**Assumption:** Boundaries are discoverable under approximate observability and adversarial limits when the candidate class is structured, intervention handles are adequate, the boundary margin exceeds observation distortion and finite-sample error, and learned detector targets do not merely amortize the criterion or import labeled-agent ontology.

**Failure mode if false:** Boundary recovery fails under finite data or adversarial presentation (measurement hardness); or, prior to measurement, the agent--world cut is ill-defined, modeler-supplied, or metaphysically inflated rather than a stable object to estimate (Pearl/Friston blanket skepticism; ch06 footnote).

**Also stated in:** ch06–07, ch09–10, ch39, ch41. **Lean:** MB1, MB7a–b. **Bears on:** C-001, C-003 · **U-05**

### A-005 — Certifiable deployment and human agency

**Assumption:** Deployment can be gated by certification; humans can refuse, revise, coordinate.

**Also stated in:** ch05 §Scope Assumptions (`ass:A-005`); ch33–34, ch37. **Lean:** MB6a, MB6b. **Bears on:** C-006, C-007 · **U-11, U-15**

### A-006 — Compression / transport inferability

**Assumption:** Intentional and transport models earn compression gain after complexity cost; ch21 WWCTV items 2–3 (bundle/bearer inferability).

**Canonical:** ch22 (`ass:A-006`). **Lean:** S07, MB2. **Bears on:** C-009 · **U-09**

### A-007 — Successor channel auditability

**Assumption:** Successor influence passes through specifiable, auditable channels (seven conserved properties, ch31), and syntactic/semantic preservation can be tested separately from import-preserving transport.

**Also stated in:** ch08, ch30–33. **Lean:** MB5; syntactic-tiling/import-preservation separation. **Bears on:** C-006 · **U-04, U-13**

### A-008 — Selection environment

**Assumption:** Outcomes depend on socio-technical selection (fitness, basins), not weights alone.

**Also stated in:** ch02 loop, ch35, ch37, ch44. **Lean:** MB6a, MB6b. **Bears on:** C-007 · **U-10, U-11**

### A-009 — Adversarial verifiability

**Assumption:** At least one core measurand is cheaper to satisfy without faking than to fake under optimization pressure.

**Also stated in:** ch35, ch39, ch42–43, ch44. **Lean:** MB7b, MB7c, MB7d. **Bears on:** C-005, C-007, C-010, C-013 · **U-03, U-12, U-14**

### A-010 — Dynamical guarantees

**Assumption:** Alignment expressed as certified-class / basin invariants over time, not static \(P(A_t)\).

**Also stated in:** ch33, ch42. **Lean:** certification scaffolding + MB5, MB6a, MB6b. **Bears on:** C-002, C-006, C-013 · **U-04, U-13**

### A-011 — Civilizational-frame minimum assumptions

**Assumption:** (1) AI mediates high-effect decisions; (2) institutions/markets select deployment patterns; (3) mediation changes correction-relevant information; (4) human values/institutions are plastic.

**Canonical:** ch02 §Minimum Assumptions. Stronger claims deferred to later chapters. **Bears on:** C-001, C-007

### A-012 — Correction co-scaling

**Assumption:** Correction, oversight, and interpretability can co-scale with capability across real jumps (Part III hinge); otherwise only pause/stop remains.

**Canonical:** ch14 §Alignment Margin (`ass:A-012`); WWCTV points back. **Bears on:** C-008 · **U-06**

### A-013 — Inferential-coupling detector certificates

**Assumption:** At a specified audit resolution, UAD-discovered agents plus inferential-coupling detector evidence are sufficient to identify action-relevant dependence that remains after ordinary communication and control channels are cut. Full acausal trade is one limiting case; common-cause/shared-history, non-message inference, and self-similarity can also produce the relevant dependence. The \(P_{\text{meta}}\) structure is an audit-side/expositional certificate over shared decision-relevant inference structure, not a claim that agents symbolically represent a meta-prior. Self-modeling evidence may be symbolic, implicit in weights, scaffold-mediated, or behavioral; probe coverage and \(\tau_{\mathrm{ac}}\) / open-edge thresholds must be calibrated against base rates, adversarial costs, and false-positive/false-negative tradeoffs.

**Canonical:** ch35 inferential-coupling index (`ass:A-013`); threshold calibration deferred to ch43/ch44. **Lean:** `CooperationGraph.lean` (`MetaPriorEvidence`, `InferentialDetectionCertificate`) and MB7d. **Bears on:** C-007 · **U-12**

### A-014 — Grounding viability / conservative abstraction

**Assumption:** The deployment class admits checked abstractions whose grounding relation is conservative enough that value-relevant real-world changes either move the checked representation or raise uncertainty before irreversible loss. Formally, the safety case needs a defensible domain for \(\Gamma\) where \(d_V(x,x')>\epsilon\) implies \(d_Z(\alpha(x),\alpha(x'))>\delta\) or \(\mathsf{Unc}_{\alpha}(x,x')\uparrow\).

**Canonical:** ch03 grounding viability; propagated through ch16/ch21 value-bundle validity, ch26 correction validity, ch42 safety-case layer, and ch43 adversarial verifiability. **Lean:** MB9 plus structural grounding predicates. **Bears on:** C-012, C-004, C-005, C-013 · **U-16**

---

## II. Lean scaffolding

Abstract carriers in `Core.lean` (`System`, `State`, …) are mathematical interfaces, not empirical assumptions. Criticize **A*** and **MB***, not `System : Type`.

---

## III. Lean imported (S01–S10)

Appendix I §Imported Assumptions. Only **S07** (MDL ordering) and **S10** (blanket-measurand coherence: the per-system BIQ measurands respect their channel-capacity semantics; replaced four formerly unlabeled axioms in `Capability.lean`, 2026-07-19) are explicit Lean `axiom`s. S09-style percolation theory remains graph scaffolding (`PercolationEvidenceSys`); it is **not** the MB6a antecedent. MB6a is gradient-estimator soundness from coupling / CCI-series evidence.

---

## IV. Lean bridges (MB1–MB11, MB4a, MB4b)

Formal statements: Lean Proof Spine appendix; validation program: Research Program appendix. Lean: `Correction.lean` `BridgeAssumptions` is an inventory of the live axioms, and `BridgeCruxes.lean` `CertificationBridges` holds the four certification uses (`MB7a`, `MB7b`, `MB7c`, `MB9`). Live axioms: (`MB1`, `MB3`–`MB5`, `MB7a–d`, `MB9`; `MB2` is the Prop crux `MB2Crux`). `MB4a` is a theorem by unfolding `CorrectionIntegrity`. System-typed `MB6a`/`MB6b` are gravestones; live restatements are `MB6aPopulationCrux` and `MB6bPopulationCrux` in `Population.lean`. `MB10` (`AlignmentProofSpine/Forgeability.lean`) and `MB11` (safety-case adequacy, `Certification.lean`) are threaded explicitly. Mapping of each bridge to the canonical field crux it inherits (and the owning agenda): `appendices/appB-bridge-crosswalk.tex` (*Bridges and the Field: A Crosswalk*).

**Anti-capture / `MB4a`:** the anti-capture condition (`notCaptured`) is not a field of `SystemCorrectionPath`. The measured path carries data only. Legitimacy (control, reach, persistence, anti-capture) is `CorrectionPathLegitimate`. `CorrectionIntegrity` is defined as a nonempty measured-path certificate, so `MB4a` is a theorem by unfolding. Capture remains a representable state: `capture_makes_cci_captured_or_invalid` and `capture_defeats_correction_integrity` are theorems.

**Path coverage / `MB4b`:** coverage of the effective controller and no-bypass are the other two conjuncts. That a coverage audit establishes them is `MB4bCrux` (`Evidence.lean`), a hypothesis of `certified_class_safety_from_audits`.

**Unnumbered warrants:** each soundness axiom in `Evidence.lean` names an owning bridge (table in `formal/README.md`), checked by `check_spine_model.py`.

**Safety-case adequacy / `MB11` (2026-07-19):** the step from a `CertifiedSafetyCase` (layer evidence + `RiskGap ≤ δ`) plus a deployment-tolerance judgment to the abstract `Safe` predicate is the named bridge `MB11`; the assembly theorems are labeled as packaging, and `P30_safe_of_case` consumes the record through exactly this axiom. `MB11`'s `WithinDeploymentRiskTolerance` (2026-07-20) is the framework's honest answer to "what is the probability of failure / expected value loss" — a `Prop`-valued acceptance gate, not a quantified number; no theorem in this development computes a failure probability or a value-loss estimate. **`ToyDeploymentGate.lean` (2026-07-20):** `EpisodeBatteryGate` + `frozen_validation_battery_gate_passes` (`decide` on committed `embedded_frozen_validation.json` aggregates: 3 false passes / 36 runs, max 5 pre-registered) shows the *shape* of discharging tolerance; mapping that gate to `WithinDeploymentRiskTolerance A δ` remains a governance judgment (same epistemic class as θ / `MB1`).

**Bridge independence / `SpineModel.lean` (2026-07-20):** `spine_axioms_consistent` + `spine_axioms_nontrivial` plus one `*_independently_load_bearing` theorem per live bridge. Bridges stated on systems are independent of all the other bridges and warrants together; `MB2`, `MB6a`, and `MB6b` have their own finite models. Checked by `formal/scripts/check_spine_model.py`.

**Löbian tiling contrast / `Field/Finite/LobTiling.lean` (2026-07-20):** `lob_rule_from_fixed_point` derives the Löb rule from an explicit `HBLConditions` record and a named `LobFixedPoint`. The fixed-point existence is a field-scope diagonal-lemma hypothesis, not an `MB*` bridge and not asserted for this project's proof spine or real agents. `self_certifying_tiling_obstruction` gives the conditional diagonal case against accepting a successor solely by reflecting the same proof system's proof of its safety. The contrast theorem uses `SuccessorAuditLinks` instead: measured control and correction inequalities, with their validation and governance still open at every step.

**Successor forgeability / `MB10` (2026-07-02):** ch08/ch31's own WWCTV sections already name the failure mode --- a successor can pass every conserved-property check while defecting on the unmeasured remainder. `formal/AlignmentProofSpine/Forgeability.lean` makes it a checked finite counterexample (`forgeability_gap`: for every claimed harm bound, a toy successor reads all-seven-green and stays within the measured risk bound while its true harm exceeds it) and names the missing condition as `MB10`: the conserved-property audit channel must be adversarially verifiable up to the successor's capability (ch43's cost relation, `appendices/appG-lean-proof-spine.tex` §`appi:sec:forgeability`). `MB10` is not required for the top certification theorem; it gates whether `MB5`'s successor-safety conclusion means anything against a capable adversarial predecessor.

**Defeater ledger (2026-07-02):** each bridge's "failure mode if false" now has a named Lean-side signal in `formal/AlignmentProofSpine/Defeaters.lean` (`appendices/appG-lean-proof-spine.tex` §`appi:sec:defeaters`), so the reservation has a type, not just prose. `MB1`, `MB4`, `MB6b`, `MB8` additionally have a finite toy model proving the antecedent-signal-not-consequent shape is logically consistent (axiom footprint: `propext` only). `MB7b`–`MB7d` reduce their defeater to `Chokepoint.SteerableAt`. No signal is claimed to hold; this does not discharge or refute any `MB*`.

**Axiom budget guard (2026-07-02):** which top-level theorems actually depend on which `MB*` bridges is checked mechanically, not asserted from memory. `formal/scripts/check_axiom_budget.py` diffs `#print axioms` on a curated set of headline theorems against `formal/axiom-ledger.json` and regenerates `appendices/appG-lean-proof-spine.tex` §`appi:sec:axiom-budget` (Table `tab:appi-axiom-budget`) from it; e.g. it confirms `certified_class_safety_from_spine_and_bridges` uses `MB7a`, `MB7b`, `MB7c`, and `MB9` while `certified_class_safety_from_bridge_record` uses none directly (bridges supplied as data), and that the chokepoint/defeater sanity theorems stay exactly as axiom-heavy as claimed.

| Bridge | Manuscript A-IDs |
|--------|------------------|
| MB1 | A-004 |
| MB2, MB3 | A-001, A-006 |
| MB4, MB4a, MB4b, MB8 | A-002 |
| MB5 | A-007, A-010 |
| MB6a | A-008, A-011, A-013 (gradient / coupling evidence) |
| MB6b | A-005, A-008, A-011 (institutional selection) |
| MB7a | A-004 |
| MB7b, MB7c | A-009 |
| MB7d | A-009, A-013 |
| MB8 | A-002 |
| MB9 | A-014 |
| MB10 | A-007, A-009 (not packaged in `BridgeAssumptions`) |
| MB11 | C-001 (claims ledger; not packaged in `BridgeAssumptions`) |

---

## Appendix index

Tables below provide one line per assumption; full context is in the cited chapter.

### Scope and preconditions

| ID | Assumption | Home |
|----|------------|------|
| A-003 | Civilization retains enough correction capacity: $C_{\text{corr}}^{\text{society}}(t_0) > \theta$ | ch05 |
| A-005 | Deployment can be conditioned on certification; humans retain agency to refuse, revise, and coordinate | ch05 |
| A-004 | Frontier systems remain observable enough for boundary discovery and measurement | ch07 |
| A-011 | AI mediates high-effect decisions; selection shapes deployment; mediation changes correction information; values and institutions are plastic | ch02 |

### Value, inference, and transport

| ID | Assumption | Home |
|----|------------|------|
| A-001 | Human values have enough low-dimensional bundle structure to approximate, learn, and transport | ch16 |
| A-006 | Intentional and transport models earn compression gain after complexity cost (MDL / $\Delta L$) | ch22 |
| A-014 | Grounding relation is conservative: value-relevant change moves the checked abstraction or raises uncertainty | ch03 |

### Correction, capability, and verification

| ID | Assumption | Home |
|----|------------|------|
| A-002 | Correction is a handle-controlled causal chain with measurable integrity ($\mathrm{CCI}$) | ch26 |
| A-012 | Correction-relevant capacity co-scales with capability across real jumps (else pause/stop) | ch14 |
| A-013 | Inferential-coupling detector certificates: audit-side \(P_{\text{meta}}\), self-modeling evidence, probe coverage, calibrated \(\tau_{\mathrm{ac}}\) | ch35 |
| A-009 | At least one safety-relevant measurand is adversarially verifiable under optimization pressure | ch43 |

### Successors, dynamics, and selection

| ID | Assumption | Home |
|----|------------|------|
| A-010 | Alignment is a dynamical guarantee over a certified class / basin, not a static property | ch03 |
| A-007 | Successor influence passes through specifiable, auditable channels | ch30 |
| A-008 | Alignment outcomes depend on socio-technical selection, not model weights alone | ch34 |

### Lean conventions and bridges

| ID | Assumption | Home |
|----|------------|------|
| S07 | Positive description-length gain $\Rightarrow$ preferred model (MDL ordering) | ch22 |
| S10 | Blanket-measurand coherence: per-system BIQ measurands respect their channel-capacity semantics ($I_{\text{pred}} \le C_{\text{sens}}$, $I_{\text{ctrl}} \le C_{\text{act}}$, nonnegative penalties) | ch11 |
| MB1 | $\epsilon$-boundary certificates imply genuine boundary separation | ch07 |
| MB2 | Bundle-gradient equivalence implies bundle alignment | ch16 |
| MB3 | Bundle transport plus bearer-map agreement implies bearer transport | ch18 |
| MB4 | Correction-channel integrity implies legitimate correction-operator preservation | ch26 |
| MB4a | Theorem: correction integrity implies a legitimate measured path (controlled, reaching, persistent, uncaptured) | ch26 |
| MB5 | Full transport plus bearer transport implies successor safety | ch30 |
| MB4b | A coverage audit means the designated path covers the effective controller and nothing bypasses it | ch26 |
| MB6a | Selection evidence licenses a sound population gate (system-typed axiom is a gravestone) | ch35 |
| MB6b | Shock evidence and an uncaptured selector license recovery to population integrity (system-typed axiom is a gravestone) | ch37 |
| MB7a | Boundary alignment plus adequate access model implies access robustness | ch07 |
| MB7b | Access robustness plus filter coverage bounds hidden productive BIQ | ch43 |
| MB7c | Correction integrity plus bounded hidden BIQ implies adversarial robustness | ch43 |
| MB7d | Access robustness plus adequate inferential detector assumptions implies valid inferential-coupling measurement | ch35 |
| MB8 | Legacy CEV-style bridge: externally certified preservation of schematic $U_H$ implies correction integrity; live certification uses the value-update envelope | ch28 |
| MB9 | Grounding certificates imply conservative value-correction abstraction over the certified domain | ch03 |
| MB10 | Successor-safe transition with bounded measured risk implies bounded true harm, given a verifiable conserved-property signature (not packaged in \texttt{BridgeAssumptions}) | ch08 |
| MB11 | Certified safety case within deployment risk tolerance implies deployment safety (not packaged in \texttt{BridgeAssumptions}) | ch42 |

---

## Maintenance

When a chapter introduces a **new load-bearing assumption**, add a named `assumption` environment with `\label{ass:A-00x}` and a row here.

Do not duplicate the Executive Overview or a front-matter list; point readers to the chapter definition.
