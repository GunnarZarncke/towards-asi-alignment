---
title: "Additive route value"
type: "lens"
status: "framework"
summary: "An edge score summed along a walk: what was done, not only where you arrived."
related:
  - "subsumption-low-impact"
  - "lenses/exact-potential"
  - "lenses/cycle-residue"
  - "lenses/lenses-and-frameworks"
  - "field-agendas/chai-russell"
external:
  - label: "LessWrong tag: Reward functions"
    url: "https://www.lesswrong.com/w/reward-functions"
  - label: "Dietz — Deliberative Credit Assignment (2025)"
    url: "https://www.lesswrong.com/posts/ucJv7ZJEwtQwAq9yu/deliberative-credit-assignment-dca-making-faithful-reasoning"
---

**Role.** Target. Graph node `route`.

### Model

**Given.** A number on each transition, called r(from-state, action, to-state).

**Rule.** The score of a walk is the sum of r along its steps. Two walks that arrive at the same state can score differently when their steps differ. Split that sum into an [exact potential](/cards/lens/exact-potential/), which depends only on the endpoints, and a [cycle residue](/cards/lens/cycle-residue/), which is what remains on a round trip.

**Leaves open.** Which transitions deserve a high r.

> Discounted potential-based reward shaping, F(s,a,s′)=γΦ(s′)−Φ(s), preserves optimal policies under its stated assumptions [Ng, Harada, and Russell 1999]; that invariance is not identity of edge values, trajectory returns, or every bounded-rational learning process.
>
> — Frames draft §4.1

Route value is a function of transitions. It is the parent of the [exact-potential](/cards/lens/exact-potential/) summand (endpoint-only) and the [cycle residue](/cards/lens/cycle-residue/) (round trips matter).

A matched-endpoint pair — learning versus rewiring a judge to the same later verdict — is invisible to a [state score](/cards/lens/state-utility/) that stores only the verdict, and visible here if the two edges are labeled differently.

Example: [Deliberative Credit Assignment](https://www.lesswrong.com/posts/ucJv7ZJEwtQwAq9yu/deliberative-credit-assignment-dca-making-faithful-reasoning) (Dietz, 2025) redistributes fixed task reward across visible chain-of-thought steps judged by external reviewers—a route-shaped training signal that does not by itself fix the endpoint objective.
