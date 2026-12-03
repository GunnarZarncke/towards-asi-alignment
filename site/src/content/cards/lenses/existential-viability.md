---
title: "Existential viability"
type: "lens"
status: "framework"
summary: "There exists an admissible control keeping trajectories in a supplied set K."
related:
  - "deployment-gate"
  - "lenses/robust-invariance"
  - "lenses/correction-relation"
  - "lenses/lenses-and-frameworks"
  - "field-agendas/davidad-guaranteed-safe-ai-gsai"
external:
  - label: "LessWrong tag: Control theory"
    url: "https://www.lesswrong.com/w/control-theory"
---

**Role.** Guarantee. Graph node `viable`.

### Model

**Given.** Dynamics (the rule for how the state moves); a set K of states called acceptable; and a set of admissible controls (steering actions the claim allows). K is an input. On this map K is usually the set of states in which the [correction relation](/cards/lens/correction-relation/) still holds. This lens does not choose that reading.

**Rule.** A starting state is viable when there is at least one admissible control such that every later state under that control lies in K. After those words, the same claim in symbols is: there exists a control π such that for every time t, the state at t under π is in K. "At least one control" means some steering stays in K. The claim that every disturbance in a named class stays in K is [robust invariance](/cards/lens/robust-invariance/).

**Leaves open.** Whether K is a good set. The same rule holds for a captured equilibrium when some control stays there.

> For a constraint set K, the viability kernel contains initial states from which at least one admissible continuation remains in K.
>
> — Frames draft §4.6 (Aubin 1990; Aubin, Bayen, and Saint-Pierre 2011)

Viability is content-neutral. It can preserve a correction-supporting region or a captured equilibrium. TSA uses it as the **shape** of the guarantee, not as a second object: K is supplied by the [correction](/cards/lens/correction-relation/) reading.
