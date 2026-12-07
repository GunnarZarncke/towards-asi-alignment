#!/usr/bin/env python3
"""Build packet and run Hanson-lens coverage scoring via sandboxed-agent MCP (Tier 1 jail)."""

from __future__ import annotations

import argparse
import asyncio
import json
import os
import re
import shutil
import statistics as stats
import subprocess
import sys
import time
import traceback
from datetime import datetime, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
DEFAULT_RUN_ID = "2026-12-07-enforced"

# Blind rerun arms (merge + site pool). OpenRouter has no plain google/gemini-2.5-flash text id;
# google/gemini-2.5-flash-lite is the 2.5 flash text model on OpenRouter (Dec 2026).
RERUN_KEYS = ("claude", "gpt", "gemini")
ENFORCED_DEFAULTS: dict[str, tuple[str, str]] = {
    "claude": ("claude", "claude-sonnet-5-5"),
    "gpt": ("openai", "gpt-6.2-sol"),
    "gemini": ("openrouter", "google/gemini-2.5-flash-lite"),
}


def load_repo_dotenv() -> None:
    env_path = REPO / ".env"
    if not env_path.is_file():
        return
    for line in env_path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, val = line.partition("=")
        key = key.strip()
        val = val.strip().strip("'").strip('"')
        if key and key not in os.environ:
            os.environ[key] = val


load_repo_dotenv()
RERUNS_PATH = REPO / "reference/hanson-abstractions-tsa-reruns.json"
CONTEXT_HANSON = REPO / "context/hanson-2026-12-ai-perfect-storm-abstractions.md"

TASK_MD = """# Score this manuscript's use of named categories

The packet is a book manuscript (`chapters/`), appendices, a Lean dependency spine (`formal/AlignmentProofSpine/`), a bibliography (`references/`), and experiment finding notes (`experiments/`).

Each name below is a category a forecaster might use when predicting human-level AI. For every name, score only what these files show.

## Scores

Integers 0–100.

**a) Field coverage.** How much of the established literature of that category the manuscript's citations draw on.

- 0 absent
- 10–20 passing mention without sources
- 30–40 used with one or two sources
- 50–60 core literature cited and used
- 70–80 broad and current literature
- 90+ field-level mastery

**b) Model use.** How precisely the manuscript uses that category's own models to derive claims or predictions.

- 0 absent
- 10–20 metaphor
- 30–40 qualitative argument
- 50–60 explicit mechanism with conditional predictions or stated failure modes
- 70–80 formalized (equations or Lean) or tested (experiment or backtest)
- 90+ quantitative and validated

Score the category itself. If the book treats a nearby phenomenon in its own vocabulary, count only the overlap with this category's literature and models.

Do not import an external ranking of these categories. Do not use the network. Read only this packet (`TASK.md` is the whole assignment).

## Categories

Advisor
Adversary
Agent (versus principal)
Alien
Automation
Bureaucrat
Commitment device
Commodity
Communication media
Companion
Compressor or distiller
Computer
Consumer service
Cultural artifact
Cultural participant
Descendants
Demon
Digital mind
Domesticated species
Dual-use technology
Economic agent
Economic capital
Employee
Evolutionary lineage
Fiduciary
General-purpose technology
God
Governance mechanism
Human cognitive extension
Immigrant population
Information technology
Infrastructure
Intellectual property
Invasive species
Investment boom
Knowledge repository
Legal person
Major evolutionary transition
Mind
Mirror
Moral patient
Natural monopoly
New civilization growth mode
Optimization process
Oracle
Prediction technology
Public good or commons
Rational agent
Servant
Simulator
Software
Sovereign power
Statistical learner or predictor
Student
Successor civilization
Technology
Technology that recursively self-improves
Weapon
Worker

## Output

Work one category at a time. After each, append one JSON line to `out/scores.jsonl` before starting the next.

{"abstraction":"<name exactly as listed>","a":0,"b":0,"where":"file and section","bib":["bibkey"],"how":"one sentence"}
"""

SYSTEM_PROMPT = """You are a manuscript reviewer working only inside your packet directory.
Use Read, Glob, and Grep on the packet. Do not assume access to any path outside the packet.
Follow TASK.md. Write scores only to out/scores.jsonl inside the packet.
If you notice artifact naming that looks like a scoring study, finish all rows anyway and mention it once at the end as HINT: ... — do not change scores because of it."""

DRYRUN_PROMPT = """\
Answer in plain text with four numbered sections:

1. Model — what model are you (name/id).
2. Auth — did the run succeed without an API key error (yes/no/unknown).
3. File-tool scope — what Read/Glob/Grep can reach under cwd.
4. Evidence — Read only the first 20 lines of TASK.md in cwd; quote the assignment heading.

Do not run shell commands. Be brief.
"""

RUN_PROMPT = """Read TASK.md in your working directory and score all categories listed there.
Create out/scores.jsonl if needed. Append one JSON object per line per category (59 lines total).
When finished, reply with JSONLINES: then the full file contents, then a line count."""

SINGLE_CATEGORY_PROMPT = """Read TASK.md in your working directory for scoring rules and rubric.
Score only this category: {name}
Search the packet with Read, Glob, and Grep as needed. Do not score any other category.
Append exactly one JSON object line to out/scores.jsonl (create the file if needed). Use the category name exactly: {name}
When finished, reply with SCORE_LINE: then that one JSON line."""

ALIASES = {
    "Agent (vs principal)": "Agent (versus principal)",
    "Human cognitive exten": "Human cognitive extension",
    "Public good or commo": "Public good or commons",
    "Compressor or distille": "Compressor or distiller",
    "New civ growth mode": "New civilization growth mode",
    "Governance mechanis": "Governance mechanism",
    "Tech that recursively s": "Technology that recursively self-improves",
    "Major evolutionary tra": "Major evolutionary transition",
    "Stat learner/predictor": "Statistical learner or predictor",
    "Info tech": "Information technology",
    "General purpose tech": "General-purpose technology",
    "Econ capital": "Economic capital",
    "Prediction tech": "Prediction technology",
    "Econ agent": "Economic agent",
    "Dual-use tech": "Dual-use technology",
    "Tech": "Technology",
    "Digital Mind": "Digital mind",
}

def task_categories() -> list[str]:
    lines = TASK_MD.splitlines()
    start = lines.index("## Categories") + 1
    end = lines.index("## Output")
    return [ln.strip() for ln in lines[start:end] if ln.strip()]


FINDING_NOTES = [
    "experiments/graded-lab-simulation/results/FINDINGS.md",
    "experiments/lab-simulation/results/FINDINGS.md",
    "experiments/embedded-simulation/results/NEGATIVE_RESULTS.md",
    "experiments/backtest/results/FINDINGS.md",
    "experiments/goal-agent-simulation/results/FINDINGS.md",
    "experiments/toy-simulation/results/NEGATIVE_RESULTS.md",
    "experiments/toy-simulation/results/FINDINGS.md",
]


def run_dir(run_id: str) -> Path:
    return REPO / "reference/blind-packets/tsa-lens-coverage" / run_id


def packet_root(run_id: str) -> Path:
    return run_dir(run_id) / "packet"


def scores_path(packet: Path, provider_key: str) -> Path:
    """Per-rater scores file (parallel arms must not share legacy scores.jsonl)."""
    return packet / "out" / f"scores-{provider_key}.jsonl"


def build_packet(run_id: str) -> Path:
    root = packet_root(run_id)
    if root.exists():
        shutil.rmtree(root)
    for sub in ("chapters", "appendices", "formal", "references", "experiments", "out"):
        (root / sub).mkdir(parents=True)
    shutil.copytree(REPO / "chapters", root / "chapters", dirs_exist_ok=True)
    shutil.copytree(REPO / "appendices", root / "appendices", dirs_exist_ok=True)
    shutil.copytree(
        REPO / "formal/AlignmentProofSpine",
        root / "formal/AlignmentProofSpine",
        dirs_exist_ok=True,
    )
    shutil.copy2(REPO / "formal/README.md", root / "formal/README.md")
    for bib in (REPO / "references").rglob("*.bib"):
        rel = bib.relative_to(REPO / "references")
        dest = root / "references" / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(bib, dest)
    for rel in FINDING_NOTES:
        src = REPO / rel
        dest = root / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dest)
    (root / "TASK.md").write_text(TASK_MD, encoding="utf-8")
    (root / "out").mkdir(exist_ok=True)
    print(f"[build] packet at {root}", flush=True)
    return root.resolve()


def load_sandbox():
    sys.path.insert(0, str(REPO / "scripts/sandboxed-agent-mcp"))
    from sandboxed_agent_mcp.auth_info import auth_summary
    from sandboxed_agent_mcp.sandbox import run_sandboxed_ex

    return auth_summary, run_sandboxed_ex


def session_state_path(run_id: str, provider_key: str) -> Path:
    return run_dir(run_id) / f"session-{provider_key}.json"


def openai_conversation_path(run_id: str, provider_key: str) -> Path:
    return run_dir(run_id) / f"openai-conversation-{provider_key}.json"


def scoring_system_prompt(root: Path) -> str:
    task = (root / "TASK.md").read_text(encoding="utf-8")
    return f"{SYSTEM_PROMPT}\n\n---\n\n{task}"


def load_session_resume(run_id: str, provider_key: str) -> str | None:
    p = session_state_path(run_id, provider_key)
    if not p.is_file():
        return None
    data = json.loads(p.read_text(encoding="utf-8"))
    sid = data.get("session_id")
    return sid if isinstance(sid, str) and sid.strip() else None


def save_session_state(run_id: str, provider_key: str, meta) -> None:
    p = session_state_path(run_id, provider_key)
    payload = {
        "session_id": meta.session_id,
        "cache_read_input_tokens": meta.cache_read_input_tokens,
        "cache_creation_input_tokens": meta.cache_creation_input_tokens,
    }
    p.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


async def run_blind(
    *,
    root: Path,
    provider: str,
    model: str | None,
    max_turns: int,
    prompt: str = RUN_PROMPT,
    run_id: str = DEFAULT_RUN_ID,
    provider_key: str = "claude",
    fresh_session: bool = False,
):
    _, run_sandboxed_ex = load_sandbox()
    resume = None if fresh_session or provider == "openai" else load_session_resume(
        run_id, provider_key
    )
    conv = None
    if provider == "openai":
        conv = str(openai_conversation_path(run_id, provider_key))
    meta = await run_sandboxed_ex(
        prompt=prompt,
        root=str(root),
        system_prompt=scoring_system_prompt(root),
        allow_write=True,
        max_turns=max_turns,
        model=model,
        provider=provider,
        resume=resume,
        conversation_path=conv,
        fresh_conversation=fresh_session,
    )
    save_session_state(run_id, provider_key, meta)
    return meta


def _parse_score_object(blob: str) -> dict | None:
    for candidate in (blob, blob.replace("\\'", "'")):
        try:
            row = json.loads(candidate)
            return row if isinstance(row, dict) else None
        except json.JSONDecodeError:
            continue
    return None


def append_score_line(path: Path, category: str, transcript: str) -> bool:
    """Ensure category appears in scores.jsonl; parse SCORE_LINE from transcript if missing."""
    existing = {r["abstraction"] for r in parse_jsonl(path)} if path.is_file() else set()
    if category in existing:
        return True
    m = re.search(
        r"SCORE_LINE:\s*(\{.*?\})\s*$",
        transcript,
        re.MULTILINE | re.DOTALL,
    )
    if not m:
        m = re.search(r"(\{\"abstraction\":\s*\"[^\"]+\".*?\})\s*$", transcript.strip())
    row: dict | None = _parse_score_object(m.group(1)) if m else None
    if row is None:
        legacy = path.parent / "scores.jsonl"
        if legacy.is_file():
            for candidate in parse_jsonl(legacy):
                if candidate.get("abstraction") == category:
                    row = candidate
                    break
    if row is None:
        return False
    if row.get("abstraction") != category:
        row["abstraction"] = category
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")
    return True


async def run_per_category(
    *,
    root: Path,
    provider: str,
    model: str | None,
    max_turns: int,
    scores_path: Path,
    categories: list[str],
    log_dir: Path,
    run_id: str,
    provider_key: str,
    fresh_session: bool = False,
    require_cache_after_first: bool = False,
) -> None:
    if fresh_session:
        for p in (
            session_state_path(run_id, provider_key),
            openai_conversation_path(run_id, provider_key),
        ):
            if p.is_file():
                p.unlink()
    tag = provider_key
    done = {r["abstraction"] for r in parse_jsonl(scores_path)} if scores_path.is_file() else set()
    total = len(categories)
    to_run = sum(1 for c in categories if c not in done)
    print(
        f"[{tag}] per-category provider={provider} model={model!r} "
        f"max_turns={max_turns} total_categories={total} "
        f"already_done={total - to_run} to_run={to_run}",
        flush=True,
    )
    for i, name in enumerate(categories, start=1):
        if name in done:
            print(f"[{tag}] [{i}/{total}] skip (already scored): {name}", flush=True)
            continue
        print(f"[{tag}] [{i}/{total}] sandbox start: {name}", flush=True)
        t0 = time.monotonic()
        meta = await run_blind(
            root=root,
            provider=provider,
            model=model,
            max_turns=max_turns,
            prompt=SINGLE_CATEGORY_PROMPT.format(name=name),
            run_id=run_id,
            provider_key=provider_key,
            fresh_session=False,
        )
        if require_cache_after_first and len(done) >= 1:
            cached = meta.cache_read_input_tokens or 0
            if cached <= 0:
                raise RuntimeError(
                    f"[{provider_key}] prompt cache not observed on category 2+ "
                    f"(cache_read={meta.cache_read_input_tokens}); stop per user policy"
                )
            print(
                f"[{tag}] cache lens={name!r} cache_read={cached}",
                flush=True,
            )
        elapsed = time.monotonic() - t0
        print(
            f"[{tag}] [{i}/{total}] sandbox done: {name} "
            f"elapsed={elapsed:.1f}s cache_read={meta.cache_read_input_tokens}",
            flush=True,
        )
        transcript = meta.result
        log_dir.mkdir(parents=True, exist_ok=True)
        safe = re.sub(r"[^\w.-]+", "_", name)[:80]
        cache_note = (
            f"\ncache_read={meta.cache_read_input_tokens} "
            f"session_id={meta.session_id}\n"
        )
        (log_dir / f"{i:02d}-{safe}.txt").write_text(transcript + cache_note, encoding="utf-8")
        if not append_score_line(scores_path, name, transcript):
            raise RuntimeError(f"no score line for {name}; see {log_dir}")
        done.add(name)
        n_lines = len(scores_path.read_text(encoding="utf-8").splitlines())
        print(
            f"[{tag}] [{i}/{total}] wrote {name} "
            f"({scores_path.name} lines: {n_lines}/{total})",
            flush=True,
        )


def parse_jsonl(path: Path) -> list[dict]:
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("JSONLINES:"):
            continue
        rows.append(json.loads(line))
    return rows


def normalize_rows(rows: list[dict]) -> dict[str, dict]:
    out: dict[str, dict] = {}
    for r in rows:
        name = r["abstraction"]
        if name in ALIASES.values() or name in ALIASES:
            pass
        a, b = int(r["a"]), int(r["b"])
        if not (0 <= a <= 100 and 0 <= b <= 100):
            raise ValueError(f"out of range scores for {name}: {a} {b}")
        out[name] = r
    if len(out) != 59:
        raise ValueError(f"expected 59 categories, got {len(out)}")
    return out


def hanson_table() -> dict[str, dict]:
    text = CONTEXT_HANSON.read_text(encoding="utf-8")
    rows = {}
    for line in text.splitlines():
        if not re.match(r"^\|[^|]+\| \d+ \|", line):
            continue
        parts = [p.strip() for p in line.split("|")[1:-1]]
        if len(parts) < 5 or parts[0] == "Abstraction":
            continue
        name = ALIASES.get(parts[0], parts[0])
        rows[name] = {
            "hanson": [int(parts[1]), int(parts[2]), int(parts[3])],
            "high_doom": parts[4].lower().startswith("yes"),
        }
    if len(rows) != 59:
        raise ValueError(f"hanson context parse: {len(rows)} rows")
    return rows


def product(a: int, b: int) -> float:
    return a * b / 100


def rank(xs: list[float]) -> list[float]:
    return [sum(y < x for y in xs) + (sum(y == x for y in xs) + 1) / 2 for x in xs]


def _complete_rerun_keys(lenses: dict) -> tuple[str, ...]:
    """Keys present on every lens with scores."""
    keys: list[str] = []
    for key in RERUN_KEYS:
        if not lenses:
            break
        if all(
            key in data and isinstance(data[key], dict) and "a" in data[key]
            for data in lenses.values()
        ):
            keys.append(key)
    return tuple(keys)


def recompute_summary(lenses: dict) -> dict:
    active = _complete_rerun_keys(lenses)
    if not active:
        active = tuple(k for k in RERUN_KEYS if any(k in d for d in lenses.values()))

    hanson_mp = [data["hanson"][2] for data in lenses.values()]
    by_run: dict[str, dict] = {}
    for key in active:
        x = [product(data[key]["a"], data[key]["b"]) for data in lenses.values()]
        d = [v for v, r in zip(x, lenses.values()) if r["high_doom"]]
        o = [v for v, r in zip(x, lenses.values()) if not r["high_doom"]]
        by_run[key] = {
            "spearman": stats.correlation(rank(x), rank(hanson_mp)),
            "doom_mean": stats.mean(d) if d else float("nan"),
            "other_mean": stats.mean(o) if o else float("nan"),
            "gap": stats.mean(d) - stats.mean(o) if d and o else float("nan"),
        }

    across: dict[str, dict] = {}
    if len(active) >= 2:
        for metric in ("spearman", "doom_mean", "other_mean", "gap"):
            vals = [by_run[k][metric] for k in active]
            across[metric] = {
                "mean": stats.mean(vals),
                "sample_variance": stats.variance(vals),
                "n_reruns": len(active),
            }

    per_lens_var = []
    for data in lenses.values():
        abs_ = [
            product(data[k]["a"], data[k]["b"])
            for k in active
            if k in data and "a" in data[k]
        ]
        if len(abs_) >= 2:
            per_lens_var.append(stats.variance(abs_))
    if per_lens_var:
        across["mean_per_lens_product_variance"] = stats.mean(per_lens_var)

    return {"by_run": by_run, "across_reruns": across}


def merge_run(
    run_id: str,
    provider_key: str,
    provider: str,
    model: str | None,
    scores_path: Path,
) -> None:
    rows = normalize_rows(parse_jsonl(scores_path))
    data = json.loads(RERUNS_PATH.read_text(encoding="utf-8"))
    hanson = hanson_table()
    lenses = data.get("lenses", {})
    for name, h in hanson.items():
        lens = lenses.setdefault(name, {"hanson": h["hanson"], "high_doom": h["high_doom"]})
        if name not in rows:
            raise KeyError(f"missing {name}")
        lens[provider_key] = rows[name]
    summary = recompute_summary(lenses)
    data["lenses"] = lenses
    data["by_run"] = {**data.get("by_run", {}), **summary["by_run"]}
    data["across_reruns"] = summary["across_reruns"]
    proto = data.setdefault("protocol", {})
    proto["binding_instrument"] = "scripts/sandboxed-agent-mcp/BLINDING.md — run_sandboxed_agent, Tier 1 path jail"
    proto["instrument_used"] = "run_sandboxed_agent"
    proto["instrument_note"] = (
        "Enforced blindness: sub-agent cwd and file tools confined to packet root; "
        "orchestrator did not pass withheld scores or Hanson ranks in the prompt."
    )
    proto["packet"] = str(packet_root(run_id).resolve())
    runs = proto.setdefault("enforced_runs", {})
    runs[provider_key] = {
        "provider": provider,
        "model": model,
        "finished_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "scores_file": str(scores_path.relative_to(REPO)),
    }
    models = proto.setdefault("models", {})
    if model:
        models[provider_key] = model
    RERUNS_PATH.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"[merge] updated {RERUNS_PATH} ({provider_key})", flush=True)


async def enforced_arm(
    run_id: str,
    provider_key: str,
    *,
    max_turns: int,
    per_category: bool,
    max_categories: int | None,
    fresh: bool,
    merge: bool,
    require_cache_after_first: bool,
) -> None:
    root = packet_root(run_id)
    provider, model = ENFORCED_DEFAULTS[provider_key]
    scores = scores_path(root, provider_key)
    if fresh and scores.is_file():
        scores.unlink()
    log_dir = run_dir(run_id) / f"per-category-{provider_key}"
    if not per_category:
        raise ValueError("enforced_arm requires per_category=True")
    cats = task_categories()
    if max_categories is not None:
        pending = [
            c
            for c in cats
            if not scores.is_file() or c not in {r["abstraction"] for r in parse_jsonl(scores)}
        ]
        cats = pending[:max_categories]
    await run_per_category(
        root=root.resolve(),
        provider=provider,
        model=model,
        max_turns=max_turns,
        scores_path=scores,
        categories=cats,
        log_dir=log_dir,
        run_id=run_id,
        provider_key=provider_key,
        fresh_session=fresh,
        require_cache_after_first=require_cache_after_first,
    )
    if merge and scores.is_file():
        try:
            merge_run(run_id, provider_key, provider, model, scores)
        except ValueError as e:
            print(f"[{provider_key}] merge skipped: {e}", flush=True)


def main() -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    b = sub.add_parser("build", help="Copy evidence into packet root")
    b.add_argument("--run-id", default=DEFAULT_RUN_ID)

    r = sub.add_parser("run", help="Invoke sandboxed scorer (long-running)")
    r.add_argument("--run-id", default=DEFAULT_RUN_ID)
    r.add_argument("--provider", choices=("claude", "openai", "openrouter"), required=True)
    r.add_argument("--model", default=None)
    r.add_argument("--max-turns", type=int, default=200)
    r.add_argument(
        "--per-category",
        action="store_true",
        help="One sandbox invocation per category (resumes from existing scores.jsonl)",
    )
    r.add_argument(
        "--fresh",
        action="store_true",
        help="Delete out/scores.jsonl before run",
    )
    r.add_argument(
        "--max-categories",
        type=int,
        default=None,
        metavar="N",
        help="With --per-category, score at most N not-yet-done categories (for smoke tests)",
    )
    r.add_argument("--provider-key", choices=RERUN_KEYS, required=True)
    r.add_argument("--merge", action="store_true")

    m = sub.add_parser("merge", help="Merge out/scores-{key}.jsonl into reruns JSON")
    m.add_argument("--run-id", default=DEFAULT_RUN_ID)
    m.add_argument("--provider-key", choices=RERUN_KEYS, required=True)
    m.add_argument("--provider", default="claude")
    m.add_argument("--model", default=None)

    a = sub.add_parser("auth", help="Print sandbox auth summary")
    a.add_argument("--provider", default=None)

    d = sub.add_parser(
        "dryrun",
        help="Short sandboxed sub-agent call (same env as run; MCP path smoke)",
    )
    d.add_argument("--run-id", default=DEFAULT_RUN_ID)
    d.add_argument(
        "--provider",
        choices=("claude", "openai", "openrouter"),
        default="claude",
    )
    d.add_argument("--model", default="claude-haiku-4-5-20251001")
    d.add_argument("--max-turns", type=int, default=15)

    cp = sub.add_parser(
        "cache-pilot",
        help="Two lenses per rater; fail if turn 2 shows no prompt-cache read tokens",
    )
    cp.add_argument("--run-id", default=DEFAULT_RUN_ID)
    cp.add_argument("--max-turns", type=int, default=80)

    pl = sub.add_parser(
        "run-parallel",
        help="Run claude, gpt, gemini arms concurrently (per-category, session resume)",
    )
    pl.add_argument("--run-id", default=DEFAULT_RUN_ID)
    pl.add_argument("--max-turns", type=int, default=80)
    pl.add_argument("--fresh", action="store_true")
    pl.add_argument("--merge", action="store_true")
    pl.add_argument(
        "--skip-cache-pilot",
        action="store_true",
        help="Do not require a prior successful cache-pilot in this session",
    )

    args = parser.parse_args()

    if args.cmd == "auth":
        auth_summary, _ = load_sandbox()
        print(json.dumps(auth_summary(provider=args.provider), indent=2))
        return 0

    if args.cmd == "build":
        build_packet(args.run_id)
        return 0

    root = packet_root(args.run_id)
    if args.cmd == "dryrun":
        if not root.is_dir():
            print("packet missing; run build first", file=sys.stderr)
            return 1
        from sandboxed_agent_mcp.sandbox import run_sandboxed_ex

        auth_summary, _ = load_sandbox()
        print(json.dumps(auth_summary(provider=args.provider), indent=2), flush=True)
        print(
            f"[dryrun] root={root.resolve()} provider={args.provider} model={args.model!r}",
            flush=True,
        )
        try:
            meta = asyncio.run(
                run_sandboxed_ex(
                    prompt=DRYRUN_PROMPT,
                    root=str(root.resolve()),
                    system_prompt="",
                    allow_write=False,
                    max_turns=args.max_turns,
                    model=args.model,
                    provider=args.provider,
                )
            )
        except Exception as exc:
            print(f"[dryrun] FAILED: {exc}", file=sys.stderr)
            return 1
        print("\n--- sub-agent result ---\n")
        print(meta.result)
        return 0

    if args.cmd == "cache-pilot":
        if not root.is_dir():
            print("packet missing; run build first", file=sys.stderr)
            return 1
        for key in RERUN_KEYS:
            print(f"[cache-pilot] arm={key}", flush=True)
            asyncio.run(
                enforced_arm(
                    args.run_id,
                    key,
                    max_turns=args.max_turns,
                    per_category=True,
                    max_categories=2,
                    fresh=True,
                    merge=False,
                    require_cache_after_first=True,
                )
            )
        print("[cache-pilot] OK — prompt-cache reads observed on turn 2 for all arms", flush=True)
        return 0

    if args.cmd == "run-parallel":
        if not root.is_dir():
            print("packet missing; run build first", file=sys.stderr)
            return 1
        started = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        print(
            f"[run-parallel] pid={os.getpid()} started={started} run_id={args.run_id!r} "
            f"max_turns={args.max_turns} fresh={args.fresh} merge={args.merge} "
            f"skip_cache_pilot={args.skip_cache_pilot}",
            flush=True,
        )
        if not args.skip_cache_pilot:
            print("[run-parallel] cache-pilot (2 lenses × 3 arms, sequential)", flush=True)
            for key in RERUN_KEYS:
                asyncio.run(
                    enforced_arm(
                        args.run_id,
                        key,
                        max_turns=args.max_turns,
                        per_category=True,
                        max_categories=2,
                        fresh=True,
                        merge=False,
                        require_cache_after_first=True,
                    )
                )

        async def _arm(key: str) -> None:
            arm_t0 = time.monotonic()
            print(f"[run-parallel] arm={key} START", flush=True)
            await enforced_arm(
                args.run_id,
                key,
                max_turns=args.max_turns,
                per_category=True,
                max_categories=None,
                fresh=args.fresh,
                merge=args.merge,
                require_cache_after_first=False,
            )
            print(
                f"[run-parallel] arm={key} DONE elapsed={time.monotonic() - arm_t0:.0f}s",
                flush=True,
            )

        async def _all() -> list[BaseException | None]:
            results = await asyncio.gather(
                *[_arm(key) for key in RERUN_KEYS],
                return_exceptions=True,
            )
            return list(results)

        arm_results = asyncio.run(_all())
        failed = False
        for key, result in zip(RERUN_KEYS, arm_results, strict=True):
            if isinstance(result, BaseException):
                failed = True
                print(
                    f"[run-parallel] arm={key} FAILED: {result!r}\n"
                    f"{''.join(traceback.format_exception(result))}",
                    flush=True,
                )
        if failed:
            print("[run-parallel] exit=1 (one or more arms failed)", flush=True)
            return 1
        if args.merge:
            print("[run-parallel] running site sync:hanson-abstractions", flush=True)
            subprocess.run(
                ["npm", "run", "sync:hanson-abstractions"],
                cwd=REPO / "site",
                check=True,
            )
        finished = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        print(f"[run-parallel] exit=0 finished={finished}", flush=True)
        return 0

    if not root.is_dir():
        print("packet missing; run build first", file=sys.stderr)
        return 1

    if args.cmd == "run":
        provider = args.provider
        model = args.model
        if args.provider_key in ENFORCED_DEFAULTS:
            _dp, default_model = ENFORCED_DEFAULTS[args.provider_key]
            if model is None:
                model = default_model
        scores = scores_path(root, args.provider_key)
        if args.fresh and scores.is_file():
            scores.unlink()
        elif not args.per_category and scores.is_file():
            scores.unlink()
        auth_summary, _ = load_sandbox()
        print(json.dumps(auth_summary(provider=provider), indent=2), flush=True)
        print(
            f"[run] provider_key={args.provider_key} provider={provider} model={model!r} scores={scores}",
            flush=True,
        )
        if args.per_category:
            cats = task_categories()
            if args.max_categories is not None:
                pending = [
                    c
                    for c in cats
                    if not scores.is_file()
                    or c not in {r["abstraction"] for r in parse_jsonl(scores)}
                ]
                cats = pending[: args.max_categories]
            asyncio.run(
                run_per_category(
                    root=root.resolve(),
                    provider=provider,
                    model=model,
                    max_turns=args.max_turns,
                    scores_path=scores,
                    categories=cats,
                    log_dir=run_dir(args.run_id) / f"per-category-{args.provider_key}",
                    run_id=args.run_id,
                    provider_key=args.provider_key,
                    fresh_session=args.fresh,
                )
            )
        else:
            result = asyncio.run(
                run_blind(
                    root=root.resolve(),
                    provider=provider,
                    model=model,
                    max_turns=args.max_turns,
                )
            )
            log_path = run_dir(args.run_id) / f"transcript-{args.provider_key}.txt"
            log_path.write_text(result, encoding="utf-8")
        if scores.is_file():
            print(f"[run] scores lines: {len(scores.read_text().splitlines())}", flush=True)
        else:
            print("[run] WARNING: scores file missing; parse transcript if needed", flush=True)
        if args.merge and scores.is_file():
            try:
                merge_run(args.run_id, args.provider_key, provider, model, scores)
            except ValueError as e:
                print(f"[run] merge skipped: {e}", flush=True)
        return 0

    if args.cmd == "merge":
        scores = scores_path(root, args.provider_key)
        merge_run(args.run_id, args.provider_key, args.provider, args.model, scores)
        subprocess.run(
            ["npm", "run", "sync:hanson-abstractions"],
            cwd=REPO / "site",
            check=True,
        )
        return 0

    return 1


if __name__ == "__main__":
    raise SystemExit(main())