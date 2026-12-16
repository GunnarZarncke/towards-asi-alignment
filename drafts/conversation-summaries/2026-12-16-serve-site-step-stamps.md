# 2026-12-16 — Incremental site sync

kind: new-work
uptake: local

## Trigger
`./serve-site.sh` was slow on repeated local starts, in particular the "Parsing Lean spine" step. Run generate and site-sync steps only when their inputs changed.
Prompts: paraphrase (no prompt id)

## Done
- bookkeeping: `scripts/step_stamp.py` content-hashes each step's inputs and skips when that hash matches and outputs exist. `STEP_STAMP_FORCE=1` rebuilds. Bootstrap skip (outputs newer than inputs, no stamp yet) is off under `GITHUB_ACTIONS`.
- bookkeeping: `scripts/generate_manuscript_tex.sh` and `site/scripts/sync-all.mjs` (`npm run sync`) stamp every step. `./serve-site.sh` also stamps the local sitemap build.
- bookkeeping: `scripts/extract_symbol_formula_graph.py` caches the Lean declaration parse in `.cache/lean-parse.json`, so a chapter-only rerun of the symbol census does not reparse `.lean` files.
- bookkeeping: Self-test: `python3 scripts/step_stamp.py self-test` → `step_stamp self-test ok`. Symbol-census check hashed chapters and the spine in the same run (under a second) and reported `run symbol-census (no stamp)` because the parser script is newer than existing outputs.

## Decisions
- Fingerprint is file bytes, not mtimes, so a step that rewrites an input with the same contents does not invalidate the next run.
- Individual `npm run sync:*` scripts still run immediately. Only the full `npm run sync` chain is incremental.
- CI has no `.cache/` and bootstrap is disabled there, so GitHub Actions still runs every step.

## Open / next
- The next `./serve-site.sh` still runs the symbol census once, because `extract_symbol_formula_graph.py` changed and there is no Lean-parse cache yet. The serve after that should skip it when chapters and `.lean` files are unchanged.

## Key paths
- `scripts/step_stamp.py`
- `scripts/generate_manuscript_tex.sh`
- `site/scripts/sync-all.mjs`
- `serve-site.sh`

## Commits
- none
