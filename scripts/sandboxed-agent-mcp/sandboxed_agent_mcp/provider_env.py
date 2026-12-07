"""Per-invocation environment for isolated sub-agent subprocesses."""

from __future__ import annotations

import os
from collections.abc import Mapping
from typing import Any

from .constants import OPENROUTER_ANTHROPIC_BASE, PROVIDERS


def validate_provider(provider: str) -> str:
    p = provider.strip().lower()
    if p not in PROVIDERS:
        allowed = ", ".join(sorted(PROVIDERS))
        raise ValueError(f"provider must be one of: {allowed}")
    return p


def child_environ(parent: Mapping[str, str], provider: str) -> dict[str, str]:
    """
    Build subprocess env for a single provider without MCP-level env hacks.

    Keys are read from the parent process (e.g. repo `.env` loaded by the host).
    """
    p = validate_provider(provider)
    env = dict(parent)

    if p == "openrouter":
        key = env.get("OPENROUTER_API_KEY", "").strip()
        if not key:
            raise ValueError(
                "OPENROUTER_API_KEY must be set in the MCP host environment "
                "for provider=openrouter"
            )
        env["ANTHROPIC_BASE_URL"] = OPENROUTER_ANTHROPIC_BASE
        env["ANTHROPIC_AUTH_TOKEN"] = key
        # OpenRouter + Agent SDK: empty API key so AUTH_TOKEN is used.
        env["ANTHROPIC_API_KEY"] = ""
        return env

    if p == "claude":
        env.pop("ANTHROPIC_BASE_URL", None)
        # Same var name OpenRouter uses for Bearer auth; drop so Claude auth wins.
        env.pop("ANTHROPIC_AUTH_TOKEN", None)
        return env

    # openai — direct OpenAI API in openai_engine (no Anthropic proxy vars).
    env.pop("ANTHROPIC_BASE_URL", None)
    env.pop("ANTHROPIC_AUTH_TOKEN", None)
    api_key = env.get("OPENAI_API_KEY", "").strip()
    if not api_key:
        raise ValueError(
            "OPENAI_API_KEY must be set in the MCP host environment "
            "for provider=openai"
        )
    return env


def provider_auth_hints(
    parent: Mapping[str, str] | None = None,
    *,
    provider: str | None = None,
) -> dict[str, Any]:
    """Non-secret readiness for sandbox_auth_status."""
    env = parent if parent is not None else os.environ
    hints: dict[str, Any] = {
        "openrouter_api_key_set": bool(env.get("OPENROUTER_API_KEY", "").strip()),
        "openai_api_key_set": bool(env.get("OPENAI_API_KEY", "").strip()),
        "anthropic_api_key_set": bool(env.get("ANTHROPIC_API_KEY", "").strip()),
        "claude_code_oauth_token_set": bool(
            env.get("CLAUDE_CODE_OAUTH_TOKEN", "").strip()
        ),
    }
    if provider is not None:
        p = validate_provider(provider)
        hints["provider"] = p
        if p == "openrouter":
            hints["mode"] = "openrouter_via_agent_sdk" if hints["openrouter_api_key_set"] else "openrouter_missing_key"
        elif p == "openai":
            hints["mode"] = "openai_api" if hints["openai_api_key_set"] else "openai_missing_key"
        else:
            hints["mode"] = _claude_auth_mode(env)
    return hints


def _claude_auth_mode(env: Mapping[str, str]) -> str:
    if env.get("ANTHROPIC_API_KEY", "").strip():
        return "anthropic_api_key"
    if env.get("CLAUDE_CODE_OAUTH_TOKEN", "").strip():
        return "claude_code_oauth_token"
    cred = os.path.join(os.path.expanduser("~"), ".claude", ".credentials.json")
    if os.path.isfile(cred):
        return "claude_cli_credentials_file"
    return "claude_cli_login_or_missing"