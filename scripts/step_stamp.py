#!/usr/bin/env python3
"""Skip a build step when its inputs are unchanged and its outputs already exist.

Fingerprint is a content hash of the input files (path + bytes), not mtimes, so
rewriting an input with the same bytes does not rerun the step. Missing outputs
always rerun. Stamps are gitignored under ``.cache/step-stamps/``.

  scripts/step_stamp.py run NAME --input PATH --output PATH -- CMD...
  scripts/step_stamp.py check NAME --input PATH --output PATH
  scripts/step_stamp.py self-test

``STEP_STAMP_FORCE=1`` runs the command even when the stamp matches.
On a developer machine, a missing stamp still skips when every output is
already newer than every input (so the first ``./serve-site.sh`` after this
landed can skip work that is already built). That bootstrap is off when
``GITHUB_ACTIONS`` is set, and when ``STEP_STAMP_BOOTSTRAP=0``.
"""

from __future__ import annotations

import hashlib
import os
import subprocess
import sys
import tempfile
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STAMP_DIR = ROOT / ".cache" / "step-stamps"

SKIP_DIRS = {
    ".git",
    "node_modules",
    ".venv",
    ".venv-test",
    "__pycache__",
    ".lake",
    ".astro",
    ".cache",
    ".worktrees",
    "telemetry",
}


@dataclass
class Fingerprint:
    digest: str
    max_input_mtime: float | None
    missing_input: bool


@dataclass
class Spec:
    name: str
    inputs: list[str] = field(default_factory=list)
    outputs: list[str] = field(default_factory=list)
    output_dirs: list[str] = field(default_factory=list)
    git_head: bool = False
    cwd: Path = field(default_factory=lambda: ROOT)
    note: str = ""


def _rel_posix(root: Path, path: Path) -> str:
    return path.resolve().relative_to(root.resolve()).as_posix()


def _under(rel: str, dirs: list[str]) -> bool:
    for directory in dirs:
        if rel == directory or rel.startswith(directory.rstrip("/") + "/"):
            return True
    return False


def _hash_file(path: Path) -> str:
    hasher = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            hasher.update(chunk)
    return hasher.hexdigest()


def _walk_files(root: Path, spec: str, exclude_dirs: list[str]) -> list[tuple[str, Path | None]]:
    if ".." in Path(spec).parts:
        raise SystemExit(f"step stamp input must stay inside the repo: {spec}")
    if any(ch in spec for ch in "*?["):
        matches = [path for path in root.glob(spec) if path.is_file()]
        found = []
        for path in matches:
            rel = _rel_posix(root, path)
            if _under(rel, exclude_dirs):
                continue
            found.append((rel, path))
        if not found:
            return [(f"glob:{spec}", None)]
        return found

    path = root / spec
    if not path.exists():
        return [(spec, None)]
    if path.is_file():
        rel = _rel_posix(root, path)
        if _under(rel, exclude_dirs):
            return []
        return [(rel, path)]

    found = []
    for dirpath, dirnames, filenames in os.walk(path, followlinks=False):
        dirnames[:] = sorted(name for name in dirnames if name not in SKIP_DIRS)
        for name in sorted(filenames):
            if name == ".DS_Store":
                continue
            full = Path(dirpath) / name
            if not full.is_file():
                continue
            rel = _rel_posix(root, full)
            if _under(rel, exclude_dirs):
                continue
            found.append((rel, full))
    return found


def fingerprint(spec: Spec, root: Path = ROOT) -> Fingerprint:
    """Content hash of spec.inputs. Output paths are not hashed unless they are explicit file inputs."""
    files: dict[str, Path | None] = {}
    for item in spec.inputs:
        for rel, path in _walk_files(root, item, spec.output_dirs):
            # Explicit file inputs stay in the hash even when also listed as outputs.
            if path is not None and item == rel and rel in spec.outputs:
                files[rel] = path
                continue
            if rel in spec.outputs and path is not None and item != rel:
                continue
            files[rel] = path

    hasher = hashlib.sha256()
    if spec.note:
        hasher.update(b"note\0")
        hasher.update(spec.note.encode())
        hasher.update(b"\n")
    max_mtime: float | None = None
    missing = False
    for rel in sorted(files):
        path = files[rel]
        hasher.update(rel.encode())
        hasher.update(b"\0")
        if path is None:
            missing = True
            hasher.update(b"MISSING\n")
            continue
        stat = path.stat()
        if max_mtime is None or stat.st_mtime > max_mtime:
            max_mtime = stat.st_mtime
        hasher.update(_hash_file(path).encode())
        hasher.update(b"\n")
    if spec.git_head:
        try:
            head = subprocess.check_output(
                ["git", "rev-parse", "HEAD"], cwd=root, text=True, stderr=subprocess.DEVNULL
            ).strip()
        except (subprocess.CalledProcessError, FileNotFoundError):
            head = "nogit"
        hasher.update(b"git-head\0")
        hasher.update(head.encode())
        hasher.update(b"\n")
    return Fingerprint(hasher.hexdigest(), max_mtime, missing)


def _output_paths(spec: Spec, root: Path = ROOT) -> list[Path]:
    paths = [root / rel for rel in spec.outputs]
    for rel in spec.output_dirs:
        directory = root / rel
        if not directory.is_dir():
            paths.append(directory)
            continue
        files: list[Path] = []
        for dirpath, dirnames, filenames in os.walk(directory, followlinks=False):
            dirnames[:] = [name for name in dirnames if name not in SKIP_DIRS]
            for name in filenames:
                if name == ".DS_Store":
                    continue
                full = Path(dirpath) / name
                if full.is_file():
                    files.append(full)
        if not files:
            paths.append(directory / ".missing")
        else:
            paths.extend(files)
    return paths


def outputs_ready(spec: Spec, root: Path = ROOT) -> tuple[bool, float | None]:
    """Explicit outputs must exist and be non-empty. A directory must contain one such file.

    Extra zero-byte files inside an output directory do not force a rebuild.
    """
    if not spec.outputs and not spec.output_dirs:
        return False, None
    min_mtime: float | None = None

    def note(path: Path) -> None:
        nonlocal min_mtime
        mtime = path.stat().st_mtime
        if min_mtime is None or mtime < min_mtime:
            min_mtime = mtime

    for rel in spec.outputs:
        path = root / rel
        if not path.is_file() or path.stat().st_size <= 0:
            return False, None
        note(path)
    for rel in spec.output_dirs:
        directory = root / rel
        if not directory.is_dir():
            return False, None
        found = False
        for path in _output_paths(Spec(name=spec.name, output_dirs=[rel]), root):
            if not path.is_file() or path.stat().st_size <= 0:
                continue
            found = True
            note(path)
        if not found:
            return False, None
    return True, min_mtime


def stamp_path(name: str) -> Path:
    if not name or any(ch in name for ch in "/\\") or name in {".", ".."}:
        raise SystemExit(f"invalid step name: {name}")
    return STAMP_DIR / f"{name}.stamp"


def read_stamp(name: str) -> str | None:
    path = stamp_path(name)
    if not path.is_file():
        return None
    return path.read_text(encoding="utf-8").strip() or None


def write_stamp(name: str, digest: str) -> None:
    path = stamp_path(name)
    path.parent.mkdir(parents=True, exist_ok=True)
    handle = tempfile.NamedTemporaryFile("w", encoding="utf-8", dir=path.parent, delete=False)
    try:
        handle.write(digest + "\n")
        handle.close()
        os.replace(handle.name, path)
    except Exception:
        handle.close()
        Path(handle.name).unlink(missing_ok=True)
        raise


def bootstrap_allowed() -> bool:
    if os.environ.get("STEP_STAMP_BOOTSTRAP") == "0":
        return False
    if os.environ.get("GITHUB_ACTIONS"):
        return False
    return True


def decide(spec: Spec, root: Path = ROOT) -> tuple[str, str, str]:
    """Return (skip|run, digest, reason)."""
    finger = fingerprint(spec, root)
    ready, min_out = outputs_ready(spec, root)
    if os.environ.get("STEP_STAMP_FORCE") == "1":
        return "run", finger.digest, "forced"
    if not ready:
        return "run", finger.digest, "outputs missing"
    current = read_stamp(spec.name)
    if current == finger.digest:
        return "skip", finger.digest, "inputs unchanged"
    if (
        current is None
        and bootstrap_allowed()
        and not finger.missing_input
        and finger.max_input_mtime is not None
        and min_out is not None
        and min_out >= finger.max_input_mtime
    ):
        return "skip", finger.digest, "outputs newer than inputs"
    return "run", finger.digest, "inputs changed" if current else "no stamp"


def parse_spec(argv: list[str]) -> tuple[Spec, list[str]]:
    if not argv:
        raise SystemExit("usage: step_stamp.py run|check NAME [--input PATH ...] [--output PATH ...] [--] CMD")
    spec = Spec(name=argv[0])
    command: list[str] = []
    i = 1
    while i < len(argv):
        arg = argv[i]
        if arg == "--":
            command = argv[i + 1 :]
            break
        if arg in {"--input", "--output", "--output-dir", "--cwd", "--note"}:
            if i + 1 >= len(argv):
                raise SystemExit(f"missing value for {arg}")
            value = argv[i + 1]
            i += 2
            if arg == "--input":
                spec.inputs.append(value)
            elif arg == "--output":
                spec.outputs.append(value)
            elif arg == "--output-dir":
                spec.output_dirs.append(value)
            elif arg == "--cwd":
                spec.cwd = Path(value)
            else:
                spec.note = value
            continue
        if arg == "--git-head":
            spec.git_head = True
            i += 1
            continue
        raise SystemExit(f"unknown argument: {arg}")
    if not spec.inputs:
        raise SystemExit(f"{spec.name}: at least one --input is required")
    return spec, command


def main(argv: list[str]) -> int:
    if len(argv) >= 1 and argv[0] == "self-test":
        return self_test()
    if len(argv) < 2 or argv[0] not in {"run", "check"}:
        raise SystemExit("usage: step_stamp.py run|check NAME --input PATH --output PATH [--] CMD")
    mode = argv[0]
    spec, command = parse_spec(argv[1:])
    action, digest, reason = decide(spec)
    if mode == "check":
        print(f"{action} {spec.name} ({reason})")
        return 0 if action == "skip" else 1
    if action == "skip":
        print(f"[stamp] skip {spec.name} ({reason})", file=sys.stderr)
        if reason == "outputs newer than inputs":
            write_stamp(spec.name, digest)
        return 0
    if not command:
        raise SystemExit(f"{spec.name}: missing command after --")
    print(f"[stamp] run {spec.name}", file=sys.stderr)
    completed = subprocess.run(command, cwd=spec.cwd)
    if completed.returncode == 0:
        write_stamp(spec.name, digest)
    return completed.returncode


def self_test() -> int:
    import shutil

    os.environ.pop("STEP_STAMP_FORCE", None)
    os.environ.pop("GITHUB_ACTIONS", None)
    os.environ.pop("STEP_STAMP_BOOTSTRAP", None)
    tmp = Path(tempfile.mkdtemp(prefix="step-stamp-"))
    global STAMP_DIR
    saved = STAMP_DIR
    STAMP_DIR = tmp / "stamps"
    try:
        src = tmp / "src.txt"
        out = tmp / "out.txt"
        src.write_text("a\n", encoding="utf-8")
        spec = Spec(name="demo", inputs=["src.txt"], outputs=["out.txt"])

        action, _, reason = decide(spec, tmp)
        assert action == "run" and reason == "outputs missing", (action, reason)

        out.write_text("built\n", encoding="utf-8")
        os.utime(out, (src.stat().st_atime, src.stat().st_mtime + 10))
        action, digest, reason = decide(spec, tmp)
        assert action == "skip" and reason == "outputs newer than inputs", (action, reason)
        write_stamp("demo", digest)

        src.write_text("a\n", encoding="utf-8")
        action, _, reason = decide(spec, tmp)
        assert action == "skip" and reason == "inputs unchanged", (action, reason)

        src.write_text("b\n", encoding="utf-8")
        action, _, reason = decide(spec, tmp)
        assert action == "run" and reason == "inputs changed", (action, reason)

        os.environ["STEP_STAMP_FORCE"] = "1"
        src.write_text("a\n", encoding="utf-8")
        write_stamp("demo", fingerprint(spec, tmp).digest)
        action, _, reason = decide(spec, tmp)
        assert action == "run" and reason == "forced", (action, reason)
        os.environ.pop("STEP_STAMP_FORCE")

        os.environ["GITHUB_ACTIONS"] = "true"
        STAMP_DIR.joinpath("demo.stamp").unlink()
        src.write_text("a\n", encoding="utf-8")
        os.utime(out, (src.stat().st_atime, src.stat().st_mtime + 10))
        action, _, reason = decide(spec, tmp)
        assert action == "run" and reason == "no stamp", (action, reason)
        os.environ.pop("GITHUB_ACTIONS")

        nested = tmp / "in"
        nested.mkdir()
        (nested / "keep.txt").write_text("k\n", encoding="utf-8")
        (nested / "gen.txt").write_text("g\n", encoding="utf-8")
        gen_out = tmp / "marker.txt"
        gen_out.write_text("m\n", encoding="utf-8")
        os.utime(gen_out, None)
        spec2 = Spec(
            name="dir",
            inputs=["in"],
            outputs=["in/gen.txt", "marker.txt"],
            output_dirs=[],
        )
        # gen.txt is an explicit output inside the walked input dir, so its bytes
        # must not keep the step dirty after a same-content rewrite.
        digest2 = fingerprint(spec2, tmp).digest
        write_stamp("dir", digest2)
        (nested / "gen.txt").write_text("g\n", encoding="utf-8")
        action, _, reason = decide(spec2, tmp)
        assert action == "skip", (action, reason)
        (nested / "keep.txt").write_text("changed\n", encoding="utf-8")
        action, _, reason = decide(spec2, tmp)
        assert action == "run", (action, reason)

        print("step_stamp self-test ok")
        return 0
    finally:
        STAMP_DIR = saved
        shutil.rmtree(tmp)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
