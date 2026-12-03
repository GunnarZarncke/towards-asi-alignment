---
title: "Safety case"
type: "lens"
status: "framework"
summary: "Structured deployment argument plus residual risk — a warrant wrapper, not the property argued for."
related:
  - "mb11-deployment-safety"
  - "what-not-claiming"
  - "evidence-and-uncertainty"
  - "lenses/model-relative-proof"
  - "lenses/control-protocol"
  - "lenses/lenses-and-frameworks"
  - "field-agendas/davidad-guaranteed-safe-ai-gsai"
  - "field-agendas/redwood-research"
external:
  - label: "LessWrong tag: Safety cases"
    url: "https://www.lesswrong.com/w/ai-safety-cases"
---

**Role.** Protocol. Graph node `safecase`.

### Model

**Given.** A deployment claim, an argument that links claims to evidence, and the evidence at the leaves.

**Rule.** On this map the leaves are a [model-relative proof](/cards/lens/model-relative-proof/), a [control protocol](/cards/lens/control-protocol/), and a [correction](/cards/lens/correction-relation/) claim. The case says how those leaves support the deployment claim, and it states the residual risk that remains when a leaf is missing or only partly supported. A missing leaf is a missing slot in the argument. The case is the wrapper around the warrant. A finished diagram does not by itself establish that a real system meets the predicates in the leaves.

**Leaves open.** Whether each leaf's assumptions hold in the deployment.

> Safety cases organize deployment claims, argument structure, evidence, and residual risk. … It does not prove that a real system satisfies the predicates, that the world model is complete, or that ASI alignment has been achieved.
>
> — Frames draft §4.9

The warrant-bundle path is [proof](/cards/lens/model-relative-proof/) | [control](/cards/lens/control-protocol/) | [correction](/cards/lens/correction-relation/) → safecase. A missing export is a missing slot, not a missing alignment criterion. Lean checks conditional composition when bridges hold; it does not discharge `Safe` for a real system.
