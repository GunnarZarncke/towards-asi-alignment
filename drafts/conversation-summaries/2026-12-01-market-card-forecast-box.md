# 2026-12-01 — Market card forecast box

kind: new-work
uptake: local

## Trigger
Individual market cards should show the same forecast box as the predictions listing.
Prompts: paraphrase only

## Done
- content: Shared `PredictionForecastBox` used by the hub panels and each catalog market card (`/cards/prediction/market-NN/`). FutureSearch snapshot, short question, and Metaculus embed priority match the listing.
- bookkeeping: Checked market 1 (OTHER 72 / NO 19 / YES 9) and market 14 (NO 60 / YES 40) on the dev server; hub listing still renders the same boxes (`200` on `/predictions/` and both card URLs).

## Decisions
- Forecast data stays in `predictions.json`. Card pages look up the market by `predictionNumber` instead of copying the snapshot into card frontmatter.
- External factor cards keep their existing Metaculus embed. They are not catalog markets.

## Open / next
- None for this box. Live Metaculus embeds still replace the snapshot when `metaculusEmbedId` is set.

## Key paths
- `site/src/components/PredictionForecastBox.astro`
- `site/src/pages/cards/[...slug].astro`
- `site/src/components/PredictionMarketPanel.astro`

## Commits
- `0b5b55f54a` Show the same FutureSearch forecast box on market cards as on the hub.
