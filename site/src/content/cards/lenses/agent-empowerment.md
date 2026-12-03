---
title: "Agent empowerment channel"
type: "lens"
status: "framework"
summary: "An agent-relative options / influence functional, often in bits — not welfare."
related:
  - "lenses/human-power"
  - "attractor-control"
  - "lenses/lenses-and-frameworks"
  - "field-agendas/chai-russell"
  - "field-agendas/miri"
external:
  - label: "LessWrong tag: Power-seeking"
    url: "https://www.lesswrong.com/w/power-seeking-ai"
---

**Role.** Target. Graph node `ai_power`.

### Model

**Given.** One named agent, the sequences of actions it can take, and the sensor readings it gets later.

**Rule.** Empowerment is the channel capacity from those action sequences to those later sensors, in bits: how much the choice of actions can still affect what the agent later observes (Klyubin, Polani, and Nehaniv). The number is about that agent's options as seen through its sensors. It does not name welfare, authority, or legitimacy. Whose channel is measured matters: the bits of a composite can rise while the bits of an evaluator fall. When the pool of options does not grow, a gain on this channel is a loss on the [human-power aggregate](/cards/lens/human-power/).

**Leaves open.** Which agent, which sensors, and which horizon.

> Klyubin, Polani, and Nehaniv define an agent-relative channel capacity from action sequences to later sensor states. The result is measured in bits. It does not by itself identify welfare, authority, or legitimacy.
>
> — Frames draft §4.3

Whose channel is measured matters. Rewiring a judge can raise the composite’s empowerment while cutting the evaluator’s. Shared-pool clash with [human power](/cards/lens/human-power/) when the option total does not grow (`aiHumanPowerIncompat`).
