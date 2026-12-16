# 2026-12-01 — Release notes v1.8.0

kind: new-work
uptake: status

## Trigger
User asked what changed since the last release, then asked for release notes.
Prompts: paraphrase only

## Done
- content: Drafted `RELEASE_NOTES.md` section **v1.8.0 — 2026-12-01 — Alignment criteria and bridge forecasts** (newest first). Commit hash left pending; tag not cut.
- bookkeeping: This log, HANDOFF recently-shipped line, INDEX row.

## Decisions
- Version is **1.8.0** (minor): alignment criteria are a new framework object (lens cards, Lean relations, spin-out paper), with the FutureSearch layer on the existing prediction markets. Citation and field-news work rides along.
- README, `docs/MANUSCRIPT.md`, `site/.gitignore`, `sync:releases`, and the annotated tag stay for the release cut. The site reads `RELEASE_NOTES.md` on sync, so syncing now would publish a card whose tag does not exist.

## Open / next
- On tag cut: replace `Commit: *(pending)*`, bump the release rows in `README.md` and `docs/MANUSCRIPT.md`, add `release-v1-8-0.md` to `site/.gitignore`, run `cd site && npm run sync:releases`, then `make check`.

## Key paths
- `RELEASE_NOTES.md`
- `docs/MAINTAINER.md` (Release / version bump)

## Commits
- none
