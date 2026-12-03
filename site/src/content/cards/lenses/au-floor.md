---
title: "Human AU landscape — on–off floor"
type: "lens"
status: "framework"
summary: "Pointwise: turning the AI on must not drop a human’s attainable value for any goal in a stated set."
related:
  - "subsumption-low-impact"
  - "lenses/au-penalty"
  - "lenses/human-power"
  - "lenses/lenses-and-frameworks"
  - "field-agendas/chai-russell"
external:
  - label: "LessWrong tag: Low impact"
    url: "https://www.lesswrong.com/w/low-impact"
---

**Role.** Constraint. Graph node `au_floor`.

### Model

**Given.** A set G of goals; a human whose attainable value is measured; a baseline (the system off, or another baseline named in the claim); a horizon; and a model of how the human acts.

**Rule.** Turning the system on is allowed only when, for every goal g in G, the human's attainable value for g is at least as high as under the baseline. The comparison is pointwise: one listed goal cannot be spent to raise another. A [fixed-rate sum](/cards/lens/weighted-scalar/) that permits that trade fails the floor.

**Leaves open.** G, the baseline, the horizon, and the model of the human. Meeting the floor is a different claim from keeping a [correction](/cards/lens/correction-relation/) channel.

> An AI can empower a human without permitting policy modification, while a corrigible AI can cause harm until it is corrected.
>
> — Frames draft §2.4 (Turner 2020 non-obstruction)

Non-obstruction is human-indexed and pointwise across a goal set. It still depends on that set, the baseline, the horizon, and the human policy model. Spending one listed goal to raise another violates the floor; a [fixed-rate sum](/cards/lens/weighted-scalar/) that permits the trade is the red edge `nonobsScalarIncompat`.
