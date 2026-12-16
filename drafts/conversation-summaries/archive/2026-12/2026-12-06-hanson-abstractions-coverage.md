# 2026-12-06 — Hanson abstractions: context and TSA coverage

kind: new-work
uptake: local

## Trigger
User shared Robin Hanson's post "AI: A Perfect Storm of Abstractions" (Overcoming Bias, 2026-12-06) with its 59-row Match/Power table; asked to extract the table, add post and table to `context/`, then review TSA for if and how it covers each abstraction, scored on (a) source coverage vs the field and (b) precision of model use.
Prompts: `7f705475-a929-4289-be12-7dceaac9c0f8`, `4c1551d0-d7ca-4b59-a10f-23b0713ddc1d` (earlier turns paraphrase-only)

## Done
- content: `context/hanson-2026-12-ai-perfect-storm-abstractions.md` — post excerpt, URL, 59-row median table; labels and the nine red "high P(doom) lens" rows taken from the published figure.
- content: `reference/hanson-abstractions-tsa-coverage.md` — per-abstraction TSA references, cited bib keys, scores a and b, a·b, one-line "how"; summary and gaps.
- bookkeeping: `metadata/source-canon.md` lists the context file. Temporary draft table under `drafts/plans/claim-extract/` deleted (untracked, created this session).

## Decisions
- Scores come from five read-only agent reviews plus a main-agent recalibration of five rows; one instrument, not a measurement (header says so; stop rule stated).
- Two reviewer bib keys did not exist (`bai2022hh`, `hadfieldmenell2019incomplete`) and were dropped. All other cited keys verified with grep against `references/*.bib`.
- Coverage file placed in `reference/` (agent crosswalk), not `context/` (source canon).

## Open / next
- Result: Spearman ρ(Hanson Ma\*Po, TSA a·b) ≈ 0.03; TSA mean a·b ≈ 31 on Hanson's nine doom lenses vs ≈ 18 on the rest. Computed by an untracked `/tmp` script; re-derive from the table if quoted.
- Author decisions listed under "Gaps worth a decision" in the coverage file (GPT/labor/capital omission, principal–agent sources, *Age of Em* bib, uncited Maynard Smith–Szathmáry and von Neumann entries).
- Human pass on scores before external use.

## Key paths
- `reference/hanson-abstractions-tsa-coverage.md`
- `context/hanson-2026-12-ai-perfect-storm-abstractions.md`

## Commits
- none
