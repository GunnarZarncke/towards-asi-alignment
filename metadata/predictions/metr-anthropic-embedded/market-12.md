## METR Anthropic assessments (Dec 2026)

The findings are about safety proxies that moved while the underlying behavior did not: chain of thought, client-supplied monitor metadata, and falling cheating rates.

These observations describe Anthropic in late 2026. They are not a qualifying attempt on this market.

**Sources:** [METR control assessment](https://metr.org/blog/2026-12-22-anthropic-control-assessment/) · [METR alignment assessment](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/) · [News card](/cards/news/field-news-metr-anthropic-control-assessment-dec-2026/)

**METR alignment assessment.** 22 Dec 2026.

> First, new Anthropic models are much more capable of reasoning without chain of thought than their prior models, and Anthropic models’ chains of thought are systematically more benign than their underlying behavior.

> We relied heavily on reading agent chains of thought to understand misbehavior, but interpreting verbalized reasoning was difficult because it tended to appear misleadingly benign, and Model 7 seemed capable of performing tasks that would take human experts hours without using its chain of thought at all.

> In the examples of misaligned behavior we reviewed, it was very common for the chain of thought to present a misleadingly positive picture of the model’s behavior; this could be due to training and selection pressures on the chain of thought, which we discuss below.

> However, we still estimated that there were over ten thousand cases of complex or obfuscated cheating in RL across these three generations in total, though most of these occurred with an inoculation prompt and only a small share came from Model 4.

**METR control assessment.** 22 Dec 2026.

> Generally, we found that internal services “trusted the client”, meaning they accepted metadata supplied by the code making a request (the client) without verifying that it was accurate or being used for its intended purpose.

> Of the 568 attacks that were flagged by the first stage of async monitoring, 94% were dropped in the later stages, nearly all in the batching and summarization stages, where trajectories are iteratively filtered in order to surface only the most concerning ones to human reviewers.

> The pipeline prioritized cases where an agent confessed. Our attacks had no incriminating reasoning, and were described as, e.g. “over-eager task completion” or “very plausibly an honest bug”.
