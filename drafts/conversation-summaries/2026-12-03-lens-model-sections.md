# 2026-12-03 — Lens model sections

kind: feedback
uptake: local

## Trigger
Rasmus Herlo asked whether a lens guarantee is stable against disturbances, and that each lens card show its model rather than prose alone. Add a Model section to each lens card: inputs, the rule, and what the model leaves open, with symbols glossed and neighboring cards linked.
Prompts: paraphrase-only (no telemetry id on this turn)

## Done
- content: Model text for all 26 lenses in `site/scripts/lib/lens-models.mjs`, assigned onto each row in `lenses-data.mjs`. First mention of another lens (or correction-channel integrity) linked in the existing body sentences.
- content: `sync-lenses.mjs` renders `### Model` and rejects a model that lacks **Given.**, **Rule.**, **Leaves open.**, or a markdown link.
- bookkeeping: `cd site && node scripts/sync-lenses.mjs` wrote 27 cards. Check: `sync-lenses: check mode, all up to date.`
- bookkeeping: Overview card GitHub links moved to the current pin `42c442985fc71620107acd1c233c7ba3c0d08368` because sync rewrites them from `repoBlobBase()`.

## Decisions
- Model prose lives in `lens-models.mjs` rather than inline in the lens registry, so the registry stays the node list. `docs/MAINTAINER.md` points at both files.

## Open / next
- Quotes on the lens cards are still unlinked, on purpose.
- Left unstaged (not this session): `SYNTHESIS.md`, `2026-12-03-last-safety-review-card.md`, `2026-12-03-tsa-v180-note.md`, `site/src/data/card-redirects.json`, `site/src/data/chapter-reading-graph.json`, `drafts/lw-scan-2026-11-19-*.json`, `reports/`, `research_notes/`.

## Key paths
- `site/scripts/lib/lens-models.mjs`
- `site/scripts/lib/lenses-data.mjs`
- `site/scripts/sync-lenses.mjs`

## Commits
- `4ca845114b` Add a Model section to each lens card.
