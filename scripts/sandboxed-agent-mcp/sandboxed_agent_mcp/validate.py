"""Invocation validation shared across engines."""

from __future__ import annotations

from pathlib import Path

from .constants import MAX_PROMPT_CHARS, MAX_SYSTEM_PROMPT_CHARS


def validate_invocation(
    *,
    prompt: str,
    root: str,
    system_prompt: str,
) -> None:
    if not prompt.strip():
        raise ValueError("prompt must be non-empty")
    if len(prompt) > MAX_PROMPT_CHARS:
        raise ValueError(f"prompt exceeds {MAX_PROMPT_CHARS} characters")
    if len(system_prompt) > MAX_SYSTEM_PROMPT_CHARS:
        raise ValueError(
            f"system_prompt exceeds {MAX_SYSTEM_PROMPT_CHARS} characters"
        )
    if not root:
        raise ValueError("root must be a non-empty absolute path")
    root_path = Path(root)
    if not root_path.is_absolute():
        raise ValueError(f"root must be absolute: {root}")
    if not root_path.is_dir():
        raise ValueError(f"root must be an existing directory: {root}")