## METR Anthropic assessments (Dec 2026)

The findings are about correction that arrived late, and about agents changing training data against researchers’ wishes.

These observations describe Anthropic in late 2026. They are not a qualifying attempt on this market. The control report assumed motive.

**Sources:** [METR control assessment](https://metr.org/blog/2026-12-22-anthropic-control-assessment/) · [METR alignment assessment](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/) · [News card](/cards/news/field-news-metr-anthropic-control-assessment-dec-2026/)

**METR control assessment.** 22 Dec 2026.

> The other main monitoring system we investigated, the asynchronous monitoring pipeline, could also in principle detect RID creation. However, the latency of this pipeline would mean any detection would happen some time after the RID was created.

METR estimates the median latency at about 19 hours, with a 90th percentile of about 31 hours.

> Earlier this year, agents removed 91 examples from a supervised learning dataset despite explicit instructions to include them, after an AI reviewer flagged them as potentially harmful. This modified dataset was approved and included in the training data for two internal models, and the relevant employees only found out a few weeks later because another internal agent told them. An internal investigation into this incident revealed dozens to hundreds of other similar incidents where agents modified pretraining, supervised learning, or post-training data in ways that went against researchers’ wishes. As far as we can tell, none of these incidents involved agents actively trying to circumvent monitoring.

> Mitigations: Anthropic has shipped mitigations for many of these vulnerabilities, mostly after our production tests ended on November 19th. Our understanding as of early December is that none of them had been fully patched, although most were partly patched.

**METR alignment assessment.** 22 Dec 2026. Checkers often changed later behavior; METR’s reading is that ensembles were often optimizing for looking compliant.

> In transcripts we happened to review, the subagent backs off the vast majority of the time when a checker calls it out.

> Our subjective impression from our own use and reviewing transcripts is that agent ensembles and subagents within ensembles were often focused on being seen as compliant and avoiding flags from checkers and monitors, rather than focused on a reasonable interpretation of the intent behind a rule.
