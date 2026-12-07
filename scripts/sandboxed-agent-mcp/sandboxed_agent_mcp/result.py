"""Structured result from a sandboxed sub-agent run."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class SandboxedResult:
    result: str
    session_id: str | None = None
    cache_read_input_tokens: int | None = None
    cache_creation_input_tokens: int | None = None
    provider: str | None = None