# Bridges: create, refactor, and keep prose in sync

Maintainer guidance for numbered `MB*` bridges and the surfaces that cite them. Inventory of what Lean currently declares: [`formal/README.md`](../formal/README.md). Field map: [`appendices/appB-bridge-crosswalk.tex`](../appendices/appB-bridge-crosswalk.tex).

This file records **current practice**. Open proposal is [`drafts/plans/spine/spine.md`](../drafts/plans/spine/spine.md) (2.0).

---

## What a bridge is

A **bridge** is a named empirical or philosophical implication the argument uses and Lean does not prove. The public roster is `MB1`–`MB11`, including `MB4a` and `MB4b`. Appendix B maps that roster, and the manuscript `A-*` boxes, onto standing field problems.

### Roles

Every arrow in the argument has one of four roles. The role says what evidence could support it and what would refute it.

| Role | Shape | Examples |
|------|-------|----------|
| **Warrant** | evidence about a system ⇒ a predicate of that system | `MB1`, `MB9`, `MB4b`, every `*_soundness` axiom in `Evidence.lean` |
| **Step** | predicates ⇒ a further predicate, no new evidence | `MB7b`, `MB7c`, `MB7d` |
| **Transfer** | a predicate survives a change of system, substrate, or population | `MB3`, `MB5`, `MB6a`, `MB6b` |
| **Closure** | a finished case and a tolerance ⇒ a verdict about harm | `MB10`, `MB11` |

A certification argument reads in that order: warrants establish the layers, steps combine them, transfers carry them across change, a closure turns the case into a verdict. A step whose antecedent is really evidence should be restated as a warrant.

### Kinds

| Kind | Lean shape | Public number? |
|------|------------|----------------|
| Live bridge | `axiom MB*`, or a `*Crux` `Prop` a theorem takes as a hypothesis (`MB2Crux`, `MB4bCrux`, `MB6aPopulationCrux`) | Yes |
| Became a theorem | Theorem under a content name, plus an `alias` with the old `MB*` name so citations resolve (`MB4a` → `correctionIntegrity_path_legitimate`) | Number stays; status is theorem |
| Gravestone | Axiom kept so an old instance still compiles, or a retired card (`MB8`; system-typed `MB6a`/`MB6b`) | Number stays; not on the live path |
| Owned warrant | Unnumbered soundness axiom (`boundary_cert_soundness`, …) or warrant hypothesis (`MB4UptakeWarrant`) | No; its docstring names the owning row |
| Convention or vote | `S07`, `S10`, `WithinDeploymentRiskTolerance` | No |
| Sub-obligation | Typed inside an existing row (bearer admission inside `MB3`; U-17) | No |

Only bridges carry an `MB*` name. A theorem gets a content name.

A bridge is never hidden inside a definition. Check the theorem signature for explicit hypotheses and `#print axioms` for global ones.

---

## Do not add a numbered bridge without a reason

A new `MB*` number, letter, or global bridge axiom is an author decision. Default: keep the claim on an existing row, as a field-local model, or as an unnumbered warrant owned by an existing row.

### Admission

Add a number only when **all** of the following hold:

1. **Named implication, with a role.** Object, antecedent, and consequent are stated, and the arrow has one of the four roles. What is held fixed (system, population, handle set, capability threshold) is stated too. A bare predicate is vocabulary. A tolerance is a vote.
2. **Still open.** The implication does not follow from the definitions, or from existing rows together. If it becomes provable, keep the number and mark the Lean status as a theorem.
3. **Refutable.** A model makes the antecedent true and the consequent false while the other rows hold. A constant antecedent does not count. `Defeaters.lean` names the failure in words a reviewer could check.
4. **Non-circular.** The antecedent does not contain the conclusion, and does not have a free `Prop` field that a caller could fill with `True`. Evidence is an opaque predicate or a parameter of the theorem.
5. **Distinct conclusion.** The book adopts a conclusion no existing row already represents. Precedent: misspecification stayed on `MB1`/`MB9`; regret stayed a side channel; logical induction stayed exclude-by-reference. Live short form: [`drafts/plans/field/field.md`](../drafts/plans/field/field.md).
6. **It lands.** A named theorem reads the conclusion at the type the bridge produces, and a manuscript or certification claim uses that theorem. Field-local Lean, a market, or a matrix cell is not enough.

**A letter instead of a number.** Split a row only when the parts can fail separately: a model where the first holds and the second fails, and one the other way round. Otherwise it stays one row. `MB4a`/`MB4b` and `MB6a`/`MB6b` have such pairs (`legitimacy_and_coverage_separate`, `gate_and_recovery_separate` in `SpineModel.lean`).

**Form.** Use a `Prop` hypothesis for a new bridge. Do not add a global `axiom`. The existing global `MB*` axioms stay.

**Owned warrants.** Every soundness axiom in `Evidence.lean` has an `Owner:` line naming the row whose empirical question it asks for one certificate. `check_spine_model.py` enforces this. A warrant that fits no row is a candidate bridge and goes through the list above.

A new bridge ships with: defeater, independence witness, axiom-ledger entry for the theorem that uses it, `formal/README.md` / Appendix G / Appendix B documentation, graph node, and card. It gets a field-matrix column only when evidence rows exist for it; otherwise set `matrixColumn: false` in the field registry.

### How the current rows stand

These rows predate the list and keep their numbers. The gaps are recorded so nobody reads the roster as uniform.

| Row | Gap |
|-----|-----|
| `MB1`, `MB5` | The certification theorem takes the layer as a hypothesis or through an owned warrant, so the numbered axiom itself does not land there. |
| `MB2`, `MB3` | They land in the bundle and bearer chapters. Certification reads the transport layers through owned warrants. |
| `MB4` | The numbered axiom concerns handles across an update. Its evidence-side use is `MB4UptakeWarrant`. |
| `MB6a`, `MB6b`, `MB7d` | They land in `Population.lean`, outside single-system certification. |
| `MB10`, `MB11` | Closures. They land after certification and are not in its footprint. |

---

## Refactor an existing bridge

Numbers are permanent. Never reuse a number or give it a new claim. A retired row keeps a gravestone because the numbers are externally visible (cards, markets, matrix, quiz). Theorems that are not `MB*` names may be deprecated silently. Before removing a cited name, grep `\leanid{`, `leanAxiom`, `metadata/lean-checks/`, and `context/lean_graph_node_aliases.json`.

---

## Keep Lean and prose in sync

A bridge change is unfinished while any citing surface still describes the old status. Update the surfaces the change actually touches, in the same pass.

**Lean and guards**

- Matching `formal/AlignmentProofSpine/*.lean` module; docstring states live / theorem / gravestone.
- `formal/axiom-ledger.json` via `python3 formal/scripts/check_axiom_budget.py --update` after an intentional footprint change.
- `SpineModel.lean` independence list and `formal/scripts/check_spine_model.py` (also checks `Owner:` lines in `Evidence.lean`).
- `Defeaters.lean` signal for the failure mode.
- `context/lean_graph_node_aliases.json` when a declaration behind a graph node is renamed.
- Graphs under `context/lean_proof_graphs/` and `context/lean_proof_dependency_graph.dot`; regenerate book PNGs if the figure changed.

**Manuscript**

- Claim strength matches Lean: **proof**, **counterexample**, or **bridge**. Do not write that Lean proves ASI alignment. A `{bridge}` tag names an unpaid inference; it is not extra evidence.
- Home-chapter `\leanspine{bridge}{MBn}` once, after the Chapter 10 genus. Before Chapter 10: `A-*` boxes only, no `MB*` IDs. Assembly ranges in Chapters 42 / 48 are composition cites. Home-chapter table: [`drafts/plans/attic/bridge-first-use.md`](../drafts/plans/attic/bridge-first-use.md).
- Appendix G assumption / theorem text, axiom-budget table, defeaters section.
- Appendix B crosswalk row. Extend that crosswalk rather than inventing a per-chapter field comparison.
- Home-chapter prose and any `{leanbox}` that states the old status.
- `metadata/assumptions-ledger.md` when the Lean assumption list changes.

**Cards, field map, site**

- [`metadata/bridges.yml`](../metadata/bridges.yml) (`status`, summary, `bookMove`) and the body under `metadata/concepts/bodies/`.
- [`reference/field-agendas/data/bridges.yml`](../reference/field-agendas/data/bridges.yml) (`leanAxiom`, noun, crux). Keep titles aligned with `metadata/bridges.yml`.
- `cd site && npm run sync:bridges` (and `sync:field-agendas` / `sync:bridge-graph` when those inputs change).
- Quiz bank: at least two questions per public bridge column (`docs/MAINTAINER.md` § Quiz bank).

**Predictions, if the market tests that crux**

- Notes in `metadata/predictions.yml` may change. Published contract text does not, unless the author asks.
- A market YES is evidence about that contract, not a bridge discharge.
- Calculator / `metadata/safety-case-model.yml` only when the route that reads the bridge changes.

**Experiments**

- Cite recorded findings and honor negatives. Toy or backtest support is tentative and partial.

If prose and spine diverge and the task is not a formal pass: note the gap in the session log and `metadata/TODO.md`. Change Lean only when the task includes formal work.

---

## Verification

```bash
cd formal && lake build
python3 formal/scripts/check_axiom_budget.py
python3 formal/scripts/check_spine_model.py
./formal/check.sh --no-build    # after lake build
make check
./build.sh                      # if manuscript or appendix text changed
cd site && npm run sync:bridges # if cards changed
```

`#print axioms` on each headline theorem the change can affect. Quote the checker’s result line in the session log.

