# 2026-11-26 — Session logs exclude personal data

kind: housekeeping
uptake: rule

## Trigger
Keep personal data about identifiable people out of tracked conversation logs and commits.
Prompts: paraphrase (no prompt id copied; the raw prompt stays in gitignored telemetry)

## Done
- bookkeeping: Exclusion in `drafts/conversation-summaries/README.md` and the milestone rule in `AGENTS.md`.
- bookkeeping: This log records the rule only.

## Decisions
- A thread whose substance is personal data gets no log and no HANDOFF line.
- A repo change in that same thread is logged without the personal data.
- Prompt text is not copied out of `telemetry/`.

## Open / next
- None.

## Key paths
- `drafts/conversation-summaries/README.md`
- `AGENTS.md`

## Commits
- None.
