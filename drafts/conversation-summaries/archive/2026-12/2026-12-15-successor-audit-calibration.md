# 2026-12-15 — Successor audit calibration

kind: correction
uptake: gate

## Trigger
Review the overall project, choose one high-impact gap tractable locally and leave the work uncommitted.
Prompts: `ac7ff2e5-4689-41b1-af60-9887f5312ac5`

## Done
- content: Reproduced a shortcut in `Forgeability.lean` on `251bcf2fc2`. With only `SuccessorSafe A B`, instantiate the old universal interface with constant cost one, surplus zero and ceiling zero, then apply MB10 at `RiskGap B`. `lake env lean --stdin` accepted `no_audit_needed : SuccessorSafe A B → TrueHarm B ≤ RiskGap B` (output: `'no_audit_needed' depends on axioms: [propext,` including the interface and MB10). This affected the successor corollary, not the main certification theorem.
- content: Replaced the opaque verdict and universal interface axiom with transition-specific threat data and a proof from one-sided bounds. Both the corollary and gated bridge require calibration. The original application is a negative compile test in `SignatureAudit.lean`; the supported example still reaches the conditional harm bound.
- content: Proved the unit-cost record threshold, a sufficient condition for a finite suite to cover a larger fault set, and an extension preserving all old readings while adding an invisible fault. `lake env lean --stdin` with `#print axioms` reports `'AlignmentProofSpine.SignatureAudit.blind_extension' depends on axioms: [propext, Classical.choice, Quot.sound]`. No host cost or capability estimate.
- bookkeeping: Updated Appendix G, formal README, axiom ledger, spine checklist and field maintainer pointer. `cd formal && lake build && ./check.sh --no-build`: `Build completed successfully (2277 jobs).` `Axiom budget check passed (147 theorems, no drift).` `SpineModel check passed (18 bridge independence theorems + 2 consistency exports).`
- bookkeeping: `make check`: `## Check — pass`. `./build.sh`: `Built dist/pdf/towards-superintelligence-alignment.pdf`. The ledger prints the generic calibration proof to fit the table; the successor corollary tracks the deployed interface.

## Decisions
The book aims to preserve grounded human correction as the optimizing system changes. The larger gaps are real-world measurement under pressure and a demonstrated link from a failed check to an AI deployment decision. Neither can be supplied by rerunning an authored simulation. The successor shortcut was independently reproducible and contradicted the advertised distinction between a passing checklist and a trustworthy one.

## Open / next
- The calibration evidence, fault coverage, and MB10 harm implication remain open for deployments. An observed high-cost forgery gives an upper bound on the cheapest forgery, not a lower bound. No Backtest or Construct gate moved.
- Ch. 43's growth language is not equivalent to the pointwise inequality (see `metadata/TODO.md`). The model covers only specified records and capabilities, not arbitrary side channels, value grounding, open-world complexity or recovery after irreversible error.
- Separate build issue, not changed here: Biber warns about keys in the generated global `\nocite` despite `make check` passing. For example, `book.blg`: `I didn't find a database entry for 'abel2021expressivity' (section 0)`. `scripts/generate_global_nocite.py` walks paper sources too; that entry belongs to the separate alignment-criteria bibliography.

## Key paths
`formal/AlignmentProofSpine/{Forgeability,SignatureAudit}.lean`, `appendices/appG-lean-proof-spine.tex` (`appi:sec:forgeability`).

## Commits
None. Existing predictions, site and draft work left separate.
