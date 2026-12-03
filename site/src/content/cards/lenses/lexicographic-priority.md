---
title: "Lexicographic priority"
type: "lens"
status: "framework"
summary: "A strict priority order on a criteria vector, not a finite exchange rate."
related:
  - "lenses/criteria-vector"
  - "lenses/weighted-scalar"
  - "lenses/lenses-and-frameworks"
external:
  - label: "LessWrong tag: Utility functions"
    url: "https://www.lesswrong.com/w/utility-functions"
---

**Role.** Target. Graph node `lex`.

### Model

**Given.** The same [criteria vector](/cards/lens/criteria-vector/), plus a strict order of its coordinates (first, second, and so on).

**Rule.** Compare the first coordinate. Only if those values tie, compare the second, and so on. A gain on a later coordinate never outweighs a loss on an earlier one. Under a [fixed-rate sum](/cards/lens/weighted-scalar/) a large later gain can buy an earlier loss; this rule refuses that purchase. An optimum under this order is still Pareto on the vector.

**Leaves open.** The priority order. The coordinates are still task or stakeholder scores, not a correction certificate.

> Fixed exchange rates do not represent a lexicographic priority: a large enough gain on a lower coordinate can outweigh any fixed rate.
>
> — Frames relations note

Lex specializes the [criteria vector](/cards/lens/criteria-vector/) problem by imposing priority rather than by projecting. It is still a target on task/stakeholder coordinates, not a [correction certificate](/cards/concept/correction-channel-integrity/).
