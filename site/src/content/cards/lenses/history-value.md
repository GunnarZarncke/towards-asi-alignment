---
title: "History / trajectory value"
type: "lens"
status: "framework"
summary: "A preference or score on whole paths, not on a snapshot state."
related:
  - "static-target-trap"
  - "value-change-vs-corruption"
  - "lenses/lenses-and-frameworks"
  - "field-agendas/christiano-lineage"
  - "field-agendas/miri"
external:
  - label: "LessWrong tag: Decision theory"
    url: "https://www.lesswrong.com/w/decision-theory"
---

**Role.** Target. Graph node `hist`.

### Model

**Given.** A path: the sequence of states and actions from a start, written (s0, a0, s1, …), where s is a state and a is an action. A preference that ranks two such paths.

**Rule.** One path ranks above another when the preference says so. Two paths that finish in the same state can still rank differently, because the steps between are part of what is ranked. A [state utility](/cards/lens/state-utility/) ranks the snapshot alone. Storing the path inside an enlarged snapshot is the [record-carrying state](/cards/lens/record-carrying-state/).

**Leaves open.** Which paths the preference ranks higher. The preference is an input.

> A utility or preference over h=(s₀,a₀,s₁,…) represents delayed and path-dependent value directly. A pathwise safety predicate is different.
>
> — Frames draft §4.1

A history-valued lens scores the sequence `(s₀, a₀, s₁, …)`. Two deployments can share an endpoint and still differ if manipulation, dissent removal, or withheld evidence is visible in the history.

Encoding a finite history into a [record-carrying state](/cards/lens/record-carrying-state/) is always available in principle. The cost is compactness, locality, observability, or stationarity — not a proof that the snapshot object was already enough.
