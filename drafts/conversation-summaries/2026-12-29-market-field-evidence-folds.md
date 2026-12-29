# 2026-12-29 — Fold market field-evidence source sections

kind: correction
uptake: local

## Trigger

User asked to make market Field evidence sections foldable and folded by default, then asked to keep the Field evidence header and source summary visible and fold only the long source sections.
Prompts: `87512e2c-0858-42b0-9629-bae9bc4076fe`, `7415ba02-f03e-4c8e-b0d6-3b73b38a5761`

## Done

- content: `site/scripts/sync-predictions.mjs` keeps `## Field evidence (current state)`, the intro, and the Sources line visible, and wraps each later source section (`Rhode Island declarations`, `METR Anthropic assessments`) in a closed `<details>`.
- content: `site/src/styles/global.css` styles those source folds. `cd site && npm run sync:predictions` → `sync-predictions: wrote 20 cards and predictions.json`.
- housekeeping: `make check` → `## Check — pass`. Live Market 1 shows the heading and sources, with both source folds closed; opening Rhode Island reveals the quotes. Market 7 has one closed Rhode Island fold. Market 2 has no Field evidence.
- notes: Strong-mapping markets show a second closed **METR Anthropic assessments** fold; Markets 7, 11, and 16 have Rhode Island testimony only.

## Decisions

- The Field evidence heading stays an `h2`. Only the long quoted source blocks fold.
- Fold CSS lives in `global.css` because a conditional Astro `<style>` on the card page was emitted uncompiled after `</html>`.

## Open / next

- None for this fold layout.

## Key paths

- `site/scripts/sync-predictions.mjs`
- `site/src/styles/global.css`

## Commits

- `8c77bb9154` — Cite Del Monte semantic erosion in Chapter 3; METR market field evidence.
