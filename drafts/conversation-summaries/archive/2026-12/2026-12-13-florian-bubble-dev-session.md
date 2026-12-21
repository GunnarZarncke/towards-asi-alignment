# 2026-12-13 — Florian bubble-dev (import reverted)

kind: housekeeping
uptake: local

## Trigger
Add Florian Dietz’s `knowledge-bubble-dev` feed; assess what it adds; keep TSA out of connector-dev scope; revert git history; end session.

## Done
- housekeeping: `bin/kx import FlorianDietz bubble-dev` (SSH; tip `5eff492`), then submodule removed — feed is Bubble Connector development, not TSA.
- notes: In chat, summarized feed contents (screening, SUMMARY/CHANGELOG proposal, template bugs, questions for Gunnar) and what to send back to Florian via connector channels — not written into repo except this log.
- housekeeping: Dropped unpushed import commit `236d037bf6`; `main` at `d408fb1305` (matches `origin/main`).
- housekeeping: `SYNTHESIS.md` § **Not imported** — pointer to [FlorianDietz/knowledge-bubble-dev](https://github.com/FlorianDietz/knowledge-bubble-dev) only.
- housekeeping: Session logs and HANDOFF/INDEX lines for this thread.

## Decisions
- Do not subscribe to `knowledge-bubble-dev` in this host repo. Connector feedback belongs with [bubble-connector-template](https://github.com/GunnarZarncke/bubble-connector-template), not `knowledge-export/tsa/`.

## Open / next
- Florian Q&A and template patches: handle outside TSA (message, template issue, or `bubble-dev` repo directly).

## Key paths
- `SYNTHESIS.md` — **Not imported**
- Earlier draft log: `2026-12-10-florian-bubble-dev-import.md` (same arc; superseded for handoff by this file)

## Commits
- None on `main` from this session. Import commit `236d037bf6` was created then removed with `git reset --mixed HEAD~1`; not pushed.