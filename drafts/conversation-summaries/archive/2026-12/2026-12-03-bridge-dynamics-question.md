# 2026-12-03 — Bridge dynamics question

kind: feedback
uptake: status

## Trigger
Rasmus Herlo asked how a partial failure of one bridge changes the difficulty of a neighbor. Record that on the v2 plan. Example: boundary discovery less precise by a stated amount, inner alignment harder by how much.
Prompts: paraphrase-only (no telemetry id on this turn)

## Done
- content: Open question on [`drafts/plans/construct/embedded-v2.md`](../plans/construct/embedded-v2.md). MB1 precision to MB7 difficulty. The curve, not a binary ablation. Not scheduled.
- bookkeeping: Contributor note points at that section. HANDOFF open-work line.

## Decisions
- Kept off the locked independence table. Those cells say whether one cut can hold while another fails. This question asks how difficulty moves under a partial degradation.
- No experiment, no threshold chosen in advance.

## Open / next
- Lens Model commits on `main`: `4ca845114b`, `6f10b9d31a`.
- Still unstaged from earlier: `SYNTHESIS.md`, last-safety and v1.8.0 session logs, `card-redirects.json`, `chapter-reading-graph.json`, lw-scan json, `reports/`, `research_notes/`.

## Key paths
- `drafts/plans/construct/embedded-v2.md`

## Commits
- `b6363e7694` Record Rasmus Herlo feedback on lenses and bridge dynamics.
