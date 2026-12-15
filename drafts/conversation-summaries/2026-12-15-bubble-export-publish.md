# 2026-12-15 — Bubble connector upgrade and tsa publish

kind: housekeeping
uptake: status

## Trigger

Refresh Observatory/Sherwood imports; draft and review `knowledge-export/tsa` pulse; upgrade bubble-connector-template; migrate to SUMMARY+CHANGELOG layout; end session — commit and `bin/kx publish tsa`.
Prompts: (session paraphrase — bubble updates, export review, template layout, EoS publish)

## Done

- housekeeping: `bin/kx refresh` Observatory + Sherwood (`cfda78749f`, `8332ef50e9`).
- content: `knowledge-export/tsa/SUMMARY.md` + `CHANGELOG.md`; removed unpublished `2026-12-08_tsa_*` pair; `index.md` workflow updated.
- housekeeping: Vendored `bin/kx`, `KNOWLEDGE_EXCHANGE.md`, `tests/kx_test.sh` to template `940b934df3`; `AGENTS.md`, `SYNTHESIS.md`, `docs/MAINTAINER.md`, `HANDOFF.md`.
- verification: `bash tests/kx_test.sh` → `all tests passed`.
- verification: `bin/kx publish tsa --message "…"` → `Published: 1d65c45304f13dc3095b11a3eaadef100def8840`.

## Open / next

- Hanson human pass before external cite of enforced scores.
- Predictions LW post blocker (author voice) — in SUMMARY.
- Unstaged working tree: predictions/safety-case site work, `appP`, field-agenda CIRIS YAML — not in this commit.

## Key paths

- `knowledge-export/tsa/SUMMARY.md`, `CHANGELOG.md`, `index.md`
- `bin/kx`, `tests/kx_test.sh`

## Commits

- `31ff582b5e` Upgrade bubble connector to template 940b934 and publish tsa pulse layout.
- (bookkeeping commit) Record knowledge-tsa publication ref on host export index.