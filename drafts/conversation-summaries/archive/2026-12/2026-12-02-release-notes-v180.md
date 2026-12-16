# 2026-12-02 — Release notes catch-up

kind: correction
uptake: status

## Trigger
User asked to incorporate changes made after the v1.8.0 notes were drafted.
Prompts: paraphrase only

## Done
- content: `RELEASE_NOTES.md` v1.8.0 date moved to 2026-12-02. Added the shared FutureSearch box on market cards, catalog page titles (markets 3–6 and 9–18) with the three shortened Appendix P headings, Dwarkesh and Knecht previews, hub social-preview images and the about portrait, and the related-repos catalog.
- bookkeeping: `site/.gitignore` includes `release-v1-8-0.md`. `cd site && npm run sync:releases` — `sync-releases: wrote 9 version cards + hub (generated).`

## Decisions
- Christiano hub-blurb shortening and the quiet-sabotage URL redirect stay out of the notes. The Christiano bullet still matches the card hook.
- Lens-card commit pins, the Nayebi redirect, and the reading-graph timestamp are sync noise and stay out.

## Open / next
- Tag still uncut. On cut: replace `Commit: *(pending)*`, bump release rows in `README.md` and `docs/MANUSCRIPT.md`, then `make check`.

## Key paths
- `RELEASE_NOTES.md`

## Commits
- `d0240e3130` Release v1.8.0: alignment criteria, FutureSearch forecasts, and pulse feed.
- (follow-up) Record v1.8.0 commit hash in RELEASE_NOTES.
