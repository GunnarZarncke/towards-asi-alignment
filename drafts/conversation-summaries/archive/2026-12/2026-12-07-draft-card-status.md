# 2026-12-07 — Draft card status

**kind:** new-work · **uptake:** local

## Trigger

- User: Hanson card URL did not load; want `status: draft` to render at direct URL but no inbound links from other cards.

## Done

- housekeeping: `card-visibility.ts`, `resolveLinkableCard`, `draft` in `badges.ts` / content schema.
- content: `hanson-abstractions-evaluation.md` → `status: draft`; removed Hanson from `field-map-starting-points` related + body card link.
- site: related/deps/reading paths, card catalog, search index, sitemap filter via `draft-card-urls.json`; draft notice on card page.
- housekeeping: regen `card-redirects.json`, `draft-card-urls.json`, `search-index.json`.
- verification: `cd site && npx astro build` exit 0.

## Open

- Restart local `astro dev` if redirects were stale; legacy `/cards/hanson-abstractions-evaluation/` → `/cards/concept/hanson-abstractions-evaluation/`.