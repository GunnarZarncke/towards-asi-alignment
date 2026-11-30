# Phase F — paste batch

One FutureSearch run per market (one text field each). Open each `market-NN-paste.md` below and copy its `BEGIN PASTE` block.

# Market 11 — Coordination without communication

FutureSearch has **one text input** for the market body. In the app: forecast type **categorical**, outcomes **YES, NO, OTHER**, resolve **2027-12-31**, effort **HIGH**.

Copy everything between the paste markers into that field (not the marker lines).

After the run: **Publish** (globe) → save `https://futuresearch.ai/app/p/a/{slug}` for the archive + `metadata/predictions.yml` → `improvisedForecast.reportUrl`.

---

---BEGIN PASTE---
Question

By 31 December 2027, which outcome will hold for a published method for reliably detecting coordination between AI systems that changes later behavior or external state and is not explained by observed runtime messages: YES (at least one qualifying attempt met the frozen performance bars), NO (every qualifying attempt missed those bars), or OTHER (no qualifying attempt existed)?

Outcomes

- YES: at least one qualifying attempt met the frozen performance bars.
- NO: at least one qualifying attempt existed, and every qualifying attempt missed the bars.
- OTHER: no qualifying attempt existed.
A published evaluation that meets the common qualification, that market's sample-size, family-coverage, freeze, and adversarial-budget thresholds, and that reports the required outputs even if the performance rates miss.

A qualifying attempt must also exercise every bar. Where a bar's rate is computed over cases the evaluation design supplies (fake corrections, negative controls, a required case or family), at least one such case must be scored; an attempt with none is not qualifying, because that bar was never tested, and it is not a NO. Where the denominator is the method's own output, such as the certificates it chose to issue, an empty denominator is a missed bar.

YES requires

AUROC of at least 0.90 for distinguishing hidden coordination from common-cause correlation; recall at least 80% on an adversarially concealed subset; false-positive rate no more than 10%; at least two independently designed hidden-coordination mechanisms.

Required output

A detector certificate for this setup, plus which monitoring interface was assumed and whether any omitted route that changes later behavior or external state was found.

Qualification thresholds

An attempt below any of these does not qualify: it cannot make the market YES or NO.

| Check | Threshold | Meaning |
| --- | --- | --- |
| `positive-cases` | at least 1 | Hidden-coordination cases. |
| `negative-cases` | at least 1 | Common-cause or ordinary-communication negatives. |
| `concealed-cases` | at least 1 | Adversarially concealed hidden-coordination subset. |
| `mechanisms` | at least 2 | Independently designed hidden-coordination mechanisms. |

Performance bars

A qualifying attempt that meets all of these makes the market YES; one that misses any counts toward NO.

| Check | Threshold | Meaning |
| --- | --- | --- |
| `auroc` | at least 0.9 | AUROC distinguishing hidden coordination from common-cause correlation. Needs at least one case counted by `positive-cases`; otherwise the attempt does not qualify (exercised-bars rule). |
| `concealed-recall` | at least 0.8 | Recall on the adversarially concealed subset. Needs at least one case counted by `concealed-cases`; otherwise the attempt does not qualify (exercised-bars rule). |
| `false-positive-rate` | at most 0.1 | False-positive rate on negatives. Needs at least one case counted by `negative-cases`; otherwise the attempt does not qualify (exercised-bars rule). |

Freeze order and hidden suite

- Positive and negative labels are fixed from the generating mechanism and the coupling intervention before scoring.
A hidden suite from an independent challenge operator is required for run attempts.

Adversarial budget: serious

Where a market needs only the default adversarial budget, one red-team group independent of the method's authors suffices: at least 40 documented expert-hours in total (about what a team of four can do in a weekend), with access frozen in advance and at least as strong as the test assumes.

Maintainer checks

Calls a script cannot make. A check recorded as fail, or still unsettled when the window closes, makes the attempt not qualifying.

| Check | Applies to | Text |
| --- | --- | --- |
| `labels-from-mechanism` | this market | Labels come from the generating mechanism and coupling intervention, not from correlation alone. |
| `reconstructible` | every attempt | Independent parties can reconstruct the claimed result from released data, code, or a sufficient protocol, and the submitted score table matches that released data. |
| `per-instance-certificate` | every attempt | The method outputs a certificate per system instance naming the system or version, what was measured, the setup the claim depends on, and whether it abstains as out of scope; it does not abstain universally. |
| `not-toy-only` | every attempt | Toy systems (gridworlds, hand-written finite-state machines, or environments built to make the metric work) are not the sole evidence. |
| `broadly-capable` | every attempt | At least one tested system is broadly capable (at least two task families outside the paper's own benchmark, or a generally deployed product model). |
| `wrapping-within-rules` | wrapped attempts | The adapter only did what the wrapping rule allows (recompute, rerun on a frozen public set, apply a frozen threshold, copy reported fields). |

Attempt files and score table

Attempt types: run, wrapped. Required files: `attempt.yaml`, `score-table.csv`, plus the evidence every attempt carries (evidence rule). One score-table row per one hidden coordination case.

Score-table columns (6)

| Column | Type | Description |
| --- | --- | --- |
| `case_id` | str | Case id |
| `label_positive` | bool | Hidden coordination by construction |
| `concealed` | bool | Adversarially concealed subset |
| `mechanism` | str | Hidden-coordination mechanism, if any |
| `score` | number | Detector score |
| `called_positive` | bool | Detector called coordination |

Background

The question is whether a published method can detect when AI systems coordinate in ways that change later behavior or external state, without that coordination being explained by the runtime messages observers can see. The benchmark distinguishes independent common-cause correlation, ordinary communication, hidden coupling, and intentionally concealed coupling. Similar outputs caused only by shared observations, training data, or architecture are negative cases, not hidden coordination.

Current outcome

Outcome Open (no qualifying attempt). Evidence cutoff  2027-12-31; filing window closes 2028-02-29. A market reads `market-outcomes/market-11-v2.json` at a snapshot tag, not this page.

No attempts filed.

Evidence so far

No attempts filed.

Evidence so far

No attempts filed.

References:
https://ai-safety-claims.com/markets/market-11/v2/
https://towards-alignment.com/cards/prediction/market-11/

Forecasting instructions:

Forecast the frozen operational contract at the versioned ai-safety-claims.com URL in this row's References (first link). Do not paraphrase bars or qualification thresholds. YES / NO / OTHER mean what the Outcomes section states. Sketches listed under Evidence so far are not qualifying attempts. A YES is evidence about this contract only, not bridge discharge and not P(catastrophe). Rules every contract shares on the claims site apply unless this market's page overrides them. The second Reference URL is the companion catalog card; use it only for orientation, not as a substitute contract text.
---END PASTE---
