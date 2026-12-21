# 2026-12-15 — Decision-boundary plan

**Superseded for handoff:** [`2026-12-15-decision-boundary-ceiling.md`](2026-12-15-decision-boundary-ceiling.md) (Parts A and B implemented).

kind: notes
uptake: status

## Trigger
Write a plan for the two review findings: decision-relevant boundary selection, then a coherent capability ceiling. Do not implement either.
Prompts: unresolved (paraphrase)

## Done
- bookkeeping: Wrote `drafts/plans/spine/decision-boundary-and-capability-ceiling.md`. Part A first (Chapter 7 discovery score versus the Chapter 1 stopping rule; observational mutual information versus control). Part B second (keep `AdversariallyVerifiableUpTo` pointwise; add through-ceiling; separate growth).
- bookkeeping: Pointed Spine, the work map, claim-extract's Chapter 7 review, and Backtest Expectation 3 at that plan. Expectation 3 stays open.

## Decisions
- Boundary work comes before the ceiling. The ceiling does not redefine the existing pointwise predicate.
- Selection is the least enlargement that changes a pre-specified failure. A better discovery score is not the tie-break. Incomparable candidates stay unresolved.
- Integer margin, not a real-valued infimum. A single \(\kappa^*\) needs monotone surplus or an explicit check of lower capabilities.

## Open / next
- None — plan executed in `2026-12-15-decision-boundary-ceiling.md` (`d233543278`). Expectation 3 and host \(\kappa^*\) remain open in that log, not here.

## Key paths
`drafts/plans/spine/decision-boundary-and-capability-ceiling.md`

## Commits
- `6d6b66ba5c` Add spine plan for decision boundaries and capability ceilings.
