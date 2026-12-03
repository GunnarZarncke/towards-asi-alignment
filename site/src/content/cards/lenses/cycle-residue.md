---
title: "Cycle residue"
type: "lens"
status: "framework"
summary: "The part of route value that survives on closed walks — reversibility and round trips."
related:
  - "lenses/additive-route-value"
  - "lenses/correction-relation"
  - "lenses/lenses-and-frameworks"
  - "field-agendas/miri"
external:
  - label: "LessWrong tag: Instrumental convergence"
    url: "https://www.lesswrong.com/w/instrumental-convergence"
---

**Role.** Target. Graph node `cycle`.

### Model

**Given.** The [route score](/cards/lens/additive-route-value/) of a walk, and the exact-potential part of that score (potential at the end minus potential at the start).

**Rule.** Residue = route score − exact part. On a loop the potential terms cancel, so a nonzero residue means the round trip itself scored. A bare [state utility](/cards/lens/state-utility/) gives every loop the same value unless the state stores the walk, which is the [record-carrying state](/cards/lens/record-carrying-state/).

**Leaves open.** Which loops should score high. Inside a [non-compensatory constraint](/cards/lens/non-compensatory-constraint/) the residue can still rank one walk above another when the endpoints match.

> This is useful for routes, reversibility, and round trips. It does not derive which transitions are good.
>
> — Frames draft §4.1

Cycle residue is what a [state utility](/cards/lens/state-utility/) cannot see unless the state carries a record of the walk. Inside a [deontic admissible region](/cards/lens/non-compensatory-constraint/) it can still rank learning above rewiring even when endpoints match.

It composes with [correction](/cards/lens/correction-relation/) as “route residue inside the region,” not as a second top-level target.
