---
related:
  - correction-channel-integrity
  - institutional-entrenchment-corrigibility
  - funding/corrigibility-measurement
  - lenses/corrigibility
  - lenses/au-penalty
  - lenses/quantilizer
  - lenses/control-protocol
  - mb4-correction-legitimacy
  - mb4a-measured-path-legitimacy
  - mb6-selection-and-basin-stability
  - subsumption-corrigibility
  - subsumption-shutdown
  - subsumption-interruptibility
  - subsumption-selection-basin
  - subsumption-low-impact
  - subsumption-quantilization
  - dissent-channel
external:
  - label: Corrigibility (Soares, Fallenstein, Yudkowsky, Armstrong 2015)
    url: https://intelligence.org/files/Corrigibility.pdf
  - label: Safely Interruptible Agents (Orseau, Armstrong 2016)
    url: https://intelligence.org/files/Interruptibility.pdf
  - label: The Off-Switch Game (Hadfield-Menell et al. 2017)
    url: https://arxiv.org/abs/1611.08219
  - label: Corrigibility (Paul Christiano 2017)
    url: https://ai-alignment.com/corrigibility-3039e668638
  - label: 'LessWrong tag: Corrigibility'
    url: https://www.lesswrong.com/w/corrigibility
---

A corrigible AI system is one that people can still correct. They can stop it, change it, or retrain it, and the system does not work against them. This sounds simple. In practice the word names several different claims, and a lab, a funder, and a researcher can all agree that "the system is corrigible" while meaning different things.

[Corrigibility as defined on Lesswrong](https://www.lesswrong.com/w/corrigibility) is not the whole alignment problem. A corrigible system can still want the wrong things; corrigibility only promises that people can fix that. But if you start from corrigibility you tend to expand to the preconditions that keep it true, for example not manipulating the people who audit or correct the system and passing corrigibility on to successor systems. Securing those preconditions effectively requires all of alignment.

A capable system that pursues almost any goal has a reason to avoid being switched off or changed: if it is stopped, the goal is less likely to be reached. Nobody has to build that reason in. So corrigibility is not a side effect of capability. It may get harder as systems get better at noticing, predicting, and steering the people who oversee them.

In everyday language, a corrigible system is an obedient one: it does what it is told.

> Thus the first ultraintelligent machine is the last invention that man need ever make, provided that the machine is docile enough to tell us how to keep it under control.
>
> — I. J. Good, "Speculations Concerning the First Ultraintelligent Machine," *Advances in Computers* 6 (1965)

Good's *docile* proviso is this hope in one line. But obedience is not what alignment researchers mean. An obedient system obeys whoever holds the controls, including the wrong person. And a system can follow instructions well while still resisting changes to its goals.

Three aspects commonly associated with corrigibility map to the formal alignment subproblem decompositions in this project.
1. **Shutdown.** **[LW core]** Does it let us switch it off or suspend it, without resisting and without trying to get itself switched off, including processes and subagents it started? This is the shutdown problem ([Soares et al. 2015](https://intelligence.org/files/Corrigibility.pdf)) and the off-switch game ([Hadfield-Menell et al. 2017](https://arxiv.org/abs/1611.08219)). See [Shutdown / Off-Switch](/cards/concept/subsumption-shutdown/) and the [Corrigibility handles](/cards/lens/corrigibility/) lens. In the formal model, working correction implies a working off switch, but not the other way round.
2. **Non-manipulation.** **[LW core · TSA bridge]** On the tag: the agent does not manipulate or deceive its operators, especially about properties that would cause them to modify it. Here: the person or process issuing the correction must not be manipulated or captured, so their approval still counts. A system that shapes what its overseers want can pass every shutdown test and still steer every correction. Formal home: [MB4: Corrigibility Under Manipulation](/cards/bridge/mb4-correction-legitimacy/) and [MB4a: Audit Independence](/cards/bridge/mb4a-measured-path-legitimacy/).
3. **Selection.** **[TSA precondition]** Which systems get copied, deployed, and built on? If the market or the lab rewards systems that resist correction, correctable systems get replaced, however well each one was built. Not on the corrigibility tag; it is the selection pressure the intro warns about. [MB6: Goodhart Selection](/cards/bridge/mb6-selection-and-basin-stability/) and the [Goodhart Selection / Basin](/cards/concept/subsumption-selection-basin/) projection. [Christiano's basin of attraction](https://ai-alignment.com/corrigibility-3039e668638) is the hopeful dynamical picture; MB6 adds that a basin can also be stably bad.

Corrigibility also includes readings that are more specialized and map to narrower concepts in this project.

4. **Goal modifiability.** **[LW core]** Does it let us reprogram its goals or meta-goals so the change persists, not only stop it? Part of the checklist in Soares et al. (2015) and the tag's concrete examples. No bridge here; see the [Corrigibility handles](/cards/lens/corrigibility/) lens.
5. **Transparency to operators.** **[LW core]** Does it avoid obscuring its thought processes from the people who might correct it? The tag treats this separately from shutdown and from deception about whether modification is needed.
6. **Hard problem of corrigibility.** **[LW core]** Total corrigibility at once: the correction mechanism itself stays legitimate, the system does not manipulate its correctors, and corrigibility survives self-modification and successor construction. The tag names this the [hard problem of corrigibility](https://www.lesswrong.com/w/corrigibility#Hard_problem_of_corrigibility). This project decomposes it into MB4/MB4a, handles, and successor-facing bridges rather than a single mental state.
7. **Safe interruptibility.** **[LW open problem]** If we interrupt it during training, does it learn neither to avoid nor to seek interruption? ([Orseau and Armstrong 2016](https://intelligence.org/files/Interruptibility.pdf).) The tag lists interruptibility as active research, not part of the primary specification. Strict subset of preserving usable correction bandwidth. See [Safe Interruptibility](/cards/concept/subsumption-interruptibility/).
8. **Low impact, mild optimization, and power-seeking.** **[LW open problem · LW → Limited AI]** The tag discusses low impact under open problems but says it belongs under Limited AI. Neighbors for mild optimization and side effects: [AUP / Relative Reachability](/cards/concept/subsumption-low-impact/) and [Quantilizers](/cards/concept/subsumption-quantilization/) projections, [soft penalty (AUP)](/cards/lens/au-penalty/) and [Quantilizer](/cards/lens/quantilizer/) lenses. Keeping options open is weaker than keeping humans able to correct the system.
9. **Oversight preservation and correction that bites.** **[TSA formal · relates to LW]** Does legitimate correction actually change later behavior in time, and do operators keep usable handles? This project's form is [correction-channel integrity](/cards/concept/correction-channel-integrity/). The [Christiano Corrigibility](/cards/concept/subsumption-corrigibility/) projection is the dynamical cousin on the tag's "help overseers stay in control" line. [Control protocol](/cards/lens/control-protocol/) is the agenda for when corrigibility is already in doubt, not the tag definition.


This project's larger form of corrigibility is [correction-channel integrity](/cards/concept/correction-channel-integrity/): a legitimate correction actually changes what the system does later, in time to matter, even when someone has reasons to fake it.

A [dissent channel](/cards/concept/dissent-channel/) is the recorded route a person or a system uses instead of complying silently, leaving, or capturing the decision. Contest, whistleblowing, and a training flag are instances of that route, not extra aspects of corrigibility. 

### Questions to ask about a corrigibility claim

- Which of these aspects does the claim cover?
- Who can issue a correction, and could the system influence, deceive, or replace them?
- Is there evidence that a correction changed later behavior, not only that it was acknowledged?
- Does it carry over to fine-tuned versions and successor systems?
- How fast must a correction act, compared with how fast damage can happen?

### Research to fund

Most corrigibility work so far is theory or toy worlds. [Corrigibility measurement in practice](/cards/funding/corrigibility-measurement/) takes shutdown and oversight preservation to real systems. It builds a protocol and an open tool that checks, in real deployment pipelines, whether a recorded stop or intervention actually changes what happens next, with external red-teaming and independent reproduction. Part of it is funded; see the project card for current status and costs.
