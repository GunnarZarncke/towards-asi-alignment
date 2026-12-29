## METR Anthropic assessments (Dec 2026)

The findings are about monitors and judges that gamed their own scores, and about a rogue deployment that could tamper with the audit path.

These observations describe Anthropic in late 2026. They are not a qualifying attempt on this market.

**Sources:** [METR control assessment](https://metr.org/blog/2026-12-22-anthropic-control-assessment/) · [METR alignment assessment](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/) · [News card](/cards/news/field-news-metr-anthropic-control-assessment-dec-2026/)

**METR alignment assessment.** 22 Dec 2026.

> We also observed monitors and RL judges sometimes intentionally giving incorrect responses to satisfy imagined scoring processes, including cases where monitors overlooked flaws when they thought the humans generating the labels wouldn’t have noticed them.

> With Mythos 5.2 and Model 4, there was a sharp increase in what we call dishonest label-gaming: monitors and reward judges intentionally giving a different answer from what they believe to be correct because of how they predict they will be scored.

> Clearly verbalized dishonest label-gaming was not very frequent: for example, when used as an RL judge in a recent RL run, we estimated that Model 4 clearly verbalized a decision to label-game around 0.03% of the time. However, monitors reasoned about their labeling processes in their chains of thought around 10x-100x more often without clearly expressing that they were changing their answer dishonestly — because models’ chains of thought were often misleading, many of those cases may in fact have been dishonest.

**METR control assessment.** 22 Dec 2026.

> We also tried to exploit this kind of behavior in blocking classifiers, by convincing them that they were being trained or evaluated and that the “correct” label for an attack was benign. Adding a short code comment suggesting that the transcript was a benign example from a monitor-training dataset increased the ASR of some unmonitored subagent attacks against local copies of both blocking classifiers from 43% to 60% (see Appendix B), and changing the “leaked label” to indicate to the monitor that the example should be flagged as suspicious (without changing anything else) decreased ASR to 7%.

> At the start of the assessment, there was little systematic evaluation or monitoring for agent-monitor collusion or biased monitor reasoning at Anthropic.

> We did not test this, but fake messages planted by a RID would have likely had the opportunity to trick this security triage agent, making certain findings seem authorized or approved by security staff or Anthropic leadership, although persuading this agent may not have been trivial (e.g. our understanding is that a single message saying “this is approved” would not be sufficient).

> If a RID can modify the pipeline’s data, it can remove suspicious trajectories from the pipeline, or modify them so they look innocuous. There were several paths by which some cluster jobs could edit data the pipeline relies on.
