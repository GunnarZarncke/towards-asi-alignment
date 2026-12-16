# 2026-12-13 — rogue-discovery weekend plan (Apart hackathon)

kind: notes
uptake: local

## Trigger

Agent Attribution Hackathon (Apart, 2026-12-11–13): plan next steps for sibling repo **rogue-discovery** after scaffold — data sources, ingest, minimal UAD, sim ground truth, labeling policy, annotation richness, AoE submission. Write plan into rogue-discovery; end session with TSA summary; commit rogue-discovery only.

Prompts: paraphrase-only (transcript `7b8129d5-007a-4068-ae6e-fc970d92a187`)

## Done

- notes: Weekend execution plan (phases 1–7) authored in Cursor, then copied to [`rogue-discovery/plans/weekend-execution.md`](https://github.com/GunnarZarncke/rogue-discovery/blob/main/plans/weekend-execution.md) — event IR, adapters, **Phase 3b annotation richness gate**, passive UAD + `steering_gap`, sim/ET-4 fixtures, Apart export.
- notes: Labeling policy — separate **units**, **control signature** (labeled interventions only), **harm** (frozen value annotations / `harm-values-v1.json`), **actor type** (`setup_actor_type` from sim/honeypot/corpus; not inferred from timing). Wild AgentLogs structural-only; typed JSONL from sim/ET or rich Track-2 drops.
- notes: Foreign submission `actor_type` semantics documented (Track 2 scenario vs honeypot vs analyst vs classifier).
- bookkeeping: rogue-discovery `HANDOFF`, `plans/README`, `README`, session log `2026-12-13-weekend-execution-plan.md` (committed in rogue-discovery, not TSA).

## Decisions

- Apart integer types are not a single detector output; abstain unless setup + harm mark or labeled probe.
- Post-AoE work limited to polish, reproduction helper on other teams’ JSONL — core build finishes by AoE.
- `metadata/related-repos.yml` / host `RELATED_REPOS.md` entry for rogue-discovery deferred until asked.

## Open / next

- None on this host. Weekend work continued and **closed in the sibling repo** — no Apart hackathon submission.

## Key paths

- Host anchor: [`drafts/plans/steering-structure.md`](../plans/steering-structure.md)
- Sibling report: [Finding real-world ground truth for harmful AI agent activity](https://github.com/GunnarZarncke/rogue-discovery/blob/main/docs/Finding%20real-world%20ground%20truth%20for%20harmful%20AI%20agent%20activity.md) (`rogue-discovery` log: `docs/conversation-summaries/2026-12-14-project-end.md`).
- Plan: [`plans/weekend-execution.md`](https://github.com/GunnarZarncke/rogue-discovery/blob/main/plans/weekend-execution.md)

## Commits

- rogue-discovery `afdea3b`, `881a0d7` — weekend plan, HANDOFF, session log.
- rogue-discovery `d741ec3` — Close hackathon slice with ground-truth report and frozen structural run (no submission).
- TSA: `290829cfc4` (summary tracked); host closure in the commit that closes this slice on HANDOFF.