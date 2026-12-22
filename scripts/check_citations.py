#!/usr/bin/env python3
"""Check that chapter citation keys exist in bibliography files."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from lib.citation_scan import PENDING_PREDICTIONS_BIB, iter_tex_files  # noqa: E402

CITE_RE = re.compile(r"\\(?:parencite|textcite|cite|autocite|footcite|wikiq)\{([^}]+)\}")
KEY_RE = re.compile(r"@\w+\{([^,]+),")


def _bib_keys_from_file(path: Path) -> set[str]:
    text = path.read_text(encoding="utf-8", errors="replace")
    return set(KEY_RE.findall(text))


def load_bib_keys() -> set[str]:
    keys: set[str] = set()
    for bib in (ROOT / "references").glob("*.bib"):
        keys.update(_bib_keys_from_file(bib))
    papers_dir = ROOT / "papers"
    if papers_dir.is_dir():
        for bib in papers_dir.rglob("*.bib"):
            keys.update(_bib_keys_from_file(bib))
    if PENDING_PREDICTIONS_BIB.is_file():
        keys.update(_bib_keys_from_file(PENDING_PREDICTIONS_BIB))
    return keys


def find_citations() -> set[str]:
    cites: set[str] = set()
    for tex in iter_tex_files(manuscript_only=False):
        text = tex.read_text(encoding="utf-8", errors="replace")
        for match in CITE_RE.findall(text):
            for key in match.split(","):
                k = key.strip()
                if k and not k.startswith("#") and k != "bibkey":
                    cites.add(k)
    return cites


def main() -> int:
    keys = load_bib_keys()
    cites = find_citations()
    missing = sorted(c for c in cites if c not in keys)
    if missing:
        print("Missing bibliography keys:", file=sys.stderr)
        for m in missing:
            print(f"  - {m}", file=sys.stderr)
        return 1
    print(f"Citation check passed ({len(cites)} keys cited, {len(keys)} keys in bib).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
