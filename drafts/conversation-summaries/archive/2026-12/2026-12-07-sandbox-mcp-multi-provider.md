# 2026-12-07 — Sandboxed MCP per-call provider (OpenRouter + OpenAI)

kind: new-work
uptake: status

## Trigger
User asked for Option 3: single MCP, per-invocation provider routing, no MCP env hacks; support OpenRouter and OpenAI.

## Done
- content: `scripts/sandboxed-agent-mcp/` — `provider` on `run_sandboxed_agent` (`claude` | `openrouter` | `openai`); subprocess worker + `provider_env.child_environ`; Agent SDK engines for claude/openrouter; `openai_engine` + `file_tools` for direct OpenAI; extended `sandbox_auth_status`; README + BLINDING updates; `openai` dep in requirements.
- bookkeeping: `PYTHONPATH=. ../../.venv/bin/python -m unittest discover -s tests -v` → 13 tests OK (after openai key test fix).

## Open / next
- Restart MCP in Cursor so tool schema picks up `provider`.
- Use `.venv/bin/python` (3.13); `python3.14` in the same venv may lack sandbox deps.

## Smoke (this session)
- `run_probe.py` + `provider=openrouter` + `openai/gpt-4o-mini` → ~9.5s, listed `readme.txt` / `visible.txt` under `/tmp/sandbox-probe-*`.
- `run_probe.py` + `provider=openai` + `gpt-4o-mini` → OK; Glob denied outside sandbox as expected.
- Fix: `sandbox.py` sets `PYTHONPATH` on worker subprocess; `pip install -r scripts/sandboxed-agent-mcp/requirements.txt` into 3.13 venv.
- bookkeeping: `run_escape_probe.py` now accepts `[provider]`; escape probe + `openrouter` denied reads outside `/tmp/sandbox-probe-*`.

## Commits
- `d35fba9ee9` — Add per-call provider routing to sandboxed sub-agent MCP.