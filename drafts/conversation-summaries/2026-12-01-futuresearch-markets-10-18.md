# 2026-12-01 — FutureSearch markets 10–18

kind: new-work
uptake: status

## Trigger
User supplied published FutureSearch reports for markets 10–18; end-of-session commit including hub prediction-card copy tweaks.

Prompts: (session paraphrase)

## Done
- bookkeeping: `improvisedForecast` on markets 10–18 in `metadata/predictions.yml`; archive snapshots `futuresearch-market-10`–`18-2026-11-30.md`; README index updated (Market 16 publish supersedes API draft).
- content: User tightened catalog `purpose` / `aggregation.blurb` / `graphPlaceholder` in `metadata/predictions.yml`.
- bookkeeping: `PredictionImprovisedForecast.astro` dropped redundant listing-platform note; `PredictionsGraphPlaceholder.astro` notes FutureSearch until listing.
- housekeeping: Corrected typo `wekaly` → `weakly` in aggregation blurb before commit.
- status: `cd site && npm run sync:predictions` → `wrote 20 cards and predictions.json` (gitignored outputs).

## Decisions
- Market 14 hub stores YES 40% / NO 60% (binary). Markets 1–18 all have FutureSearch snapshots; 19–21 unchanged.

## Open / next
- Optional: push; Metaculus listing per plan. Markets 19–21 have no FutureSearch run in scope.

## Key paths
- `metadata/predictions.yml`
- `drafts/predictions/futuresearch-market-*-2026-11-30.md`
- `site/src/components/PredictionImprovisedForecast.astro`

## Commits
- `eaa83a66aa` Add FutureSearch hub forecasts for markets 10–18 and refine prediction UI.