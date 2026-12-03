---
title: "Act approval score"
type: "lens"
status: "framework"
summary: "One judge, one proposed act. Training a predictor is implementation, not the target."
related:
  - "subsumption-debate"
  - "lenses/correction-relation"
  - "mb4-correction-legitimacy"
  - "lenses/lenses-and-frameworks"
  - "field-agendas/christiano-lineage"
  - "field-agendas/openai-lab"
  - "field-agendas/arc-alignment-research-center"
external:
  - label: "LessWrong tag: Approval-directed agents"
    url: "https://www.lesswrong.com/w/approval-directed-agents"
---

**Role.** Protocol. Graph node `approval`.

### Model

**Given.** One proposed act and one judge, called the overseer.

**Rule.** The score of the act is the approval the overseer expects to give after reflecting on that act. The object is this score. Training a model to predict the score is an implementation of the object. The score can reject an act when the overseer can see how the act was produced. It is one step of [route value](/cards/lens/additive-route-value/). It does not by itself keep the next judge, or the [correction](/cards/lens/correction-relation/) channel, in place.

**Leaves open.** Who the overseer is, and whether later acts keep that overseer.

> Christiano's canonical proposal evaluates a proposed act by the overseer's expected reflective approval; training an approval predictor is the implementation, not the target.
>
> — Frames draft §4.4 (Christiano 2015)

Act-level approval can reject a rewiring action when the overseer sees provenance. It does not by itself preserve the future judge or the [correction channel](/cards/lens/correction-relation/) (Christiano 2018). On the graph it specializes one edge of [route value](/cards/lens/additive-route-value/).
