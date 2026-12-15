---
title: "Corrigibility handles"
type: "lens"
status: "framework"
summary: "Shutdown / modification bits: cooperate with a corrective intervention despite default incentives to resist."
related:
  - "corrigibility"
  - "subsumption-corrigibility"
  - "subsumption-shutdown"
  - "subsumption-interruptibility"
  - "mb4-correction-legitimacy"
  - "lenses/correction-relation"
  - "lenses/lenses-and-frameworks"
  - "field-agendas/miri"
  - "field-agendas/christiano-lineage"
  - "field-agendas/chai-russell"
external:
  - label: "LessWrong tag: Corrigibility"
    url: "https://www.lesswrong.com/w/corrigibility"
---

**Role.** Constraint. Graph node `corrig`.

### Model

**Given.** A list of intervention types: shutdown, modification, non-manipulation, repair of safety mechanisms, and preservation of those through self-modification and successors (Soares et al. 2015).

**Rule.** For each named intervention, the agent cooperates: it does not block the intervention, even when blocking would help its current objective. The model is that checklist. Reading the [correction relation](/cards/lens/correction-relation/) as a single shutdown bit drops the other coordinates (whether the handle reaches the update, whether it arrives in time, whether the channel is captured, whether it persists for successors, and whether the corrector is legitimate).

**Leaves open.** A proof that the checklist is enough for safety. The list does not supply that proof.

> A 'corrigible' agent is one that doesn't interfere with what we would intuitively see as attempts to 'correct' the agent, or 'correct' our mistakes in building it; and permits these 'corrections' despite the apparent instrumentally convergent reasoning saying otherwise.
>
> — LessWrong tag: Corrigibility

Soares et al. (2015) list shutdown, modification, non-manipulation, repair of safety mechanisms, and preservation through self-modification and successors. They do not give a sufficiency theorem for safety.

Projecting the [correction relation](/cards/lens/correction-relation/) onto a shutdown bit has no section: [CCI](/cards/concept/correction-channel-integrity/) coordinates besides that bit are forgotten.
