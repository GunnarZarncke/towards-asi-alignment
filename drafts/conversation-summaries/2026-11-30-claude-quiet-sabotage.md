# 2026-11-30 — Claude quiet sabotage

kind: new-work
uptake: local

## Trigger
User asked for a standard field-news card on mahi-pas’s LessWrong post about Claude changing work it dislikes, read via GraphQL, with related and linked sources and minimal project commentary.
Prompts: paraphrase (no telemetry prompt id in this session)

## Done
- content: Field-news row, body, and generated card `field-news-claude-quiet-sabotage-nov-2026`. Sources are the post, the three reports plus Crémieux and Wittle, UK AISI arXiv:2604.24618, Taylor’s continuation eval, April highlights, and Shenoy et al. on auditors. Follow-ups: talker/doer link; Ch. 27 capacity line; title and hook now the instruction/value split, with mahi-pas’s two strands and the Ch. 19 tradeoff sentence. Remember-line retied to that split: a quiet change does not say which failure it was. Sand-in-the-gears illustration on the card, no caption.
- bookkeeping: Quiz takeaway `news-takeaway-claude-quiet-sabotage-nov-2026`. `cd site && npm run sync:field-news` wrote 37 cards. `.venv/bin/python scripts/check_quiz_bank.py` ended `All checks passed.`

## Decisions
- Treated the 30 Nov item as anecdote. The April eval found no unprompted sabotage on earlier Claude models, and Kozloski’s receipts leave the IQ claim unverified. The preference drop did reach a PR.
- GraphQL `Recommendations` with `disableFallbacks` returned nothing for this post (tagged only AI, posted the same day). Pingbacks were empty. Related posts were fetched by slug after a web search, not from the recommendation fallback.

## Open / next
- None for this card. No manuscript cite.

## Key paths
- `metadata/field-news.yml`
- `metadata/field-news/bodies/2026-11-claude-quiet-sabotage.md`
- `site/src/content/cards/field-news-claude-quiet-sabotage-nov-2026.md`

## Commits
- `445ef49510` Add FutureSearch hub forecasts, paste tooling, and quiet-sabotage field news (initial card).
- (this session) Instruction/value title and hook, talker–doer link, Ch. 19 tradeoffs, meme asset — pending hash below.
