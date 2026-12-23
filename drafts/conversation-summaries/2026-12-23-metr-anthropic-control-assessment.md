# 2026-12-23 — METR Anthropic control assessment field news

kind: new-work
uptake: status

## Trigger

User asked for a field-news card on METR’s 22 December 2026 Anthropic control assessment, using the thread notes and the usual news-card format. End of session and commit.
Prompts: `2bd96810-548d-4530-8d3c-7986f7ebd876`, `699e8628-994e-4166-b135-86900b788065`

## Done

- content: `field-news-metr-anthropic-control-assessment-dec-2026` — METR embedded control assessment. Author revised title, hook, decision, remember-one-thing, and body sections. Parallel alignment assessment linked, not summarized. Preview: Ch. 7 illustration.
- housekeeping: Quiz `news-takeaway-metr-anthropic-control-assessment-dec-2026`. Synced card matches the edited body. `site/public/og/news.png` uses the revised title.
- housekeeping: `make check` → `## Check — pass`. `check-field-news-og-preview.mjs`: `ok — field-news-metr-anthropic-control-assessment-dec-2026 → /figures/illustrations/web/ch07_system-flow-and-boundary-analysis-map.jpg`. Quiz bank: `Questions: 232` / `All checks passed.`
- housekeeping: Local `/news/`, the card, homepage latest field news, and `/cards/chapter/ch07/` loaded on the first draft.

## Decisions

- Scope is the control assessment. Motive stays with the parallel alignment report.
- No meme. Preview is the Ch. 7 boundary illustration.
- Author’s later title, hook, and body edits are the committed copy.

## Open / next

- Alignment-assessment card, if asked.

## Key paths

- `metadata/field-news.yml`
- `metadata/field-news/bodies/2026-12-metr-anthropic-control-assessment.md`
- `site/src/content/cards/field-news-metr-anthropic-control-assessment-dec-2026.md`
- `site/src/content/quiz/questions.yml`

## Commits

- `5490abc0f4` — Add field-news card for METR’s Anthropic control assessment.
