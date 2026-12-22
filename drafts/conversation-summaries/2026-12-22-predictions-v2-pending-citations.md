# 2026-12-22 — Predictions v2 pending citation keys

kind: housekeeping
uptake: gate

## Trigger
Run `make check` (citations failed on seven draft-only keys); park internal keys for safety-case v2 without polluting book bib or `global-nocite.tex`; end of session and commit.

Prompts: (paraphrase — no prompt id in thread)

## Done
- housekeeping: `drafts/predictions/v2/pending-citation-keys.bib` — seven `@misc` keys for check only (not biber).
- housekeeping: Moved `drafts/predictions-safety-case-calculator-derivation.tex` → `drafts/predictions/v2/safety-case-calculator-derivation.tex` (standalone local `thebibliography` retained).
- housekeeping: `drafts/predictions/v2/citation-keys-pending.md` — promotion map; `drafts/predictions/README.md` v2 table.
- gate: `scripts/lib/citation_scan.py`; `check_citations.py` loads pending bib; `generate_global_nocite.py` manuscript-only `.tex` scan.
- bookkeeping: `make check` → pass (`citations`: 562 cited / 779 bib keys).

## Decisions
- Pending bib lives under `drafts/predictions/v2/`, not `references/`, until manuscript cites them; nocite generator excludes `drafts/` so draft `\cite{}` does not register in `metadata/global-nocite.tex`.

## Open / next
- Promote keys: copy into `references/*.bib` + `\bibsummary`, cite from App P / chapters, trim `pending-citation-keys.bib`.
- Unstaged in working tree (not this commit): safety-case demo/YML/JSON, field-news cards, robotics session log tweak, predictions post drafts.

## Key paths
- `drafts/predictions/v2/pending-citation-keys.bib`
- `scripts/lib/citation_scan.py`

## Commits
- `2b04e4576d` Stash predictions v2 citation keys so make check passes without book bib.