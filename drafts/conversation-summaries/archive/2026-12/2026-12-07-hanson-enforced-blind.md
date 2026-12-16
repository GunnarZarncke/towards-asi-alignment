# 2026-12-07 — Hanson lens enforced blind scoring

kind: correction  
uptake: status

## Trigger

User asked to rerun Hanson abstraction scoring with binding blinding after MCP gained `openrouter` / `openai` providers; later: continue resume after parallel partial.

## Done

- housekeeping: `scripts/hanson_abstractions_blind_score.py` (build packet, per-key `scores-{claude,gpt,gemini}.jsonl`, merge, site sync).
- verification: **59/59** enforced scores for **claude** (`claude-sonnet-5-5`), **gpt** (`gpt-6.2-sol`, resumed 14 early rows into `scores-gpt.jsonl`), **gemini** (`google/gemini-2.5-flash-lite`, `--max-turns 120`; one OpenRouter stream retry on God).
- verification: `merge` → `reference/hanson-abstractions-tsa-reruns.json` `enforced_runs` all three keys; `cd site && npm run sync:hanson-abstractions` → 59 rows, pool **n = 3**.
- housekeeping: deduped legacy `packet/out/scores.jsonl` → `scores-gpt.jsonl` (45 rows) before GPT resume.

## Logs

- `reference/blind-packets/tsa-lens-coverage/2026-12-07-enforced/run-parallel.log` (partial)
- `run-gemini-resume.log`, `run-gpt-resume.log`

## Open

- Commit updated `reference/hanson-abstractions-tsa-reruns.json` and `site/src/data/hanson-abstractions-scores.json` when author asks.
- Human pass on enforced scores before publishing card beyond draft.