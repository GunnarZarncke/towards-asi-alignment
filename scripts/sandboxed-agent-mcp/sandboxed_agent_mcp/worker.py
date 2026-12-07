"""Isolated subprocess entrypoint: env already set by parent before spawn."""

from __future__ import annotations

import asyncio
import json
import sys
from typing import Any

from .provider_env import validate_provider


def _run_payload(payload: dict[str, Any]) -> str:
    provider = validate_provider(str(payload.get("provider", "claude")))
    common = {
        "prompt": payload["prompt"],
        "root": payload["root"],
        "system_prompt": payload.get("system_prompt", ""),
        "allow_write": bool(payload.get("allow_write", True)),
        "max_turns": int(payload.get("max_turns", 30)),
        "model": payload.get("model"),
    }

    if provider == "openai":
        from .openai_engine import run_openai

        return asyncio.run(run_openai(**common))

    from .agent_sdk_engine import run_agent_sdk

    return asyncio.run(
        run_agent_sdk(
            **common,
            effort=payload.get("effort"),
        )
    )


def main() -> int:
    try:
        raw = sys.stdin.read()
        payload = json.loads(raw)
        if not isinstance(payload, dict):
            raise ValueError("worker payload must be a JSON object")
        result = _run_payload(payload)
        sys.stdout.write(json.dumps({"ok": True, "result": result}))
        return 0
    except Exception as exc:
        sys.stdout.write(
            json.dumps({"ok": False, "error": f"{type(exc).__name__}: {exc}"})
        )
        return 1


if __name__ == "__main__":
    raise SystemExit(main())