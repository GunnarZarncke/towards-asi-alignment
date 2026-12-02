# 2026-12-02 — Dwarkesh RSI distracted-boyfriend meme

kind: new-work
uptake: status

## Trigger
User asked for a distracted-boyfriend meme on the Dwarkesh RSI field-news card, labeled labs, capability RSI, and alignment RSI.
Prompts: paraphrase-only (no telemetry prompt id in this session)

## Done
- content: Job `dwarkesh-rsi-alignment-gap` in `scripts/meme_workflow/memes.json`; distracted-boyfriend layout in `meme_workflow.py`. Labels: labs (boyfriend), capability RSI (red dress, the one he turns toward), alignment RSI (the one he is with).
- content: Figure in `metadata/field-news/bodies/2026-11-dwarkesh-rsi-alignment-gap.md`. `sync:field-news-memes` and `sync:field-news` wrote `site/public/field-news/memes/2026-11-dwarkesh-rsi-alignment-gap.jpg` and set `previewImage` on the card.
- bookkeeping: Rendered with `.venv/bin/python scripts/meme_workflow/meme_workflow.py --job dwarkesh-rsi-alignment-gap`. First pass had the two women swapped; second pass matches the photo.

## Decisions
- Template is imgflip Distracted Boyfriend (`112126428`). Text order in the job is boyfriend, distraction, the one left.

## Done (same session, Knecht)
- content: Monkey puppet on `field-news-knecht-shutdown-sabotage-sep-2026`. Top line only: “Do not touch the shutdown.” No reply caption. Figure sits in “A prompt is not a stop.”

## Open / next
- Unrelated dirty tree: `RELEASE_NOTES.md`, `site/src/content/cards/release-v1-8-0.md`, lenses/redirects/graph JSON — not in this commit.

## Key paths
- `scripts/meme_workflow/memes.json`
- `metadata/field-news/bodies/2026-11-dwarkesh-rsi-alignment-gap.md`
- `site/public/field-news/memes/2026-11-dwarkesh-rsi-alignment-gap.jpg`

## Commits
- `a7eee0cacb` Add field-news memes for Dwarkesh RSI and Knecht shutdown.
