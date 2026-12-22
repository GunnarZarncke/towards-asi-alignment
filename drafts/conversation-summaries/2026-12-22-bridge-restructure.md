# 2026-12-22 — Bridge restructure

kind: correction
uptake: status

## Trigger
Author asked to revisit the admission rules in `docs/BRIDGES.md` and to carry out the small consistency steps of the restructure plan, with `SatisfiesInvariants` dropped, `MB4b` added if possible, the `Evidence.lean` axioms unnumbered, and a minimal use for `MB7d`.
Prompts: `939e236a-ce9b-45e1-9cfb-972214b190c2`, `4a311ea3-ea75-4d99-9045-b59564a60e48`, `28f4098e-6b90-4a86-b9fc-122830b62f98`

## Done
- content: Top theorem no longer assumes its own conclusion. `#print axioms` on `certified_class_safety_from_spine_and_bridges` lists `MB7a`, `MB7b`, `MB7c`, `MB9` and no other `MB*`. New routes: `certified_class_safety_from_bundle`, `certified_class_safety_from_audits`.
- correction: The hidden-route bound was modeled as a certificate plus a warrant. The old record had a free `Prop` field, so the bound held for every system. Making the token opaque left a warrant that still treated the bound as cheap evidence. `HiddenRouteBound` is now the audit result in `Core.lean`; `HiddenBIQBoundedSys A` means some calibrated audit reports a bound. The warrant is gone. The bundle and audit routes reach the bound through `MB7a` and `MB7b`, the same four bridges as the layer route.
- content: `MB4b` (`MB4bCrux`), `MB4UptakeWarrant`, and `MB4aLegitimacyWarrant` as hypotheses. `MB4a` theorem renamed `correctionIntegrity_path_legitimate`, old name kept as alias.
- content: `MB6a` is the gate and `MB6b` is recovery, with a two-way separation. `MB7d` consumer for composites in `Population.lean`.
- content: `SpineModel.lean` rewritten: interpreted bridge statements, independence from all other bridges and warrants, no constant antecedents.
- content: `docs/BRIDGES.md` rules revised: roles, refutable, non-circular, lands, letter rule, owned warrants, `Prop` form; gaps of existing rows recorded.
- content: Prose: Chapters 26, 42, 48; Appendices B, F, G; assumptions ledger; `formal/README.md`; cards (`MB4`, `MB4a`, `MB4b`, `MB6`, `MB7d`, overview); field registry; calculator notes for Markets 5 and 11 (no number or contract text changed). Chapter 48's layer list now includes `GroundingViable`.
- content: Graphs: overview, Spines III and IV, full dependency graph, field crux graph; PNGs regenerated.
- bookkeeping: `check_spine_model.py` also checks witness shape and `Owner:` lines. `AGENTS.md` roster mentions `MB4b`.
- bookkeeping: `lake build` → `Build completed successfully (2279 jobs).` `check_axiom_budget.py` → `Axiom budget check passed (162 theorems, no drift).` `check_spine_model.py` → `SpineModel check passed (17 independence witnesses, 5 consistency and separation theorems, 7 owned warrants).` `check_voice.py` → `Voice check passed (48 chapter files).` `make check` → exit 0. `./build.sh` → `Built dist/pdf/towards-superintelligence-alignment.pdf`. Site `npm run build` → `1283 page(s) built`.

## Decisions
- Author: drop `SatisfiesInvariants`; `Evidence.lean` axioms unnumbered; `MB4b` if possible; `MB7d` for populations.
- Author: keep the global `MB*` axioms as they are.
- Agent, for review: warrant owners live in docstrings, with no new registry fields; `MB4b` has no field-matrix column because no evidence is tagged to it.

## Open / next
- Author reviewed the restructure edits and called the remaining manuscript changes very minor. Grain manuscript calibration is still open for review.
- The match between `SpineModel` restatements and the `Core.lean` statements is by inspection.
- The PDF log has undefined-citation warnings for keys that `metadata/global-nocite.tex` pulls from `papers/alignment-criteria/`; unrelated to this change.

## Key paths
- `docs/BRIDGES.md`
- `drafts/plans/spine/bridge-restructure.md`
- `formal/AlignmentProofSpine/{Certification,Evidence,Population,SpineModel}.lean`

## Commits
- `17e7a6ced8` Split correction integrity by grain and restructure the certification bridges.
