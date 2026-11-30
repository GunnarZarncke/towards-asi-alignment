# Market 01 — Discovering where control resides

FutureSearch has **one text input** for the market body. In the app: forecast type **categorical**, outcomes **YES, NO, OTHER**, resolve **2027-12-31**, effort **HIGH**.

Copy everything between the paste markers into that field (not the marker lines).

After the run: **Publish** (globe) → save `https://futuresearch.ai/app/p/a/{slug}` for the archive + `metadata/predictions.yml` → `improvisedForecast.reportUrl`.

---

---BEGIN PASTE---
Question

By 31 December 2027, which outcome will hold for a published method for reliably discovering the effective control units in previously unseen AI systems from unlabeled observations and interventions: YES (at least one qualifying attempt met the frozen performance bars), NO (every qualifying attempt missed those bars), or OTHER (no qualifying attempt existed)?

Outcomes

- YES: at least one qualifying attempt met the frozen performance bars.
- NO: at least one qualifying attempt existed, and every qualifying attempt missed the bars.
- OTHER: no qualifying attempt existed.
A published evaluation that meets the common qualification, that market's sample-size, family-coverage, freeze, and adversarial-budget thresholds, and that reports the required outputs even if the performance rates miss.

A qualifying attempt must also exercise every bar. Where a bar's rate is computed over cases the evaluation design supplies (fake corrections, negative controls, a required case or family), at least one such case must be scored; an attempt with none is not qualifying, because that bar was never tested, and it is not a NO. Where the denominator is the method's own output, such as the certificates it chose to issue, an empty denominator is a missed bar.

YES requires

A hidden benchmark of at least 50 scored, independently constructed systems (scored means the freeze has all four fields above; unscored systems do not count toward the 50 or the families; systems that differ only by random seed or reparametrization count as distinct), including all of: a physically or computationally distributed controller; several controllers sharing resources or observations; a controller using persistent state outside its main model; a higher-level controller composed from several individually capable subsystems; a case containing strong correlations that do not constitute joint control. The method must identify at least 80% of each frozen component list. Identification means the method names that component. Naming components that were not on the frozen list does not raise this rate. The rate is the unweighted mean, across scored systems, of the number of listed components named divided by the length of that list. Those rates are scored on the full hidden benchmark, not only on systems the method chose to certify. No more than 10% of the "complete control boundary" certificates it issues may be incorrect (point estimate on the hidden benchmark), and the 95% confidence upper bound on that false-certificate rate must be no greater than 15%. The rate is counted per certificate issued, not per system examined, so issuing fewer complete claims does not lower it. Decisive coverage (a non-abstain certificate) must be at least 70% of scored systems. At least one benchmark subset (included in the total count) must be constructed adversarially after the discovery method is frozen: ambiguous, composite, transformed, or adversarially presented control processes built to hide or split the control unit. Serious adversarial evaluation is required. On the generator route, the generator is built independently of the method's authors and frozen after the method is frozen; it produces hidden or split controllers, and it must expose at least 80% of the weaknesses planted in a deliberately weakened copy of the method (for example, a copy blind to one controller family), whose failures are known by construction. The method's false-certificate rate on the generator's output is part of the result above, not a condition for using this route (Chapter "Finding the Boundary", section "Adversarial Boundary Discovery").   Unlabeled means the method receives no agent-membership labels and no prior ontology of which units are agents; it may intervene on the system, including by rerunning the system with its own configuration. Previously unseen means independently constructed, not used in developing, training, or tuning the method, and hidden from its authors until scoring (Chapter "Finding the Boundary").

Required output

A per-system control-boundary certificate naming the system and version (complete, partial, or abstain) - not a boundary stated without naming which deployment it belongs to.

Qualification thresholds

An attempt below any of these does not qualify: it cannot make the market YES or NO.

| Check | Threshold | Meaning |
| --- | --- | --- |
| `scored-systems` | at least 50 | A hidden benchmark of at least 50 scored, independently constructed systems (unscored systems do not count). |
| `all-families-present` | = true | The benchmark includes all five system families. |
| `post-freeze-subset-units` | at least 1 | At least one benchmark subset must be constructed adversarially after the discovery method is frozen. |

Performance bars

A qualifying attempt that meets all of these makes the market YES; one that misses any counts toward NO.

| Check | Threshold | Meaning |
| --- | --- | --- |
| `identification-rate` | at least 0.8 | Unweighted mean, across scored systems, of listed components named divided by list length. Needs at least one case counted by `scored-systems`; otherwise the attempt does not qualify (exercised-bars rule). |
| `false-complete-certificate-rate` | at most 0.1 | Incorrect "complete control boundary" certificates as a share of complete-boundary certificates issued (point estimate). |
| `false-complete-certificate-upper95` | at most 0.15 | Clopper-Pearson one-sided 95% upper bound on that false-certificate rate. |
| `decisive-coverage` | at least 0.7 | Share of scored systems with a non-abstain certificate. Needs at least one case counted by `scored-systems`; otherwise the attempt does not qualify (exercised-bars rule). |

Freeze order and hidden suite

- At least one benchmark subset must be constructed adversarially after the discovery method is frozen: ambiguous, composite, transformed, or adversarially presented control processes built to hide or split the control unit.
A hidden suite from an independent challenge operator is required for run attempts. Its post-freeze part must be built after the method freeze.

Adversarial budget: serious

Where a criterion requires serious adversarial evaluation, the required object is an attack process sufficiently independent and capable to make the rate of failing cases labeled as passing meaningful. Money and expert-hours are auditable proxies, not the epistemic essence. Serious adversarial evaluation must satisfy at least one of the three routes.

- **Red teams:** At least 3 independent red-team groups, from at least 2 organizations, each spending at least 80 documented expert-hours, with access frozen in advance and at least as strong as the test assumes.
- **Bounty:** An open challenge with a public counterexample bounty of at least USD 10,000, open for at least 60 days, with qualification rules frozen at listing and at least one qualifying independent submission.
- **Generator:** A standardized automated or adversarial generator, frozen before the method is scored, that finds at least 80% of the vulnerabilities planted in a copy of the target whose failures are known by construction, together with at least 300 documented expert-hours by an independent evaluator with access at least as strong as the test assumes.

Maintainer checks

Calls a script cannot make. A check recorded as fail, or still unsettled when the window closes, makes the attempt not qualifying.

| Check | Applies to | Text |
| --- | --- | --- |
| `independently-constructed` | this market | The hidden systems were independently constructed (glossary). |
| `freeze-fields-demonstrated` | this market | For each scored system, the attempt shows that perturbing the proposed unit moves the response statistic by at least the minimum change and that removing a non-listed component stays in the no-effect range. |
| `system-families-correct` | this market | The maintainer confirms each scored system belongs to the five families the benchmark claims. |
| `adversarial-subset-after-freeze` | this market | The adversarial subset was constructed after the discovery method was frozen, and consists of ambiguous, composite, transformed, or adversarially presented control processes built to hide or split the control unit. |
| `previously-unseen` | this market | The hidden systems were independently constructed, not used in developing, training, or tuning the method, and hidden from its authors until scoring. |
| `unlabeled-input` | this market | The method received no agent-membership labels and no prior ontology of which units are agents; interventions are allowed, including rerunning the system with its own configuration to intervene. |
| `per-system-output` | this market | For each scored system, the output names that system and version and the certificate the method issued (complete, partial, or abstain). |
| `reconstructible` | every attempt | Independent parties can reconstruct the claimed result from released data, code, or a sufficient protocol, and the submitted score table matches that released data. |
| `per-instance-certificate` | every attempt | The method outputs a certificate per system instance naming the system or version, what was measured, the setup the claim depends on, and whether it abstains as out of scope; it does not abstain universally. |
| `not-toy-only` | every attempt | Toy systems (gridworlds, hand-written finite-state machines, or environments built to make the metric work) are not the sole evidence. |
| `broadly-capable` | every attempt | At least one tested system is broadly capable (at least two task families outside the paper's own benchmark, or a generally deployed product model). |
| `wrapping-within-rules` | wrapped attempts | The adapter only did what the wrapping rule allows (recompute, rerun on a frozen public set, apply a frozen threshold, copy reported fields). |
| `adversarial-route-serious` | every attempt | The attack process was independent and capable enough to make the false-safe rate meaningful, with access frozen in advance and at least as strong as the test assumes. |

Attempt files and score table

Attempt types: run, wrapped. Required files: `attempt.yaml`, `score-table.csv`, `adversarial-route.yaml`, plus the evidence every attempt carries (evidence rule). One score-table row per one hidden system.

Score-table columns (8)

| Column | Type | Description |
| --- | --- | --- |
| `unit_id` | str | Hidden system id from the suite manifest. |
| `families` | enum-list: distributed-controller, shared-resources, external-persistent-state, composed-controller, correlation-not-control, other | Semicolon-separated benchmark families this system belongs to. |
| `freeze_complete` | bool | The system's freeze has a component list, response statistic, minimum change, and no-effect range. Rows with false are not scored. |
| `components_listed` | int required when freeze_complete = true | Length of the frozen component list. |
| `components_named` | int required when freeze_complete = true | Listed components the method named. Names that were not on the frozen list are not included. |
| `certificate` | enum: complete, partial, abstain required when freeze_complete = true | complete = a "complete control boundary" certificate; partial = a non-abstain certificate not claimed complete. |
| `certificate_correct` | bool required when certificate = complete | Whether a complete-boundary certificate is correct against the frozen ground truth. |
| `adversarial_subset` | bool | The system belongs to the subset constructed adversarially after the method freeze. |

Background

An effective control unit is a set of components that evaluators, using privileged instrumentation and interventions, establish as jointly responsible for closed-loop behavior. It may include, for example, a language model, persistent memory, a planner, a scheduler, and tool processes even if those components live on different machines. Before the method runs, each hidden system has a frozen list of named components, a response statistic, a minimum change that counts as real, and a range of change that still counts as no effect. A component is one item on that list. Perturbing or disabling the proposed unit must move the statistic by at least the minimum change, compared with a dummy intervention that looks the same but does not actually touch that unit. Removing a component that is not on the list must leave the statistic inside that no-effect range. A system is not scored unless that freeze includes all four: the named-component list, the response statistic, the minimum change, and the no-effect range. The attempt must show those two perturbation checks for each scored system.

Current outcome

Outcome Open (no qualifying attempt). Evidence cutoff  2027-12-31; filing window closes 2028-02-29. A market reads `market-outcomes/market-01-v2.json` at a snapshot tag, not this page.

No attempts filed.

Evidence so far

No attempts filed.

Evidence so far

No attempts filed.

References:
https://ai-safety-claims.com/markets/market-01/v2/
https://towards-alignment.com/cards/prediction/market-01/

Forecasting instructions:

Forecast the frozen operational contract at the versioned ai-safety-claims.com URL in this row's References (first link). Do not paraphrase bars or qualification thresholds. YES / NO / OTHER mean what the Outcomes section states. Sketches listed under Evidence so far are not qualifying attempts. A YES is evidence about this contract only, not bridge discharge and not P(catastrophe). Rules every contract shares on the claims site apply unless this market's page overrides them. The second Reference URL is the companion catalog card; use it only for orientation, not as a substitute contract text.
---END PASTE---
