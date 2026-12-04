# 2026-11-26 — Nayebi agreement on the score lens

kind: new-work
uptake: local

## Trigger
Cite arXiv:2502.05934 on the score card and leave a TODO to formalize the proofs in Lean.
Prompts: paraphrase (no prompt id in this session)

## Done
- content: **State-utility lens** — Nayebi ⟨M,N,ε,δ⟩-agreement sentence and arXiv link (`lenses-data.mjs`, synced card).
- content: **`nayebi2025agreement`** in `references/external-alignment.bib` and `bibliography-summaries.tex`. Bibliography summary check passed (594 summaries for 594 bib keys).
- content: **Lean TODO** — `FrameDecision.lean` module note; spine checklist P3; `formal/README.md` and `AlignmentProofSpine.lean` say the bounds are not formalized.
- bookkeeping: HANDOFF and INDEX.

## Decisions
- The score card is the state-utility lens (scalar state score), not a new Scores-class card.
- The public card states the gap in prose. The task marker lives in `FrameDecision.lean` and `drafts/plans/spine/spine.md`.

## Open / next
- Formalize the communication lower bound, matching upper bounds, and finite-sample under-coverage claim. Not started.

## Key paths
- `site/src/content/cards/lenses/state-utility.md`
- `formal/AlignmentProofSpine/FrameDecision.lean`
- `drafts/plans/spine/spine.md`

## Commits
- `9aec5d5767` Cite Nayebi agreement bounds on the state-utility score lens.
