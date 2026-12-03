---
title: "Robust invariance"
type: "lens"
status: "framework"
summary: "The same geometry as viability, with ∀ disturbance in a named class."
related:
  - "lenses/existential-viability"
  - "lenses/correction-relation"
  - "certification-under-manipulation"
  - "lenses/lenses-and-frameworks"
  - "field-agendas/davidad-guaranteed-safe-ai-gsai"
external:
  - label: "LessWrong tag: AI robustness"
    url: "https://www.lesswrong.com/w/ai-robustness"
---

**Role.** Guarantee. Graph node `robust`.

### Model

**Given.** The same dynamics and the same supplied set K as [existential viability](/cards/lens/existential-viability/), plus a named class D of disturbances. A disturbance is an input the claim promises to withstand: model error, an adversary, a shock. Each member of D is listed or characterized in the claim. A robustness sentence with no class is not this lens.

**Rule.** There is a control π such that for every disturbance d in D and every time t, the state under that control and that disturbance stays in K. In symbols, after that sentence: there exists π such that for all d in D and all t, the state at t under π and d is in K. When the quiet case (no extra shock) is itself a member of D, this implies viability. Viability does not imply this: a control that works on one course can fail on another d in D.

A correction is an external input too. If that input is placed in D, and the correction aims at a state outside K, the invariance claim and the [correction](/cards/lens/correction-relation/) claim cannot both hold, because staying in K under every d forbids the step that leaves K. Both claims hold together when correction inputs are kept out of D, and when the system does not get to decide which inputs count as corrections.

**Leaves open.** The class D, and whether K is a good set. Invariance of a fully captured K is lock-in under the same rule.

> Compare ∃π ∀t: X_t^π ∈ K with ∀d∈D ∀t: X_t^{π,d} ∈ K. They support different deployment conclusions.
>
> — Frames draft §3.2

Purple edge: strengthens ∃ control to ∀ disturbance. Lean (`robust_strengthens_viable`, `viable_not_robust`): a robust control is [viable](/cards/lens/existential-viability/) when the nominal disturbance is in the class, and not conversely. Red edge with [correction](/cards/lens/correction-relation/): if correction inputs sit in the disturbance class and the target lies outside K, both cannot hold (`robustCorrectionIncompat`). Exempting corrections from the class is the boundary where both can hold.
