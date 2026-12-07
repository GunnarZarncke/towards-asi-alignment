"""In-process file tools for the OpenAI engine (pathguard parity with Agent SDK)."""

from __future__ import annotations

import fnmatch
import os
import re
from pathlib import Path

from .constants import MAX_READ_FILE_BYTES
from .pathguard import path_field_allowed

WRITE_TOOL_NAMES = frozenset({"Write", "Edit", "MultiEdit"})


def _resolve_path(real_root: str, file_path: str) -> Path:
    p = Path(file_path)
    if not p.is_absolute():
        p = Path(real_root) / p
    return p.resolve()


def _deny_or_run(
    real_root: str,
    tool_name: str,
    tool_input: dict,
    *,
    allow_write: bool,
) -> str | None:
    if tool_name in WRITE_TOOL_NAMES and not allow_write:
        return "Error: write tools disabled (allow_write=false)"
    ok, msg = path_field_allowed(real_root, tool_name, tool_input)
    if not ok:
        return f"Error: {msg or 'Path outside sandbox'}"
    return None


def execute_file_tool(
    *,
    real_root: str,
    tool_name: str,
    tool_input: dict,
    allow_write: bool,
) -> str:
    err = _deny_or_run(real_root, tool_name, tool_input, allow_write=allow_write)
    if err:
        return err

    if tool_name == "Read":
        fp = tool_input.get("file_path")
        if not isinstance(fp, str):
            return "Error: file_path must be a string"
        path = _resolve_path(real_root, fp)
        if not path.is_file():
            return f"Error: not a file: {fp}"
        size = path.stat().st_size
        if size > MAX_READ_FILE_BYTES:
            return f"Error: file too large ({size} bytes)"
        try:
            return path.read_text(encoding="utf-8", errors="replace")
        except OSError as exc:
            return f"Error: read failed: {exc}"

    if tool_name == "Write":
        fp = tool_input.get("file_path")
        content = tool_input.get("content")
        if not isinstance(fp, str) or not isinstance(content, str):
            return "Error: file_path and content must be strings"
        path = _resolve_path(real_root, fp)
        path.parent.mkdir(parents=True, exist_ok=True)
        try:
            path.write_text(content, encoding="utf-8")
            return "Wrote file."
        except OSError as exc:
            return f"Error: write failed: {exc}"

    if tool_name == "Edit":
        fp = tool_input.get("file_path")
        old = tool_input.get("old_string")
        new = tool_input.get("new_string")
        if not isinstance(fp, str) or not isinstance(old, str) or not isinstance(new, str):
            return "Error: file_path, old_string, new_string must be strings"
        path = _resolve_path(real_root, fp)
        if not path.is_file():
            return f"Error: not a file: {fp}"
        try:
            text = path.read_text(encoding="utf-8")
        except OSError as exc:
            return f"Error: read failed: {exc}"
        if old not in text:
            return "Error: old_string not found in file"
        path.write_text(text.replace(old, new, 1), encoding="utf-8")
        return "Edited file."

    if tool_name == "MultiEdit":
        fp = tool_input.get("file_path")
        edits = tool_input.get("edits")
        if not isinstance(fp, str) or not isinstance(edits, list):
            return "Error: file_path and edits required"
        path = _resolve_path(real_root, fp)
        if not path.is_file():
            return f"Error: not a file: {fp}"
        try:
            text = path.read_text(encoding="utf-8")
        except OSError as exc:
            return f"Error: read failed: {exc}"
        for edit in edits:
            if not isinstance(edit, dict):
                return "Error: each edit must be an object"
            old = edit.get("old_string")
            new = edit.get("new_string")
            if not isinstance(old, str) or not isinstance(new, str):
                return "Error: edit old_string and new_string must be strings"
            if old not in text:
                return "Error: old_string not found in file"
            text = text.replace(old, new, 1)
        path.write_text(text, encoding="utf-8")
        return "Applied edits."

    if tool_name == "Glob":
        pattern = tool_input.get("pattern", "**/*")
        base = tool_input.get("path", ".")
        if not isinstance(pattern, str) or not isinstance(base, str):
            return "Error: pattern and path must be strings"
        base_path = _resolve_path(real_root, base)
        if not base_path.is_dir():
            return f"Error: not a directory: {base}"
        matches: list[str] = []
        for root_dir, _dirs, files in os.walk(base_path):
            rel_root = Path(root_dir).relative_to(Path(real_root))
            for name in files:
                rel = (rel_root / name).as_posix() if str(rel_root) != "." else name
                if fnmatch.fnmatch(name, pattern) or fnmatch.fnmatch(rel, pattern):
                    matches.append(rel)
        return "\n".join(sorted(matches)[:500]) or "(no matches)"

    if tool_name == "Grep":
        pattern = tool_input.get("pattern")
        if not isinstance(pattern, str):
            return "Error: pattern must be a string"
        search_path = tool_input.get("path", ".")
        if not isinstance(search_path, str):
            return "Error: path must be a string"
        base_path = _resolve_path(real_root, search_path)
        try:
            rx = re.compile(pattern)
        except re.error as exc:
            return f"Error: invalid regex: {exc}"
        lines_out: list[str] = []
        if base_path.is_file():
            files = [base_path]
        elif base_path.is_dir():
            files = [p for p in base_path.rglob("*") if p.is_file()]
        else:
            return f"Error: path not found: {search_path}"
        for fp in sorted(files):
            try:
                for i, line in enumerate(
                    fp.read_text(encoding="utf-8", errors="replace").splitlines(), 1
                ):
                    if rx.search(line):
                        try:
                            rel = fp.relative_to(Path(real_root)).as_posix()
                        except ValueError:
                            continue
                        lines_out.append(f"{rel}:{i}:{line}")
                        if len(lines_out) >= 200:
                            return "\n".join(lines_out)
            except OSError:
                continue
        return "\n".join(lines_out) or "(no matches)"

    return f"Error: unknown tool {tool_name}"