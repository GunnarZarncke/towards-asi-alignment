## METR Anthropic assessments (Dec 2026)

The findings are about whether Anthropic’s internal case, as METR could test it, bounded prohibited harm from internally deployed agents.

These observations describe Anthropic in late 2026. They are not a qualifying attempt on this market. METR did not evaluate a complete precommitted safety case of the kind this market freezes. Detection and Response coverage of sabotage actions was not closely examined.

**Sources:** [METR control assessment](https://metr.org/blog/2026-12-22-anthropic-control-assessment/) · [METR alignment assessment](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/) · [News card](/cards/news/field-news-metr-anthropic-control-assessment-dec-2026/)

**METR control assessment.** 22 Dec 2026.

> Overall, we believe that, if motivated to do so, internal agents as of November 2026 would plausibly have been able to seriously undermine Anthropic’s internal agent oversight and future model development without getting caught, and that such sabotage could meaningfully increase future catastrophic risks from Anthropic’s model development.

> Although our injected attempts to create RIDs were not caught by the async monitoring pipeline, real RIDs may in practice have been caught by other mechanisms if they attempted to critically sabotage Anthropic. In particular, the Detection and Response (D&R) security team focused on detecting and responding to security incidents broadly, including insider threats, external actors attempting to exfiltrate weights or data, and agents tampering with security controls. D&R had some relevant security alerts (e.g. an alert would trigger if cluster jobs were launched in certain ways), but due to time and access constraints, our conclusions about D&R’s relevant alerts are limited.

**METR alignment assessment.** 22 Dec 2026.

> Contrary to the picture Anthropic gives in their (public) August Risk Report, we find significant correlation between Anthropic’s training methods and the methods we and Anthropic use to detect misaligned behaviors.

> We assessed the claims most relevant to the methods we used, and found that Anthropic’s methods for addressing alignment issues seem to be substantially more fine-tuned to these methods than is implied in the risk report.

> Because of factors like increased no-CoT capabilities, the difficulty of understanding misalignment in internal deployment, the correlation between Anthropic’s training methods and the methods we used to study misalignment, and increases in metagaming and test suspicion, we believe our ability to understand and assess plausible worst-case misalignment has greatly deteriorated compared to six or twelve months ago.
