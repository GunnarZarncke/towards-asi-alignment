# 2026-12-14 — Krier meme and field-news OG check

kind: new-work
uptake: gate

## Trigger
CI failed `build:og-images` because the newest field-news card had no `previewImage`; user asked to add a `make check` gate, refine the Krier meme, then end session and commit.

## Done
- content: Distracted-boyfriend meme for Krier (`AI labs` / `RSI` / `deploy control`); body figure + `sync-field-news-memes` entry; regenerated `public/og/news.png`.
- gate: `site/scripts/check-field-news-og-preview.mjs` in `scripts/check.sh`; `docs/MAINTAINER.md` step 7; ISO date sort fix for js-yaml `Date` values.
- bookkeeping: Session log and HANDOFF/INDEX update.

## Decisions
- Check resolves preview from metadata (same as sync) so CI fails before site build, not only at `build:og-images`.

## Open / next
- Unrelated working-tree changes (safety-case demo, CIRIS, predictions) were not staged.

## Key paths
- `site/scripts/check-field-news-og-preview.mjs`
- `scripts/meme_workflow/memes.json` (`krier-intelligence-as-a-resource`)

## Commits
- `bd2899cfae` Gate latest field-news preview for hub OG images.