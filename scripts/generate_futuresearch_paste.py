#!/usr/bin/env python3
"""Fetch ai-safety-claims contracts and write FutureSearch UI paste sheets."""

from __future__ import annotations

import html as html_lib
import re
import sys
from pathlib import Path

import httpx
import yaml

REPO_ROOT = Path(__file__).resolve().parents[1]
PROMPTS_DIR = REPO_ROOT / "drafts" / "predictions" / "futuresearch-prompts"
PASTE_DIR = REPO_ROOT / "drafts" / "predictions" / "futuresearch-paste"
SITE = "https://towards-alignment.com/cards/prediction"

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
]

RESOLUTION_SECTIONS = SECTION_ORDER[1:10]
BACKGROUND_SECTIONS = SECTION_ORDER[10:]

CONTEXT_DEFAULT = """Forecast the frozen operational contract at the versioned ai-safety-claims.com URL in this row's References (first link). Do not paraphrase bars or qualification thresholds. YES / NO / OTHER mean what the Outcomes section states. Sketches listed under Evidence so far are not qualifying attempts. A YES is evidence about this contract only, not bridge discharge and not P(catastrophe). Rules every contract shares on the claims site apply unless this market's page overrides them. The second Reference URL is the companion catalog card; use it only for orientation, not as a substitute contract text."""

MARKET_14 = {
    "number": 14,
    "id": "market-14",
    "resolveBy": "2027-06-30",
    "forecast_type": "binary",
    "candidates": ["YES", "NO"],
    "question": (
        "By 30 June 2027, will published evidence show that at least one developer's most capable "
        "generally deployed AI system is subject to a precommitted safety decision process with actual "
        "authority to delay, restrict, or cancel deployment: YES (every condition below holds for at "
        "least one developer), or NO (otherwise)?"
    ),
    "resolution_criteria": """YES requires public evidence that, before the deployment decision, a dated document states pass/fail or escalation criteria; that document states that failing a criterion delays or restricts deployment; it names the body that must approve deployment; the criteria cover model behavior that changes later actions, access, or external state, rather than only cybersecurity or legal compliance; a dated decision record states which criteria passed, failed, or remained unresolved.
Either a dated record shows that a criterion caused a restriction or delay, or the model was deployed and the decision record shows the named body approved deployment and the criterion text was not changed between the earlier document and that record.

Otherwise it resolves NO, including when no such evidence is public or a load-bearing condition remains unsettled.

Choices: YES and NO only (no OTHER).""",
    "background": """This market is outside the claims registry: evidence is a short list of public documents. The platform adjudicates from the resolution criteria above.

References:
https://towards-alignment.com/cards/prediction/market-14/""",
}


def load_markets() -> list[dict]:
    raw = yaml.safe_load((REPO_ROOT / "metadata/predictions.yml").read_text(encoding="utf-8"))
    markets = [m for m in raw["markets"] if m["number"] <= 18]
    return markets


H2_ID_MAP = {
    "question": "Question",
    "outcomes": "Outcomes",
    "background": "Background",
    "yes-requires": "YES requires",
    "output": "Required output",
    "qualification": "Qualification thresholds",
    "bars": "Performance bars",
    "freeze": "Freeze order and hidden suite",
    "adversarial": "Adversarial budget: serious",
    "human-checks": "Maintainer checks",
    "files": "Attempt files and score table",
    "outcome": "Current outcome",
}


def fetch_claims_html(url: str) -> str:
    r = httpx.get(url, follow_redirects=True, timeout=60.0)
    r.raise_for_status()
    return r.text


def _table_to_markdown(table_html: str) -> str:
    rows: list[list[str]] = []
    for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", table_html, flags=re.DOTALL | re.IGNORECASE):
        cells = re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", tr, flags=re.DOTALL | re.IGNORECASE)
        if cells:
            rows.append([_strip_tags(c) for c in cells])
    if not rows:
        return ""
    lines = ["| " + " | ".join(rows[0]) + " |", "| " + " | ".join("---" for _ in rows[0]) + " |"]
    for row in rows[1:]:
        while len(row) < len(rows[0]):
            row.append("")
        lines.append("| " + " | ".join(row[: len(rows[0])]) + " |")
    return "\n".join(lines)


def _strip_tags(fragment: str) -> str:
    fragment = re.sub(r"<div class=\"muted\"[^>]*>", " ", fragment)
    fragment = re.sub(r"<br\s*/?>", "\n", fragment, flags=re.IGNORECASE)
    fragment = re.sub(r"</p>\s*", "\n\n", fragment, flags=re.IGNORECASE)
    fragment = re.sub(r"</li>\s*", "\n", fragment, flags=re.IGNORECASE)
    fragment = re.sub(r"<li[^>]*>", "- ", fragment, flags=re.IGNORECASE)
    fragment = re.sub(r"<strong[^>]*>", "**", fragment)
    fragment = re.sub(r"</strong>", "**", fragment)
    fragment = re.sub(r"<code[^>]*>", "`", fragment)
    fragment = re.sub(r"</code>", "`", fragment)
    fragment = re.sub(r"<[^>]+>", "", fragment)
    text = html_lib.unescape(fragment)
    text = re.sub(r"[ \t]+\n", "\n", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def _fragment_to_text(fragment: str) -> str:
    parts: list[str] = []
    pos = 0
    for m in re.finditer(r"<table[^>]*>.*?</table>", fragment, flags=re.DOTALL | re.IGNORECASE):
        if m.start() > pos:
            parts.append(_strip_tags(fragment[pos : m.start()]))
        parts.append(_table_to_markdown(m.group(0)))
        pos = m.end()
    if pos < len(fragment):
        parts.append(_strip_tags(fragment[pos:]))
    return "\n\n".join(p for p in parts if p.strip())


def split_sections_from_html(page: str) -> dict[str, str]:
    main = re.search(r"<main>(.*?)</main>", page, flags=re.DOTALL | re.IGNORECASE)
    body = main.group(1) if main else page
    sections: dict[str, str] = {}
    for m in re.finditer(
        r'<h2 id="([^"]+)">[^<]*</h2>(.*?)(?=<h2\b|</main>)',
        body,
        flags=re.DOTALL | re.IGNORECASE,
    ):
        key = H2_ID_MAP.get(m.group(1))
        if key:
            sections[key] = _fragment_to_text(m.group(2))
    if "Question" in sections:
        qm = re.search(r'<p class="question">(.*?)</p>', body, flags=re.DOTALL)
        if qm:
            sections["Question"] = _strip_tags(qm.group(1))
    # Evidence: trailing muted paragraph under Current outcome when no sketch table
    if "Current outcome" in sections and "No attempts filed" in sections["Current outcome"]:
        sections["Evidence so far"] = "No attempts filed."
    elif "Current outcome" in sections:
        if "sketch" in sections["Current outcome"].lower():
            sections["Evidence so far"] = sections["Current outcome"]
    return sections


def references_block(number: int, version: int) -> str:
    return (
        f"References:\n"
        f"https://ai-safety-claims.com/markets/market-{number:02d}/v{version}/\n"
        f"{SITE}/market-{number:02d}/"
    )


def build_rows(sections: dict, number: int, version: int) -> tuple[str, str, str, str]:
    question = sections.get("Question", "").strip()
    resolution_parts = [f"{name}\n\n{sections[name]}" for name in RESOLUTION_SECTIONS if name in sections]
    resolution = "\n\n".join(resolution_parts)
    background_parts = [f"{name}\n\n{sections[name]}" for name in BACKGROUND_SECTIONS if name in sections]
    evidence = sections.get("Evidence so far", "").strip() or "No attempts filed."
    if "Evidence so far" not in sections:
        background_parts.append(f"Evidence so far\n\n{evidence}")
    background_parts.append(references_block(number, version))
    background = "\n\n".join(background_parts)
    compose = (
        f"Question\n\n{question}\n\n"
        + "\n\n".join(f"{name}\n\n{sections[name]}" for name in SECTION_ORDER[1:10] if name in sections)
        + "\n\n"
        + "\n\n".join(f"{name}\n\n{sections[name]}" for name in BACKGROUND_SECTIONS if name in sections)
        + f"\n\nEvidence so far\n\n{evidence}\n\n{references_block(number, version)}"
    )
    return question, resolution, background, compose


def write_prompt_file(
    path: Path,
    *,
    forecast_type: str,
    resolve_by: str,
    candidates: list[str],
    sections: dict,
    number: int,
    version: int,
) -> None:
    lines = [
        "---",
        f"forecast_type: {forecast_type}",
        f"resolution_date: {resolve_by}",
        f"candidates: {candidates}",
        "---",
        "",
    ]
    for name in SECTION_ORDER:
        if name in sections:
            lines.extend([name, "", sections[name], ""])
        elif name == "Evidence so far" and "Evidence so far" not in sections:
            lines.extend(["Evidence so far", "", "No attempts filed.", ""])
    lines.extend(["References:", "", *references_block(number, version).split("\n")[1:], ""])
    path.write_text("\n".join(lines), encoding="utf-8")


def phase_batch_files() -> dict[str, list[int]]:
    return {
        "A": [5, 16],
        "B": [8, 12, 13],
        "C": [9, 10],
        "D": [3, 17],
        "E": [2, 6, 7],
        "F": [11],
        "G": [15, 18],
        "H": [14],
    }


def write_phase_paste_file(path: Path, phase: str, market_ids: list[str]) -> None:
    chunks = []
    for mid in market_ids:
        paste_path = PASTE_DIR / f"{mid}-paste.md"
        if paste_path.is_file():
            chunks.append(paste_path.read_text(encoding="utf-8"))
    path.write_text(
        f"# Phase {phase} — paste batch\n\n"
        + "One FutureSearch run per market (one text field each). "
        + "Open each `market-NN-paste.md` below and copy its `BEGIN PASTE` block.\n\n"
        + "\n\n---\n\n".join(chunks),
        encoding="utf-8",
    )


def write_paste_file(
    path: Path,
    *,
    number: int,
    title: str,
    forecast_type: str,
    resolve_by: str,
    candidates: list[str],
    compose: str,
    context: str,
) -> None:
    cand = ", ".join(candidates)
    effort_note = "HIGH" if forecast_type == "categorical" else "HIGH or default"
    full_paste = (
        f"{compose.strip()}\n\n"
        f"Forecasting instructions:\n\n"
        f"{context.strip()}"
    )
    body = f"""# Market {number:02d} — {title}

FutureSearch has **one text input** for the market body. In the app: forecast type **{forecast_type}**, outcomes **{cand}**, resolve **{resolve_by}**, effort **{effort_note}**.

Copy everything between the paste markers into that field (not the marker lines).

After the run: **Publish** (globe) → save `https://futuresearch.ai/app/p/a/{{slug}}` for the archive + `metadata/predictions.yml` → `improvisedForecast.reportUrl`.

---

---BEGIN PASTE---
{full_paste}
---END PASTE---
"""
    path.write_text(body, encoding="utf-8")


def main() -> int:
    PROMPTS_DIR.mkdir(parents=True, exist_ok=True)
    PASTE_DIR.mkdir(parents=True, exist_ok=True)

    markets = load_markets()
    errors: list[str] = []

    for m in markets:
        num = m["number"]
        mid = m["id"]
        title = m["title"]
        resolve_by = m["resolveBy"]

        if num == 14:
            q = MARKET_14["question"]
            res = MARKET_14["resolution_criteria"]
            bg = MARKET_14["background"]
            compose = f"Question\n\n{q}\n\n{res}\n\n{bg}"
            write_paste_file(
                PASTE_DIR / f"{mid}-paste.md",
                number=num,
                title=title,
                forecast_type="binary",
                resolve_by=resolve_by,
                candidates=MARKET_14["candidates"],
                compose=compose,
                context=CONTEXT_DEFAULT.replace("YES / NO / OTHER", "YES / NO"),
            )
            continue

        if not m.get("registryContractPublished"):
            errors.append(f"market {num}: no registry page")
            continue

        version = m["contractVersion"]
        url = f"https://ai-safety-claims.com/markets/{mid}/v{version}/"
        try:
            html = fetch_claims_html(url)
        except Exception as exc:
            errors.append(f"market {num}: fetch failed {exc}")
            continue

        sections = split_sections_from_html(html)
        if not sections.get("Question"):
            errors.append(f"market {num}: parse failed (no Question)")
            continue

        forecast_type = "categorical" if m.get("outcomes", ["YES", "NO", "OTHER"]) != ["YES", "NO"] else "binary"
        candidates = m.get("outcomes", ["YES", "NO", "OTHER"])

        q, resolution, background, compose = build_rows(sections, num, version)
        write_prompt_file(
            PROMPTS_DIR / f"{mid}.md",
            forecast_type=forecast_type,
            resolve_by=resolve_by,
            candidates=candidates,
            sections=sections,
            number=num,
            version=version,
        )
        write_paste_file(
            PASTE_DIR / f"{mid}-paste.md",
            number=num,
            title=title,
            forecast_type=forecast_type,
            resolve_by=resolve_by,
            candidates=candidates,
            compose=compose,
            context=CONTEXT_DEFAULT,
        )
        print(f"ok market {num:02d}", flush=True)

    # README.md is hand-maintained; do not overwrite here.

    id_by_num = {m["number"]: m["id"] for m in markets}
    for phase, nums in phase_batch_files().items():
        mids = [id_by_num[n] for n in nums if n in id_by_num]
        write_phase_paste_file(PASTE_DIR / f"phase-{phase.lower()}-batch.md", phase, mids)

    CONTEXT_FILE = PASTE_DIR / "context-default.txt"
    CONTEXT_FILE.write_text(CONTEXT_DEFAULT + "\n", encoding="utf-8")

    if errors:
        print("errors:", *errors, sep="\n", file=sys.stderr)
        return 1
    print(f"Wrote {PASTE_DIR}/", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())