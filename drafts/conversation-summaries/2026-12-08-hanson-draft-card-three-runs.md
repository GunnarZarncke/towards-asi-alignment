# 2026-12-08 — Hanson draft card and rerun completion

kind: correction
uptake: status

## Trigger

User asked to continue enforced Hanson blind reruns, review findings, explain blinding leaks, update draft card to three-run results, link full JSON catalog and v2 construction plan; end session with commit.

Prompts: paraphrase-only (resume and EoS in this thread)

## Done

- verification: resumed GPT (14 lenses) and Gemini (36 lenses, `--max-turns 120`); merged all three enforced arms; prior commit `21cc7c1211` on reruns JSON + site pool.
- content: `site/src/content/cards/hanson-abstractions-evaluation.md` — n=3 stats, top-five list, construction/v2 paragraph, external links.
- bookkeeping: `reference/hanson-abstractions-tsa-reruns.json` — `protocol.complete_runs` for original + claude/gpt/gemini.
- notes: reviewed ρ/gap and rater-spread rows; explained study-shaped cues (TASK list, `out/scores-*.jsonl`, prompts).

## Open / next

- Human pass on high-spread lenses before lifting `status: draft` on Hanson card.
- Optional runner hardening: per-arm `out/` isolation, drop arm names from score filenames.

## Key paths

- `site/src/content/cards/hanson-abstractions-evaluation.md`
- `reference/hanson-abstractions-tsa-reruns.json`
- `drafts/plans/construct/growth-integration-v2.md`

## Commits

- `3c8b9f85a9` Update Hanson draft card for three enforced blind runs.
- `21cc7c1211` Complete Hanson enforced blind reruns for all three raters (earlier in session).