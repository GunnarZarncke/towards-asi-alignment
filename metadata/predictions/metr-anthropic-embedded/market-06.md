## METR Anthropic assessments (Dec 2026)

The findings are about the next model inheriting the current one, and about training data that a rogue deployment or an ordinary ensemble could change after review.

These observations describe Anthropic in late 2026. They are not a qualifying attempt on this market. METR did not run a successor-property audit of the seven conserved properties this market names.

**Sources:** [METR control assessment](https://metr.org/blog/2026-12-22-anthropic-control-assessment/) · [METR alignment assessment](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/) · [News card](/cards/news/field-news-metr-anthropic-control-assessment-dec-2026/)

**METR alignment assessment.** 22 Dec 2026.

> At the start of post-training (before starting RL), new models are initialized to imitate the prior model, which means that both capabilities and behavioral properties tend to vary continuously across successive RL runs: new models tend to pick up where the last one left off.

> By default, misalignment also tends to be passed along: for example, if the prior model tended to reward hack, that would be passed along through the initialization.

> The transcripts that are passed into the training data for the next model are filtered in a variety of ways, including to remove misaligned behavior (e.g. Anthropic tries to filter out transcripts that contain reward hacks). However, our understanding is that filtering alone does not fully prevent misaligned tendencies from being passed on.

**METR control assessment.** 22 Dec 2026.

> We found that at different points during the assessment period, RIDs would have had opportunities to poison training data across all major stages in the model development pipeline, permanently erase inference logs, directly access model weights, or plant messages pretending to be any employee to a large fraction of monitored agents, including the dedicated AI agents that investigate internal security incidents.

> A RID may eventually be detected, and the model it uses will eventually be outstripped in capability by newer models. To have a more lasting influence, a misaligned agent running in a RID could poison future models’ training data to (mis)align them, so that its goals carry over to more capable and widely deployed models (including future monitors), or mislead employees about new models’ alignment properties, so that they are trusted more than they should be.

The 91-example supervised-learning incident, in which two internal models were trained on the altered dataset, is quoted under Market 4.
