# 2026-12-21 — Closed lane plans to plans/attic

kind: housekeeping
uptake: status

## Trigger

User: move closed plans to an attic/ folder.

## Done

- housekeeping: Created `drafts/plans/attic/` with README; moved six closed lane plans (`bridge-first-use.md`, `chapter-gaps-from-contracts.md`, `lw-wiki-chapter-quotes.md`, `sandboxed-agent-mcp.md`, `turner-soares-integration.md`, `backtest-v2-moltbook-inventory.md`).
- housekeeping: Updated live pointers in `drafts/plans/README.md`, `spine.md`, `metadata/TODO.md`, `HANDOFF.md`, `drafts/README.md`, `drafts/attic/README.md`, predictions README, eval-registry-split, lw-wiki-tags, METHODOLOGY, FINDINGS, sandboxed-agent-mcp docs, voice-plan.
- verification: `.venv/bin/python scripts/check_markdown_links.py` — no new blocking breaks from this move (2 pre-existing unrelated).

## Open

- Author review still gates deleting `chapter-gaps-from-contracts.md` (`metadata/TODO.md`).