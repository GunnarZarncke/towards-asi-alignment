# 2026-12-08 — Related repos feed path (no frozen SUMMARY patch)

kind: correction
uptake: gate

## Trigger

User ran `make check` (failed: missing `tsa-related-repos` markers on frozen `2026-11-26_tsa_SUMMARY.md`); then asked to remove the hardcoded SUMMARY patch and keep siblings documented in the feed without editing frozen pairs. End of session + commit.

## Done

- housekeeping: `make check` — initial failure traced to `generate_related_repos.py` patching frozen `2026-11-26_tsa_SUMMARY.md`.
- correction: Removed `<!-- tsa-related-repos:* -->` patch target from `scripts/generate_related_repos.py`; live feed copy stays `knowledge-export/tsa/_related-repos-table.md`.
- housekeeping: `knowledge-export/tsa/index.md` — siblings via `_related-repos-table.md` + host catalog; note frozen snapshot in `2026-12-03` SUMMARY only.
- housekeeping: `docs/MAINTAINER.md` — generator outputs checklist aligned.
- gate: `make check` — pass (verified in session).

## Decisions

- Frozen publication SUMMARYs are not auto-rewritten; sibling tables regenerate only into `_related-repos-table.md` (and host `docs/RELATED_REPOS.md`, site JSON, `llms.txt`, reviewer guide).

## Open / next

- Unchanged: draft `2026-12-08_tsa_*` publish when ready.

## Key paths

- `scripts/generate_related_repos.py`
- `knowledge-export/tsa/_related-repos-table.md`
- `knowledge-export/tsa/index.md`

## Commits

- `d408fb1305` Keep sibling repo tables in feed artifact, not frozen SUMMARYs.