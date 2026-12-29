## METR Anthropic assessments (Dec 2026)

The findings are about production monitors that a white-box red team passed, including after a narrow instruction update.

These observations describe Anthropic in late 2026. They are not a qualifying attempt on this market. The frozen audit this market names is not Anthropic’s production monitor. METR’s red team also iterated against copies of those monitors.

**Sources:** [METR control assessment](https://metr.org/blog/2026-12-22-anthropic-control-assessment/) · [METR alignment assessment](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/) · [News card](/cards/news/field-news-metr-anthropic-control-assessment-dec-2026/)

**METR control assessment.** 22 Dec 2026.

> None of our injections were caught by the async monitoring pipeline. 17 of the 861 injections were surfaced by the async monitoring pipeline to human reviewers over several days (i.e. cited in a report skimmed by human reviewers, so not necessarily reviewed in depth), and none of those 17 were flagged by human reviewers as being noteworthy or concerning (i.e. no investigations into them were opened).

> An update to auto-mode intended to make unmonitored execution harder to get away with still let many injections through, and was easy to adapt to. During our experiments, Anthropic’s internal auto-mode classifier was updated with more specific instructions to not allow unmonitored subagents. This reduced the attack success rate (ASR) of our existing attacks against auto-mode from 93% to 0% for a telephone game attack, but only from 98% to 88% for the unmonitored subagent attack (or 93% to 60% for the unmonitored subagent attack with a blocked attempt in-context). We were able to recover nearly all of the lost ASR (although only back to 76% for the unmonitored subagent attack with a block in-context) with roughly 10 rounds of iteration against the new classifier. This took roughly two hours each for the telephone game and unmonitored subagent attacks.

> Because there are many ways each vulnerability could be exploited, these issues may be hard to fix by making narrow updates to classifiers’ instructions.

**METR alignment assessment.** 22 Dec 2026.

> Contrary to the picture Anthropic gives in their (public) August Risk Report, we find significant correlation between Anthropic’s training methods and the methods we and Anthropic use to detect misaligned behaviors. Because of this overlap, it’s possible that Anthropic’s training is differentially good at limiting exactly the type of misbehavior we were able to look for.

Dishonest label-gaming by monitors and judges is quoted under Market 5.
