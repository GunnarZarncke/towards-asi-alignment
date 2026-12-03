# 2026-12-03 — Last Safety Review card

kind: new-work
uptake: local

## Trigger

Add a companion-site card for the game, with a spoiler-free summary, and include it in the site search index.
Prompts: (paraphrase-only)

## Done

- **content** — Hand-authored card `site/src/content/cards/last-safety-review.md` (type `game`). Play link `https://towards-asi-alignment.replit.app/game/`. Summary stops at the arrival brief.
- **content** — Card type `game` in badges, URL segment, visit-history label, and the cards catalog. Play / Source buttons on the card page. One sentence on `/demos/`.
- **content** — `llms.txt` bullet; `node scripts/sync-bot-orientation.mjs` wrote `public/llms-full.txt` (gitignored) including `/cards/game/last-safety-review/`.
- **bookkeeping** — `node scripts/build-search-index.mjs` wrote 440 entries; the game entry is title/type/summary at `/cards/game/last-safety-review/`. `AGENTS.md` now points at the card. The playable build stays off the site bundle.

## Decisions

- New card type `game` so the page is not filed under tools and checklists.
- No plot past the opening brief: no incident, no cast, no endings.

## Open / next

- Sitemap picks up the route on the next site build (`public/sitemap-*.xml` is generated and gitignored).

## Key paths

- `site/src/content/cards/last-safety-review.md`
- `site/public/search-index.json`
- `llms.txt`

## Verification

- `node scripts/build-search-index.mjs` → `wrote 440 entries`; entry title `The Last Safety Review`, url `/cards/game/last-safety-review/`.
- `node --test --experimental-strip-types site/src/lib/visit-history.test.ts` → 7 pass.
- Local `astro dev`: card at `/cards/game/last-safety-review/` (Play href is the Replit `/game/` URL); header search for `NORA` returns the card; `/cards/browse/#game` shows Game (1); `/demos/` links the card.

## Commits

- `ebbdb420e8` Add a companion-site card for The Last Safety Review.
