# 2026-11-30 — Observatory knowledge integration

kind: new-work
uptake: status

## Trigger
Import AntoniaFi/knowledge-observatory; site and App B pointers; tsa export and append-only LOG; dedupe bubble agent docs; end-of-session commits.
Prompts: (session paraphrase)

## Done
- content: `kx import AntoniaFi observatory`; `SYNTHESIS.md` import map; site starting-points, what-map-misses, field hub; App B intervention row (`0f72a7a24d`).
- content: `knowledge-export/tsa` SUMMARY update; new `2026-11-30_tsa_LOG.md` (did not edit published `2026-11-26_tsa_LOG.md`); `index.md` SUMMARY vs LOG rules (`dc834ca390`, `519a93ed97`).
- housekeeping: Removed `AGENT.md`; bubble rules consolidated in `AGENTS.md`; `MAINTAINER` + `KNOWLEDGE_EXCHANGE` + `kx_test.sh` (this session cleanup commit).
- housekeeping: `./build.sh` passed before site/App B commit (`0f72a7a24d`).

## Decisions
- Observatory on spec sheet / funder path / funding card: no (like Compendium).
- Republish Observatory text into `knowledge-export/tsa`: no.
- LOG: new dated `*_tsa_LOG.md` per disclosure after publication; state in SUMMARY.

## Open / next
- `bin/kx publish tsa` when ready (new LOG file not on remote `knowledge-tsa` yet).
- Push local `main` (ahead of origin) when asked.
- Optional: taxonomy crosswalk Observatory 16 topics ↔ TSA bridges (private note).

## Key paths
- `knowledge-import/AntoniaFi/observatory/`
- `knowledge-export/tsa/`
- `SYNTHESIS.md`
- `metadata/concepts/bodies/field-map-starting-points.md`

## Commits
- `57b5a541b8` Import knowledge from AntoniaFi/observatory
- `051d57582f` Record AntoniaFi observatory import and TSA cross-feed map
- `0f72a7a24d` Point readers to AI Safety Observatory on site and in App B
- `519a93ed97` Note Observatory bubble import in the tsa knowledge export
- `dc834ca390` Fix tsa feed LOG as append-only per disclosure file
- `15d4613f20` Session handoff for Observatory bubble import and tsa export.
- `fd0684ec0f` Remove redundant AGENT.md and consolidate bubble connector rules.