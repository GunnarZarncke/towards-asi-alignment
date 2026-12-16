# 2026-12-05 — Export pair-per-publication convention

kind: correction
uptake: rule

## Trigger

Owner: one LOG + SUMMARY pair per `kx publish`; append while drafting; freeze after publish; new date prefix for the next cycle. Align with EpistemicMemory / bubble connector lineage.

Prompts: paraphrase-only

## Done

- content: `knowledge-export/tsa/index.md` — **Publication pairs** table and frozen-pair list.
- content: Restored frozen `2026-11-26_tsa_*` (pub 2026-11-27) and `2026-12-03_tsa_*` (pub 2026-12-03); consolidated former orphan LOGs into `2026-12-03_tsa_LOG.md`; draft `2026-12-05_tsa_*`.
- housekeeping: `AGENTS.md` bubble bullet; `docs/MAINTAINER.md` export row; HANDOFF shipped line; INDEX rows; superseded pulse log `2026-12-05-knowledge-export-pulse.md`.
- housekeeping: End-of-session commit + `bin/kx publish tsa` (owner request).

## Decisions

- Filename date = day the **pair was opened**, not last edit.
- Draft pair was `2026-12-05` until publish; next pulse needs a new date prefix.

## Open / next

- Next publication: new `YYYY-MM-DD_tsa_*` pair only.
- Optional: vendor updated `KNOWLEDGE_EXCHANGE.md` / `AGENT_INSTRUCTIONS` from template after template push.

## Key paths

- `knowledge-export/tsa/`
- `/Users/GunnarZarncke/repos/bubble_connector_template/`

## Commits

- `c487da4c4e` Adopt one LOG+SUMMARY pair per TSA knowledge publication.
- `bin/kx publish tsa` → `3bbb19e666`, `31ecd0216d`, `c9c45c691a` on knowledge-tsa (`Source-Commit` `9bee551d08` on third publish).
- content: Template `AGENT_INSTRUCTIONS.md` § LOG/SUMMARY convention rewritten shorter: pair definition, filename date, one pair per publish, markers as a short list (`dd1e407`).
- housekeeping: bubble-connector-template committed locally; push `origin main` from `/Users/GunnarZarncke/repos/bubble_connector_template` (not pushed this session).