# 2026-12-07 — Hanson lens enforced blind scoring

kind: new-work  
uptake: local

## Trigger

User asked to rerun Hanson abstraction scoring with binding blinding after MCP gained `openrouter` / `openai` providers.

## Done

- housekeeping: `scripts/hanson_abstractions_blind_score.py` (build packet, `run_sandboxed_agent`, merge into `reference/hanson-abstractions-tsa-reruns.json`, sync site pool JSON).
- housekeeping: `reference/blind-packets/` README + gitignore.
- content: `reference/hanson-abstractions-tsa-coverage.md` method line points at enforced script.
- verification: `scripts/hanson_abstractions_blind_score.py build` → packet at `reference/blind-packets/tsa-lens-coverage/2026-12-07-enforced/packet`.

## In flight

- `run --provider openai --provider-key gpt --model gpt-4.1 --max-turns 250 --merge` (log: `reference/blind-packets/.../run-openai.log`).

## Blocked / retry

- `provider=claude` (direct): worker `Invalid API key` with repo `.env` `ANTHROPIC_API_KEY`.
- `provider=openrouter` + `anthropic/claude-sonnet-4`: model retired on OpenRouter.
- **Claude slot:** retry with working `ANTHROPIC_API_KEY`, Claude CLI login (`provider=claude`), or a current OpenRouter slug (see openrouter.ai/models).

## Commands

```bash
.venv/bin/python scripts/hanson_abstractions_blind_score.py auth
.venv/bin/python scripts/hanson_abstractions_blind_score.py build
.venv/bin/python scripts/hanson_abstractions_blind_score.py run --provider openai --provider-key gpt --model gpt-4.1 --max-turns 250 --merge
.venv/bin/python scripts/hanson_abstractions_blind_score.py run --provider openrouter --provider-key claude --model '<slug>' --max-turns 250 --merge
cd site && npm run sync:hanson-abstractions
```