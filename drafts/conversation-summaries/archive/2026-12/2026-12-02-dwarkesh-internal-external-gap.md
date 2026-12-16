# 2026-12-02 — Dwarkesh internal–external gap

kind: new-work
uptake: status

## Trigger
User asked for a very minimal field-news card on Dwarkesh Patel’s 2 Dec 2026 essay, then for the monkey-puppet caption “the model is safe for RSI development but not for users,” plus one manuscript section that exemplifies it.
Prompts: paraphrase-only (no telemetry prompt id in this session)

## Done
- content: `field-news-dwarkesh-internal-external-gap-dec-2026` in `metadata/field-news.yml` and `metadata/field-news/bodies/2026-12-dwarkesh-internal-external-gap.md`. Chapters 30, 27, 39, 42. Bridges MB7, MB10, MB11.
- content: Quiz `news-takeaway-dwarkesh-internal-external-gap-dec-2026` on those chapters.
- content: Monkey puppet on the card. Caption: “The model is safe for RSI development / but not for users.” Section quote from Ch. 30, The Successor-Channel Principle: a system kept off external action can still be the template the next system is trained from.
- bookkeeping: `npm run sync:field-news-memes` and `sync:field-news`. Quiz bank check printed `All checks passed.` Render wrote `scripts/meme_workflow/output/dwarkesh-internal-external-gap.jpg`.
- content: Dropped the `Fragment` import on the about page. Astro already declares it, so the site build failed with “The symbol Fragment has already been declared.” Sibling repo links are a keyed `span`. `ASTRO_TELEMETRY_DISABLED=1 npx astro build` in `site/` completed with exit 0.

## Decisions
- Card stays on one claim: the model outside users can use and the model writing the successor have to be the same model. The 90-day industry rule and the 14-day Anthropic ask stay in the essay, not in the card.
- Meme is the lab’s line, one header, puppet looking away. Explicit newline so the break falls after “development.”
- The TSA section is Ch. 30 “The Successor-Channel Principle,” not a new paraphrase of the essay.

## Open / next
- Left unstaged (not this session): `lenses-and-frameworks.md` blob pins, `card-redirects.json` (nayebi agreement, release v1.8.0), `chapter-reading-graph.json` timestamp, `drafts/lw-scan-2026-11-19-*.json`, `reports/`, `research_notes/`.

## Key paths
- `metadata/field-news/bodies/2026-12-dwarkesh-internal-external-gap.md`
- `site/src/content/cards/field-news-dwarkesh-internal-external-gap-dec-2026.md`
- `scripts/meme_workflow/output/dwarkesh-internal-external-gap.jpg`

## Commits
- `1a70289e36` Add the internal-external gap field-news card.
