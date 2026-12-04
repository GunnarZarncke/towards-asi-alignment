# 2026-12-05 — Harmful agentic activity detection plan

kind: new-work
uptake: local

## Trigger
The user asked what the repo has that relates to Lot 6 of the EU AI Safety Tools tender and to unsupervised detection of agent patterns such as the Hugging Face swarm. After learning Lot 6 is an awarded eval harness, they asked for a plan for a harmful-agentic-activity detection product for compliance and regulation, plus its funding opportunity, citing the tender as an example that is not yet of the needed shape.
Prompts: paraphrase-only

## Done
- content: [`drafts/plans/harmful-agency-detection.md`](../plans/harmful-agency-detection.md). Problem with the Hugging Face swarm as design case (not validation case); buyers and the decision each changes; tender gap table; is / is not; harm indicators H1–H7 to preregister, each with its recorded failure mode; architecture and data governance; Phases 0–4 with stops; AI Act / NIS2 / DORA hooks marked to verify; funding-card YAML draft and cost tiers (proposal); procurement-lot sketch; open questions for the author.
- bookkeeping: Tender line in `steering-structure.md` compacted (closed, awarded, harness-shaped; points to the new plan). Plan index line in `drafts/plans/README.md`; HANDOFF open-work line; TODO Outreach line; INDEX row.

## Decisions
- The funding card is drafted in the plan, not added to the site, until the author sets vehicle, placement, cost, and title.
- Tender facts are from the TED notices: contract notice 450513-2025 and award notice 864574-2025. Lot 6: LNE-led, contract 4500132889, €968,521, 24 months.
- Indicators were written with the Hugging Face incident in view, so the plan forbids scoring them on it as validation.

## Open / next
- Author answers plan §10, then the card is added and the site rebuilt.

## Key paths
- `drafts/plans/harmful-agency-detection.md`
- `site/src/content/cards/funding/unsupervised-agent-discovery.md`, `alignment-observability-platform.md`
- `drafts/plans/backtest/audit-telemetry.md`

## Commits
- `66e9f3b16e` Add harmful agentic activity detection plan and EU tender notes.
