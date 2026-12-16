# 2026-12-04 — Experiment timelines

kind: correction
uptake: local

## Trigger

For each experiment, backtest, and external test that was run, record the earliest and latest day of work on the metadata and the matching site card. Follow-up: sibling lines should use that repo, with commit logs where the conversations do not cover the work. The card label is "Experiment timeline", not "Session logs".

Prompts: paraphrase (no telemetry id in this session)

## Done

- content: `experimentTimeline.earliest` / `latest` on every line in `metadata/experiments.yml` and `metadata/experiments-backtests.yml`.
- content: `site/scripts/sync-experiments.mjs` writes `Experiment timeline: …` as the first line of each line card. Class overview cards are unchanged.
- content: Agency-detect is 2025-06-23 to 2026-09-14. Conversations in `../agency-detect/docs/conversations/` start 2026-05-27. Commit log supplies the start (detection commits 2025-06-23) and the end (E21 merge 2026-09-14). Later commits file papers.
- content: Deployment-pipeline-simulator is 2026-03-31 to 2026-04-02. That repo has no conversation summaries. 2026-03-30 is a Replit scaffold. The simulation commit is 2026-03-31. The last detection commit is 2026-04-02.
- bookkeeping: `site/scripts/check-experiments.mjs` requires both dates, `YYYY-MM-DD`, earliest not after latest. `npm run check:experiments` → `metadata/experiments.yml OK`. `npm run sync:experiments` → 28 line cards.
- bookkeeping: Rendered `/cards/experiment/agency-detect/` (`Experiment timeline: 2025-06-23 to 2026-09-14.`) and `/cards/experiment/deployment-pipeline-simulator/` (`Experiment timeline: 2026-03-31 to 2026-04-02.`).

## Decisions

- A day counts when a record shows building, running, scoring, or editing that test. In this repo the record is `drafts/conversation-summaries/` (filename date; pruned logs in `RECOVERY.md`; a log that states two dates counts both).
- A citation, a license copy, or the 2026-09-07 Witness-to-Backtest rename does not extend a span.
- W-3 and W-4 include the 2026-08-28 Phase 2 log (Linux review tags and Wikipedia), which does not use the W- ids. The same day's book index assigns those runs to W-1 through W-4.
- W-11 and W-16 run through 2026-09-23, when the consistency pass relabelled those two outcomes.
- W-17 is 2026-08-31 to 2026-09-01 because that log names both days.

## Open / next

- None for this pass. Later work on a test should move `experimentTimeline.latest`.

## Key paths

- `metadata/experiments.yml`
- `metadata/experiments-backtests.yml`
- `site/scripts/sync-experiments.mjs`
- `site/scripts/check-experiments.mjs`

## Commits

- `b0b4f1e93f` Add experiment timelines to metadata and experiment cards.
