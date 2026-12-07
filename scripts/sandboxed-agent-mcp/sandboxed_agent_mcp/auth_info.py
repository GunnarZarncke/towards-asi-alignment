"""Non-secret hint about which auth path the sub-agent subprocess will use."""

from __future__ import annotations

from typing import Any

from .provider_env import provider_auth_hints


def auth_mode(provider: str = "claude") -> str:
    hints = provider_auth_hints(provider=provider)
    mode = hints.get("mode")
    return mode if isinstance(mode, str) else "unknown"


def auth_summary(provider: str | None = None) -> dict[str, Any]:
    """Report readiness for blind-run provenance (no secrets)."""
    base = provider_auth_hints()
    if provider is not None:
        base.update(provider_auth_hints(provider=provider))
    else:
        base["providers"] = {
            "claude": provider_auth_hints(provider="claude"),
            "openrouter": provider_auth_hints(provider="openrouter"),
            "openai": provider_auth_hints(provider="openai"),
        }
    return base