---
title: "State utility"
type: "lens"
status: "framework"
summary: "A scalar order or welfare score on snapshots. Adequate only if the state already carries what matters."
related:
  - "static-target-trap"
  - "pointing-problem"
  - "outer-alignment"
  - "lenses/lenses-and-frameworks"
  - "field-agendas/chai-russell"
  - "field-agendas/miri"
  - "field-agendas/openai-lab"
external:
  - label: "LessWrong tag: Expected utility formalism"
    url: "https://www.lesswrong.com/w/expected-utility-formalism"
  - label: "Nayebi — Intrinsic Barriers and Practical Pathways (2025)"
    url: "https://arxiv.org/abs/2502.05934"
---

**Role.** Target. Graph node `state`.

### Model

**Given.** A number U on each snapshot. Snapshot means the state with no memory of how it was reached.

**Rule.** Prefer the snapshot with the higher U. At a maximum, a move to a strictly lower U is refused; a move that ties the maximum is accepted. U has no extra term for keeping a [correction](/cards/lens/correction-relation/) channel, so the maximum does not prefer to keep the channel. A per-step reward summed along a path is [route value](/cards/lens/additive-route-value/); the best value of that sum, as a function of the starting snapshot, is a state utility.

**Leaves open.** Whether the snapshot already stores everything that matters. If the path has to be stored, the object is a [record-carrying state](/cards/lens/record-carrying-state/).

> State value is adequate when the state carries all normatively relevant information. It is not adequate merely because an implementation calls its representation a state.
>
> — Frames draft §4.1

This is the default welfare object. In RL, the per-step state reward summed along a path is a [route value](/cards/lens/additive-route-value/), not this (`markov_reward_not_state_utility`); its optimal value function is a state utility, and that is where Omohundro-style instrumental arguments meet [correction](/cards/lens/correction-relation/). *State* means the bare state, with no record of how it was reached; adding the record gives the [record-carrying state](/cards/lens/record-carrying-state/) lens, where round trips can have value.

Fixed *U* is incompatible with correction only for updates that make the agent pick an outcome *U* ranks strictly lower — not for every change of *U*. At its optimum it accepts a correction only if the target ties the optimum, and it never prefers keeping the channel (`soares_button_neutrality_iff`). That is the red edge `stateCorrectionIncompat`, not “utility hates all revision.” It holds by the choice of situation class; what correction endorses is not modeled.

[Nayebi (2025)](https://arxiv.org/abs/2502.05934) treats alignment as agreement on scalar state scores: N agents must match posterior expectations on each of M objectives to within a tolerance ε, with probability at least 1−δ. Large M or N forces a communication cost no amount of rationality removes, and finite samples of a large state space leave rare high-loss states under-covered. Those bounds are not in the Lean scores cluster yet.
