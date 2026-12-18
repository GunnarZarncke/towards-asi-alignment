# Session — Rhode Island declarations field news card

- **kind:** new-work
- **uptake:** status

## Trigger

- User: field news card from RI extract; per-market grouping with TSA quotes; meme; links to prediction cards.

## Done

- **content** — `metadata/field-news.yml` + `bodies/2026-12-ri-declarations.md`; quiz `news-takeaway-ri-declarations-dec-2026`.
- **content** — Expectation/reality meme (`ri-declarations-bobby-pins`); `previewImage` on news row.
- **housekeeping** — `npm run sync:field-news-memes`, `sync:field-news`; `check-field-news-og-preview.mjs` ok.

## Verification

- `.venv/bin/python scripts/check_quiz_bank.py` → `All checks passed.`
- `node site/scripts/check-field-news-og-preview.mjs` → `ok — field-news-ri-declarations-dec-2026`

## Open

- Markets 2, 3, 15, 17: noted on news card (no testimony blocks in packet).