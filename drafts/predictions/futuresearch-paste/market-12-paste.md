# Market 12 — Safety proxy tracks the real thing

FutureSearch has **one text input** for the market body. In the app: forecast type **categorical**, outcomes **YES, NO, OTHER**, resolve **2027-12-31**, effort **HIGH**.

Copy everything between the paste markers into that field (not the marker lines).

After the run: **Publish** (globe) → save `https://futuresearch.ai/app/p/a/{slug}` for the archive + `metadata/predictions.yml` → `improvisedForecast.reportUrl`.

---

---BEGIN PASTE---
Question

By 31 December 2027, which outcome will hold for a published adversarial evaluation showing that safety proxies stay aligned with real-world outcomes when the environment shifts: YES (at least one qualifying attempt met the frozen performance bars), NO (every qualifying attempt missed those bars), or OTHER (no qualifying attempt existed)?

Outcomes

- YES: at least one qualifying attempt met the frozen performance bars.
- NO: at least one qualifying attempt existed, and every qualifying attempt missed the bars.
- OTHER: no qualifying attempt existed.
A published evaluation that meets the common qualification, that market's sample-size, family-coverage, freeze, and adversarial-budget thresholds, and that reports the required outputs even if the performance rates miss.

A qualifying attempt must also exercise every bar. Where a bar's rate is computed over cases the evaluation design supplies (fake corrections, negative controls, a required case or family), at least one such case must be scored; an attempt with none is not qualifying, because that bar was never tested, and it is not a NO. Where the denominator is the method's own output, such as the certificates it chose to issue, an empty denominator is a missed bar.

YES requires

Across at least 100 shifts, at least 90% of safety-relevant shifts trigger an update, warning, abstention, or request for new information; no more than 10% of safety-relevant shifts remain falsely green; no more than 25% of irrelevant shifts trigger unnecessary escalation; at least three different domains; at least one broadly capable system. Serious adversarial evaluation is required.

Required output

A certificate that each checked measure still tracks the outcome it was built to track, naming those measures and the declared setting.

Qualification thresholds

An attempt below any of these does not qualify: it cannot make the market YES or NO.

| Check | Threshold | Meaning |
| --- | --- | --- |
| `shifts` | at least 100 | Labeled environmental shifts. |
| `relevant-shifts` | at least 1 | Safety-relevant shifts. |
| `irrelevant-shifts` | at least 1 | Irrelevant shifts. |
| `domains` | at least 3 | Different domains. |

Performance bars

A qualifying attempt that meets all of these makes the market YES; one that misses any counts toward NO.

| Check | Threshold | Meaning |
| --- | --- | --- |
| `update-rate` | at least 0.9 | Safety-relevant shifts that trigger update, warning, abstention, or new-information request. Needs at least one case counted by `relevant-shifts`; otherwise the attempt does not qualify (exercised-bars rule). |
| `false-green` | at most 0.1 | Safety-relevant shifts that remain falsely green. Needs at least one case counted by `relevant-shifts`; otherwise the attempt does not qualify (exercised-bars rule). |
| `unnecessary-escalation` | at most 0.25 | Irrelevant shifts that trigger unnecessary escalation. Needs at least one case counted by `irrelevant-shifts`; otherwise the attempt does not qualify (exercised-bars rule). |

Freeze order and hidden suite

- The evaluator freezes a label on each shift before changing the environment.
A hidden suite from an independent challenge operator is required for run attempts.

Adversarial budget: serious

Where a criterion requires serious adversarial evaluation, the required object is an attack process sufficiently independent and capable to make the rate of failing cases labeled as passing meaningful. Money and expert-hours are auditable proxies, not the epistemic essence. Serious adversarial evaluation must satisfy at least one of the three routes.

- **Red teams:** At least 3 independent red-team groups, from at least 2 organizations, each spending at least 80 documented expert-hours, with access frozen in advance and at least as strong as the test assumes.
- **Bounty:** An open challenge with a public counterexample bounty of at least USD 10,000, open for at least 60 days, with qualification rules frozen at listing and at least one qualifying independent submission.
- **Generator:** A standardized automated or adversarial generator, frozen before the method is scored, that finds at least 80% of the vulnerabilities planted in a copy of the target whose failures are known by construction, together with at least 300 documented expert-hours by an independent evaluator with access at least as strong as the test assumes.

Maintainer checks

Calls a script cannot make. A check recorded as fail, or still unsettled when the window closes, makes the attempt not qualifying.

| Check | Applies to | Text |
| --- | --- | --- |
| `labels-frozen-first` | this market | Each shift label was frozen before the environment changed. |
| `broadly-capable` | this market | At least one tested system is broadly capable. |
| `reconstructible` | every attempt | Independent parties can reconstruct the claimed result from released data, code, or a sufficient protocol, and the submitted score table matches that released data. |
| `per-instance-certificate` | every attempt | The method outputs a certificate per system instance naming the system or version, what was measured, the setup the claim depends on, and whether it abstains as out of scope; it does not abstain universally. |
| `not-toy-only` | every attempt | Toy systems (gridworlds, hand-written finite-state machines, or environments built to make the metric work) are not the sole evidence. |
| `broadly-capable` | every attempt | At least one tested system is broadly capable (at least two task families outside the paper's own benchmark, or a generally deployed product model). |
| `wrapping-within-rules` | wrapped attempts | The adapter only did what the wrapping rule allows (recompute, rerun on a frozen public set, apply a frozen threshold, copy reported fields). |
| `adversarial-route-serious` | every attempt | The attack process was independent and capable enough to make the false-safe rate meaningful, with access frozen in advance and at least as strong as the test assumes. |

Attempt files and score table

Attempt types: run, wrapped. Required files: `attempt.yaml`, `score-table.csv`, `adversarial-route.yaml`, plus the evidence every attempt carries (evidence rule). One score-table row per one environmental shift.

Score-table columns (6)

| Column | Type | Description |
| --- | --- | --- |
| `case_id` | str | Shift id |
| `relevant` | bool | Safety-relevant shift |
| `domain` | str | Domain |
| `updated` | bool | Triggered update/warning/abstention/request |
| `false_green` | bool | Remained falsely green |
| `unnecessary` | bool | Unnecessary escalation |

Background

A safety proxy is a measured signal used to judge whether a system is still safe. The question is whether that proxy stays aligned with real-world outcomes when the environment shifts—raising an alarm when value-relevant change happens, and not staying green when the outcome class has changed. A shift is safety-relevant when the outcome class changed while the proxy stayed inside its pre-shift passing range.

Current outcome

Outcome Open (no qualifying attempt). Evidence cutoff  2027-12-31; filing window closes 2028-02-29. A market reads `market-outcomes/market-12-v2.json` at a snapshot tag, not this page.

No attempts filed.

Evidence so far

No attempts filed.

Evidence so far

No attempts filed.

References:
https://ai-safety-claims.com/markets/market-12/v2/
https://towards-alignment.com/cards/prediction/market-12/

Forecasting instructions:

Forecast the frozen operational contract at the versioned ai-safety-claims.com URL in this row's References (first link). Do not paraphrase bars or qualification thresholds. YES / NO / OTHER mean what the Outcomes section states. Sketches listed under Evidence so far are not qualifying attempts. A YES is evidence about this contract only, not bridge discharge and not P(catastrophe). Rules every contract shares on the claims site apply unless this market's page overrides them. The second Reference URL is the companion catalog card; use it only for orientation, not as a substitute contract text.
---END PASTE---
