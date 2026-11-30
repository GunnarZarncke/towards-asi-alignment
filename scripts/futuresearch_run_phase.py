#!/usr/bin/env python3
"""Run FutureSearch categorical forecast from drafts/predictions/futuresearch-prompts/*.md."""

from __future__ import annotations

import argparse
import asyncio
import json
import os
import re
import sys
from datetime import date
from pathlib import Path

import pandas as pd
import yaml

REPO_ROOT = Path(__file__).resolve().parents[1]
PROMPTS_DIR = REPO_ROOT / "drafts" / "predictions" / "futuresearch-prompts"
RUNS_DIR = REPO_ROOT / "drafts" / "predictions" / "futuresearch-runs"

SECTION_ORDER = [
    "Question",
    "Outcomes",
    "YES requires",
    "Required output",
    "Qualification thresholds",
    "Performance bars",
    "Freeze order and hidden suite",
    "Adversarial budget: serious",
    "Maintainer checks",
    "Attempt files and score table",
    "Background",
    "Current outcome",
    "Evidence so far",
    "References:",
]

RESOLUTION_SECTIONS = SECTION_ORDER[1:10]
BACKGROUND_SECTIONS = SECTION_ORDER[10:]

PHASE_A_CONTEXT = (
    "Forecast the frozen operational contract at the versioned ai-safety-claims.com URL "
    "in each row's References (first link). Do not paraphrase bars or qualification thresholds. "
    "YES / NO / OTHER mean what the Outcomes section states. Sketches listed under Evidence so far "
    "are not qualifying attempts. A YES is evidence about this contract only, not bridge discharge "
    "and not P(catastrophe). Rules every contract shares on the claims site apply unless this "
    "market's page overrides them. The second Reference URL is the companion catalog card for the "
    "same market number; use it only for orientation, not as a substitute contract text. "
    "Markets 4, 5, and 16 share correction measurements; do not treat their forecasts as "
    "independent confirmations."
)


def load_dotenv() -> None:
    env_path = REPO_ROOT / ".env"
    if not env_path.is_file():
        return
    for line in env_path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, val = line.partition("=")
        key, val = key.strip(), val.strip()
        if key == "FUTURE_SEARCH_API_KEY" and val:
            os.environ.setdefault("FUTURESEARCH_API_KEY", val)
        elif key and val and key not in os.environ:
            os.environ[key] = val


def parse_prompt_file(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    meta: dict = {}
    body = text
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            meta = yaml.safe_load(text[3:end]) or {}
            body = text[end + 4 :].lstrip()

    sections: dict[str, str] = {}
    pattern = "|".join(re.escape(s) for s in SECTION_ORDER)
    parts = re.split(rf"(?=^(?:{pattern})\s*$)", body, flags=re.MULTILINE)

    for part in parts:
        part = part.strip()
        if not part:
            continue
        first_line, _, rest = part.partition("\n")
        title = first_line.strip()
        if title in SECTION_ORDER:
            sections[title] = rest.strip()

    missing = [s for s in SECTION_ORDER if s not in sections and s != "References:"]
    if "Question" not in sections or "Outcomes" not in sections:
        raise ValueError(f"{path.name}: missing Question or Outcomes")

    resolution_parts = []
    for name in RESOLUTION_SECTIONS:
        if name in sections:
            resolution_parts.append(f"{name}\n\n{sections[name]}")
    resolution_criteria = "\n\n".join(resolution_parts)

    background_parts = []
    for name in BACKGROUND_SECTIONS:
        if name in sections:
            background_parts.append(f"{name}\n\n{sections[name]}")
    background = "\n\n".join(background_parts)

    market_id = path.stem
    return {
        "market_id": market_id,
        "question": sections["Question"],
        "resolution_criteria": resolution_criteria,
        "background": background,
        "resolution_date": meta.get("resolution_date", "2027-12-31"),
        "candidates": meta.get("candidates", ["YES", "NO", "OTHER"]),
    }


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="FutureSearch forecast for prompt markdown files.")
    p.add_argument(
        "prompts",
        nargs="+",
        type=Path,
        help="Paths to market-NN.md under futuresearch-prompts",
    )
    p.add_argument("--session", default="TSA bridge markets")
    p.add_argument("--phase", default="phase-a", help="Label for output subdirectory")
    return p.parse_args()


async def run_forecast(rows: list[dict], session_name: str) -> pd.DataFrame:
    from futuresearch import create_session
    from futuresearch.ops import forecast

    df = pd.DataFrame(rows)
    print(f"[futuresearch] Submitting {len(df)} row(s), session={session_name!r} ...", flush=True)
    async with create_session(name=session_name) as session:
        result = await forecast(
            session=session,
            input=df,
            forecast_type="categorical",
            categories_field="candidates",
            effort_level="high",
            world_model="account",
            context=PHASE_A_CONTEXT,
        )
    return result.data


def probabilities_to_outcomes(raw: str | dict) -> list[dict]:
    if isinstance(raw, str):
        parsed = json.loads(raw)
    else:
        parsed = raw
    return [{"label": k.upper(), "pct": int(round(float(v)))} for k, v in parsed.items()]


def main() -> int:
    load_dotenv()
    if not os.environ.get("FUTURESEARCH_API_KEY"):
        print("Missing FUTURESEARCH_API_KEY (set FUTURE_SEARCH_API_KEY in .env)", file=sys.stderr)
        return 1

    args = parse_args()
    rows = [parse_prompt_file(p if p.is_absolute() else PROMPTS_DIR / p.name) for p in args.prompts]

    try:
        data = asyncio.run(run_forecast(rows, args.session))
    except Exception as exc:
        print(f"[futuresearch] failed: {exc}", file=sys.stderr)
        return 1

    out_dir = RUNS_DIR / args.phase / date.today().isoformat()
    out_dir.mkdir(parents=True, exist_ok=True)
    tasks_log = RUNS_DIR / "tasks.jsonl"

    records = []
    for idx, row in enumerate(rows):
        if idx >= len(data):
            break
        out = data.iloc[idx].to_dict()
        probs = probabilities_to_outcomes(out.get("probabilities", "{}"))
        record = {
            "market_id": row["market_id"],
            "probabilities": probs,
            "rationale": out.get("rationale", ""),
            "question": row["question"][:200] + "..." if len(row["question"]) > 200 else row["question"],
        }
        records.append(record)
        out_path = out_dir / f"{row['market_id']}.json"
        out_path.write_text(json.dumps(record, indent=2), encoding="utf-8")
        print(f"[{idx + 1}/{len(rows)}] {row['market_id']}: " + ", ".join(f"{o['label']} {o['pct']}%" for o in probs))

    bundle = out_dir / "summary.json"
    bundle.write_text(json.dumps(records, indent=2), encoding="utf-8")
    with tasks_log.open("a", encoding="utf-8") as f:
        f.write(json.dumps({"phase": args.phase, "date": date.today().isoformat(), "markets": records}) + "\n")

    print(f"Wrote {out_dir}/", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())