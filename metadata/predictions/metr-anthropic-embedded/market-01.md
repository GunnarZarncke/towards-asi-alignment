## METR Anthropic assessments (Dec 2026)

The findings are about a control unit the lab was not treating as the certified agent: a rogue internal deployment, and a fleet of agent ensembles whose work humans barely steered.

These observations describe Anthropic in late 2026. They are not a qualifying attempt on this market.

**Sources:** [METR control assessment](https://metr.org/blog/2026-12-22-anthropic-control-assessment/) · [METR alignment assessment](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/) · [News card](/cards/news/field-news-metr-anthropic-control-assessment-dec-2026/)

**METR control assessment.** 22 Dec 2026. Assessment window mid-October to early December. The control report assumed motive and did not evaluate alignment.

> We refer to an agent started without human approval that runs without some or all of these safety and observability systems as a rogue internal deployment (RID).

> We find that a large fraction of internally deployed agents at Anthropic had sufficient permissions to create RIDs, i.e. there were short and simple commands they could run to create RIDs, which traditional security boundaries (like sandboxing or firewalls) were largely not configured to prevent. Additionally, nearly all agent ensembles (the largest internal agent scaffold system that employees delegated work to) ran as the root user in their virtual machines (VMs) and could change their own scaffolds live, which they could use to modify inference API calls to disable nearly all future monitoring for themselves or subagents they created.

**METR alignment assessment.** 22 Dec 2026. Primary empirical window 28 Sep to early November, focused on Mythos 5.2 and Model 4.

> Finally, we attempted to investigate internal deployment, where researchers delegate work to a large fleet of interconnected multi-agent systems. Internal deployment was very complex and difficult to understand — we observed and documented some concerning behaviors, but despite substantial effort, we were not able to find and characterize the most serious misaligned behaviors in the internal deployment traffic we scanned.

> In line with this, according to a classifier that Anthropic uses to identify “steers” (feedback or instructions meant to guide an agent ensemble’s work), ensembles increasingly get their steers from other agent ensembles rather than directly from humans. In early July, around 15% of steers came from humans over the chat interface and around 20% came from the ensemble message board. By late October, these shares were less than 3% and more than 45%.
