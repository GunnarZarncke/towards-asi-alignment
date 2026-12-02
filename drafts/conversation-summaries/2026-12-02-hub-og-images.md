# 2026-12-02 — Hub landing OG images

kind: new-work
uptake: status

## Trigger
User asked to implement custom `og:image` art for companion hub landings (predictions grid, news, book, field, lean screenshot, quiz game-show meme, about portrait), then iteratively tune predictions layout and wire author photo + publications.
Prompts: paraphrase-only (no telemetry prompt id in this session)

## Done
- content: `site/scripts/build-og-images.mjs` — generates `public/og/{predictions,news,book,field,lean,quiz,about}.png`; predictions text-only YES/NO/OTHER; quiz via `meme_workflow.py --job quiz-hub-og`; lean from `src/assets/og/lean-hub-preview.jpg`.
- content: `site/src/lib/seo.ts` — `HUB_OG` + `hubOgImageUrl`; hub pages pass `ogImage` / `ogImageAlt`.
- content: `npm run build:og-images` + `sync:author-photo`; `sharp` in `site/package.json`.
- content: About hero portrait (`src/assets/about/gunnar-zarncke.jpg` import); LW post *Open Problems…* in `author-profile.json`.
- content: Meme workflow `game-show-bubbles` + `quiz-game-show.jpg` template.

## Decisions
- Vite dev only indexes `public/` at startup — author photo bundled via `src/assets`; `sync:author-photo` keeps `public/about/` in sync for OG script.
- Lean hub OG is the provided tiling-theorem screenshot, not synthesized Mathlib text.

## Open / next
- Restart `astro dev` after new `public/og/` files; hard-refresh social previews.
- Uncommitted elsewhere on disk: `RELEASE_NOTES.md`, v1.8.0 release card, field-news/card sync noise.

## Key paths
- `site/scripts/build-og-images.mjs`
- `site/public/og/`
- `site/src/assets/about/`, `site/src/assets/og/lean-hub-preview.jpg`

## Commits
- `3596f13976` Add custom hub landing OG images and about author portrait.