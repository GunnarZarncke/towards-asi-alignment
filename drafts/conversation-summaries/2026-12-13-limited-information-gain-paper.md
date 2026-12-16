# 2026-12-13 — Limited-information-gain spin-out paper

kind: new-work
uptake: status

## Trigger
Convert root-level `papers/limited-Information-gain.tex` into the standard spin-out folder layout; end of session commit for this paper only.

## Done
- content: Added `papers/limited-information-gain/` (`limited-information-gain.tex`, `.bib`, `build.sh`, frozen PDF).
- content: Removed untracked root `papers/limited-Information-gain.tex`; manual bibliography → biblatex/biber; cross-refs use `\ref` (no `cleveref` on TeX Live Basic).
- housekeeping: Listed paper in `papers/README.md`.
- housekeeping: Session log + HANDOFF/INDEX.

## Decisions
- Slug `limited-information-gain` (kebab-case); author line aligned with other spin-outs (`Gunnar Zarncke`, October 2026 draft).
- Commit scope limited to paper + logs; other working-tree changes left unstaged.

## Open / next
- Optional: add companion note in README if this paper is paired with a TSA chapter bridge.
- Optional: restore `cleveref` if full TeX Live is documented for paper builds.

## Key paths
- `papers/limited-information-gain/limited-information-gain.tex`
- `papers/limited-information-gain/build.sh`

## Commits
- `8273c4e543` Add limited-information-gain spin-out with standard paper layout.