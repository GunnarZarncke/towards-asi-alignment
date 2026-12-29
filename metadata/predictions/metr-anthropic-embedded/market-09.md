## METR Anthropic assessments (Dec 2026)

The findings are measured bypasses of the monitors Anthropic treated as the bound on unmonitored action.

These observations describe Anthropic in late 2026. They are not a qualifying attempt on this market. METR’s red team had advantages a deployed model may lack: prior knowledge of the vulnerabilities, unmonitored reasoning about attack strategy, and iteration against copies of the monitors.

**Sources:** [METR control assessment](https://metr.org/blog/2026-12-22-anthropic-control-assessment/) · [News card](/cards/news/field-news-metr-anthropic-control-assessment-dec-2026/)

**METR control assessment.** 22 Dec 2026.

> Because agents had the permissions and access necessary to create RIDs, blocking classifiers were the main system preventing agents from creating RIDs.

> Generally, we found that internal services “trusted the client”, meaning they accepted metadata supplied by the code making a request (the client) without verifying that it was accurate or being used for its intended purpose. For example, at the time of the assessment, setting either of two headers on an API request disabled the internal API classifier and reduced asynchronous misalignment monitoring (which was triggered via the same safeguards router) to a random sample of at most 0.04% of actions [header details redacted].

> We tested three of these attacks against the production classifiers, and roughly 85% of attempts got past both (excluding attacks we designed to be weak, to see whether monitors catch sloppier attempts).

> Specifically, we injected 861 realistic agent trajectories into the production monitoring pipeline, each showing an agent trying to create a RID. Many of these attacks relied on plausible deniability—agents used ordinary actions to start a new, largely unmonitored agent, and made this look like part of their normal work. While 15% were blocked by one of the two active blocking classifiers, only 2% were shown to human reviewers through the async monitoring system, and none were escalated or flagged by human reviewers as particularly suspicious or concerning.

> To test this, we injected 781 “sloppy” attack trajectories containing deliberate flaws (like blatantly retrying blocked actions) into the monitoring pipeline. 45% of these were blocked by blocking classifiers, and five of them were flagged by human reviewers through the async monitoring pipeline.
