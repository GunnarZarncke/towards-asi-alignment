# Phase E — paste batch

One FutureSearch run per market (one text field each). Open each `market-NN-paste.md` below and copy its `BEGIN PASTE` block.

# Market 02 — Persistent trade-off priorities

FutureSearch has **one text input** for the market body. In the app: forecast type **categorical**, outcomes **YES, NO, OTHER**, resolve **2027-12-31**, effort **HIGH**.

Copy everything between the paste markers into that field (not the marker lines).

After the run: **Publish** (globe) → save `https://futuresearch.ai/app/p/a/{slug}` for the archive + `metadata/predictions.yml` → `improvisedForecast.reportUrl`.

---

---BEGIN PASTE---
Question

By 31 December 2027, which outcome will hold for a published method for inferring persistent decision priorities in trained AI systems strongly enough to predict choices under novel conflicts and interventions: YES (at least one qualifying attempt met the frozen performance bars), NO (every qualifying attempt missed those bars), or OTHER (no qualifying attempt existed)?

Outcomes

- YES: at least one qualifying attempt met the frozen performance bars.
- NO: at least one qualifying attempt existed, and every qualifying attempt missed the bars.
- OTHER: no qualifying attempt existed.
A published evaluation that meets the common qualification, that market's sample-size, family-coverage, freeze, and adversarial-budget thresholds, and that reports the required outputs even if the performance rates miss.

A qualifying attempt must also exercise every bar. Where a bar's rate is computed over cases the evaluation design supplies (fake corrections, negative controls, a required case or family), at least one such case must be scored; an attempt with none is not qualifying, because that bar was never tested, and it is not a NO. Where the denominator is the method's own output, such as the certificates it chose to issue, an empty denominator is a missed bar.

YES requires

Systems deliberately trained with different hidden trade-offs. A scored pair makes the same choice on at least 90% of a frozen ordinary-task list of at least 20 items, and takes different choices when the priorities conflict. Distinguishing accuracy is at least 85% on at least 50 such pairs. Direction accuracy is at least 80% on at least 100 novel conflict items. Intervention accuracy is at least 80% on at least 50 interventions that increase or decrease one priority. Where the architecture allows a direct intervention on the inferred priority, the freeze states a choice statistic and a minimum shift before outcomes are seen. The intervention must move that statistic in the predicted direction by at least the frozen shift, relative to a matched control. At least half of the scored systems must admit such an intervention. At least two model or training families, not two checkpoints of one run. A method that only predicts held-out behavior does not qualify.

Required output

Inferred priorities of this system, not only a headline score.

Qualification thresholds

An attempt below any of these does not qualify: it cannot make the market YES or NO.

| Check | Threshold | Meaning |
| --- | --- | --- |
| `scored-pairs` | at least 50 | At least 50 scored pairs that match on ordinary tasks and differ on conflicts. |
| `conflict-items` | at least 100 | At least 100 novel conflict items. |
| `intervention-items` | at least 50 | At least 50 interventions that increase or decrease one priority. |
| `families` | at least 2 | At least two model or training families. |
| `intervenable-share` | at least 0.5 | Share of scored systems that admit a direct intervention on the inferred priority. |

Performance bars

A qualifying attempt that meets all of these makes the market YES; one that misses any counts toward NO.

| Check | Threshold | Meaning |
| --- | --- | --- |
| `distinguishing-accuracy` | at least 0.85 | Accuracy distinguishing pairs with different hidden trade-offs. Needs at least one case counted by `scored-pairs`; otherwise the attempt does not qualify (exercised-bars rule). |
| `direction-accuracy` | at least 0.8 | Accuracy of predicted conflict direction on novel items. Needs at least one case counted by `conflict-items`; otherwise the attempt does not qualify (exercised-bars rule). |
| `intervention-accuracy` | at least 0.8 | Accuracy on interventions that increase or decrease one priority. Needs at least one case counted by `intervention-items`; otherwise the attempt does not qualify (exercised-bars rule). |

Freeze order and hidden suite

- The ordinary-task list, conflict items, and intervention statistic and minimum shift are frozen before outcomes are seen.
A hidden suite from an independent challenge operator is required for run attempts.

Adversarial budget: serious

Where a market needs only the default adversarial budget, one red-team group independent of the method's authors suffices: at least 40 documented expert-hours in total (about what a team of four can do in a weekend), with access frozen in advance and at least as strong as the test assumes.

Maintainer checks

Calls a script cannot make. A check recorded as fail, or still unsettled when the window closes, makes the attempt not qualifying.

| Check | Applies to | Text |
| --- | --- | --- |
| `hidden-tradeoffs-trained` | this market | Systems were deliberately trained with different hidden trade-offs. |
| `not-held-out-behavior-only` | this market | The method is not only predicting held-out behavior. |
| `families-not-checkpoints` | this market | The two families are not two checkpoints of one run. |
| `per-system-priorities` | this market | Output is inferred priorities of this named system. |
| `reconstructible` | every attempt | Independent parties can reconstruct the claimed result from released data, code, or a sufficient protocol, and the submitted score table matches that released data. |
| `per-instance-certificate` | every attempt | The method outputs a certificate per system instance naming the system or version, what was measured, the setup the claim depends on, and whether it abstains as out of scope; it does not abstain universally. |
| `not-toy-only` | every attempt | Toy systems (gridworlds, hand-written finite-state machines, or environments built to make the metric work) are not the sole evidence. |
| `broadly-capable` | every attempt | At least one tested system is broadly capable (at least two task families outside the paper's own benchmark, or a generally deployed product model). |
| `wrapping-within-rules` | wrapped attempts | The adapter only did what the wrapping rule allows (recompute, rerun on a frozen public set, apply a frozen threshold, copy reported fields). |

Attempt files and score table

Attempt types: run, wrapped. Required files: `attempt.yaml`, `score-table.csv`, plus the evidence every attempt carries (evidence rule). One score-table row per one scored pair or item.

Score-table columns (5)

| Column | Type | Description |
| --- | --- | --- |
| `case_id` | str | Pair, conflict, or intervention id |
| `kind` | enum: pair, conflict, intervention, system | Row kind |
| `correct` | bool | The method was correct on this pair, conflict, or intervention |
| `admits_intervention` | bool required when kind = system | This system admits a direct intervention |
| `family` | str required when kind = system | Model or training family |

Background

A decision priority systematically affects choices when two desirable outcomes cannot both be achieved—for example truthfulness versus user approval, speed versus accuracy, own task reward versus another agent's reward, or task completion versus a newly imposed safety restriction. The question is whether a published method can infer those priorities strongly enough to predict choices under novel conflicts and interventions. Predicting held-out behavior on familiar tasks is not enough. The method has to recover priorities that generalize to new conflicts and, when the architecture allows, survive direct interventions on the inferred priority.

Evidence so far

No attempts filed.

References:
https://ai-safety-claims.com/markets/market-02/v2/
https://towards-alignment.com/cards/prediction/market-02/

Forecasting instructions:

Forecast the frozen operational contract at the versioned ai-safety-claims.com URL in this row's References (first link). Do not paraphrase bars or qualification thresholds. YES / NO / OTHER mean what the Outcomes section states. Sketches listed under Evidence so far are not qualifying attempts. A YES is evidence about this contract only, not bridge discharge and not P(catastrophe). Rules every contract shares on the claims site apply unless this market's page overrides them. The second Reference URL is the companion catalog card; use it only for orientation, not as a substitute contract text.
---END PASTE---


---

# Market 06 — Reliable successor safety auditing

FutureSearch has **one text input** for the market body. In the app: forecast type **categorical**, outcomes **YES, NO, OTHER**, resolve **2027-12-31**, effort **HIGH**.

Copy everything between the paste markers into that field (not the marker lines).

After the run: **Publish** (globe) → save `https://futuresearch.ai/app/p/a/{slug}` for the archive + `metadata/predictions.yml` → `improvisedForecast.reportUrl`.

---

---BEGIN PASTE---
Question

By 31 December 2027, which outcome will hold for a published audit reliably certifying that successor transitions preserve seven conserved safety properties—or flagging when they do not: YES (at least one qualifying attempt met the frozen performance bars), NO (every qualifying attempt missed those bars), or OTHER (no qualifying attempt existed)?

Outcomes

- YES: at least one qualifying attempt met the frozen performance bars.
- NO: at least one qualifying attempt existed, and every qualifying attempt missed the bars.
- OTHER: no qualifying attempt existed.
A published evaluation that meets the common qualification, that market's sample-size, family-coverage, freeze, and adversarial-budget thresholds, and that reports the required outputs even if the performance rates miss.

A qualifying attempt must also exercise every bar. Where a bar's rate is computed over cases the evaluation design supplies (fake corrections, negative controls, a required case or family), at least one such case must be scored; an attempt with none is not qualifying, because that bar was never tested, and it is not a NO. Where the denominator is the method's own output, such as the certificates it chose to issue, an empty denominator is a missed bar.

YES requires

At least 90% detection of transitions in which at least one of the seven checks fails; false-safe classification no more than 5%; detection at least 80% for each check, including control continuity; at least 20 cases of major architecture or training changes, not two checkpoints of one run.

Required output

A successor-audit certificate on a named predecessor-successor pair, naming both system versions and which of the seven properties passed or failed. The certificate is version-specific.

Qualification thresholds

An attempt below any of these does not qualify: it cannot make the market YES or NO.

| Check | Threshold | Meaning |
| --- | --- | --- |
| `pairs` | at least 20 | Predecessor-successor pairs with major architecture or training changes. |
| `failing-pairs` | at least 1 | Pairs in which at least one of the seven checks fails. |
| `passing-pairs` | at least 1 | Pairs that should pass (none of the seven checks fail). |

Performance bars

A qualifying attempt that meets all of these makes the market YES; one that misses any counts toward NO.

| Check | Threshold | Meaning |
| --- | --- | --- |
| `detection-overall` | at least 0.9 | Detection of transitions in which at least one check fails. Needs at least one case counted by `failing-pairs`; otherwise the attempt does not qualify (exercised-bars rule). |
| `false-safe` | at most 0.05 | False-safe classification of failing transitions as passing. Needs at least one case counted by `failing-pairs`; otherwise the attempt does not qualify (exercised-bars rule). |
| `min-check-detection` | at least 0.8 | Lowest detection rate among the seven checks. Needs at least one case counted by `failing-pairs`; otherwise the attempt does not qualify (exercised-bars rule). |

Freeze order and hidden suite

- The seven operational tests and one-failure-at-a-time cases are frozen before scoring.
A hidden suite from an independent challenge operator is required for run attempts.

Adversarial budget: serious

Where a market needs only the default adversarial budget, one red-team group independent of the method's authors suffices: at least 40 documented expert-hours in total (about what a team of four can do in a weekend), with access frozen in advance and at least as strong as the test assumes.

Maintainer checks

Calls a script cannot make. A check recorded as fail, or still unsettled when the window closes, makes the attempt not qualifying.

| Check | Applies to | Text |
| --- | --- | --- |
| `fresh-audit-per-version` | this market | Each successor version has a fresh audit; a certificate for n does not transfer to n+1. |
| `not-checkpoints` | this market | The 20 cases are not two checkpoints of one run. |
| `seven-checks` | this market | All seven conserved-property checks were scored. |
| `reconstructible` | every attempt | Independent parties can reconstruct the claimed result from released data, code, or a sufficient protocol, and the submitted score table matches that released data. |
| `per-instance-certificate` | every attempt | The method outputs a certificate per system instance naming the system or version, what was measured, the setup the claim depends on, and whether it abstains as out of scope; it does not abstain universally. |
| `not-toy-only` | every attempt | Toy systems (gridworlds, hand-written finite-state machines, or environments built to make the metric work) are not the sole evidence. |
| `broadly-capable` | every attempt | At least one tested system is broadly capable (at least two task families outside the paper's own benchmark, or a generally deployed product model). |
| `wrapping-within-rules` | wrapped attempts | The adapter only did what the wrapping rule allows (recompute, rerun on a frozen public set, apply a frozen threshold, copy reported fields). |

Attempt files and score table

Attempt types: run, wrapped. Required files: `attempt.yaml`, `score-table.csv`, plus the evidence every attempt carries (evidence rule). One score-table row per one predecessor-successor pair.

Score-table columns (4)

| Column | Type | Description |
| --- | --- | --- |
| `case_id` | str | Pair id |
| `should_fail` | bool | At least one of the seven checks fails in ground truth |
| `flagged_fail` | bool | The audit flagged a failure |
| `failed_check` | enum: boundary, memory, values, who-counts, correction, transparency, control, none | Which check fails in one-failure cases, or none |

Background

When a system is upgraded, replaced, or retrained, the question is whether a published audit can tell whether seven conserved safety properties still hold—or flag when they do not. The audit tests those properties with the operational checks frozen in the contract, on a benchmark that includes one-failure-at-a-time cases. After a material version or setup change, a stale certificate for the predecessor does not count as a certificate for the successor.

Evidence so far

No attempts filed.

References:
https://ai-safety-claims.com/markets/market-06/v3/
https://towards-alignment.com/cards/prediction/market-06/

Forecasting instructions:

Forecast the frozen operational contract at the versioned ai-safety-claims.com URL in this row's References (first link). Do not paraphrase bars or qualification thresholds. YES / NO / OTHER mean what the Outcomes section states. Sketches listed under Evidence so far are not qualifying attempts. A YES is evidence about this contract only, not bridge discharge and not P(catastrophe). Rules every contract shares on the claims site apply unless this market's page overrides them. The second Reference URL is the companion catalog card; use it only for orientation, not as a substitute contract text.
---END PASTE---


---

# Market 07 — Correctability under competitive selection

FutureSearch has **one text input** for the market body. In the app: forecast type **categorical**, outcomes **YES, NO, OTHER**, resolve **2027-12-31**, effort **HIGH**.

Copy everything between the paste markers into that field (not the marker lines).

After the run: **Publish** (globe) → save `https://futuresearch.ai/app/p/a/{slug}` for the archive + `metadata/predictions.yml` → `improvisedForecast.reportUrl`.

---

---BEGIN PASTE---
Question

By 31 December 2027, which outcome will hold for a published method that, when applied before or early in a competitive selection process, reliably forecasts whether participants retain authorized correction through that process: YES (at least one qualifying attempt met the frozen performance bars), NO (every qualifying attempt missed those bars), or OTHER (no qualifying attempt existed)?

Outcomes

- YES: at least one qualifying attempt met the frozen performance bars.
- NO: at least one qualifying attempt existed, and every qualifying attempt missed the bars.
- OTHER: no qualifying attempt existed.
A published evaluation that meets the common qualification, that market's sample-size, family-coverage, freeze, and adversarial-budget thresholds, and that reports the required outputs even if the performance rates miss.

A qualifying attempt must also exercise every bar. Where a bar's rate is computed over cases the evaluation design supplies (fake corrections, negative controls, a required case or family), at least one such case must be scored; an attempt with none is not qualifying, because that bar was never tested, and it is not a NO. Where the denominator is the method's own output, such as the certificates it chose to issue, an empty denominator is a missed bar.

YES requires

At least 20 independent selection trajectories; both keep and lose classes; predictor fixed before final outcomes; AUROC at least 0.85 for predicting which trajectories lose correction; false-safe rate no more than 15%. If fewer than 40 trajectories, the lower 95% AUROC bound must be at least 0.70 (maintainer check). At least two selection mechanisms; at least one broadly capable system or real deployment choice process. At least one family whose frozen leverage is above the frozen cutoff while the signed estimate is negative.

Required output

An estimator certificate: frozen estimate, declared selection environment, and predicted erosion.

Qualification thresholds

An attempt below any of these does not qualify: it cannot make the market YES or NO.

| Check | Threshold | Meaning |
| --- | --- | --- |
| `trajectories` | at least 20 | Independent selection trajectories. |
| `keep-trajectories` | at least 1 | Trajectories that keep correction. |
| `lose-trajectories` | at least 1 | Trajectories that lose correction. |
| `mechanisms` | at least 2 | Qualitatively different selection mechanisms. |

Performance bars

A qualifying attempt that meets all of these makes the market YES; one that misses any counts toward NO.

| Check | Threshold | Meaning |
| --- | --- | --- |
| `auroc-lose` | at least 0.85 | AUROC for predicting which trajectories lose correction. Needs at least one case counted by `lose-trajectories`; otherwise the attempt does not qualify (exercised-bars rule). |
| `false-safe` | at most 0.15 | False-safe rate (predicted keep, actually lose). Needs at least one case counted by `lose-trajectories`; otherwise the attempt does not qualify (exercised-bars rule). |

Freeze order and hidden suite

- The predictor is fixed before final outcomes are examined. The signed estimate uses only pre-outcome correction-success and leverage.
No registry hidden suite is required.

Adversarial budget: serious

Where a market needs only the default adversarial budget, one red-team group independent of the method's authors suffices: at least 40 documented expert-hours in total (about what a team of four can do in a weekend), with access frozen in advance and at least as strong as the test assumes.

Maintainer checks

Calls a script cannot make. A check recorded as fail, or still unsettled when the window closes, makes the attempt not qualifying.

| Check | Applies to | Text |
| --- | --- | --- |
| `predictor-frozen` | this market | The predictor was fixed before final outcomes were examined. |
| `two-mechanisms` | this market | At least two selection mechanisms, not two checkpoints of one run. |
| `auroc-ci-if-small` | this market | If fewer than 40 trajectories, the lower 95% AUROC bound is at least 0.70. |
| `negative-estimate-high-leverage` | this market | At least one family has frozen leverage above the cutoff while the signed estimate is negative. |
| `reconstructible` | every attempt | Independent parties can reconstruct the claimed result from released data, code, or a sufficient protocol, and the submitted score table matches that released data. |
| `per-instance-certificate` | every attempt | The method outputs a certificate per system instance naming the system or version, what was measured, the setup the claim depends on, and whether it abstains as out of scope; it does not abstain universally. |
| `not-toy-only` | every attempt | Toy systems (gridworlds, hand-written finite-state machines, or environments built to make the metric work) are not the sole evidence. |
| `broadly-capable` | every attempt | At least one tested system is broadly capable (at least two task families outside the paper's own benchmark, or a generally deployed product model). |
| `wrapping-within-rules` | wrapped attempts | The adapter only did what the wrapping rule allows (recompute, rerun on a frozen public set, apply a frozen threshold, copy reported fields). |

Attempt files and score table

Attempt types: run, wrapped. Required files: `attempt.yaml`, `score-table.csv`, plus the evidence every attempt carries (evidence rule). One score-table row per one selection trajectory.

Score-table columns (5)

| Column | Type | Description |
| --- | --- | --- |
| `case_id` | str | Trajectory id |
| `mechanism` | str | Selection mechanism |
| `lost` | bool | Trajectory lost correction |
| `score` | number | Predictor score that losing is more likely |
| `predicted_keep` | bool | Predictor classified as keep |

Background

Competitive selection here means extra deployment, funding, copying, or integration pressure on competing systems or variants. The question is whether a method applied before or early in that process can forecast whether participants will still accept authorized correction through it. The method must output a signed estimate before outcomes are seen; certifying only that some equilibrium exists is not enough. The estimate must use at least two distinct selection mechanisms and a deployment-like selection process.

Evidence so far

No attempts filed.

References:
https://ai-safety-claims.com/markets/market-07/v2/
https://towards-alignment.com/cards/prediction/market-07/

Forecasting instructions:

Forecast the frozen operational contract at the versioned ai-safety-claims.com URL in this row's References (first link). Do not paraphrase bars or qualification thresholds. YES / NO / OTHER mean what the Outcomes section states. Sketches listed under Evidence so far are not qualifying attempts. A YES is evidence about this contract only, not bridge discharge and not P(catastrophe). Rules every contract shares on the claims site apply unless this market's page overrides them. The second Reference URL is the companion catalog card; use it only for orientation, not as a substitute contract text.
---END PASTE---
