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

- Execute [`rogue-discovery` weekend plan](https://github.com/GunnarZarncke/rogue-discovery/blob/main/plans/weekend-execution.md): early Apart submit → prereg freeze → `DATA_SOURCES.md` → code under `rogue_discovery/`.
- Host anchor unchanged: [`drafts/plans/steering-structure.md`](../plans/steering-structure.md).

## Key paths

- Host: `drafts/plans/steering-structure.md`
- Sibling: https://github.com/GunnarZarncke/rogue-discovery (`plans/weekend-execution.md`)

## Commits

- rogue-discovery `afdea3b`, `881a0d7` — `plans/weekend-execution.md`, HANDOFF, session log.
- TSA: uncommitted (session summary + HANDOFF line only).