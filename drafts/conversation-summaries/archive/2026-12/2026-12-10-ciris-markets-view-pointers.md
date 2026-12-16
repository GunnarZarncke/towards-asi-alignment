# 2026-12-10 — CIRIS markets-view pointers

kind: notes
uptake: local

## Trigger
Add the four pointers to the CIRIS markets view: the CIRIS card, the claims-registry card, the predictions draft beside the sketch, and one clause in the Market 4 note.
Prompts: paraphrase-only (no telemetry id)

## Done
- content: Linked the RATCHET explorer markets view from `reference/field-agendas/data/agendas/ciris.yml` (status sentence and link), the claims-registry card, `drafts/predictions-post.md` beside the CIRIS sketch, and the Market 4 authbar in `appendices/appP-bridge-predictions.tex`. The sentence is that each registry contract is mapped onto agent 3.0, with no YES/NO/OTHER branch and every stake unscored.
- bookkeeping: Regenerated the CIRIS card and field-agenda index. `cd site && node scripts/sync-field-agendas.mjs` printed `sync-field-agendas: 31 agenda cards, field-agendas.json, index markdown (generated).` Diff of the pointer files is those four sources plus the generated card and index.

## Decisions
- Left the wagers out of outcome files, FutureSearch panels, the safety-case calculator, and evidence rows.
- Left the agent 3.0 battery result and the Market 4 authority-change reading unchecked.

## Open / next
- Read RATCHET `experiments/claims_registry/m4_battery/review-v3.0.0/RESULT.md` before changing the CIRIS card's "not run" status.
- Settle the authority-change reading in sketch review before any contract or manuscript clarification.

## Key paths
- `reference/field-agendas/data/agendas/ciris.yml`
- `site/src/content/cards/external-services/ai-safety-claims.md`
- `drafts/predictions-post.md`
- `appendices/appP-bridge-predictions.tex`

## Commits
- none
