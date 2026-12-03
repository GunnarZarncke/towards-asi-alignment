---
title: "Control protocol"
type: "lens"
status: "framework"
summary: "Monitors and safety rates around an untrusted model under intentional subversion — not a moral target."
related:
  - "subsumption-deployment-gate"
  - "mb7-hidden-capability-and-access"
  - "lenses/safety-case"
  - "lenses/lenses-and-frameworks"
  - "field-agendas/redwood-research"
  - "field-agendas/google-deepmind-safety"
external:
  - label: "LessWrong tag: AI control"
    url: "https://www.lesswrong.com/w/ai-control"
  - label: "Dietz et al. — Split Personality Training (2026)"
    url: "https://www.lesswrong.com/posts/og7km7vmJ6Ktay9Ds/split-personality-training-revealing-latent-knowledge-1"
---

**Role.** Protocol. Graph node `control`.

### Model

**Given.** An untrusted model; a threat model in which that model may deliberately subvert the deployment; and the monitors and vetoes placed around it.

**Rule.** The protocol's result is a safety rate, or a pass or fail, under that threat model: how often the monitors and vetoes stop the action the threat model calls bad. The rate is evidence about the protocol. It is one leaf of a [safety case](/cards/lens/safety-case/). The moral target, when the case has one, is a separate object, such as the [correction relation](/cards/lens/correction-relation/).

**Leaves open.** The threat model and the monitor. A different story about subversion is a different claim.

> AI Control studies protocols around untrusted models under intentional-subversion threat models. Its monitor games and safety rates are protocol evidence. They do not supply a moral target.
>
> — Frames draft §4.9 (Greenblatt et al. 2024)

A protocol family for deployment when the objective is untrusted. It composes as a leaf of a [safety case](/cards/lens/safety-case/). It does not replace the [correction relation](/cards/lens/correction-relation/).

Example: [Split Personality Training](https://www.lesswrong.com/posts/og7km7vmJ6Ktay9Ds/split-personality-training-revealing-latent-knowledge-1) (Dietz et al., 2026) adds a non-influencing “honest persona” that reviews the main reply from shared activations—monitor-style evidence on misalignment, not a replacement for correction.
