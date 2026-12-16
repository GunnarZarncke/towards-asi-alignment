# 2026-12-16 — Import FlorianDietz/research feed

kind: new-work
uptake: local

## Trigger
Import the knowledge feed at https://github.com/FlorianDietz/knowledge-research.
Prompts: paraphrase (no prompt id)

## Done
- bookkeeping: `bin/kx import FlorianDietz research --url git@github.com:FlorianDietz/knowledge-research.git` → `Imported knowledge-import/FlorianDietz/research` / `Committed locally. The private repository was not pushed.` The HTTPS URL failed (private repo, no credentials), so the SSH URL was used, the same as the other imports.

## Open / next
- `SYNTHESIS.md` has no "Imported knowledge" entry for this feed yet (the earlier imports have one). Feed topics: Split Personality Training, Epistemic Memory, memetic alignment of agent swarms, and a flag channel for models under bad training. Write the entry only if the owner asks.

## Key paths
- `knowledge-import/FlorianDietz/research/`
- `.gitmodules`

## Commits
- `aff920404` Import knowledge from FlorianDietz/research
