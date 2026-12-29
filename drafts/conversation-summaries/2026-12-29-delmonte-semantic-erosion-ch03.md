# 2026-12-29 — Del Monte semantic erosion in Chapter 3

kind: new-work
uptake: local

## Trigger
User asked to cite Christian Del Monte's semantic-erosion work as in-the-wild evidence of the grounding-drift mechanism in the manuscript.
Prompts: `76fb4954-7fb4-4df9-b4f4-8237c3c8a48d`, `827f3096-d4ed-46c6-b6ea-eaf5f9610a87`

## Done
- content: Chapter 3, after abstraction-gap exploitation, cites Del Monte's Java Magazin / devm.io article and the GitHub refactoring experiment as current-tool evidence of the silent-gap shape. Claim stays calibrated: not MB9 discharge, not a superintelligence claim.
- content: Bib keys `delmonte2026semanticerosion` and `delmonte2026semanticerosionexp`; matching `\bibsummary` lines; C-012 support and references updated.
- bookkeeping: `make check` → `## Check — pass` (citations: `Citation check passed (564 keys cited, 781 keys in bib).`; summaries: `Bibliography summary check passed (623 summaries for 623 bib keys).`).
- bookkeeping: `cd site && npm run sync:chapters && npm run sync:chapter-cards && npm run sync:reference-cards`. Generated `site/src/content/book/ch03.md` contains the RightsHolder paragraph and both reference links.

## Decisions
- Home is Chapter 3 (grounding viability), not Chapter 24. Chapter 24 is labels surviving while referents change; Del Monte is identifiers changing while usual checks stay green.
- Two sources: the published article for the field report, the experiment repo for the multi-model runs and glossary control.
- Lean unchanged. `MB9_grounding_certificate_soundness` remains a bridge.

## Open / next
- Author review of the Chapter 3 paragraph.

## Key paths
- `chapters/ch03-dynamical-guarantee.tex`
- `references/manuscript-citations.bib`
- `metadata/claims-ledger.md` (C-012)

## Commits
- `bf6efc8edc` — Cite Del Monte semantic erosion in Chapter 3; METR market field evidence.
