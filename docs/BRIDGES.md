# Bridges: create, refactor, and keep prose in sync

Maintainer guidance for numbered `MB*` bridges and the surfaces that cite them. Inventory of what Lean currently declares: [`formal/README.md`](../formal/README.md). Field map: [`appendices/appB-bridge-crosswalk.tex`](../appendices/appB-bridge-crosswalk.tex).

This file records **current practice**. Open proposal is [`drafts/plans/spine/spine.md`](../drafts/plans/spine/spine.md) (2.0).

---

## What a bridge is

A **bridge** is a named empirical or philosophical implication the argument uses and Lean does not prove. The public roster is `MB1`–`MB11`, including `MB4a`. Appendix B maps that roster, and the manuscript `A-*` boxes, onto standing field problems.

Reader-facing `A-*` keys are a different list. Construction (`AlignmentTarget`, `ConstructionCrux`) is a different interface. Certificate tokens and eval-soundness adapters in `Evidence.lean` are empirical and unnumbered.

| Kind | Lean shape | Public number? |
|------|------------|----------------|
| Live bridge | `axiom MB*`, or a `*Crux` `Prop` a theorem takes as a hypothesis (`MB2Crux`) | Yes |
| Became a theorem | `theorem` that keeps the old name so citations resolve (`MB4a`) | Number stays; status is theorem |
| Gravestone | Axiom kept so an old instance still compiles, or a retired card (`MB8`; system-typed `MB6a`/`MB6b`) | Number stays; not on the live path |
| Adapter | Unnumbered soundness axiom (`boundary_cert_soundness`, …) | No |
| Convention or vote | `S07`, `S10`, `WithinDeploymentRiskTolerance` | No |
| Sub-obligation | Typed inside an existing row (bearer admission inside `MB3`; U-17) | No |

A bridge is never hidden inside a definition. Check the theorem signature for explicit hypotheses and `#print axioms` for global ones.

---

## Do not add a numbered bridge without a reason

A new `MB*` number, letter, or global bridge axiom is an author decision. Default: keep the claim on an existing row, as a field-local model, or as an unnumbered adapter.

Add a number only when **all** of the following hold:

1. **Named implication.** Object, antecedent, and consequent are stated. A bare predicate is vocabulary. A tolerance is a vote.
2. **Still open.** The implication does not follow from the definitions. If it becomes provable, keep the number and mark the Lean status as a theorem.
3. **Distinct conclusion.** The book adopts a conclusion no existing row already represents. Precedent: misspecification stayed on `MB1`/`MB9`; regret stayed a side channel; logical induction stayed exclude-by-reference. Live short form: [`drafts/plans/field/field.md`](../drafts/plans/field/field.md).
4. **A manuscript or certification claim consumes it.** Field-local Lean, a market, or a matrix cell is not enough. Promote only when a book claim actually uses the evidence.

If a future pass accepts a new bridge, it should add: defeater, independence witness, axiom-ledger entry, `formal/README.md` / Appendix G / Appendix B documentation, graph node, card, and field-matrix column if the public roster grows.

Prefer a `Prop` hypothesis or an unnumbered adapter over a new global `axiom`.

---

## Refactor an existing bridge

Numbers are permanent. Never reuse a number or give it a new claim. A retired row keeps a gravestone because the numbers are externally visible (cards, markets, matrix, quiz). Theorems that are not `MB*` names may be deprecated silently. Before removing a cited name, grep `\leanid{`, `leanAxiom`, `metadata/lean-checks/`, and `context/lean_graph_node_aliases.json`.

---

## Keep Lean and prose in sync

A bridge change is unfinished while any citing surface still describes the old status. Update the surfaces the change actually touches, in the same pass.

**Lean and guards**

- Matching `formal/AlignmentProofSpine/*.lean` module; docstring states live / theorem / gravestone.
- `formal/axiom-ledger.json` via `python3 formal/scripts/check_axiom_budget.py --update` after an intentional footprint change.
- `SpineModel.lean` independence list and `formal/scripts/check_spine_model.py`.
- `Defeaters.lean` signal for the failure mode.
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

