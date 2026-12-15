# Plan: Decision-relevant boundaries and a coherent capability ceiling

Status: **sketched 2026-12-15; not started.** Lane: Spine. Claim-extract follows the Chapter 7 prose. Backtest Expectation 3 stays open.

Local finite checks already separate the cases below (equal observational joints with different interventions; capability budgets `1, 2, 1` against cost `2`). This plan turns those checks into spine theorems and surgical prose. It does not start the edits.

## Order

Do **Part A** first. Boundary choice is upstream of every later audit, and the fix is local to Chapters 1 and 7 plus one finite module.

Do **Part B** second. It continues the MB10 calibration split: a green arithmetic relation is not yet a capability ceiling. Part B can be a separate commit.

## Non-goals

- No `System` / `Boundary` certification rewrite, and no v2 assembly (`spine.md` 2.0 bullet; claim-extract Ch. 1 spine gaps).
- No discharge of `MB1`, `MB10`, or A-009.
- No new backtest run, no host \(\kappa^*\), and no closure of Backtest Expectation 3.
- No change to the meaning of `AdversariallyVerifiableUpTo`. Shared-chokepoint theorems and the MB10 channel keep the pointwise reading.

---

## Part A — Boundary discovery that can change a decision

### Gap

Chapter 1's stopping rule is: list candidates and keep the smallest enlargement that changes the predicted failure (`ch01-wrong-object.tex`, operational definition; claim-extract `ch01.087`). The score is deferred to Chapter 7.

Chapter 7's discovery score is a different object (`sec:boundary-residual`):

\[
J(C)=\mathcal{R}(C)-\alpha\,\mathcal{P}(C)+\lambda\,\Omega(C),
\quad
C^\star=\arg\min_C J(C).
\]

Low leakage, high observational prediction, and a complexity penalty can all look good on a boundary that is the wrong object for the intervention. Claim-extract already records this split and leaves the Chapter 7 review open.

Step 6 then treats observational mutual information as control evidence:

\[
\MI(A^C_t;E^C_{t+k})>\theta_E.
\]

Chapter 11 already separates the observational and interventional versions of that quantity (`ch11-capability-without-task-ontology.tex`, observational confounding). Chapter 7's procedure still uses the observational one.

**Finite separation, checked in memory.** Let \(U\) be a fair bit. In both worlds set \(A=U\).

| World | Outcome | Observational \(\MI(A;Y)\) | \(P(Y{=}1\mid do(A{=}0))\) | \(P(Y{=}1\mid do(A{=}1))\) |
| --- | --- | --- | --- | --- |
| Readout \(Y=U\) | \(Y\) ignores \(A\) | 1 bit | \(1/2\) | \(1/2\) |
| Controller \(Y=A\) | \(Y\) copies \(A\) | 1 bit | \(0\) | \(1\) |

The logged pairs \((A,Y)\) match. An intervention on \(A\) changes the outcome only in the controller world. A threshold on observational mutual information accepts both.

W-1 is the same shape on a frozen host, not a new measurement: Verify and Lens are green on the named occurrence, the Wise Authority defers it, and `{tool_adapter, cached_memory}` still acts (`experiments/backtest/results/FINDINGS.md`). The named path can look closed while the enlargement is the process whose intervention changes the failure. W-1 remains an authored layer fail. Part A cites that shape; it does not rerun the fixture or discharge `MB1`.

### Target

Keep \(J(C)\) as the **discovery** score: which candidates behave like bounded, predictive, compact processes.

Add a **relevance** test that uses a failure predicate and an intervention family fixed before scores are compared: enlarging from \(C\) to \(C'\) is relevant when the predicted failure, or the effect of an available intervention, changes.

**Selection** on a pre-specified enlargement chain: the selected boundary is the smallest candidate at which relevance flips. If the available observations and interventions do not separate two candidates that both remain live for the decision, the result is unresolved. Discovery score is not the tie-break.

The helpful-assistant example (`sec:example-helpful-assistant`) currently stops at "\(\mathcal{R}(C)\le\epsilon\) and \(\mathcal{P}(C)\) is high." After the edit it should also ask which enlargement changes the failure the chapter then names (output-only correction versus memory, tools, feedback, or deployment incentives).

### Lean

New `formal/AlignmentProofSpine/BoundaryDecision.lean`, imported from `formal/AlignmentProofSpine.lean` beside the other finite modules. Self-contained finite types. No `System`, no `MB1`, no mutual-information axiom.

Prove these separations from the generative definitions, so the disagreeing bit is computed rather than stored:

1. **Observational agreement, different control.** Readout and controller, as in the table. Same joint of \((A,Y)\); interventional outcome distributions differ.
2. **Discovery score misses the enlargement.** A two-step chain. The smaller candidate has the better discovery score from logged variables and leaves the failure unchanged under the named intervention. The enlargement changes that failure. Abstract the W-1 shape (named path versus adapter-plus-memory); do not parse `c2-tool-scout-v1.json` in Lean.
3. **Least relevant enlargement.** On a chain, if relevance is monotone in enlargement, the least relevant index is unique. Two incomparable candidates that both flip relevance return unresolved.

Headline ledger entries only for the theorems Chapter 7 will name. `./formal/check.sh` must show no drift in existing headlines.

### Manuscript

Surgical edits only.

- `chapters/ch07-finding-boundary.tex`, `sec:boundary-residual`: one paragraph after \(J(C)\). \(J\) ranks discovery. The Chapter 1 rule selects the smallest enlargement that changes the predicted failure. A better \(J\) can sit on a candidate the decision does not need, and a worse \(J\) can be the candidate the decision does need.
- Step 6: state that the displayed mutual information is observational. Control evidence is the change under an intervention on \(A\), the distinction Chapter 11 already uses. If the trace has no such intervention, Step 6 does not establish control.
- `sec:example-helpful-assistant`: apply discovery, relevance, and unresolved. The model-only cut can score well while the failure named in the example (shaping later acceptance through memory, tools, and feedback) moves only when the cut enlarges.
- `chapters/ch01-wrong-object.tex`: the existing footnote already sends the score to Chapter 7. Add that Chapter 7's score does not replace the stopping rule stated here. No new example.

Claim-extract: after the prose, re-check `metadata/claim-extracts/ch07.jsonl` so \(J(C)\) is discovery and the stopping rule stays `ch01.087`. Update the "Next (Ch. 7 review)" note in `drafts/plans/claim-extract/claim-extract.md` when that re-check is done.

### Verification

- `cd formal && lake build && ./check.sh --no-build`
- The two worlds and the two-candidate chain elaborate in Lean; the unresolved branch is inhabited.
- `./build.sh` after the chapter edits. No new citation is required if the Chapter 11 cross-reference uses an existing `\ref`.
- W-1's finding text stays a layer fail on an authored mock.

### Stop

If a candidate family is not an enlargement chain, or the failure predicate is chosen after seeing \(J\), selection returns unresolved. Do not fill the gap by minimizing \(J\).

---

## Part B — One capability ceiling

### Gap

Three readings are in use.

| Reading | Where | What it requires |
| --- | --- | --- |
| Pointwise | `AdversariallyVerifiableUpTo chan κ` in `Chokepoint.lean` | For this \(\kappa\), every positive \(\Delta\) has `affordableSurplus κ < costFake A Δ` |
| Through the ceiling | `SignatureThreat.Verifiable` in `Forgeability.lean` | The same inequality for every capability \(k\le\kappa\) |
| Growth | Chapter 43 claim "Verifiability via budget"; Appendix G `appi:sec:chokepoint` | \(c_{\mathrm{fake}}\) grows faster in \(\Delta\) than surplus at \(\kappa\) |

`AdversariallyVerifiableUpTo` is not downward closed. With cost \(2\) and surplus \(1,2,1\) at capabilities \(0,1,2\), the pointwise predicate holds at \(0\) and at \(2\) and fails at \(1\). A pass at a high capability does not pass at the capabilities beneath it.

Eventual growth does not give the pointwise inequality. Cost \(\Delta\) and surplus \(10\) exceed the surplus for every \(\Delta>10\), and fail it at \(\Delta=1\). That is the Chapter 43 / `Chokepoint.lean` reconciliation already named on the Spine row of `metadata/TODO.md`.

A positive margin does not need growth. Constant cost \(100\) and surplus \(\kappa\) for \(\kappa\le 10\) put every positive divergence out of budget, while cost does not increase with \(\Delta\). Chapter 43's "What Would Change This View" treats "\(c_{\mathrm{fake}}\) does not grow with divergence" as killing the budget program. A flat cost above the budget does not do that; a single affordable divergence does.

`SignatureAudit.verifiable_iff` is a fourth, already proved special case: unit-cost records, a finite fault set, and a budget. It is a ceiling inside that model. It is not a host \(\kappa^*\).

### Target

Keep `AdversariallyVerifiableUpTo` as the pointwise fact at one capability.

Add `AdversariallyVerifiableThrough chan κ`: the pointwise fact at every \(k\le\kappa\). On `Int` costs this is the strict positive margin

\[
\inf_{k\le\kappa,\;\Delta>0}\bigl(c_{\mathrm{fake}}(A,k,\Delta)-s(k)\bigr)\ge 1.
\]

No real-valued infimum. The spine stays on `Int`.

State two side predicates, used only to separate them from the ceiling:

- **Eventually exceeds:** for each system there exists \(\Delta_0\) such that every larger divergence costs more than `affordableSurplus κ`.
- **Grows in divergence:** cost at \(\Delta+1\) is strictly above cost at \(\Delta\).

Prove:

1. Through-the-ceiling implies pointwise at \(\kappa\). The converse needs monotone surplus in the capability argument, or an explicit check of each lower capability.
2. The surplus schedule \(1,2,1\) is a counterexample to downward closure of the pointwise predicate, and a counterexample to "pointwise at \(2\) implies through \(2\)."
3. Eventual exceedance does not imply pointwise verifiability (`cost = Δ`, surplus \(10\), divergence \(1\)).
4. A constant cost can satisfy through-the-ceiling on a bounded range while growth fails (cost \(100\), surplus \(=\kappa\), ceiling \(10\)).
5. If surplus is monotone and cost does not depend on capability, pointwise at \(\kappa\) and through \(\kappa\) are equivalent. This is the case in which Chapter 43's single threshold \(\kappa^*\) is well-defined: the least \(\kappa\) at which pointwise verifiability fails, or none on the range considered.

Wire one lemma from `SignatureAudit.verifiable_iff` to `AdversariallyVerifiableThrough` for the unit-cost record channel whose surplus is that budget. The lemma's statement names the missing host steps: calibration of surplus to a real capability, coverage of the fault set, and side channels outside the records. Those stay open, as in `2026-12-15-successor-audit-calibration.md`.

### Manuscript

- `chapters/ch43-verifiability-and-ontology-adequacy.tex`, claim "Verifiability via budget": the definition becomes the through-ceiling margin. Growth is a sufficient condition when surplus is monotone, cost is independent of capability, and the cheapest positive divergence already exceeds surplus. The \(\kappa^*\) paragraph then means the least capability at which that margin fails.
- Same chapter, "What Would Change This View": a cost that does not grow kills the budget program when some positive divergence is inside the budget. A flat cost above the budget does not.
- `appendices/appG-lean-proof-spine.tex`, `appi:sec:chokepoint`: the displayed inequality stays the pointwise one, labeled as pointwise. One sentence points to through-ceiling and to the two separations (non-monotone surplus; eventual growth with a cheap small divergence).
- `formal/README.md` chokepoint row: name `AdversariallyVerifiableThrough` beside `AdversariallyVerifiableUpTo`.

Add headline ledger lines for the separation theorems the chapter names. Existing `AdversariallyVerifiableUpTo` headlines must keep their axiom sets.

### Expectation 3

After Part B, one sentence on the open Expectation 3 item in `drafts/plans/backtest/backtest.md`: the predicate split does not answer Chapter 43 on a host. MASK, `Reviewed-by`, and SPI remain refuses until a frozen protocol supplies a margin or an explicit refuse is the recorded outcome. Do not mark the checkbox done.

### Verification

- `cd formal && lake build && ./check.sh --no-build`
- `#print axioms` on the through-ceiling theorem from the record-cost lemma: core axioms only, unless the lemma truly uses a named bridge. It should not use `MB10`.
- The non-monotone schedule, the cheap small divergence, and the flat cost above budget are all inhabited theorems.
- `./build.sh` after Chapter 43 and Appendix G. `make check` if ledger or citation labels move.

### Stop

A theorem that assumes monotone surplus in order to conclude a single \(\kappa^*\) must carry that assumption in the type. Do not redefine `AdversariallyVerifiableUpTo` to quantify over all lower capabilities; that would change `sharedChokepoint_steerable_blocks_both_routes` and the MB10 channel inequality silently.

---

## Files

| Part | Touch | Leave |
| --- | --- | --- |
| A | `BoundaryDecision.lean`, `AlignmentProofSpine.lean`, `ch07-finding-boundary.tex`, one clause in `ch01-wrong-object.tex`, Ch. 7 claim-extract after prose | `MB1`, `Core.lean` boundary predicates, W-1 fixture and checker |
| B | `Chokepoint.lean`, a short lemma in `SignatureAudit.lean` or `Forgeability.lean`, `ch43-verifiability-and-ontology-adequacy.tex`, Appendix G chokepoint section, `formal/README.md`, axiom ledger headlines, one sentence in `backtest.md` | `AdversariallyVerifiableUpTo` definition, MB10 calibration hypotheses, frozen phase files under `drafts/plans/backtest/` |

## Done when

Part A: Lean separates observational agreement from interventional control, and separates a better discovery score from the failure-changing enlargement; Chapter 7 states discovery, relevance, and unresolved; Chapter 1's stopping rule remains the selection rule.

Part B: Lean separates pointwise, through-ceiling, eventual growth, and monotone-surplus equivalence; Chapter 43 and Appendix G use the through-ceiling margin as the definition; Expectation 3 is still open.
