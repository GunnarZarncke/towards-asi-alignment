# 2026-12-29 — METR December cites in Chapters 30, 39, and 42

kind: new-work
uptake: local

## Trigger

User asked whether the METR Anthropic assessments should be cited in the manuscript, then asked to add the Chapter 42, 39, and 30 additions.
Prompts: `2b094bf1-a9fa-4cfc-907d-e1ff8ea46b17`, `5f58d05e-4fa3-4f7d-9a80-9c2056176a3a`

## Done

- content: Chapter 42 adversarial-measurement bullet keeps the March METR red-team cite and adds the December control assessment: 861 realistic RID trajectories, 15 percent blocked, 2 percent to human review, none flagged; motive assumed.
- content: Chapter 39 cites the same injection result as a perturbation finding that passive monitoring left weak.
- content: Chapter 30 cites RID permissions and root-capable ensembles from the control assessment, and internal-deployment opacity plus ensemble-to-ensemble steers from the alignment assessment.
- content: Bib keys `metr2026anthropiccontrol` and `metr2026anthropicalignment`; matching `\bibsummary` lines.
- bookkeeping: `make check` → `## Check — pass` (citations: `Citation check passed (566 keys cited, 783 keys in bib).`; summaries: `Bibliography summary check passed (625 summaries for 625 bib keys).`).
- bookkeeping: `cd site && npm run sync:chapters && npm run sync:chapter-cards && npm run sync:reference-cards`. Generated `site/src/content/book/ch30.md`, `ch39.md`, and `ch42.md` contain the new sentences and reference links.

## Decisions

- Homes are Chapters 42, 39, and 30 only. Chapters 10, 7, and 27 were left unchanged.
- Claims stay field evidence for one lab in late 2026. They do not discharge `MB11`, `MB7b`, or `SuccessorSafe`.
- Control-report motive is assumed. Alignment-report motive judgment stays contested and is not used as a verdict.
- PDF rebuild deferred at user request.

## Open / next

- `./build.sh` when a PDF is wanted.
- Optional later cites in Chapters 10, 7, and 27, if asked.
- Alignment-assessment news card, if asked.

## Key paths

- `chapters/ch42-safety-case.tex`
- `chapters/ch39-passive-observation-not-enough.tex`
- `chapters/ch30-successor-central-test.tex`
- `references/manuscript-citations.bib`

## Commits

- `7d1cd8f592` — Cite METR December Anthropic assessments in Chapters 30, 39, and 42.
