---
title: "Criteria vector"
type: "lens"
status: "framework"
summary: "A Pareto / multi-objective vector of task, cost, or stakeholder coordinates — not a CCI certificate."
related:
  - "lenses/weighted-scalar"
  - "correction-channel-integrity"
  - "lenses/lenses-and-frameworks"
  - "field-agendas/mai-cip-institutional-alignment"
external:
  - label: "LessWrong tag: Goodhart's Law"
    url: "https://www.lesswrong.com/w/goodhart-s-law"
---

**Role.** Target. Graph node `criteria_vector`.

### Model

**Given.** Several coordinates on each option — task score, cost, stakeholder scores — written as a vector v.

**Rule.** Option A beats option B in the Pareto sense when A is at least as high on every coordinate and strictly higher on one. The vector does not pick a weighted sum, a bargain, or a lexicographic order. Those are further rules: a [fixed-rate sum](/cards/lens/weighted-scalar/) and a [lexicographic priority](/cards/lens/lexicographic-priority/). A [correction-channel profile](/cards/concept/correction-channel-integrity/) is a different vector; a stakeholder vector is not that certificate.

**Leaves open.** Which coordinates are on the vector, and which point on the Pareto front is chosen.

> A vector does not choose its scalarization, Pareto solution, bargaining rule, or lexicographic order.
>
> — Frames draft §4.2 (Roijers et al. 2013)

Whether a Pareto objective clashes with a correction floor depends on the coordinates. With the floor coordinate inside the vector, Pareto never excludes the floor but does not require it (`pareto_with_floor_coordinate_meets_floor`, `pareto_does_not_entail_floor`). On task coordinates only, it excludes the floor wherever every admissible option is task-dominated (`vectorCCIIncompat`). Do not call a stakeholder vector a [CCI](/cards/concept/correction-channel-integrity/) score.
