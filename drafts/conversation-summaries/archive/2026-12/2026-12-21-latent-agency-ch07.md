# 2026-12-21 — Latent agency cite in Ch. 7

kind: correction
uptake: local

## Trigger

Add Witkowski et al., *Latent Agency in Large Language Models* as a special case of agent discovery within the model. Opening of Ch. 7 was too early. The Helpful Assistant worked example does not need model details.

Prompts: `7c6d3d2c-184f-461b-b67c-36a4f3f154e8`, `1a968ccd-17cc-41a4-b908-d93a10eff4c8`, `8a2376a7-0290-4ac8-a2a1-8a55bfae320e`

## Done

- content: Restored **Worked Example: The Helpful Assistant**. Cited `witkowski2026latentagency` in Ch. 7 **Wrong Scale**, as a smaller-than-chatbot candidate. Hypothesis and assay program only; no detection claim.
- bookkeeping: Bib entry in `references/external-alignment.bib` and matching `\bibsummary`. Chapter references line includes the key.
- bookkeeping: `./.venv/bin/python scripts/check_bibliography_summaries.py` → `Bibliography summary check passed (607 summaries for 607 bib keys).`

## Decisions

- Home is **Wrong Scale**: that subsection already lists chatbot, product, and race as scale examples. The Helpful Assistant example stays on tools, memory, and feedback. Lean: Ch. 7 still rests on `Boundaries.lean` (`P05`–`P09`) and bridge `MB1`; the preprint is a candidate-cut hypothesis, not a spine result.

## Open / next

- Author may still prefer Ch. 6 scale-relative agency or Ch. 9 identity boundaries.

## Key paths

- `chapters/ch07-finding-boundary.tex` (Wrong Scale)
- `references/external-alignment.bib` (`witkowski2026latentagency`)

## Commits

- `ab80fea71c` — Cite latent quasi-agents in Ch. 7 boundary scaling.
