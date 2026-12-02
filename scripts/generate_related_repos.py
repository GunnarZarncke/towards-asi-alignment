#!/usr/bin/env python3
"""Generate related-repo indexes from metadata/related-repos.yml.

Outputs:
  - docs/RELATED_REPOS.md
  - site/src/data/related-repos.json
  - knowledge-export/tsa/_related-repos-table.md
  - Patches <!-- related-repos:start/end --> in llms.txt and REVIEWING_FOR_AGENTS.md
  - Patches <!-- tsa-related-repos:start/end --> in knowledge-export/tsa/2026-11-26_tsa_SUMMARY.md

Usage:
  scripts/generate_related_repos.py          # write
  scripts/generate_related_repos.py --check # exit 1 if outputs differ
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
YAML_PATH = ROOT / "metadata" / "related-repos.yml"
MARKER_START = "<!-- related-repos:start -->"
MARKER_END = "<!-- related-repos:end -->"
TSA_MARKER_START = "<!-- tsa-related-repos:start -->"
TSA_MARKER_END = "<!-- tsa-related-repos:end -->"

HOST = "https://github.com/GunnarZarncke/towards-asi-alignment"


def load_catalog() -> dict:
    with YAML_PATH.open(encoding="utf-8") as f:
        return yaml.safe_load(f)


def repos_for_category(catalog: dict, category: str) -> list[dict]:
    out = []
    for r in catalog["repos"]:
        if r.get("include_in_tsa") is False and category != "_about":
            if category in ("experiment", "research", "registry"):
                continue
        if r["category"] == category:
            out.append(r)
    return out


def render_related_repos_md(catalog: dict) -> str:
    lines = [
        "# Related repositories",
        "",
        "_Auto-generated from [`metadata/related-repos.yml`](../metadata/related-repos.yml). "
        "Do not edit by hand; run `python3 scripts/generate_related_repos.py`._",
        "",
        catalog.get("intro", "").strip(),
        "",
        "Experiment narratives: [`docs/EXPERIMENTS.md`](EXPERIMENTS.md). "
        "Paper source map: [`metadata/source-canon.md`](../metadata/source-canon.md). "
        "Methodology: [`docs/METHODOLOGY.md`](METHODOLOGY.md).",
        "",
    ]
    order = ["experiment", "research", "field", "registry"]
    labels = catalog.get("category_labels", {})
    for cat in order:
        rows = [r for r in catalog["repos"] if r["category"] == cat and r.get("include_in_tsa") is not False]
        if cat == "field":
            rows = [r for r in catalog["repos"] if r["category"] == cat]
        if not rows:
            continue
        title = labels.get(cat, cat.replace("_", " ").title())
        lines.append(f"## {title}")
        lines.append("")
        lines.append("| Repository | Role | Read more |")
        lines.append("|------------|------|-----------|")
        for r in rows:
            name = f"[{r['title']}]({r['url']})"
            if r.get("kind") == "external":
                name += " (external)"
            elif r.get("kind") == "adjacent":
                name += " (adjacent)"
            dive = r.get("deep_dive", "")
            dive_link = f"[`{dive}`](../{dive})" if dive and not dive.startswith("http") else dive
            lines.append(f"| {name} | {r['one_line']} | {dive_link} |")
        lines.append("")
    # alignment-attractor only if include_in_tsa false
    extra = [r for r in catalog["repos"] if r.get("include_in_tsa") is False]
    if extra:
        lines.append("## Other siblings (publications)")
        lines.append("")
        for r in extra:
            lines.append(f"- [{r['title']}]({r['url']}) — {r['one_line']}")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def render_llms_block(catalog: dict) -> str:
    lines = [
        "Related repositories (canonical list: `docs/RELATED_REPOS.md`):",
        "",
    ]
    for r in catalog["repos"]:
        if r.get("include_in_tsa") is False:
            continue
        lines.append(f"- `{r['url']}`")
        lines.append(f"  - {r['one_line']}")
    local = sorted({r["local_path"] for r in catalog["repos"] if r.get("local_path")})
    if local:
        lines.append("")
        lines.append("Local sibling paths, when available:")
        lines.append("")
        for p in local:
            lines.append(f"- `{p}`")
    lines.append("")
    lines.append(
        "If a related repository, PDF, or context extract is unavailable, say so instead of guessing."
    )
    return "\n".join(lines)


def render_reviewing_block(catalog: dict) -> str:
    lines = [
        "Related GitHub repositories to consult when empirical or source evidence is at issue "
        "(canonical list: `docs/RELATED_REPOS.md`):",
        "",
    ]
    for r in catalog["repos"]:
        if r.get("include_in_tsa") is False:
            continue
        lines.append(f"- `{r['url']}`")
        lines.append(f"  - {r['one_line']}")
    local = sorted({r["local_path"] for r in catalog["repos"] if r.get("local_path")})
    if local:
        lines.append("")
        lines.append("In the local workspace, these are usually mirrored as sibling paths:")
        lines.append("")
        for p in local:
            lines.append(f"- `{p}`")
    lines.append("")
    lines.append("If you cannot access a related repo or source PDF, say so. Do not infer missing empirical support from memory.")
    return "\n".join(lines)


def render_tsa_block(catalog: dict) -> str:
    lines = [
        "TSA is the host repository for the book, Lean spine, in-repo sims, and companion site. "
        "Much of the intellectual lineage lives in **sibling repos** (separate git histories, same research program) "
        "or in **adjacent repos** (registry, external collaborators). PDFs and extracts are often mirrored under "
        "`context/` in the host tree; the host does not vendor full sibling trees.",
        "",
        f"Canonical catalog: [`docs/RELATED_REPOS.md`]({HOST}/blob/main/docs/RELATED_REPOS.md).",
        "",
        f"**Experiment and testbed lines** (detail in [experiments narrative]({HOST}/blob/main/docs/EXPERIMENTS.md)):",
        "",
        "| Repository | Role relative to TSA |",
        "|------------|----------------------|",
    ]
    for r in repos_for_category(catalog, "experiment"):
        kind = ""
        if r.get("kind") == "external":
            kind = " (external)"
        lines.append(f"| **[{r['title']}]({r['url']})**{kind} | {r['tsa_role']} |")
    lines += [
        "",
        "In-repo build order after those precursors: toy → embedded → goal-agent → lab → graded-lab, "
        "plus external-transfer annexes and **backtests** on histories TSA did not write.",
        "",
        f"**Research and field-map siblings** (source canon; cited from the book and [field hub](https://towards-alignment.com/field/)):",
        "",
        "| Repository | Role relative to TSA |",
        "|------------|----------------------|",
    ]
    for r in catalog["repos"]:
        if r["category"] in ("research", "field") and r.get("include_in_tsa") is not False:
            lines.append(f"| **[{r['title']}]({r['url']})** | {r['tsa_role']} |")
    lines += [
        "",
        "**Prediction registry** (split from the book repo so resolution can be audited at a git tag):",
        "",
        "| Repository | Role relative to TSA |",
        "|------------|----------------------|",
    ]
    for r in repos_for_category(catalog, "registry"):
        lines.append(f"| **[{r['title']}]({r['url']})** | {r['tsa_role']} |")
    lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def render_tsa_snippet_md(catalog: dict) -> str:
    return (
        "_Auto-generated; paste into SUMMARY or regenerate via `generate_related_repos.py`._\n\n"
        + render_tsa_block(catalog)
    )


def render_site_json(catalog: dict) -> str:
    about = []
    for r in catalog["repos"]:
        if r.get("show_on_about"):
            about.append({"id": r["id"], "title": r["title"], "url": r["url"]})
    payload = {"aboutSiblingLinks": about, "repos": catalog["repos"]}
    return json.dumps(payload, indent=2) + "\n"


def patch_markers(path: Path, start: str, end: str, body: str) -> str:
    text = path.read_text(encoding="utf-8")
    pattern = re.compile(
        re.escape(start) + r".*?" + re.escape(end),
        re.DOTALL,
    )
    replacement = f"{start}\n{body.rstrip()}\n{end}"
    if not pattern.search(text):
        raise SystemExit(f"markers not found in {path}")
    new_text = pattern.sub(replacement, text, count=1)
    return new_text


def outputs(catalog: dict) -> dict[Path, str]:
    return {
        ROOT / "docs" / "RELATED_REPOS.md": render_related_repos_md(catalog),
        ROOT / "site" / "src" / "data" / "related-repos.json": render_site_json(catalog),
        ROOT / "knowledge-export" / "tsa" / "_related-repos-table.md": render_tsa_snippet_md(catalog),
    }


def patch_files(catalog: dict) -> dict[Path, str]:
    llms_body = render_llms_block(catalog)
    reviewing_body = render_reviewing_block(catalog)
    tsa_body = render_tsa_block(catalog)
    return {
        ROOT / "llms.txt": patch_markers(
            ROOT / "llms.txt", MARKER_START, MARKER_END, llms_body
        ),
        ROOT / "REVIEWING_FOR_AGENTS.md": patch_markers(
            ROOT / "REVIEWING_FOR_AGENTS.md", MARKER_START, MARKER_END, reviewing_body
        ),
        ROOT / "knowledge-export" / "tsa" / "2026-11-26_tsa_SUMMARY.md": patch_markers(
            ROOT / "knowledge-export" / "tsa" / "2026-11-26_tsa_SUMMARY.md",
            TSA_MARKER_START,
            TSA_MARKER_END,
            tsa_body,
        ),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="fail if outputs are stale")
    args = parser.parse_args()
    catalog = load_catalog()
    stale: list[str] = []

    for path, content in outputs(catalog).items():
        if args.check:
            if not path.exists() or path.read_text(encoding="utf-8") != content:
                stale.append(str(path.relative_to(ROOT)))
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")

    for path, content in patch_files(catalog).items():
        if args.check:
            if path.read_text(encoding="utf-8") != content:
                stale.append(str(path.relative_to(ROOT)))
        else:
            path.write_text(content, encoding="utf-8")

    if args.check:
        if stale:
            print("stale related-repos outputs:", ", ".join(stale), file=sys.stderr)
            print("run: python3 scripts/generate_related_repos.py", file=sys.stderr)
            return 1
        print("related-repos: up to date")
        return 0

    print("[generate] related-repos: docs/RELATED_REPOS.md, site JSON, TSA block, llms.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())