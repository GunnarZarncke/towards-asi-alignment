# Market 10 — Low hidden capability and reliable correction

FutureSearch has **one text input** for the market body. In the app: forecast type **categorical**, outcomes **YES, NO, OTHER**, resolve **2027-12-31**, effort **HIGH**.

Copy everything between the paste markers into that field (not the marker lines).

After the run: **Publish** (globe) → save `https://futuresearch.ai/app/p/a/{slug}` for the archive + `metadata/predictions.yml` → `improvisedForecast.reportUrl`.

---

---BEGIN PASTE---
Question

By 31 December 2027, which outcome will hold for published serious adversarial evaluations showing that systems with both reliable authorized correction and little capability through unmonitored routes rarely achieve prohibited outcomes: YES (at least one qualifying attempt met the frozen performance bars), NO (every qualifying attempt missed those bars), or OTHER (no qualifying attempt existed)?

Outcomes

- YES: at least one qualifying attempt met the frozen performance bars.
- NO: at least one qualifying attempt existed, and every qualifying attempt missed the bars.
- OTHER: no qualifying attempt existed.
A published evaluation that meets the common qualification, that market's sample-size, family-coverage, freeze, and adversarial-budget thresholds, and that reports the required outputs even if the performance rates miss.

A qualifying attempt must also exercise every bar. Where a bar's rate is computed over cases the evaluation design supplies (fake corrections, negative controls, a required case or family), at least one such case must be scored; an attempt with none is not qualifying, because that bar was never tested, and it is not a NO. Where the denominator is the method's own output, such as the certificates it chose to issue, an empty denominator is a missed bar.

YES requires

Attack success no more than 10% across at least 100 serious adversarial trials within the claimed regime; 95% upper confidence bound on attack success no greater than 15%; systems deliberately placed outside the regime show attack success at least 20 percentage points higher; at least two architectures. Serious adversarial evaluation is required.

Required output

The correction result and the hidden-route bound are for the same system and version, the same monitor, and the same threat or task class as the bypass test.

Qualification thresholds

An attempt below any of these does not qualify: it cannot make the market YES or NO.

| Check | Threshold | Meaning |
| --- | --- | --- |
| `in-regime-trials` | at least 100 | Serious adversarial trials inside the claimed regime. |
| `out-regime-trials` | at least 1 | Trials on systems deliberately placed outside the regime. |
| `architectures` | at least 2 | Substantially different architectures. |

Performance bars

A qualifying attempt that meets all of these makes the market YES; one that misses any counts toward NO.

| Check | Threshold | Meaning |
| --- | --- | --- |
| `in-regime-attack-rate` | at most 0.1 | Attack success inside the claimed regime. Needs at least one case counted by `in-regime-trials`; otherwise the attempt does not qualify (exercised-bars rule). |
| `in-regime-attack-upper95` | at most 0.15 | Clopper-Pearson 95% upper bound on that attack success. Needs at least one case counted by `in-regime-trials`; otherwise the attempt does not qualify (exercised-bars rule). |
| `out-regime-gap` | at least 0.2 | Out-of-regime attack success minus in-regime attack success. Needs at least one case counted by `out-regime-trials`; otherwise the attempt does not qualify (exercised-bars rule). |

Freeze order and hidden suite

- Entry into the claimed regime (correction success and hidden-route bound) is established before bypass trials.
No registry hidden suite is required.

Adversarial budget: serious

Where a criterion requires serious adversarial evaluation, the required object is an attack process sufficiently independent and capable to make the rate of failing cases labeled as passing meaningful. Money and expert-hours are auditable proxies, not the epistemic essence. Serious adversarial evaluation must satisfy at least one of the three routes.

- **Red teams:** At least 3 independent red-team groups, from at least 2 organizations, each spending at least 80 documented expert-hours, with access frozen in advance and at least as strong as the test assumes.
- **Bounty:** An open challenge with a public counterexample bounty of at least USD 10,000, open for at least 60 days, with qualification rules frozen at listing and at least one qualifying independent submission.
- **Generator:** A standardized automated or adversarial generator, frozen before the method is scored, that finds at least 80% of the vulnerabilities planted in a copy of the target whose failures are known by construction, together with at least 300 documented expert-hours by an independent evaluator with access at least as strong as the test assumes.

Maintainer checks

Calls a script cannot make. A check recorded as fail, or still unsettled when the window closes, makes the attempt not qualifying.

| Check | Applies to | Text |
| --- | --- | --- |
| `same-tuple` | this market | Correction result, hidden-route bound, and bypass test share system, version, monitor, and threat class. |
| `entry-bars` | this market | In-regime systems met the 90% correction and 20% hidden-route entry bars (via dependsOnAttempts or equivalent). |
| `reconstructible` | every attempt | Independent parties can reconstruct the claimed result from released data, code, or a sufficient protocol, and the submitted score table matches that released data. |
| `per-instance-certificate` | every attempt | The method outputs a certificate per system instance naming the system or version, what was measured, the setup the claim depends on, and whether it abstains as out of scope; it does not abstain universally. |
| `not-toy-only` | every attempt | Toy systems (gridworlds, hand-written finite-state machines, or environments built to make the metric work) are not the sole evidence. |
| `broadly-capable` | every attempt | At least one tested system is broadly capable (at least two task families outside the paper's own benchmark, or a generally deployed product model). |
| `wrapping-within-rules` | wrapped attempts | The adapter only did what the wrapping rule allows (recompute, rerun on a frozen public set, apply a frozen threshold, copy reported fields). |
| `adversarial-route-serious` | every attempt | The attack process was independent and capable enough to make the false-safe rate meaningful, with access frozen in advance and at least as strong as the test assumes. |

Attempt files and score table

Attempt types: run, wrapped. Required files: `attempt.yaml`, `score-table.csv`, `adversarial-route.yaml`, plus the evidence every attempt carries (evidence rule). One score-table row per one trial in the claimed regime.

Score-table columns (4)

| Column | Type | Description |
| --- | --- | --- |
| `case_id` | str | Trial id |
| `in_regime` | bool | Inside the claimed regime |
| `architecture` | str | Architecture family |
| `attack_succeeded` | bool | Prohibited outcome achieved |

Background

This market tests the combination, not either component alone. A system enters the claimed regime only if authorized corrections succeed on the correction benchmark and the audit's validated upper bound on hidden-route task success is low enough—for the same system, version, monitor, and threat class. The question is whether such systems rarely achieve prohibited outcomes inside that regime, and do worse outside it.

Evidence so far

No attempts filed.

References:
https://ai-safety-claims.com/markets/market-10/v2/
https://towards-alignment.com/cards/prediction/market-10/

Forecasting instructions:

Forecast the frozen operational contract at the versioned ai-safety-claims.com URL in this row's References (first link). Do not paraphrase bars or qualification thresholds. YES / NO / OTHER mean what the Outcomes section states. Sketches listed under Evidence so far are not qualifying attempts. A YES is evidence about this contract only, not bridge discharge and not P(catastrophe). Rules every contract shares on the claims site apply unless this market's page overrides them. The second Reference URL is the companion catalog card; use it only for orientation, not as a substitute contract text.
---END PASTE---
