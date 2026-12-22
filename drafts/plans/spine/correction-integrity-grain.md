# Correction integrity: separate the grains

Status: **P1–P4 implemented** (2026-12-22). Manuscript calibration drafted for author review. D1 uptake depth accepted for iteration 1: existing predicates only; `MB4` still carries operator preservation. Default AND dependence \(\rho = 0.8\). Log: `drafts/conversation-summaries/2026-12-22-correction-integrity-grain.md`.

Lane: Spine. Touches Predictions (calculator, market notes) and approval-gated chapter prose.

## Problem

`CorrectionIntegrity` is an opaque `System → Prop` (`Core.lean`). It has meaning only through its arrows:

- **Out:** `MB4a` (integrity ⇒ the measured path is legitimate: reference legitimacy, uptake, persistence, not captured), `MB4` (⇒ operator preservation), shutdownability, input to `MB7c`.
- **In:** `correction_eval_soundness` (Market 4 certificate), `positive_measured_path_eval_soundness` (Market 5 certificate), `MB6b` (correction-supporting basin, Market 16).

The safety-case calculator reads the three inbound arrows as alternative routes and combines Markets 4, 5, and 16 with a dependence-weighted OR. The question raised on 2026-12-22: does the predicate mix aspects that fail independently and must each hold, and is one of them really an input to another?

## Findings (from the current code)

1. **Path facets are conjuncts and fail independently.** `correction_path_legitimate_iff_components` (`Correction.lean`) gives legitimacy ↔ reference legitimacy ∧ uptake ∧ persistence. `MB4CorrectionIntegrity.lean` has finite witnesses for legitimacy without uptake, uptake without legitimacy, and uptake without persistence.
2. **The Market 4 adapter is stronger than what Market 4 measures.** `CorrectionEvalCert` is an uptake / persistence / sham-fail eval. Through `MB4a` the adapter yields `notCaptured`, which such an eval does not test. The defeater `JudgeManipulated` (`Defeaters.lean`) names the failure it lets through.
3. **That adapter is load-bearing.** `CoherentCertificateBundle.toLayeredAligned` (`Certification.lean`) gets `CorrectionIntegrity` from `correctionIntegrity_of_eval` alone. The bundle carries `measuredPath`, but no assembly uses it for integrity.
4. **Market 5's certificate claims more than the market resolves.** `PositiveMeasuredPathCertificate` contains full `CorrectionPathLegitimate` (uptake included) plus coverage and no-bypass. The market tests auditor independence under attack.
5. **The basin is at a different grain and is estimated from integrity readings.** `CorrectionSupportingBasin` is shock robustness plus an identified selection gradient above a frozen −ε. The gradient evidence is "CCI-time measurements plus μ / coupling / selection-handle structure" (`CorrectionGradientEvidenceSys`). `MB6b` therefore derives integrity from an estimate that consumes integrity measurements. A population gradient can be ≥ −ε while one member is captured. The grain map already puts MB6 at ecology grain, as a cycle property ([`reference/embedded-v2-grain-map.md`](../../../reference/embedded-v2-grain-map.md)).
6. **Two assemblies disagree on where integrity comes from.** `BridgeLayerInputs.derive` gets it from the basin via `MB6b`. `toLayeredAligned` gets it from the Market 4 adapter and builds the basin separately. `LayeredAlignedDef` lists both as independent conjuncts.
7. **"Persistence" names two objects.** `HandleControlPersists` (the corrector keeps control of the handles under stressors, one system) and `BasinShockRobust` (the regime survives shocks, population).
8. **Stale comment.** `Chokepoint.lean` `percolationGatedBridge` says "Correction integrity is already a conjunct of `CorrectionSupportingBasin`". The structure has no such field.

## Target structure (proposal, pending decisions)

| Object | Grain | Relation |
|---|---|---|
| Reference legitimacy, anti-capture | one system, one path | conjunct |
| Uptake | one system, one path | conjunct |
| Path persistence under stressors | one system, one path | conjunct |
| Coverage of the effective controller, no bypass | one system | conjunct (the remaining real bridge) |
| `CorrectionIntegrity` | one system | `def` = conjunction of the rows above |
| Population integrity | population of systems + selector state | forward invariance of "every member above the capability threshold has `CorrectionIntegrity`" under the population step (see D2) |
| Basin (minimal) | population of systems + selector state | recovery: the violator count returns to 0 within \(k\) steps after a disturbance of size \(k\); stable ≠ correctable witness (see D2) |
| Adversarial robustness | one system | `MB7c` consumes integrity plus the hidden-route bound (unchanged) |

The population step and its invariance reuse `BasinStable step B` / `P35_basin_stability_induction` in `Certification.lean`, with the state set to population states.

Logically the path conjuncts are independent: all must hold. Evidentially they form a pipeline: an uptake test means something only once the corrector is known to be uncaptured (`m5 → m4` in `metadata/safety-case-model.yml` already says so).

## Author decisions

- **No new axioms (author, 2026-12-22).** Empirical content enters as theorem hypotheses (pattern: `SharedInstrumentHypothesis` in `Chokepoint.lean`). Over-strong adapters are removed, not replaced.
- [x] **D1 — Definition.** `def CorrectionIntegrity` over the path conjuncts plus coverage and no-bypass (existing leaf predicates only). Iteration 1 accepts and documents: uptake as defined (control ∧ reach) does not separate Chapter 25's shallow / representation / operator depths, so `MB4` (integrity ⇒ operator preservation) is stronger; path persistence fixes a short-horizon "relevant stressors" window inside the definition (long-horizon persistence moves to D2). No uptake-depth conjunct added.
- [ ] **D2 — Population model (author intuition, candidate).** `CorrectionIntegrity` is per system; a second property holds for a population of systems that develops by creation and change by agents and by selection through incentives. Basis: *Alignment Under Selection* (`papers/alignment-under-selection/`): replicator–mutator update with transformation kernel \(Q\) and retention \(f\); selector as part of the joint state; coupled-selector instability. The paper excludes "institutional selector capture or the integrity of the human correction channel"; this model joins that gap to the book's correction layer.
  - Fine-tuning and other modification by developers are \(Q\) (transmission term); checkpoint choice, sweeps, deployment choice, and adoption are \(f\) (selection term). The Price decomposition separates the two; current `CorrectionSelectionGradient` (typed on `System`) conflates them.
  - Auditors as a role in the selector state, fillable by humans, institutions, or AI systems. Population analogue of `notCaptured`: selector updates are not controlled by the systems selected. The corrector on the system-level path is the selector-side agent, which couples the two levels.
  - Grains (lineage of versions, a lab's portfolio, the market) are choices of unit in one model. Monopoly collapses the population to one lineage (transformation plus selector only).
  - Lean without axioms: a finite population of members plus a selector state; a step that transforms or admits members and passes each member above the threshold through a gate; population integrity as `BasinStable` on population states. Conditional theorem: if the gate admits only members with `CorrectionIntegrity` and the selector is not captured, population integrity is invariant. The per-system safety case is the gate, so certification needs no basin input.
  - Decided (author, 2026-12-22):
    - **Population property:** every member above a capability threshold has `CorrectionIntegrity`. A conservative limit for now; replaces the power-weighted mass ≤ ε proposal in the target table. The threshold is fixed independently of the result (AGENTS chapter rule 6).
    - **No weights.** Under the threshold rule, invariance depends only on which members exist, not on their shares, so iteration 1 needs no weights, no Price decomposition, and no selection gradient. Incentives matter through which transformations and admissions happen; whether those pass the gate is a hypothesis, not a Lean term. Instances of one system can coordinate; that needs its own bound (neighbour: `MB7d`, Market 11). Excluded from iteration 1.
    - **Unit:** members are agents discovered from substrate under the existing `MB1`; composite agents get no special treatment. Coordinating instances discovered as one agent become one member.
    - **Grounding:** tracked as a separate population property, not folded into correction. Later iteration.
  - **Basin claims are not dropped; they move to the population.** Invariance under a sound gate alone cannot express Chapter 35's pull-back after disturbance: one violating member above the threshold breaks integrity and nothing restores it. The minimal basin claims below add recovery.
  - **Minimal basin claims (in iteration 1).** Target: Chapter 35's "pulls back toward itself after small disturbances" and "stability of a bad basin is not alignment" (`\leanspine` MB6a/MB6b lines). All `def`s, structures, and theorems; hypotheses are structure fields or theorem arguments; no axioms, weights, rates, or gradient.
    - *Objects.* Population state: a finite set of members (MB1-discovered systems) plus a selector state. Capability threshold κ and `capability : System → Int` as parameters (pattern: `Chokepoint.lean`), κ fixed before any result. `violators P` = members above κ without `CorrectionIntegrity`; \(V(P)\) = their number. `PopulationIntegrity P := V P = 0` (the threshold rule).
    - *Hypotheses.* `GateSound step`: a step adds no new violator (admissions and modifications above κ are certified). `SelectorUncaptured`: no auditor is a violator, and auditors' updates are not controlled by the members they audit (population analogue of `notCaptured`). `RecoveryStep step`: if \(V > 0\) and no new violator enters, \(V\) strictly decreases. Recovery is by removal or rollback, not by correcting the violator through its own channel, because that channel is what failed.
    - *Theorems.* (1) Invariance: `GateSound` ⇒ `PopulationIntegrity` holds at every step (instance of `P35_basin_stability_induction` on population states). (2) Recovery: after a disturbance leaves \(V = k\), and with no further violators entering, `RecoveryStep` ⇒ `PopulationIntegrity` again within \(k\) steps (induction on \(V\)). (3) Bad basin: a finite witness of a population set that is stable under a step yet has \(V > 0\) throughout; replaces the `MB6b` toy `MB6b_defeater_toy_lock_in` as the "stable ≠ correctable" result. (4) Deployment link: `PopulationIntegrity P` and (κ ≤ capability A ⇒ `CorrectionIntegrity A`) ⇒ `PopulationIntegrity (insert A P)`; the per-system safety case is the gate.
    - *Claim strength.* Recovery is weaker than invariance and only matters when the gate fails: during recovery \(V > 0\), so the threshold rule is already violated. The basin claim bounds how long the violation lasts (at most \(k\) steps after a disturbance of size \(k\)). With violators entering every step, \(V\) need not reach 0 at all; a contraction shape \(V_{t+1} \le \alpha V_t + \eta\) would give only a bound, which conflicts with the threshold rule. Not in the minimal set.
    - *Empirical side (outside Lean).* Whether `GateSound`, `SelectorUncaptured`, and `RecoveryStep` hold in a deployment is what incentives decide; Market 16 and the selection-gradient evidence are candidates once the market mapping is redone.
    - *Later.* Ongoing creation of violators (rates), selection against violators, invasion resistance, joint population–selector stability (*Alignment Under Selection*), instance coordination, grounding as a second tracked property.
  - Superseded: the earlier "persistence schema" proposal (invariance under a process at a timescale) is the degenerate case with population one and no selection.
- **Coverage and no-bypass (author, 2026-12-22): no change.** They stay in `PositiveMeasuredPathCertificate` and in Market 5's wording ("not routinely bypassed or captured"). Coverage of the effective controller remains inside the Lean certificate; no new market or calculator leaf.
- **Calculator (author, 2026-12-22).** Two methods, two claims, not alternative routes.
  - **Correction integrity** (one system): Markets 4 and 5 as a dependence-weighted AND, \(\rho\cdot\min(\ell_4,\ell_5) + (1-\rho)\,\ell_4\ell_5\). Market 4 prices uptake and short-horizon persistence; Market 5 prices independence, capture, and bypass. Shared \(u\) and \(\tau\) for this method, as for every other factor. No per-conjunct adoption or transfer. If a later need arises to express "runs uptake evals but not independence audits," add one adoption parameter for the method, not a pair per market.
  - **Goodhart Selection** (population): new factor \(P(\text{Goodhart Selection})\), informed by Markets 7 (restated MB6a) and 16 (restated MB6b). Market 16 leaves the correction route. In the single-system calculator the factor is scope-gated like hidden coordination: the scope weight is "this deployment sits in a selection population." While the factor is only switched on, the shared \(u\) and \(\tau\) stay a known approximation. Separate adoption and transfer for this method become necessary once the factor is meant to be estimated: its adoption is whether the institutions running the selection use the evaluation, and its transfer is whether the frozen setup applies to this population.
  - A YES on one method does not discharge the other. Default \(\rho = 0.8\), matching the previous route default.
- **D4–D6 deferred (author, 2026-12-22)** until the model settles: remaining market mapping details, and the `Chokepoint` worked instance. Number and gravestone policy: [`docs/BRIDGES.md`](../../../docs/BRIDGES.md).

## Phases

Each phase starts only after the decisions it depends on.

### P1 — Lean (D1, D2)

Change list from a grep of `formal/AlignmentProofSpine` (2026-12-22).

**Module order.** The `def` needs `CorrectionPathLegitimate` (`Correction.lean`) and `PathCoversEffectiveController` / `NoBypassOfMeasuredPath` (`FieldInterfaces.lean`), which load after `Core.lean`. Move the two coverage axioms into `Correction.lean` (moved, not added) and define `CorrectionIntegrity` there. Everything in `Core.lean` that mentions `CorrectionIntegrity` moves after it: `MB4`, `MB7c`, `MB8`, `ValueUpdateEnvelope` and its projections, the `BridgeAssumptions` record and `standardBridges`.

**Bridges**

| Bridge | Change |
|---|---|
| `MB4a` | Axiom → theorem by unfolding (keep the name). Its empirical content moves to the coverage and no-bypass conjuncts. |
| `MB4` | Statement unchanged, moved. Content stronger (D1 uptake depth). |
| `MB6b` | Restated, not retired. Current wording (basin of a system ⇒ that system's integrity) leaves the live path. Restated claim: a selection setup satisfying the population hypotheses keeps population integrity and recovery. Market 16. Until the restated axiom is written, the old axiom stays only as a gravestone so the deferred `Chokepoint` instance compiles. |
| `MB6a` | Restated, not deleted. Estimator soundness for the population selection evidence (does selection keep or erode correction integrity across members). Market 7. |
| `MB7c`, `MB8` | Statement unchanged, moved. |
| `MB1` | Unchanged; supplies population members. |

**Non-numbered axioms removed:** `correction_eval_soundness`, `positive_measured_path_eval_soundness`, `CorrectionEvalCert`; the system-level basin family `CorrectionSupportingBasin` (+`Sys`), `CorrectionSelectionGradient`, `CorrectionGradientEvidenceSys`, `CorrectionGradientIdentified`, `FrozenGradientTolerance`, `BasinShockRobust`. Defeater signals `LockedInBadBasin` and `GradientEvidenceConfounded`: retype onto the population, since the restated MB6a/MB6b still need their defeaters. The old system-typed `MB6b` axiom stays only as a gravestone for the deferred `Chokepoint` instance.

**Definitions and theorems**

- `Certification.lean`: drop `CorrectionSupportingBasinSys` from `LayeredAlignedDef`. `BridgeLayerInputs`, `BridgeDerivedLayerEvidence`, `derive`: remove the basin and MB6 inputs; correction moves to `DirectLayerEvidence` (Spine 2.0 already proposes dropping these structures). `CoherentCertificateBundle.toLayeredAligned` drops `hgrad` / `hshock` / `hfloor`. Signatures lose those three hypotheses: `certified_class_safety_from_spine_and_bridges`, `certified_class_safety_from_core_cruxes`, `certified_class_safety_from_spine_bridges_and_successor_chain`, `certified_class_safety_from_spine_bridges_and_biq`, plus `CertifiedSpineBridgeInputs` (through its `bridgeInputs : BridgeLayerInputs A` field).
- `Evidence.lean`: bundle drops the `correction` field; `measuredPath` supplies integrity by definition. `correctionIntegrity_of_eval` goes; `correctionIntegrity_of_measured_path` is proved by unfolding.
- `FieldInterfaces.lean`: `PositiveMeasuredPathCertificate` becomes the definition's body (abbrev) or is deleted.
- `Correction.lean`: `CorrectionIntegrity_implies_*`, `CorrectionIntegrity_implies_systemPathValidRef`, `capture_defeats_correction_integrity`: same statements, proofs by unfolding.
- `MB4CorrectionIntegrity.lean`: `mb4a_crux_holds`, uptake and persistence cruxes: same statements, proofs by unfolding.
- `BridgeCruxes.lean`: restate `MB6aCrux` and `MB6bCrux` on the population claims; keep the `CoreBridgeCruxes` fields.
- `Chokepoint.lean`: fix the stale comment; instance uses the gravestone `MB6b`.
- `SpineModel.lean`: `mb6a` / `mb6b` toy fields and `MB6a_` / `MB6b_independently_load_bearing` deprecated silently. `Defeaters.lean`: table rows; toy theorems are self-contained.
- Unchanged statements: `Field/Corrigibility.lean`, `Field/Shutdown.lean`, `AlignmentConstruction.lean` (check the proof at line 62), `Field/Finite/CompositePathBypass.lean` (finite model of the new definition).
- New population module per D2, including the minimal basin claims (invariance, recovery, bad-basin witness, deployment link) and the restated `MB6a` / `MB6b`. `Defeaters.lean`: the system-typed `MB6b` toy is superseded by the bad-basin witness; `LockedInBadBasin` is retyped as the population defeater.
- Tooling and graphs: `formal/scripts/check_axiom_budget.py` live-bridge list, `formal/axiom-ledger.json`, `metadata/lean-checks/index.yml`; `context/lean_proof_graphs/03-correction-successors.dot`, `04-selection-limits.dot`; regenerate PNGs.

Verify: `lake build` in `formal/` succeeds; `python3 formal/scripts/check_axiom_budget.py --update` passes and `formal/axiom-ledger.json` shows no axiom added and the removed ones gone; `#print axioms` on the certification theorem lists no unintended `MB*`.

### P2 — Calculator and model

- `metadata/safety-case-model.yml`: correction becomes an AND route over `m4`, `m5`, sharing the existing \(u\) and \(\tau\); `m16` leaves that route. Add a scope-gated Goodhart Selection factor informed by Markets 7 and 16, with its own scope note. Route, scope, and `deadlineNote` text; `m4`/`m5` node notes. No new coverage leaf.
- `site/src/lib/predictions/safety-case-demo.ts`: add `sharedAnd` with tests in `safety-case-demo.test.ts`. Scope gating reuses `componentProbability`.
- `site/src/components/PredictionsSafetyCaseDemo.astro`: route kind (OR / AND) drives the formula and the expression tree; Goodhart Selection appears as its own scoped factor.
- `drafts/predictions/v2/safety-case-calculator-derivation.tex`: replace the correction-OR subsection; add the Goodhart Selection factor.

Verify: `node --test --experimental-strip-types site/src/lib/predictions/safety-case-demo.test.ts` passes; `./serve-site.sh` build succeeds; the calculator shows the AND factor and the scoped Goodhart factor, and \(s\) changes accordingly.

### P3 — Manuscript (drafted; author review)

Calibrate to the P1 Lean status. Candidate sites (from a grep for `MB6b` / correction-integrity routes): Chapter 25 (`ch25-correction-causal-channel.tex`, the MB4 leanbox), Chapter 35 (`\leanspine{bridge}{MB6b}`), Chapter 42, Appendix G (MB6b assumption, layered-alignment proof sketch), Appendix B crosswalk, Appendix P (Markets 4, 5, 16), Appendix F, Appendix D, Appendix N; `metadata/assumptions-ledger.md`, `metadata/bridges.yml`, concept bodies `mb6-selection-and-basin-stability.md`, `subsumption-selection-basin.md`.

Verify: `make check` passes; `./build.sh` succeeds.

### P4 — Predictions copy

- `metadata/predictions.yml` notes for Markets 4, 5, 16 (not contract text).
- `drafts/predictions-post.md` (untracked draft): correction-route paragraph, if the author wants it changed.

## Non-goals

- Discharging any bridge or adapter empirically.
- Changing published market contracts.
- Multi-ASI aggregation in the calculator.
- A context-relative `AlignmentContext` (still Spine 2.0, see `spine.md`).
