# 2026-12-09 — TSA-on-itself process sources

kind: correction
uptake: rule

## Trigger
User asked that sources used for TSA on itself include agent instruction files, plans in `drafts/plans/`, and knowledge export files; clarified they meant **conversation edit-attribution tooling**, not pulse docs alone.

## Done
- bookkeeping: `drafts/plans/tsa-on-itself.md` — §1.1 process sources (+ conversation handoff); §3.12 tracked paths.
- bookkeeping: `scripts/hooks/edit_attr.py`, `snapshot.sh`, `declare_edits.py`, `human_delta.py` — track instructions, plans, knowledge-export, conversation-summaries.
- bookkeeping: `AGENTS.md` rule 9, `docs/MAINTAINER.md` declare_edits row.
- bookkeeping: `SYNTHESIS.md`, `knowledge-export/tsa/index.md` (pulse corpus pointer to §1.1).

## Open / next
- None.

## Key paths
- `drafts/plans/tsa-on-itself.md` §1.1

## Commits
- `07b42788c5` — Extend edit-attribution hooks to TSA process trees.