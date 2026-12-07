# 2026-12-07 — Prediction evaluation order and claims host

kind: feedback
uptake: status

## Trigger
The user kept market 15 contract-independent, and placed it after markets 1 and 4 on usefulness. Hosting is either inside the evaluation grant or a separate grant that the evaluation grant depends on.
Prompts: paraphrase-only (no telemetry id on this turn)

## Done
- content: New funding card `site/src/content/cards/funding/claims-registry-host.md` ($10k–$30k, twelve months, one maintainer). Evaluation card depends on it and names campaigns 1, then 4, then 15. At $120k the full campaign is market 1.
- content: Funding hub lede and graph label; claims-registry card links the host ask.
- content: `hanson-abstractions-evaluation.md` status `draft` → `framework` so the card collection schema accepts it and the site can build.
- bookkeeping: This log. HANDOFF recently-shipped line.

## Decisions
- Separate host grant, not a line inside the $50k–$250k evaluation bands. The evaluation card's `dependsOn` is the link.
- Market 15 stays third because a checker on planted bundles is more useful once there are certificates worth reading together. The contract still does not require markets 1 or 4 to pass.
- Host dollar band assumes a paid retainer. An organization that already meets the host criteria and takes the repository without pay can close the ask by accepting the transfer.

## Open / next
- Author may retune the $10k–$30k band.
- Do not file evaluation attempts until `hostIndependent` is true and an unconflicted maintainer can record checks.

## Key paths
- `site/src/content/cards/funding/claims-registry-host.md`
- `site/src/content/cards/funding/prediction-evaluation-program.md`

## Commits
- none
