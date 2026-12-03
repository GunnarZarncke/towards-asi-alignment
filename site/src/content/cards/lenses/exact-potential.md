---
title: "Exact potential summand"
type: "lens"
status: "framework"
summary: "The part of an additive route score that depends only on endpoints."
related:
  - "lenses/additive-route-value"
  - "lenses/state-utility"
  - "lenses/lenses-and-frameworks"
external:
  - label: "LessWrong tag: Utility functions"
    url: "https://www.lesswrong.com/w/utility-functions"
---

**Role.** Target. Graph node `exact`.

### Model

**Given.** A number Φ on each state, called the potential. (Φ is only a name for that table of numbers.)

**Rule.** Score a step from state s to state s′ by Φ(s′) − Φ(s): the potential after the step, minus the potential before it. Any loop sums to zero, because each increase is paid back on the way around. This is the part of [route value](/cards/lens/additive-route-value/) that a [state utility](/cards/lens/state-utility/) can already see.

**Leaves open.** Whether endpoints were the object someone intended. Exactness is a fact about this scoring rule.

> If every state is reachable from a fixed start, path worth depends only on the final state exactly when r is an exact potential: each edge scores the utility of its target minus the utility of its source.
>
> — Frames relations note

If an edge score is a gradient of a state potential, every closed walk sums to zero. That is why [state utility](/cards/lens/state-utility/) and [cycle residue](/cards/lens/cycle-residue/) conflict on round trips: see the red edge in Lean (`stateCycleIncompat`).

Exactness is a representation fact about a particular reward, not a claim that endpoints were the intended moral object.
