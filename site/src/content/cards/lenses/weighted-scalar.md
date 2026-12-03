---
title: "Fixed-rate sum"
type: "lens"
status: "framework"
summary: "A criteria vector summed at fixed exchange rates. Fixed exchange rates cannot represent a hard floor."
related:
  - "lenses/criteria-vector"
  - "lenses/non-compensatory-constraint"
  - "lenses/lenses-and-frameworks"
  - "field-agendas/openai-lab"
  - "field-agendas/anthropic-lab"
external:
  - label: "LessWrong tag: Goodhart's Law"
    url: "https://www.lesswrong.com/w/goodhart-s-law"
---

**Role.** Target. Graph node `weighted_scalar`.

### Model

**Given.** A [criteria vector](/cards/lens/criteria-vector/) and a fixed exchange rate w_i on each coordinate. Each w_i is a positive finite number: how much of coordinate i one unit of score is worth.

**Rule.** Score = sum of (rate × coordinate). Maximize that score. Because each rate is finite, a large enough gain on one coordinate outweighs a loss on another, including a loss that a [non-compensatory constraint](/cards/lens/non-compensatory-constraint/) or an [attainable-utility floor](/cards/lens/au-floor/) would forbid.

**Leaves open.** The rates. No single finite list of rates represents a hard floor on every choice set.

> If a violation is non-compensatory, a sufficiently large but finite reward elsewhere must not purchase it.
>
> — Frames draft §4.2

Lean’s `no_finite_weights_represent_floor`: for every choice of strictly positive integer exchange rates there is a choice set where every optimum of the sum violates the floor. The real-valued version is expected to follow by the same argument but is not yet proven. Pulled back along the floor-coordinate maps, it gives the [deontic](/cards/lens/non-compensatory-constraint/)– and [AU-floor](/cards/lens/au-floor/)–scalar red edges for every such choice of rates (`deontic_no_finite_weights`, `nonobs_no_finite_weights`).
