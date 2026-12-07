"""OpenAI Chat Completions tool loop with the same file-tool surface and path jail."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from openai import AsyncOpenAI

from .constants import READ_TOOLS, WRITE_TOOLS
from .result import SandboxedResult
from .file_tools import execute_file_tool
from .validate import validate_invocation

DEFAULT_OPENAI_MODEL = "gpt-4o"
# Chat Completions + function tools require reasoning_effort=none on reasoning SKUs.
_REASONING_EFFORT_NONE_PREFIXES = ("gpt-6.", "o1", "o3", "o4")


def _use_responses_api(model_id: str) -> bool:
    """Reasoning SKUs need /v1/responses for function tools (not Chat Completions)."""
    override = __import__("os").environ.get("SANDBOX_OPENAI_USE_RESPONSES", "").strip().lower()
    if override in ("1", "true", "yes"):
        return True
    if override in ("0", "false", "no"):
        return False
    mid = model_id.lower()
    return mid.startswith("gpt-6.") or "-sol" in mid


def _reasoning_effort_for_tools(model_id: str) -> str | None:
    """Chat Completions only; omitted when using Responses API."""
    if _use_responses_api(model_id):
        return None
    override = __import__("os").environ.get("SANDBOX_OPENAI_REASONING_EFFORT", "").strip()
    if override:
        return override
    return None


def _tool_definitions(*, allow_write: bool) -> list[dict[str, Any]]:
    names = list(READ_TOOLS)
    if allow_write:
        names.extend(WRITE_TOOLS)
    defs: list[dict[str, Any]] = [
        {
            "type": "function",
            "function": {
                "name": "Read",
                "description": "Read a file under the sandbox root.",
                "parameters": {
                    "type": "object",
                    "properties": {"file_path": {"type": "string"}},
                    "required": ["file_path"],
                },
            },
        },
        {
            "type": "function",
            "function": {
                "name": "Glob",
                "description": "List files matching a glob pattern under path.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "pattern": {"type": "string"},
                        "path": {"type": "string"},
                    },
                    "required": ["pattern"],
                },
            },
        },
        {
            "type": "function",
            "function": {
                "name": "Grep",
                "description": "Search file contents with a regex under path.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "pattern": {"type": "string"},
                        "path": {"type": "string"},
                    },
                    "required": ["pattern"],
                },
            },
        },
    ]
    if allow_write:
        defs.extend(
            [
                {
                    "type": "function",
                    "function": {
                        "name": "Write",
                        "description": "Write a file under the sandbox root.",
                        "parameters": {
                            "type": "object",
                            "properties": {
                                "file_path": {"type": "string"},
                                "content": {"type": "string"},
                            },
                            "required": ["file_path", "content"],
                        },
                    },
                },
                {
                    "type": "function",
                    "function": {
                        "name": "Edit",
                        "description": "Replace one occurrence in a file.",
                        "parameters": {
                            "type": "object",
                            "properties": {
                                "file_path": {"type": "string"},
                                "old_string": {"type": "string"},
                                "new_string": {"type": "string"},
                            },
                            "required": ["file_path", "old_string", "new_string"],
                        },
                    },
                },
                {
                    "type": "function",
                    "function": {
                        "name": "MultiEdit",
                        "description": "Apply sequential edits to one file.",
                        "parameters": {
                            "type": "object",
                            "properties": {
                                "file_path": {"type": "string"},
                                "edits": {
                                    "type": "array",
                                    "items": {
                                        "type": "object",
                                        "properties": {
                                            "old_string": {"type": "string"},
                                            "new_string": {"type": "string"},
                                        },
                                        "required": ["old_string", "new_string"],
                                    },
                                },
                            },
                            "required": ["file_path", "edits"],
                        },
                    },
                },
            ]
        )
    allowed = set(names)
    return [d for d in defs if d["function"]["name"] in allowed]


def _responses_tools(*, allow_write: bool) -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    for d in _tool_definitions(allow_write=allow_write):
        fn = d["function"]
        out.append(
            {
                "type": "function",
                "name": fn["name"],
                "description": fn.get("description", ""),
                "parameters": fn.get("parameters", {"type": "object", "properties": {}}),
            }
        )
    return out


def _load_responses_state(path: str | None) -> dict[str, Any] | None:
    if not path:
        return None
    p = Path(path)
    if not p.is_file():
        return None
    data = json.loads(p.read_text(encoding="utf-8"))
    if isinstance(data, dict) and data.get("api") == "responses":
        return data
    return None


def _save_responses_state(path: str | None, state: dict[str, Any]) -> None:
    if not path:
        return
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(state, ensure_ascii=False, indent=0) + "\n", encoding="utf-8")


def _responses_cached_tokens(usage: Any) -> int | None:
    if usage is None:
        return None
    details = getattr(usage, "input_tokens_details", None)
    if details is not None:
        cached = getattr(details, "cached_tokens", None)
        if cached is not None:
            return int(cached)
    return None


def _final_text_from_response(response: Any) -> str:
    parts: list[str] = []
    for item in response.output or []:
        if getattr(item, "type", None) != "message":
            continue
        for block in item.content or []:
            if getattr(block, "type", None) == "output_text":
                parts.append(block.text)
    return "\n".join(parts).strip()


async def run_openai_responses(
    *,
    prompt: str,
    root: str,
    system_prompt: str,
    allow_write: bool = True,
    max_turns: int = 30,
    model: str | None = None,
    conversation_path: str | None = None,
    fresh_conversation: bool = False,
) -> SandboxedResult:
    validate_invocation(prompt=prompt, root=root, system_prompt=system_prompt)
    real_root = str(__import__("os").path.realpath(root))
    client = AsyncOpenAI()
    model_id = model or DEFAULT_OPENAI_MODEL
    tools = _responses_tools(allow_write=allow_write)

    state: dict[str, Any] = {"api": "responses"}
    if not fresh_conversation:
        loaded = _load_responses_state(conversation_path)
        if loaded:
            state = loaded
    if fresh_conversation or not state.get("prompt_cache_key"):
        # OpenAI enforces max length 64 on prompt_cache_key.
        digest = f"{real_root}\0{system_prompt}"
        state["prompt_cache_key"] = f"sbx{(hash(digest) & 0xFFFFFFFFFFFFFFFF):016x}"[:64]

    chain_id: str | None = state.get("previous_response_id")
    instructions: str | None = system_prompt if chain_id is None else None
    current_input: str | list[dict[str, Any]] = prompt
    cache_key: str | None = state.get("prompt_cache_key")
    cache_read: int | None = None

    for _ in range(max_turns):
        create_kwargs: dict[str, Any] = {
            "model": model_id,
            "tools": tools,
            "input": current_input,
        }
        if instructions:
            create_kwargs["instructions"] = instructions
        if chain_id:
            create_kwargs["previous_response_id"] = chain_id
        if cache_key:
            create_kwargs["prompt_cache_key"] = cache_key
        response = await client.responses.create(**create_kwargs)
        chain_id = response.id
        ct = _responses_cached_tokens(response.usage)
        if ct is not None:
            cache_read = ct
        instructions = None

        calls = [
            o
            for o in (response.output or [])
            if getattr(o, "type", None) == "function_call"
        ]
        if not calls:
            state["previous_response_id"] = chain_id
            _save_responses_state(conversation_path, state)
            return SandboxedResult(
                result=_final_text_from_response(response),
                session_id=conversation_path,
                cache_read_input_tokens=cache_read,
            )

        outputs: list[dict[str, Any]] = []
        for call in calls:
            name = call.name or ""
            try:
                args = json.loads(call.arguments or "{}")
            except json.JSONDecodeError:
                args = {}
            if not isinstance(args, dict):
                args = {}
            result = execute_file_tool(
                real_root=real_root,
                tool_name=name,
                tool_input=args,
                allow_write=allow_write,
            )
            outputs.append(
                {
                    "type": "function_call_output",
                    "call_id": call.call_id,
                    "output": result,
                }
            )
        current_input = outputs

    raise RuntimeError(f"OpenAI Responses sandbox exceeded max_turns={max_turns}")


def _load_conversation(path: str | None) -> list[dict[str, Any]] | None:
    if not path:
        return None
    p = Path(path)
    if not p.is_file():
        return None
    data = json.loads(p.read_text(encoding="utf-8"))
    if isinstance(data, list):
        return data
    if isinstance(data, dict) and isinstance(data.get("messages"), list):
        return data["messages"]
    return None


def _save_conversation(path: str | None, messages: list[dict[str, Any]]) -> None:
    if not path:
        return
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(
        json.dumps({"messages": messages}, ensure_ascii=False, indent=0) + "\n",
        encoding="utf-8",
    )


def _cached_tokens(usage: Any) -> int | None:
    if usage is None:
        return None
    details = getattr(usage, "prompt_tokens_details", None)
    if details is not None:
        cached = getattr(details, "cached_tokens", None)
        if cached is not None:
            return int(cached)
    if isinstance(usage, dict):
        det = usage.get("prompt_tokens_details") or {}
        if isinstance(det, dict) and det.get("cached_tokens") is not None:
            return int(det["cached_tokens"])
    return None


async def run_openai(
    *,
    prompt: str,
    root: str,
    system_prompt: str,
    allow_write: bool = True,
    max_turns: int = 30,
    model: str | None = None,
    conversation_path: str | None = None,
    fresh_conversation: bool = False,
) -> SandboxedResult:
    validate_invocation(prompt=prompt, root=root, system_prompt=system_prompt)
    model_id = model or DEFAULT_OPENAI_MODEL
    if _use_responses_api(model_id):
        return await run_openai_responses(
            prompt=prompt,
            root=root,
            system_prompt=system_prompt,
            allow_write=allow_write,
            max_turns=max_turns,
            model=model_id,
            conversation_path=conversation_path,
            fresh_conversation=fresh_conversation,
        )

    real_root = str(__import__("os").path.realpath(root))
    client = AsyncOpenAI()
    tools = _tool_definitions(allow_write=allow_write)

    messages: list[dict[str, Any]] = []
    if not fresh_conversation:
        loaded = _load_conversation(conversation_path)
        if loaded:
            messages = loaded
    if not messages:
        if system_prompt.strip():
            messages.append({"role": "system", "content": system_prompt})
    messages.append({"role": "user", "content": prompt})

    cache_read: int | None = None
    for _ in range(max_turns):
        create_kwargs: dict[str, Any] = {
            "model": model_id,
            "messages": messages,
            "tools": tools,
            "tool_choice": "auto",
        }
        effort = _reasoning_effort_for_tools(model_id)
        if effort is not None:
            create_kwargs["reasoning_effort"] = effort
        response = await client.chat.completions.create(**create_kwargs)
        ct = _cached_tokens(response.usage)
        if ct is not None:
            cache_read = ct
        choice = response.choices[0]
        msg = choice.message
        assistant_payload: dict[str, Any] = {
            "role": "assistant",
            "content": msg.content or "",
        }
        if msg.tool_calls:
            assistant_payload["tool_calls"] = [
                {
                    "id": tc.id,
                    "type": "function",
                    "function": {
                        "name": tc.function.name,
                        "arguments": tc.function.arguments,
                    },
                }
                for tc in msg.tool_calls
            ]
        messages.append(assistant_payload)

        if not msg.tool_calls:
            _save_conversation(conversation_path, messages)
            text = (msg.content or "").strip()
            return SandboxedResult(
                result=text,
                session_id=conversation_path,
                cache_read_input_tokens=cache_read,
            )

        for tc in msg.tool_calls:
            name = tc.function.name or ""
            try:
                args = json.loads(tc.function.arguments or "{}")
            except json.JSONDecodeError:
                args = {}
            if not isinstance(args, dict):
                args = {}
            result = execute_file_tool(
                real_root=real_root,
                tool_name=name,
                tool_input=args,
                allow_write=allow_write,
            )
            messages.append(
                {
                    "role": "tool",
                    "tool_call_id": tc.id,
                    "content": result,
                }
            )

    raise RuntimeError(f"OpenAI sandbox exceeded max_turns={max_turns}")