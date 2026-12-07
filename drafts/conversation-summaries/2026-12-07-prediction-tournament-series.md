# 2026-12-07 — Prediction tournament series

kind: new-work
uptake: local

## Trigger

User asked for a funding ask covering the spine-ordered sequence of prediction-market tournaments (all markets, partly parallel).

## Done

- content: `site/src/content/cards/funding/prediction-tournament-series.md`. Waves 0–7. Bands $60k (wave 1), $220k (through wave 3), $480k (through market 18). Depends on the claims-registry host. Community listing and forecasting companion stay unnamed.
- content: related links on the host card and the staffed evaluation card. Graph label `Prediction tournaments`. Funding index lede mentions the series.
- verification: `http://localhost:4321/cards/funding/prediction-tournament-series/` loads after a dev-server restart. Funding index lists `$60,000 – $480,000 · 24 mo · 1–4 people` and a Claims host → Prediction tournaments edge.

## Also

- correction: search index omitted every funding card and the external-service card. `build-search-index.mjs` now walks all card directories except `references/`, still skips `status: draft`. Rebuilt `public/search-index.json` (453 entries). URL diff of non-reference, non-draft cards: 0 missing.

## Open

- Staffed evaluation card still campaigns markets 1, then 4, then 15. This series does not replace that grant.
