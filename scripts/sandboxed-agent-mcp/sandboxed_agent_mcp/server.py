"""Stdio MCP server exposing run_sandboxed_agent (Claude Code + Cursor)."""

from __future__ import annotations

from mcp.server.mcpserver import MCPServer

from .auth_info import auth_summary
from .sandbox import run_sandboxed

server = MCPServer(
    name="sandboxed-agent",
    version="0.2.0",
    instructions=(
        "Spawn an isolated sub-agent confined to `root` with a custom system prompt. "
        "File tools only; no shell. Inner agent runs in a subprocess with per-call "
        "`provider`: claude (Agent SDK + Claude CLI), openrouter (same SDK via "
        "OpenRouter Messages API), or openai (OpenAI API tool loop). "
        "Keys come from the host environment (OPENROUTER_API_KEY, OPENAI_API_KEY, "
        "Anthropic/Claude auth) — not from MCP env hacks."
    ),
)


@server.tool(
    name="sandbox_auth_status",
    description=(
        "Report auth readiness for a provider (no secrets). Optional `provider` "
        "selects claude, openrouter, or openai; omit for all three."
    ),
)
def sandbox_auth_status(provider: str | None = None) -> dict:
    return auth_summary(provider)


@server.tool(
    name="run_sandboxed_agent",
    description=(
        "Run a sub-agent with a full-replacement system prompt, cwd=root, and "
        "Read/Glob/Grep plus optional Write/Edit inside root only. Returns final text."
    ),
)
async def run_sandboxed_agent(
    prompt: str,
    root: str,
    system_prompt: str,
    allow_write: bool = True,
    max_turns: int = 30,
    model: str | None = None,
    effort: str | None = None,
    provider: str = "claude",
) -> str:
    return await run_sandboxed(
        prompt=prompt,
        root=root,
        system_prompt=system_prompt,
        allow_write=allow_write,
        max_turns=max_turns,
        model=model,
        effort=effort,
        provider=provider,
    )


def main() -> None:
    server.run(transport="stdio")


if __name__ == "__main__":
    main()