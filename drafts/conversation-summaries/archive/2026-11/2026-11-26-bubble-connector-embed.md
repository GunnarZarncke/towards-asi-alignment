# 2026-11-26 — Bubble connector embed

kind: new-work
uptake: local

## Trigger
Implement bubble connector (`knowledge-export` branch) in TSA with feed name `tsa`, draft pulse extract, no first publish.

## Done
- housekeeping: Vendored `bin/kx`, `KNOWLEDGE_EXCHANGE.md`, `tests/kx_test.sh` (agent-rule grep adapted for `AGENT.md` / `AGENTS.md` without `AGENT_INSTRUCTIONS.md`).
- content: `knowledge-export/tsa/` (index, SUMMARY, LOG), `knowledge-import/README.md`, `SYNTHESIS.md`, `AGENT.md`.
- housekeeping: `AGENTS.md`, `docs/MAINTAINER.md`, `README.md` pointers.
- housekeeping: `bash tests/kx_test.sh` → `all tests passed`.

- content: SUMMARY rewritten for a cold reader after author feedback: project orientation, glossary (correction channel, bridge, Lean spine, simulation, backtest, negative result, prediction question, field map), seven sections without internal ids. Links made absolute because the feed becomes the root of `knowledge-tsa`. First LOG entry rewritten for readers (unpublished, so not an append-only violation).

## Decisions
- The first SUMMARY is self-contained; later SUMMARYs follow the normal short protocol and assume it. No change to general feed rules.
- Feed files use absolute GitHub or site URLs, never `../../` paths.
- Feed `tsa` → future publication repo `knowledge-tsa`.
- No `kx publish` in this session; SUMMARY carries **DRAFT FOR REVIEW** banner.

## Open / next
- Author review SUMMARY; remove banner; then explicit `bin/kx create tsa --visibility public` + `bin/kx publish tsa` when ready.
- Optional: `bin/kx import` for other bubble feeds.

## Key paths
- `knowledge-export/tsa/2026-11-26_tsa_SUMMARY.md`
- `SYNTHESIS.md`
- `KNOWLEDGE_EXCHANGE.md`