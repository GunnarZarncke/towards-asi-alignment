# Session — RI declarations on Appendix P market cards

- **kind:** new-work
- **uptake:** status

## Trigger

- User: per-market field evidence + sworn testimony sections on prediction cards, sourced from RI extract; link to field news for catalog.

## Done

- **content** — `metadata/predictions/ri-lab-testimony/market-{01,04–14,16,18}.md`; `sync-predictions.mjs` merges after Closest existing work.
- **housekeeping** — `sync-all.mjs` lists `metadata/predictions/ri-lab-testimony` as `sync:predictions` input.

## Verification

- `node site/scripts/sync-predictions.mjs` → `sync-predictions: wrote 20 cards and predictions.json`

## Open

- Markets 2, 3, 15, 17: no overlay files (no packet match).