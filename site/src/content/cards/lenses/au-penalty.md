---
title: "Human AU landscape — soft penalty (AUP)"
type: "lens"
status: "framework"
summary: "Penalize movement of attainable auxiliary values while keeping a primary objective."
related:
  - "subsumption-low-impact"
  - "lenses/au-floor"
  - "lenses/lenses-and-frameworks"
  - "field-agendas/chai-russell"
external:
  - label: "LessWrong: Attainable Utility Preservation"
    url: "https://www.lesswrong.com/posts/4J4TA2ZF3wmSxhxuc/attainable-utility-preservation-empirical-results"
---

**Role.** Constraint. Graph node `au_penalty`.

### Model

**Given.** A primary reward; a list of auxiliary goals, each with an attainable value (how well that goal can still be pursued after the action); and a penalty weight λ, a positive number saying how hard to punish movement of those attainable values.

**Rule.** Reward of an action = primary reward − λ × (how far the attainable auxiliary values move). This is the same landscape as the [on–off floor](/cards/lens/au-floor/), with a penalty instead of a pass or fail. The auxiliary list is not automatically a list of human goals. Keeping their peaks does not name a particular human option or a [correction](/cards/lens/correction-relation/) handle.

**Leaves open.** The auxiliary list, λ, and the horizon over which "attainable" is computed.

> If that change precludes optimization of the correctly specified reward function, then correction is futile. … we introduce an approach that balances optimization of the primary reward function with preservation of the ability to optimize auxiliary reward functions.
>
> — Turner, Hadfield-Menell, and Tadepalli, Conservative Agency via AUP (abstract)

AUP’s auxiliaries are not intrinsically human-indexed. Preserving their maxima does not guarantee a particular human option or [correction](/cards/lens/correction-relation/) handle. It composes with [non-obstruction](/cards/lens/au-floor/) as the same landscape family: soft penalty, then on–off floor.
