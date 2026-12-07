"""Shared limits for sandbox invocations."""

from __future__ import annotations

READ_TOOLS = ["Read", "Glob", "Grep"]
WRITE_TOOLS = ["Write", "Edit", "MultiEdit"]

PROVIDERS = frozenset({"claude", "openrouter", "openai"})
OPENROUTER_ANTHROPIC_BASE = "https://openrouter.ai/api"

MAX_SYSTEM_PROMPT_CHARS = 120_000
MAX_PROMPT_CHARS = 200_000
# Agent SDK JSON transport limit is 1 MiB; block huge Read payloads early.
MAX_READ_FILE_BYTES = 900_000