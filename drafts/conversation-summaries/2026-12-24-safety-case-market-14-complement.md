# 2026-12-24 — Safety-case Market 14 complement copy

kind: correction
uptake: local

## Trigger
Deploy without case (`o`) used Market 14 copy as raw YES; Market 14 YES means deployment criteria are binding, so copy should use 1 − YES. Follow-up: audit other market→parameter links (read-only; no further wiring changes).

## Done
- content: `MarketCopyRow.astro` — optional `complement` on `MarketCopyInfo`; copy buttons write 1 − share and label `1−YES …`.
- content: `PredictionsSafetyCaseDemo.astro` — `marketMeta` supports `{ market, complement }`; `o` uses Market 14 with complement; inspector market buttons match.
- content: `metadata/safety-case-model.yml` + synced `site/src/data/safety-case-model.json` — note on `o` documents 1 − YES illustration.
- housekeeping: session log; HANDOFF recently-shipped line.

## Decisions
- Only Market 14 gets `complement` among wired copy buttons; M18→`pDgivenF` stays raw YES with “not this parameter” tooltips; `b` figure presets already use 1 − doom quotes.

## Open / next
- None for this fix. External pause Metaculus factors remain unhooked if governance branch is modeled later.

## Key paths
- `site/src/components/safety-case/MarketCopyRow.astro`
- `site/src/components/PredictionsSafetyCaseDemo.astro` (`paramMeta.o`, inspector market copy)
- `metadata/safety-case-model.yml` (`parameters.doomGivenAsi.o`)

## Commits
- `df37d8fa24` Fix Market 14 copy for deploy-without-case as 1 − YES.