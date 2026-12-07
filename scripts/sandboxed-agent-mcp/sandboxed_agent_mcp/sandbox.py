"""Spawn an isolated sub-agent subprocess with per-invocation provider env."""

from __future__ import annotations

import asyncio
import json
import os
import sys

from .provider_env import child_environ, validate_provider
from .result import SandboxedResult
from .validate import validate_invocation


async def run_sandboxed(
    *,
    prompt: str,
    root: str,
    system_prompt: str,
    allow_write: bool = True,
    max_turns: int = 30,
    model: str | None = None,
    effort: str | None = None,
    provider: str = "claude",
    resume: str | None = None,
    conversation_path: str | None = None,
    fresh_conversation: bool = False,
) -> str:
    return (
        await run_sandboxed_ex(
            prompt=prompt,
            root=root,
            system_prompt=system_prompt,
            allow_write=allow_write,
            max_turns=max_turns,
            model=model,
            effort=effort,
            provider=provider,
            resume=resume,
            conversation_path=conversation_path,
            fresh_conversation=fresh_conversation,
        )
    ).result


async def run_sandboxed_ex(
    *,
    prompt: str,
    root: str,
    system_prompt: str,
    allow_write: bool = True,
    max_turns: int = 30,
    model: str | None = None,
    effort: str | None = None,
    provider: str = "claude",
    resume: str | None = None,
    conversation_path: str | None = None,
    fresh_conversation: bool = False,
) -> SandboxedResult:
    validate_invocation(prompt=prompt, root=root, system_prompt=system_prompt)
    p = validate_provider(provider)
    env = child_environ(os.environ, p)
    package_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    existing_pp = env.get("PYTHONPATH", "")
    if existing_pp:
        if package_root not in existing_pp.split(os.pathsep):
            env["PYTHONPATH"] = os.pathsep.join([package_root, existing_pp])
    else:
        env["PYTHONPATH"] = package_root

    payload = {
        "provider": p,
        "prompt": prompt,
        "root": root,
        "system_prompt": system_prompt,
        "allow_write": allow_write,
        "max_turns": max_turns,
        "model": model,
        "effort": effort,
        "resume": resume,
        "conversation_path": conversation_path,
        "fresh_conversation": fresh_conversation,
    }
    stdin_bytes = json.dumps(payload).encode("utf-8")

    proc = await asyncio.create_subprocess_exec(
        sys.executable,
        "-m",
        "sandboxed_agent_mcp.worker",
        stdin=asyncio.subprocess.PIPE,
        stdout=asyncio.subprocess.PIPE,
        stderr=asyncio.subprocess.PIPE,
        env=env,
        cwd=os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    )
    stdout, stderr = await proc.communicate(input=stdin_bytes)

    if stderr:
        # Claude CLI may log to stderr; keep for error messages only.
        err_text = stderr.decode("utf-8", errors="replace").strip()
    else:
        err_text = ""

    if proc.returncode != 0 and not stdout:
        raise RuntimeError(
            f"Sandbox worker exited {proc.returncode}: {err_text or 'no output'}"
        )

    try:
        data = json.loads(stdout.decode("utf-8"))
    except json.JSONDecodeError as exc:
        snippet = stdout.decode("utf-8", errors="replace")[:500]
        raise RuntimeError(
            f"Invalid worker JSON: {exc}; stdout={snippet!r}; stderr={err_text!r}"
        ) from exc

    if not data.get("ok"):
        raise RuntimeError(data.get("error") or "Sandbox worker failed")

    result = data.get("result")
    if not isinstance(result, str):
        raise RuntimeError("Sandbox worker returned non-string result")
    return SandboxedResult(
        result=result,
        session_id=data.get("session_id"),
        cache_read_input_tokens=data.get("cache_read_input_tokens"),
        cache_creation_input_tokens=data.get("cache_creation_input_tokens"),
        provider=p,
    )