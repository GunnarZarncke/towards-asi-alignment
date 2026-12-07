"""Isolated subprocess entrypoint: env already set by parent before spawn."""

from __future__ import annotations

import asyncio
import json
import sys
from typing import Any

from .provider_env import validate_provider


def _run_payload(payload: dict[str, Any]) -> dict[str, Any]:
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

        out = asyncio.run(
            run_openai(
                **common,
                conversation_path=payload.get("conversation_path"),
                fresh_conversation=bool(payload.get("fresh_conversation")),
            )
        )
    else:
        from .agent_sdk_engine import run_agent_sdk

        out = asyncio.run(
            run_agent_sdk(
                **common,
                effort=payload.get("effort"),
                resume=payload.get("resume"),
            )
        )

    return {
        "result": out.result,
        "session_id": out.session_id,
        "cache_read_input_tokens": out.cache_read_input_tokens,
        "cache_creation_input_tokens": out.cache_creation_input_tokens,
    }


def main() -> int:
    try:
        raw = sys.stdin.read()
        payload = json.loads(raw)
        if not isinstance(payload, dict):
            raise ValueError("worker payload must be a JSON object")
        meta = _run_payload(payload)
        sys.stdout.write(json.dumps({"ok": True, **meta}))
        return 0
    except Exception as exc:
        sys.stdout.write(
            json.dumps({"ok": False, "error": f"{type(exc).__name__}: {exc}"})
        )
        return 1


if __name__ == "__main__":
    raise SystemExit(main())