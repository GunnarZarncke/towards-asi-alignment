# 2026-12-15 — Field-news quote fixes

kind: correction
uptake: local

## Trigger
Audit field-news `src-quote` blockquotes against sources; then fix three manuscript attribution issues only (intro link, Ch. 42 list, Ch. 42 thesis closing). End of session and commit.

Prompts: (chat thread; no telemetry id in session)

## Done
- content: Audited blockquotes in `metadata/field-news/bodies/` (spot checks + fetch); reported systematic issues; user scoped fixes to three items.
- content: `2026-08-anthropic-risk-report.md` — intro boundary claim `href` → `/cards/chapters/frontmatter/`; Ch. 42 thesis closing matches `ch42-safety-case.tex`.
- content: `2026-09-ban-asi-act.md` — Ch. 42 quote matches manuscript (*restrict, redesign, or refuse*).
- housekeeping: `node site/scripts/sync-field-news.mjs` for synced cards (committed only anthropic-risk + ban-asi card paths).

## Decisions
- Left other audit findings (Ch. 43 “this book” → “this project”, em-dash, etc.) untouched per user.

## Open / next
- Optional: repeatable quote checker; PDF/LW sources still manual.

## Key paths
- `metadata/field-news/bodies/2026-08-anthropic-risk-report.md`
- `metadata/field-news/bodies/2026-09-ban-asi-act.md`

## Commits
- `73f19ae8df` Align field-news Ch. 42 and intro quotes with manuscript sources.