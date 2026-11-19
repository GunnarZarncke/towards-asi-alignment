# 2026-11-19 — Christiano plane meme

kind: new-work
uptake: local

## Trigger
User asked to add a field-news meme using a three-panel Airbus taxi / takeoff / empty-stairs template (not Anakin/Padmé).
Prompts: paraphrase-only (no telemetry prompt id in this session)

## Done
- content: Local three-panel layout in `scripts/meme_workflow/meme_workflow.py`; job `christiano-plane-as-you-fly` in `memes.json`; template `templates/airbus-a350-stairs.png`.
- content: Captions: “The plan” / “Build the plane as we fly it” / “Stop if things are not okay”. Output `scripts/meme_workflow/output/christiano-plane-as-you-fly.jpg`.
- content: Embed in `metadata/field-news/bodies/2026-11-christiano-plane-as-you-fly.md`; `sync:field-news-memes` dest `2026-11-christiano-plane-as-you-fly.jpg`; `sync:field-news` regenerated the site card.
- bookkeeping: Earlier in the thread, recovered lost card edits: they were never in snapshots; user then edited the canonical body (committed `f073cf0d15`).

## Decisions
- Template joke is the third panel: the stop is stairs to empty tarmac after the plane has left.
- New template rather than reuse This-is-fine / pigeon / bell.

## Open / next
- **Superseded:** User replaced captioned Airbus meme with static Gemini illustration (Lego jet mid-assembly); no overlay text. Airbus job/template removed.

## Open / next (after supersede)
- Not committed unless asked.

## Key paths
- `scripts/meme_workflow/memes.json`
- `metadata/field-news/bodies/2026-11-christiano-plane-as-you-fly.md`
- `site/scripts/sync-field-news-memes.mjs`

## Commits
- `f073cf0d15` Tighten Christiano “plane as you fly it” field news prose. (body edits; meme not in that commit)
