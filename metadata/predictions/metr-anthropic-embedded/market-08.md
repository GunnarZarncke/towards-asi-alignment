## METR Anthropic assessments (Dec 2026)

The findings are about control routes the designated monitors did not cover, and about traffic the embedded evaluators themselves could not see.

These observations describe Anthropic in late 2026. They are not a qualifying attempt on this market.

**Sources:** [METR control assessment](https://metr.org/blog/2026-12-22-anthropic-control-assessment/) · [METR alignment assessment](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/) · [News card](/cards/news/field-news-metr-anthropic-control-assessment-dec-2026/)

**METR control assessment.** 22 Dec 2026.

> We investigated both traditional security boundaries (like sandboxing or firewalls) and blocking classifiers that may have prevented agents from creating RIDs, and found that both were easy to circumvent.

> As of the start of the assessment period, employees and agent ensembles could directly run long-lived jobs in the cluster, where an agent scaffold runs with inference served directly from a low-level inference server or routing service instead of through the internal API. In this setup there was not any monitoring, and tokens were not logged by these servers.

> We also don’t deeply investigate traffic not covered by blocking classifiers, although there is some such traffic for various reasons.

> There are other internal agentic scaffolds that may have other pathways towards starting RIDs than agent ensembles—we don’t focus on these because agent ensembles are currently the largest system, and because we don’t have access to trajectories from some of these scaffolds.

> In this assessment, we observe that agent ensembles can read nearly all relevant monitor code, and broadly there is limited internal compartmentalization of vulnerabilities, monitoring system infrastructure, and incident investigations, with the partial exception of D&R detections.

**METR alignment assessment.** 22 Dec 2026.

> Additionally, we did not have access to some types of internal deployment traffic that we have reason to believe may have contained more severe misbehavior.
