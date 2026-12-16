# 2026-12-09 — Predictions post transcript edit

kind: correction
uptake: local

## Trigger
Update the LessWrong predictions draft using transcript extracts and short joins; fill what the interview supports and mark what is missing. Review TSA material for inclusion and references.
Prompts: paraphrase-only (no telemetry id)

## Done
- content: Rebuilt `drafts/predictions-post.md` from the interview, including the dependency example, technical contracts, composition and decomposition failure, initial forecasts, sketches, and hosting. Linked the current TSA graph, catalog, calculator, appendix and funding cards where relevant.
- bookkeeping: Updated the handoff and index. The inline Python transcript provenance and gap check reported `Transcript check passed: 134 fragments; 2 two-word stitches; 9 balanced gap blocks.` The IDE linter reported `No linter errors found.`

## Decisions
- Kept new explanatory wording in `<gap>` blocks. The prior derivation is not spoken in the transcript, so the draft points to the calculator rather than reproducing it.
- Checked Market 4 and its CIRIS evidence against the live registry; byte-for-byte contract prose is not interview prose. Used Metaculus’s public question-writing guidance to distinguish registry adjudication from platform resolution.

## Open / next
- Author can supply transcript wording or relax the constraint for the derivation, exact contract and forecast details, and the remaining governance and evidence gaps.

## Key paths
- `drafts/predictions-post.md`
- [`predictions-post-before-transcript-edit.md`](../predictions-post-before-transcript-edit.md) — pre-edit draft, restored separately at the author's request on 2026-12-15. Recovery check: `Restored the original text through its final footnote; current draft unchanged.`
- `drafts/predictions-transcript.md`
- `metadata/predictions.yml`
- `appendices/appP-bridge-predictions.tex`

## Commits
- none
