# 2026-12-29 — METR findings on market field-evidence sections

kind: new-work
uptake: status

## Trigger

User asked whether METR’s embedded Anthropic findings relate to TSA subproblems, then asked to add evidence with references to the METR reports on the markets’ evidence sections for the strong mappings.
Prompts: `6502b550-076f-4f2e-8b54-34f9a817f590`, `06e786bd-2e2d-4218-8b34-93a27cee9037`

## Done

- content: `metadata/predictions/metr-anthropic-embedded/market-{01,04,05,06,08,09,10,12,13,14,18}.md` — quoted METR control and alignment assessment findings, with report links. Each file states that the observations are not a qualifying attempt.
- content: matching Field evidence intros and source lines on the Rhode Island overlays for those markets.
- housekeeping: `site/scripts/sync-predictions.mjs` appends the METR overlay after the RI overlay; `sync-all.mjs` lists the new directory.
- housekeeping: `cd site && npm run sync:predictions` → `sync-predictions: wrote 20 cards and predictions.json`. `make check` → `## Check — pass`. Local Market 1, Market 9, and Market 2 pages loaded; Market 2 has no METR section.

## Decisions

- Strong mappings only: Markets 1, 4, 5, 6, 8, 9, 10, 12, 13, 14, and 18. Weaker mappings (2, 3, 7, 11, 15, 16, 17) were left unchanged.
- METR excerpts sit beside the RI testimony under Field evidence. They describe one lab in late 2026 and do not resolve the markets.
- Market 14 notes that the reports concern internal deployment, not the public generally-deployed listing.

## Open / next

- Alignment-assessment news card, if asked.
- Weaker mappings, if asked.

## Key paths

- `metadata/predictions/metr-anthropic-embedded/`
- `metadata/predictions/ri-lab-testimony/`
- `site/scripts/sync-predictions.mjs`

## Commits

- `8c77bb9154` — Cite Del Monte semantic erosion in Chapter 3; METR market field evidence.
