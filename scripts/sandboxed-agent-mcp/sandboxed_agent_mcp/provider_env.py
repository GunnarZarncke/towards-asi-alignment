"""Per-invocation environment for isolated sub-agent subprocesses."""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import time
from collections.abc import Mapping
from typing import Any

from .constants import OPENROUTER_ANTHROPIC_BASE, PROVIDERS

_CLAUDE_CREDENTIALS_PATH = os.path.join(os.path.expanduser("~"), ".claude", ".credentials.json")
_CLAUDE_LOGIN_CACHE: tuple[float, bool] | None = None
_CLAUDE_LOGIN_CACHE_TTL_S = 60.0


def _truthy_env(env: Mapping[str, str], key: str) -> bool:
    return env.get(key, "").strip().lower() in {"1", "true", "yes"}


def claude_cli_logged_in(*, use_cache: bool = True) -> bool:
    """
    Claude Code CLI subscription login (`claude auth status`), not CLAUDE_CODE_OAUTH_TOKEN.

    Newer installs store session auth outside ~/.claude/.credentials.json (e.g. Keychain).
    """
    global _CLAUDE_LOGIN_CACHE
    if use_cache and _CLAUDE_LOGIN_CACHE is not None:
        ts, val = _CLAUDE_LOGIN_CACHE
        if time.monotonic() - ts < _CLAUDE_LOGIN_CACHE_TTL_S:
            return val
    if not shutil.which("claude"):
        logged_in = False
    else:
        logged_in = False
        try:
            proc = subprocess.run(
                ["claude", "auth", "status"],
                capture_output=True,
                text=True,
                timeout=20,
            )
            if proc.returncode == 0 and proc.stdout.strip():
                payload = json.loads(proc.stdout)
                logged_in = bool(payload.get("loggedIn"))
        except (OSError, subprocess.TimeoutExpired, json.JSONDecodeError, ValueError):
            logged_in = False
    if use_cache:
        _CLAUDE_LOGIN_CACHE = (time.monotonic(), logged_in)
    return logged_in


def claude_code_auth_available(env: Mapping[str, str]) -> bool:
    """Subscription / Claude Code login path (not Anthropic console API key)."""
    if env.get("CLAUDE_CODE_OAUTH_TOKEN", "").strip():
        return True
    if os.path.isfile(_CLAUDE_CREDENTIALS_PATH):
        return True
    return claude_cli_logged_in()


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
        # Agent SDK prefers ANTHROPIC_API_KEY over Claude Code login when both exist.
        # Drop the API key when OAuth token or ~/.claude credentials are present so
        # blind runs are not blocked by a stale key in repo .env.
        if not _truthy_env(env, "FORCE_ANTHROPIC_API_KEY") and claude_code_auth_available(env):
            env.pop("ANTHROPIC_API_KEY", None)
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
        "claude_cli_logged_in": claude_cli_logged_in(),
        "claude_cli_credentials_file": os.path.isfile(_CLAUDE_CREDENTIALS_PATH),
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
    """Effective auth after the same precedence as child_environ(provider=claude)."""
    simulated = child_environ(env, "claude")
    if simulated.get("ANTHROPIC_API_KEY", "").strip():
        return "anthropic_api_key"
    if env.get("CLAUDE_CODE_OAUTH_TOKEN", "").strip():
        return "claude_code_oauth_token"
    if os.path.isfile(_CLAUDE_CREDENTIALS_PATH):
        return "claude_cli_credentials_file"
    if claude_cli_logged_in():
        return "claude_cli_subscription"
    return "claude_cli_login_or_missing"