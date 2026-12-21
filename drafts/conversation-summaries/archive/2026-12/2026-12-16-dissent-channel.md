# 2026-12-16 — Dissent channel home

kind: new-work
uptake: status

## Trigger
Give whistleblowing, a training flag, and the contest outlet one manuscript home, one glossary entry, and one site card. Headword: dissent channel.
Prompts: paraphrase (no prompt id)

## Done
- content: `sec:dissent-channel` in Ch. 25 after the four-action corrigibility paragraph. Menu, hearer condition, pressure redirected not removed, whistleblowing / flag / contest as instances. `\leanspine` for `contest_is_the_outlet`, `unconstrained_disables`, `blind_constraint_cannot_separate`, `blind_constraint_manipulates`. Cites `dietz2026flag`, `greenblatt2024alignmentfaking`, `shlegeris2022whistleblowing`.
- content: Glossary paragraph in `appE` (Hirschman once as analogy, not a theorem name). Concept `dissent-channel` in `metadata/concepts.yml` + body. Pointers in Ch. 13, 14, 26, 29, 32, 36, App. C CCI row, App. G. One sentence on the corrigibility card and the correction-relation lens.
- bookkeeping: bib keys `dietz2026flag`, `hirschman1970exit`, `shlegeris2022whistleblowing`. `make check` generate/structure/bib-summaries passed. Citations step failed on preexisting `yudkowsky2026pdoom` and App P nocite keys in a drafts file, not this work. `sync-concepts` wrote 72 cards; `--check` up to date. Glossary audit: Dissent channel → `sec:dissent-channel` ok. Chapter symbol-dependency DAG unchanged (no new `\symboldef`).
- bookkeeping: Cite-board line in `metadata/TODO.md` to consider a Humenansky field-news card after this rework.

## Decisions
- Headword is dissent channel. Contest, flag, and whistleblowing stay instance words. Theorem names unchanged.
- Hirschman is a one-sentence human analogy in the glossary, not a map onto Lean.

## Open / next
- Humenansky field-news: consider only (`metadata/TODO.md`). Do not write in this session.

## Follow-up (same day)
- content: Expanded `unconstrained_disables` / `blind_constraint_manipulates` prose in `sec:dissent-channel`. Influence-in-the-record is Lean (`ChannelAdmissible`, `blind_constraint_*`); hearer independence is the institutional reading, not a separate theorem. Option-counting sentence now cites `turner2021corrigibilityvnm` and `turner2021seekpower`. Glossary and concept body matched.
- content: Distracted-boyfriend meme (`dissent-channel-voice`) on the concept card below the Hirschman paragraph. Template and job in `scripts/meme_workflow/`; asset `site/public/concepts/dissent-channel-voice.jpg`.

## Key paths
- `chapters/ch25-correction-causal-channel.tex`
- `appendices/appE-glossary.tex`
- `metadata/concepts.yml`
- `metadata/concepts/bodies/dissent-channel.md`

## Verification
- `make check`: generate, structure, bib summaries, quiz, site tests pass; **citations FAIL** — missing keys in `drafts/predictions-safety-case-calculator-derivation.tex` (preexisting; not this work).

## Commits
- `b5e2fa16e7` — dissent channel home, MB4a Dietz weak-swarm paragraph, concept meme, meme workflow layout.
