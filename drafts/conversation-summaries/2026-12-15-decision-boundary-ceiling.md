# 2026-12-15 — Decision boundary and capability ceiling

kind: new-work
uptake: gate

## Trigger
Implement the complete plan in `drafts/plans/spine/decision-boundary-and-capability-ceiling.md`.
Prompts: unresolved (paraphrase)

## Done
- content: `BoundaryDecision.lean`: observational agreement with different control; discovery score can miss the failure-changing enlargement; incomparable enlargements stay unresolved. Chapter 7 treats \(J(C)\) as discovery; Step 6 is observational unless an intervention is present; the helpful-assistant example uses relevance. Chapter 1 footnote: the score does not replace the stopping rule.
- content: `AdversariallyVerifiableThrough` in `Chokepoint.lean`. Pointwise is not downward closed (`1,2,1` surplus). Eventual growth is not a ceiling. Flat cost above budget can pass through-ceiling. Monotone surplus makes pointwise at \(\kappa\) equivalent to through \(\kappa\). `SignatureAudit.verifiable_through_record_channel` maps `verifiable_iff` onto that channel. No `MB10` in that axiom set.
- content: Chapter 43 claim and \(\kappa^{*}\) statement use the through-ceiling margin. Appendix G labels the displayed inequality as pointwise. Expectation 3 stays open.
- bookkeeping: `cd formal && lake build && ./check.sh --no-build`: `Build completed successfully (2278 jobs).` `Axiom budget check passed (155 theorems, no drift).` `SpineModel check passed (18 bridge independence theorems + 2 consistency exports).` `make check`: `## Check — pass`. `./build.sh`: exit 0; `dist/pdf/towards-superintelligence-alignment.pdf` present.
- bookkeeping: `chapter-informal-edges.yml` adds **ch07 → ch11** (Step 6 observational vs control forward to capability chapter). Listed in `chapter-informal-dependency.md`; combined reading DAG transitively thins it because **ch07 → ch08 → ch11** already holds.

## Decisions
- Chapter 7 has no `{leanbox}` (first-use is Chapter 10).
- `AdversariallyVerifiableUpTo` is unchanged. Shared-chokepoint theorems still use the pointwise reading.
- No `ch07.jsonl` yet; claim-extract notes the prose split.

## Open / next
- Host \(\kappa^{*}\) and Backtest Expectation 3 remain unpaid.
- `System`/`Boundary` certification gap and v2 assembly remain out of scope.

## Key paths
`formal/AlignmentProofSpine/BoundaryDecision.lean`, `formal/AlignmentProofSpine/Chokepoint.lean`, `chapters/ch07-finding-boundary.tex`, `chapters/ch43-verifiability-and-ontology-adequacy.tex`

## Commits
- `d233543278` Implement decision-boundary Lean spine and calibrate Ch. 7/43 prose.
