# Sandboxed sub-agent MCP (Tier 1)

Stdio MCP server for **Claude Code** and **Cursor**: the parent agent calls
`run_sandboxed_agent` to spawn an isolated sub-agent with a custom system prompt,
`cwd` confined to `root`, file tools only (no shell).

Each invocation passes `provider` (`claude`, `openrouter`, or `openai`). The MCP
server spawns a **child subprocess** with the matching auth env — no OpenRouter
or OpenAI vars in `mcp.json`.

Decisions (2026-11): location `scripts/sandboxed-agent-mcp`, Python, Tier 1.
Design notes: [`drafts/plans/backtest/sandboxed-agent-mcp.md`](../../drafts/plans/backtest/sandboxed-agent-mcp.md).

## Requirements

- Python 3.11+ (repo `.venv` recommended)
- [`claude`](https://docs.anthropic.com/en/docs/claude-code) CLI on `PATH` (Agent SDK runs via CLI)
- Claude (`provider=claude`): [`claude`](https://docs.anthropic.com/en/docs/claude-code) CLI on `PATH`; Claude Code login / `CLAUDE_CODE_OAUTH_TOKEN`, or `ANTHROPIC_API_KEY` in the **host** environment
- OpenRouter (`provider=openrouter`): same Agent SDK + CLI; host `OPENROUTER_API_KEY` (routed per subprocess via Anthropic Messages API on OpenRouter)
- OpenAI (`provider=openai`): host `OPENAI_API_KEY`; in-repo tool loop with the same path jail as Tier 1 (no `claude` CLI)

Both hosts register one stdio MCP server; the inner sub-agent never uses Cursor’s model.

## Install

From repo root:

```bash
.venv/bin/pip install -r scripts/sandboxed-agent-mcp/requirements.txt
```

Pinned: `claude-agent-sdk==0.2.176` (pulls `mcp` 2.x).

## Run (manual smoke)

```bash
cd scripts/sandboxed-agent-mcp
PYTHONPATH=. ../../.venv/bin/python -m sandboxed_agent_mcp
```

Server speaks MCP over stdio (no HTTP process to manage).

## Register — Claude Code

Copy [`mcp.example.json`](mcp.example.json) into the repo’s `.mcp.json` or run
`claude mcp add` with the same `command` / `args` / `cwd` / `PYTHONPATH`.

Optional: pass `CLAUDE_CODE_OAUTH_TOKEN` in `env` (from `claude setup-token`).

## Register — Cursor

Project: `.cursor/mcp.json` (or user MCP settings). Use the **same** block as in
[`mcp.example.json`](mcp.example.json) (adjust absolute paths).

After enabling, the parent agent gets tools:

| Tool | Purpose |
|------|---------|
| `sandbox_auth_status` | Which auth path is active (no secrets) |
| `run_sandboxed_agent` | Confined sub-agent run |

### `run_sandboxed_agent` arguments

| Field | Type | Notes |
|-------|------|-------|
| `prompt` | string | Task for the sub-agent |
| `root` | string | **Absolute** existing directory; jail boundary |
| `system_prompt` | string | Full system prompt (replacement, not append) |
| `allow_write` | bool | Default `true`; if `false`, Read/Glob/Grep only |
| `max_turns` | int | Default `30` |
| `model` | string | Optional model id (OpenRouter slug or OpenAI model name) |
| `effort` | string | Optional; Agent SDK only (`claude` / `openrouter`) |
| `provider` | string | `claude` (default), `openrouter`, or `openai` |

Returns the sub-agent’s final result text (no streaming yet). Library callers can use
`sandbox.run_sandboxed_ex` for `session_id` and prompt-cache token counts; see
`openai_engine.run_openai_responses` for `gpt-6.*` / `-sol` tool loops.

**Prompt caching (library / worker):** Claude and OpenRouter use Agent SDK
`system_prompt: {type: custom, snapshot: true}` plus `resume`. OpenAI `gpt-6.*` uses the
Responses API with `prompt_cache_key` and `previous_response_id` (persisted via
`conversation_path`). Chat Completions remains for `gpt-4o`-class models.

Example OpenRouter blind read (keys in repo `.env` visible to Cursor, not in MCP config):

```text
run_sandboxed_agent(..., provider="openrouter", model="anthropic/claude-sonnet-4")
```

## Auth / billing

Call `sandbox_auth_status` with the same `provider` you will use on the run.

For `provider=claude`, the child subprocess **drops `ANTHROPIC_API_KEY`** when any
subscription path is present: `CLAUDE_CODE_OAUTH_TOKEN` (from `claude setup-token`),
`~/.claude/.credentials.json`, or **`claude auth status` reports `loggedIn`** (typical
after `claude` / claude.ai login — auth may live in Keychain, not `.env`). That lets
subscription billing win over a stale console key in repo `.env`. Set
`FORCE_ANTHROPIC_API_KEY=1` on the host to keep billing the Anthropic API.

`sandbox_auth_status` exposes `claude_code_oauth_token_set` (env var only) and
`claude_cli_logged_in` (CLI session). OpenRouter and OpenAI keys apply only when their
`provider` is selected (subprocess env is isolated per call).

## Tier 1 limits

- Enforcement is **PreToolUse** path guard (Read/Glob/Grep/Write/Edit fields,
  including Glob `pattern`) + no `Bash`. Unmapped tool args would not be guarded.
- Do not add shell tools to the inner agent.
- Tier 2 (OS sandbox / scoped filesystem MCP) is out of scope for this build.

**Blinding (binding):** [`BLINDING.md`](BLINDING.md) — when to use vs physical
stash; void conditions; link from [`docs/METHODOLOGY.md`](../../docs/METHODOLOGY.md).

## Tests

```bash
cd scripts/sandboxed-agent-mcp
PYTHONPATH=. ../../.venv/bin/python -m unittest discover -s tests -v
```

Escape/allow tests that hit a live model are manual (see plan §11).

## Probes (manual)

- [`run_probe.py`](run_probe.py) — model/time/scope introspection
- [`run_escape_probe.py`](run_escape_probe.py) — structured Read escapes
- [`run_tool_escape_probe.py`](run_tool_escape_probe.py) — open-ended red-team
