# 2026-12-14 — Divided authority on the criteria graph

kind: new-work
uptake: local

## Trigger
Place divided authority on the lenses graph: determine the missing edges, prove them in the existing relation style, and check the rendering.
Prompts: paraphrase

## Done
- content: Three edges. `dividedAuthority → robust` specializes (unit control; coalition moves are the disturbances). `deontic → dividedAuthority` composes (the ban is the complement of the safe region). `dividedAuthority – correction` is rigid incompatibility when a correction is a coalition step and aims outside the region.
- content: Proofs in `FrameAuthority.lean` and `authorityCorrectionIncompat` in `FrameIncompatibility.lean`. Registries, graphs a/b/c, inventory row, relations note.
- content: No edge to control or to selection stability. A safety rate is not path-closure. The step model has no selector.
- bookkeeping: Lens cards regenerated. Site graph and `drafts/alignment-frames-relations.svg` (and variant x) re-rendered. The specialize label carries two trailing blank lines so it sits above the arrow.
- content: Krier field-news card links robust invariance, the non-compensatory constraint, and correction. The correction quote is the Chapter 26 sentence on a preserved pathway.
- correction: Removed the layout-only `state_corr_gap` node. State–correction is one edge. Graph b keeps an invisible `state → weighted_scalar` rank edge; without it certification edges make the ranking infeasible.
- correction: Removed the invisible `selection → proof` and `viable → safecase` edges. On graph a, Warrants now sits above Guarantees.

## Decisions
- Authority-closure is robust invariance with a trivial control, not a second quantifier and not existential viability.
- The correction conflict is the robust–correction situation class, with acceptance rewritten as closure under coalition steps. Boundary: the corrector is not a coalition step.
- Control and selection stay related cards. They are not graph edges.

## Open / next
- None for this session (graph and proofs shipped in `f7a545f60f`).
- Research follow-up (not scheduled): the step model still does not say which coalitions can force an outcome against an active defender.

## Key paths
- `formal/AlignmentProofSpine/FrameAuthority.lean`
- `formal/AlignmentProofSpine/FrameIncompatibility.lean` (`authorityCorrectionIncompat`)
- `drafts/alignment-frames-relations.dot`

## Commits
- `f7a545f60f` Put divided authority on the criteria graph.
