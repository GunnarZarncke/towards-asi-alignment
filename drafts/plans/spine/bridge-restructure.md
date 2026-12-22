# Bridge restructure

Status: **steps now implemented** (2026-12-22). What is left belongs to Lean 2.0. Live rules: [`docs/BRIDGES.md`](../../../docs/BRIDGES.md). Log: [`2026-12-22-bridge-restructure.md`](../../conversation-summaries/2026-12-22-bridge-restructure.md).

Lane: Spine. Follows [`correction-integrity-grain.md`](correction-integrity-grain.md). Feeds the 2.0 bullet in [`spine.md`](spine.md) and [`../construct/embedded-v2.md`](../construct/embedded-v2.md).

## Decided

- **D1.** `SatisfiesInvariants` is dropped. The top theorem had assumed its own layered conclusion under that name.
- **D2.** `MB4b` (path coverage) is a row. It enters as a hypothesis. It does not follow from `MB1` plus `MB7b`, and it separates from `MB4a` both ways.
- **D3.** The `Evidence.lean` axioms stay unnumbered. Each names an owning row in its docstring; `check_spine_model.py` enforces it. No registry fields were added, because the docstring is the single source.
- **D5.** `MB7d` has a population consumer (`coupled_integrity_of_mb7d`).
- **D4.** Keep the global `MB*` axioms as they are.

## Left for 2.0

- **V1 Make rows land.** Add a `System` → `Boundary` link so `MB1` reaches `BoundaryAligned`. Separate the unary "aligned" predicates from the binary "transport" ones so `MB3` and `MB5` connect. Decide whether the case should read `PreservesCorrectionOperator`, which would put the `MB4` step on the path.
- **V2 Join the four spine exports.** Drop `DirectLayerEvidence` and `BridgeDerivedLayerEvidence`. Easier after V1.
- **V3 Context, one row at a time.** `MB6` with `Environment`, then `MB11` as `SafeIn`.
- **V4 Real gates.** `AdversariallyVerifiableUpTo` as an antecedent of `MB7b` and `MB7c`, with `MB1` as a candidate. `MB6b` leaves the G2 list; its system-typed form is a gravestone.
