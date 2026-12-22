# Spine — Lean dependency spine follow-through

Status: **Spine lane** (2026-08-22). Krym revision **closed** 2026-08-17. Module map + build: [`formal/README.md`](../../../formal/README.md). Per-chapter `% TODO[formalize]:` stay local.

**Boundaries:** reader copy + WWCTV refs → [`voice-plan.md`](../../attic/voice-plan.md) (closed); **bridge create / refactor / first-use** → [`docs/BRIDGES.md`](../../../docs/BRIDGES.md); external fixtures → [`backtest.md`](../backtest/backtest.md); field homographs → [`../field/field.md`](../field/field.md); construction / constructibility → [`../construct/construct.md`](../construct/construct.md) (not a spine `MB*` column); context-relative 2.0 reading → [`../construct/embedded-v2.md`](../construct/embedded-v2.md) (no covering `AlignmentContext` tuple); grain map → [`reference/embedded-v2-grain-map.md`](../../../reference/embedded-v2-grain-map.md).

## Goal

Align **drafted chapter formalism** with the **Lean dependency spine**: finite models, typed interfaces, bridge vocabulary, `\leanspine{}` / `{leanbox}` where chapters cite the spine. Done = checked Lean module, explicit **refuse** in prose, or deferral named to another lane.

**Non-goals:** discharge bridges on real systems; prove `Safe`; Backtest measurand protocols; field synonym renames.

---

## Checklist

- [x] **P1 MB10 interface** — `ConservedPropertySignatureVerifiable_of_chokepoint` proved conditional on transition-specific calibration (`Forgeability.lean`); exact finite record-cost threshold in `SignatureAudit.lean`. No deployment calibration or MB10 discharge.
- [ ] **P1 MB10 prose** — non-enumerability (ch08/ch30/ch31/ch48). The finite result assumes a specified fault set; it does not show that the set covers all routes.
- [x] **P1 Decision boundary and capability ceiling** — [`decision-boundary-and-capability-ceiling.md`](decision-boundary-and-capability-ceiling.md). Part A: `BoundaryDecision.lean`; Chapter 7 discovery versus the Chapter 1 stopping rule. Part B: `AdversariallyVerifiableThrough`; pointwise is not downward closed; growth is not a ceiling. Expectation 3 still open.
- [ ] **P1 Chokepoint** — optional rename gravestone identifiers; optional empirical note on `SharedInstrumentHypothesis` (Backtest may supply data)
- [ ] **P2** — `Field/Finite/PredictorLoop.lean` (ch10 genesis path)
- [x] **P2** — **MB6 signed gradient.** Live objects: `CorrectionSelectionGradient`, `CorrectionSupportingBasin` / `CorrectionSupportingBasinSys`, `MB6a_gradient_estimator_soundness`, `MB6b_correction_supporting_basin`. Unsigned `BasinShockRobust` (`abbrev BasinStableSys`) is not the MB6 consequent. Frozen `ε` is independent of the measured gradient. `LockedInBadBasin` kept as the negative. No covering tuple. Detail: [`../predictions/bridge-prediction-markets.md`](../predictions/bridge-prediction-markets.md) § MB6. Shipped 2026-09-18.
- [x] **P2** — **Certificate / evidence layer** (`Evidence.lean`). Typed per-system certificates + soundness adapters onto **existing unary** predicates; `CoherentCertificateBundle` (same `A`); derive `Certified` as bundle inhabitance; (`SatisfiesInvariants` dropped 2026-12-22, see [`bridge-restructure.md`](bridge-restructure.md)). `HiddenRouteBound` beside Boolean `HiddenBIQBoundedSys`. `SafeIn` stub (does **not** retarget `MB11`). Fold `PositiveMeasuredPath → CorrectionIntegrity` as eval-soundness adapter, not reverse of `MB4a`. No `AlignmentContext`. No market YES constructors. No 80/90/15% in `RiskGap`. Detail: [`../predictions/prediction-interface.md`](../predictions/prediction-interface.md). Shipped 2026-09-19.
- [ ] **P2** — Defeaters finite toys: MB2, MB3, MB5, MB6a, MB7a, MB9
- [x] **P2** — `PositiveMeasuredPath → CorrectionIntegrity` — **subsumed** by `Evidence.positive_measured_path_eval_soundness`
- [ ] **P3** — Trace ↔ Shannon MI on pinned fixture; `WorkedInstance` vs rich `cci_audit` scoping
- [ ] **P3** — `{leanbox}` on remaining high-value chapters (~26 without)
- [x] **P3** — Bridge first-use: Ch. 10 genus + home-chapter `\leanspine{bridge}` only; freeze Lean/`MB*` before Ch. 10 (2026-09-01). Live rules: [`docs/BRIDGES.md`](../../../docs/BRIDGES.md)
- [ ] **P3** — Chapter ↔ Lean gaps opportunistically: `Bundles.lean`, ch13 `P12`, ch07 boundaries, ch48 basins, ch42 `P40` (do not scatter extra `{bridge}` tags; [`docs/BRIDGES.md`](../../../docs/BRIDGES.md))
- [ ] **P3** — Formalize Nayebi 2025 ⟨M,N,ε,δ⟩-agreement in `FrameDecision.lean` (scores cluster): communication lower bound for large M or N, matching upper bounds, finite-sample under-coverage. Source `nayebi2025agreement` (arXiv:2502.05934), cited on the state-utility lens card. Not a bridge.
- [ ] **P3 (optional)** — Population/overlap finite toy for ch15 `sec:overlapping-environments-ch15`: pooled `PolicyProfile`s from two demonstrators identify shared salience but not per-person residual; bearer-map divergence already covered by `P17`. No new `MB*`; `MB2Crux` stays single-experiment.
- [ ] **P3** — App G translation spine opener (**author**); wire `BundleEvidenceAdequate` to experiments
- [ ] **P3 (deferred)** — CCI coordinates in the corrector model: four decision classes (reach, timing, source, uptake), waiting on measured coordinates per class. Scalar blindness step done (`scalar_floor_blind_to_process`). Plan: [`corrector-cci-vector.md`](corrector-cci-vector.md).
- [ ] **P4** — App B secondary sync (overlaps Field); regret leaf; field-agenda build-time codegen; axiom budget in `make check`; Debate site prose grep
- [ ] **2.0 (not v1):** if authorized, MB6 then MB11 context-relative (`Environment` / `SafeIn`); comments on unary MB1/2/9. No `AlignmentContext` n-tuple; no new axiom to `Safe`. `BridgeCut` stays a review method until a rewrite needs it. **Ch. 42 claim-extract items (decided 2026-10-02, assembly 2026-10-03):** (G2) restate `MB6b`/`MB7b`/`MB7c` with `AdversariallyVerifiableUpTo chan (capability A)` as a true antecedent, replacing the nominal `VerifiabilityGatedBridge`; (D, T) make the deployment setting and threat model explicit via `DeclaredSetting` / `SafeIn` (no n-tuple), as part of one book-wide parameterization scheme with a context-parameter convention (`P`, `D`, `T`; see `construct.md` checklist); (join) assemble certification from the four spine exports in `context/lean_proof_graphs/00-overview.dot`, keep the 8-way conjunction only as the blocking view, and drop `DirectLayerEvidence` / `BridgeDerivedLayerEvidence`. **Ch. 1 claim-extract candidates (2026-10-16, undecided):** the object slot (`System`) is chosen outside the spine, with no relation between evaluated and risk-determining system and no `System`→`Boundary` link; `MB1` as a G2 candidate (boundary camouflage). Detail: [`../claim-extract/claim-extract.md`](../claim-extract/claim-extract.md). **Certificate adapters are v1**, not this bullet ([`../predictions/prediction-interface.md`](../predictions/prediction-interface.md)).

**Voice coordinates (not duplicated here):** WWCTV → chokepoint forward refs; U-ledger U-03/U-05/U-14/U-16. Source: `review/adversarial-steerability-correlated-failure-2026-06-30.md`.

---

## Verification

`lake build` · `python3 formal/scripts/check_axiom_budget.py` · `./build.sh` after App G / `\leanspine` edits. Claim strength: proof / counterexample / bridge only.

## Related

[`docs/BRIDGES.md`](../../../docs/BRIDGES.md) · [`appendices/appG-lean-proof-spine.tex`](../../../appendices/appG-lean-proof-spine.tex) · [`appendices/appB-bridge-crosswalk.tex`](../../../appendices/appB-bridge-crosswalk.tex) · [`metadata/assumptions-ledger.md`](../../../metadata/assumptions-ledger.md) · [`metadata/uncertainty-ledger.md`](../../../metadata/uncertainty-ledger.md) (U-04 forgeability) · [`../construct/embedded-v2.md`](../construct/embedded-v2.md) · [`../predictions/prediction-interface.md`](../predictions/prediction-interface.md) · [`drafts/attic/krym-architecture-revision-plan.md`](../../attic/krym-architecture-revision-plan.md)
