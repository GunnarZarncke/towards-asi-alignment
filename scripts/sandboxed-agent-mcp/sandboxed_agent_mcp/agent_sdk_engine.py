"""Claude Agent SDK loop (provider claude or openrouter — env set before import)."""

from __future__ import annotations

from claude_agent_sdk import query
from claude_agent_sdk.types import (
    ClaudeAgentOptions,
    HookContext,
    HookInput,
    HookMatcher,
    ResultMessage,
    SyncHookJSONOutput,
)

from .constants import MAX_READ_FILE_BYTES, READ_TOOLS, WRITE_TOOLS
from .result import SandboxedResult
from .pathguard import path_field_allowed
from .validate import validate_invocation


def _system_prompt_for_cache(system_prompt: str):
    if not system_prompt.strip():
        return system_prompt
    return {
        "type": "custom",
        "prompt": system_prompt,
        "snapshot": True,
    }


def _usage_cache(usage: dict | None) -> tuple[int | None, int | None]:
    if not usage:
        return None, None
    read = usage.get("cacheReadInputTokens") or usage.get("cache_read_input_tokens")
    create = usage.get("cacheCreationInputTokens") or usage.get(
        "cache_creation_input_tokens"
    )
    return (
        int(read) if read is not None else None,
        int(create) if create is not None else None,
    )


async def run_agent_sdk(
    *,
    prompt: str,
    root: str,
    system_prompt: str,
    allow_write: bool = True,
    max_turns: int = 30,
    model: str | None = None,
    effort: str | None = None,
    resume: str | None = None,
) -> "SandboxedResult":
    validate_invocation(prompt=prompt, root=root, system_prompt=system_prompt)

    allowed = list(READ_TOOLS)
    if allow_write:
        allowed.extend(WRITE_TOOLS)

    real_root = str(__import__("os").path.realpath(root))

    async def path_guard_hook(
        hook_input: HookInput,
        _tool_use_id: str | None,
        _context: HookContext,
    ) -> SyncHookJSONOutput:
        if hook_input.get("hook_event_name") != "PreToolUse":
            return {"continue_": True}
        tool_name = hook_input["tool_name"]
        tool_input = hook_input["tool_input"]
        ok, msg = path_field_allowed(real_root, tool_name, tool_input)
        if not ok:
            return {
                "continue_": True,
                "hookSpecificOutput": {
                    "hookEventName": "PreToolUse",
                    "permissionDecision": "deny",
                    "permissionDecisionReason": msg or "Path outside sandbox",
                },
            }
        if tool_name == "Read":
            from pathlib import Path

            fp = tool_input.get("file_path")
            if isinstance(fp, str):
                candidate = (
                    Path(real_root) / fp if not Path(fp).is_absolute() else Path(fp)
                )
                try:
                    if candidate.is_file():
                        size = candidate.stat().st_size
                        if size > MAX_READ_FILE_BYTES:
                            return {
                                "continue_": True,
                                "hookSpecificOutput": {
                                    "hookEventName": "PreToolUse",
                                    "permissionDecision": "deny",
                                    "permissionDecisionReason": (
                                        f"File too large for sandbox Read ({size} bytes)"
                                    ),
                                },
                            }
                except OSError:
                    pass
        return {
            "continue_": True,
            "hookSpecificOutput": {
                "hookEventName": "PreToolUse",
                "permissionDecision": "allow",
            },
        }

    tool_matcher = "Read|Glob|Grep|Write|Edit|MultiEdit"
    options = ClaudeAgentOptions(
        cwd=real_root,
        system_prompt=_system_prompt_for_cache(system_prompt),
        setting_sources=[],
        tools=allowed,
        allowed_tools=allowed,
        permission_mode="dontAsk",
        hooks={
            "PreToolUse": [
                HookMatcher(matcher=tool_matcher, hooks=[path_guard_hook]),
            ],
        },
        max_turns=max_turns,
        model=model,
        effort=effort,
        resume=resume,
    )

    final: str | None = None
    errors: list[str] = []
    session_id: str | None = None
    cache_read: int | None = None
    cache_create: int | None = None

    async for message in query(prompt=prompt, options=options):
        if isinstance(message, ResultMessage):
            session_id = message.session_id or session_id
            if message.usage:
                cr, cc = _usage_cache(message.usage)
                if cr is not None:
                    cache_read = cr
                if cc is not None:
                    cache_create = cc
            if message.is_error:
                detail = message.result or message.errors
                raise RuntimeError(f"Sandboxed agent failed: {detail}")
            if message.result is not None:
                final = message.result
            elif message.errors:
                errors.extend(message.errors)

    if final is not None:
        return SandboxedResult(
            result=final,
            session_id=session_id,
            cache_read_input_tokens=cache_read,
            cache_creation_input_tokens=cache_create,
        )
    if errors:
        raise RuntimeError("; ".join(errors))
    return SandboxedResult(result="", session_id=session_id)