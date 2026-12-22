# 2026-12-22 — Correction integrity grain

kind: new-work
uptake: status

## Trigger
User asked to implement the correction-integrity grain plan, then to edit the manuscript for author review.
Prompts: `96b18303-a454-4f4b-8f28-2cc2f3621625`

## Done
- content: Lean: `CorrectionIntegrity` is a per-system `def` over the measured-path certificate; `MB4a` is a theorem; live `BridgeAssumptions` drops `MB6a`/`MB6b`; `Population.lean` adds population integrity, invariance, recovery, bad-basin witness, and deployment link. System-typed `MB6a`/`MB6b` remain as gravestones for the Chokepoint instance.
- content: Calculator: correction integrity is a dependence-weighted AND of Markets 4 and 5; Goodhart Selection is a separate scope-gated AND of Markets 7 and 16. Default \(\rho = 0.8\). Published market contract text unchanged.
- content: Manuscript calibration: Chapters 25, 26, 35, 42, 48; Appendices B, D, F, G, P; `figures/ch42-safety-case-join.dot` (correction from `MB4`; population integrity named on the selection box, not a join conjunct); `metadata/bridges.yml`, assumptions ledger, concept bodies, reviewer/contributor live-bridge sentences.
- bookkeeping: `lake build` in `formal/` succeeded (2279 jobs). `python3 formal/scripts/check_axiom_budget.py` → `Axiom budget check passed (157 theorems, no drift).`
- bookkeeping: `python3 scripts/check_voice.py` → `Voice check passed (48 chapter files).` `python3 scripts/check_claim_extract.py` → `ch42.jsonl: 0 error(s)` after line repair. `./build.sh` → `Built dist/pdf/towards-superintelligence-alignment.pdf`.
- bookkeeping: `make check` → `| markdown links | FAIL — 1 blocking broken link(s)` only: `metadata/TODO.md:130` links the untracked plan. All other rows pass, including `sharedAnd` / `scopeGate` site lib tests.
- bookkeeping: Calculator preview at `http://127.0.0.1:4322/predictions/safety-case/`: Case passes product includes Correction integrity (AND of Markets 4 and 5) and Goodhart Selection (scoped AND of Markets 7 and 16). Raising Goodhart scope from 0.20 to 1 changed Case passes from `7.24e-8` to `1.12e-8`. Raising auditor independence from 0.3 toward 0.9 changed Correction integrity from `0.1279` to `0.1331`.

## Decisions
- No new axioms. Empirical content stays in theorem hypotheses.
- Coverage and no-bypass unchanged.
- D1: iteration 1 keeps existing uptake (`control ∧ reach`); `MB4` still carries operator preservation.
- Basin claims stay, at population grain. Certification of one system takes `CorrectionIntegrity` as direct evidence.
- Held-out ch42 packet left unchanged.

## Open / next
- Author review of the manuscript calibration.
- `make check` markdown-link fail clears when the plan, TODO line, and this log are committed together.
- Chapter 48 `LayeredAlignedDef` still omits `GroundingViable` (pre-existing mismatch with Chapter 42).
- `drafts/predictions-post.md` left unchanged (plan: only if the author wants it).
- D4–D6 remain deferred: remaining market mapping and the Chokepoint worked instance.

## Key paths
- `drafts/plans/spine/correction-integrity-grain.md`
- `formal/AlignmentProofSpine/Correction.lean`
- `formal/AlignmentProofSpine/Population.lean`
- `chapters/ch42-safety-case.tex`
- `appendices/appG-lean-proof-spine.tex`

## Commits
- `17e7a6ced8` Split correction integrity by grain and restructure the certification bridges.
