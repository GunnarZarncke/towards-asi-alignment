# 2026-12-04 — Bubble connector upgrade

kind: housekeeping
uptake: status

## Trigger

Upgrade TSA bubble connector to latest `bubble-connector-template` `main`.

## Done

- housekeeping: Vendored `bin/kx`, `KNOWLEDGE_EXCHANGE.md`, `tests/kx_test.sh` from template tip `a28b26adc6b7d8a7017f6928a0de705259f6906d` (PR #1 merge).
- content: `knowledge-export/tsa/feed.yaml`; **Usage** / **Forwarding** in `index.md` and `2026-11-26_tsa_SUMMARY.md`.
- housekeeping: `AGENTS.md`, `docs/MAINTAINER.md`, `knowledge-import/README.md`, `SYNTHESIS.md` (connector row + republish note).
- housekeeping: `tests/kx_test.sh` agent-rule grep uses `AGENTS.md` / `SYNTHESIS.md` (no `AGENT_INSTRUCTIONS.md` in this host).
- housekeeping: `bash tests/kx_test.sh` → `all tests passed`.

## Open / next

- Explicit `bin/kx publish tsa` after commit so `knowledge-tsa` gets `feed.yaml`, `BUBBLE.md`, and stamped `version` on next pulse.

## Key paths

- `bin/kx`, `KNOWLEDGE_EXCHANGE.md`, `knowledge-export/tsa/feed.yaml`