# Session — serve-site metadata watch-sync

- **kind:** new-work
- **uptake:** status

## Trigger

- User: regenerate site cards on metadata edits during local dev without restart.

## Done

- **housekeeping** — `site/scripts/watch-metadata-sync.mjs`: debounced incremental `npm run sync` on manuscript/metadata paths.
- **housekeeping** — `./serve-site.sh` starts watch-sync by default in dev; `--no-watch-sync` to disable; cleanup on exit.

## Verification

- `node site/scripts/watch-metadata-sync.mjs` lists watchers without crash (full permissions).

## Open

- None.