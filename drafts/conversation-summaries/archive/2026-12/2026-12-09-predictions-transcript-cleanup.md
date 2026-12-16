# 2026-12-09 — Predictions transcript cleanup

kind: correction
uptake: local

## Trigger
Clean obvious typos and factual errors in `drafts/predictions-transcript.md` with the smallest edits. Larger mismatches reported in chat, not rewritten.
Prompts: paraphrase-only (no telemetry id)

## Done
- correction: Name, title, and resolution fixes in `drafts/predictions-transcript.md` (CIRIS, prior LessWrong title, Metaculus 6509 resolves on expert consensus, Market 7 and 18 titles, Market 9 subject).
- correction: Follow-up on the same file. Principles of Intelligence linked. Source URLs added. OpenAI swarm wording set to "ahead of time." False "only gap is adversarial testing" and "two teams" lines removed. Market 17–18 spoken deferral removed. Remaining mismatches marked `<TODO>`.

## Decisions
- Replaced terms and deleted false sentences. Did not rewrite the market explanations.
- Kulveit link is *The Artificial Self* (`douglas2026artificialself`). The model/inference/toolchain list is not in that paper; noted in a TODO.
- OpenAI's sentence is "not a perfectly coherent intelligence," with coordination-failure examples and no definition. Left the transcript's "unusually coherently" and marked it.

## Open / next
- Same name and title errors are still in `drafts/predictions-post.md`.
- TODO marks in the transcript are the remaining mismatches with `metadata/predictions.yml` and the OpenAI postmortem.

## Key paths
- `drafts/predictions-transcript.md`
- `metadata/predictions.yml`
- `drafts/predictions/futuresearch-paste/market-04-paste.md`

## Commits
- none
