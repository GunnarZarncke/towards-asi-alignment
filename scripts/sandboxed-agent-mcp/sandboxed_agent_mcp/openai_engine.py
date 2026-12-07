"""OpenAI Chat Completions tool loop with the same file-tool surface and path jail."""

from __future__ import annotations

import json
from typing import Any

from openai import AsyncOpenAI

from .constants import READ_TOOLS, WRITE_TOOLS
from .file_tools import execute_file_tool
from .validate import validate_invocation

DEFAULT_OPENAI_MODEL = "gpt-4o"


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


async def run_openai(
    *,
    prompt: str,
    root: str,
    system_prompt: str,
    allow_write: bool = True,
    max_turns: int = 30,
    model: str | None = None,
) -> str:
    validate_invocation(prompt=prompt, root=root, system_prompt=system_prompt)
    real_root = str(__import__("os").path.realpath(root))
    client = AsyncOpenAI()
    model_id = model or DEFAULT_OPENAI_MODEL
    tools = _tool_definitions(allow_write=allow_write)

    messages: list[dict[str, Any]] = []
    if system_prompt.strip():
        messages.append({"role": "system", "content": system_prompt})
    messages.append({"role": "user", "content": prompt})

    for _ in range(max_turns):
        response = await client.chat.completions.create(
            model=model_id,
            messages=messages,
            tools=tools,
            tool_choice="auto",
        )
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
            return (msg.content or "").strip()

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