"""Shared manuscript .tex discovery for citation tooling."""

from __future__ import annotations

from collections.abc import Iterator
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

SKIP_PARTS = frozenset({".venv", ".worktrees"})

PENDING_PREDICTIONS_BIB = ROOT / "drafts" / "predictions" / "v2" / "pending-citation-keys.bib"

MANUSCRIPT_SUBDIRS = ("chapters", "appendices", "frontmatter", "parts", "tables")


def iter_tex_files(*, manuscript_only: bool) -> Iterator[Path]:
    """Yield .tex paths. manuscript_only skips drafts/ and other non-book trees."""
    if manuscript_only:
        book = ROOT / "book.tex"
        if book.is_file():
            yield book
        for name in MANUSCRIPT_SUBDIRS:
            base = ROOT / name
            if base.is_dir():
                yield from sorted(base.rglob("*.tex"))
        meta = ROOT / "metadata"
        if meta.is_dir():
            yield from sorted(meta.glob("*.tex"))
        papers = ROOT / "papers"
        if papers.is_dir():
            yield from sorted(papers.rglob("*.tex"))
        return

    for tex in ROOT.rglob("*.tex"):
        if SKIP_PARTS.intersection(tex.parts):
            continue
        yield tex