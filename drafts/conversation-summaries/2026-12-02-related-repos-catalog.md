# 2026-12-02 — Related repos catalog and TSA export

kind: new-work
uptake: status

## Trigger

Expand TSA knowledge-export with sibling repo context and registry asks; consolidate duplicate repo listings via a single YAML catalog and generator.

## Done

- content: `metadata/related-repos.yml` + `scripts/generate_related_repos.py`; generated `docs/RELATED_REPOS.md`, `site/src/data/related-repos.json`, `knowledge-export/tsa/_related-repos-table.md`; marked blocks in `llms.txt`, `REVIEWING_FOR_AGENTS.md`, TSA SUMMARY.
- housekeeping: Thin pointers in README, MANUSCRIPT, CONTRIBUTING, AGENTS, experiments README, source-canon, HANDOFF; About page from JSON; MAINTAINER checklist; `check.sh` + `generate_manuscript_tex.sh` hooks.
- content: TSA SUMMARY sibling tables + registry asks (contributors, independent host, lab intros).

## Decisions

- Canonical edit surface is `metadata/related-repos.yml`; TSA SUMMARY registry asks stay outside generated block (pulse-only).

## Open / next

- Stage new files and run full `make check` after commit (markdown link gate needs tracked paths).
- Publish TSA feed when ready (`bin/kx publish tsa`).

## Key paths

- `metadata/related-repos.yml`
- `docs/RELATED_REPOS.md`
- `scripts/generate_related_repos.py`
- `knowledge-export/tsa/2026-11-26_tsa_SUMMARY.md`

## Commits

- `02f90455c1` Centralize sibling repo listings in metadata/related-repos.yml with a generator.