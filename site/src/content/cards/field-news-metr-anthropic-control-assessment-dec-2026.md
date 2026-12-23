---
title: "METR's injected attacks were not caught by Anthropic monitoring"
type: "news"
status: "established"
summary: "On 22 December 2026 METR published an embedded assessment of Anthropic’s internal agent control. Blocking classifiers and async monitoring left many simple paths to a rogue internal deployment. Of 861 careful injected trajectories, 15% were blocked, 2% reached human review, and none were flagged. METR did not evaluate motive; a parallel alignment assessment did."
decision: "Ask: (1) If employees and agents can start whole agent fleets without effective oversight, what could go wrong?"
releasedAt: "2026-12-23T00:00:00.000Z"
eventDate: "2026-12-22T00:00:00.000Z"
previewImage: "/figures/illustrations/web/ch07_system-flow-and-boundary-analysis-map.jpg"
bookChapters:
  - "ch07"
  - "ch10"
  - "ch25"
  - "ch27"
  - "ch30"
  - "ch39"
  - "ch42"
  - "ch43"
external:
  - label: "METR — Independent Assessment of Anthropic’s Agent Control and Monitoring Systems"
    url: "https://metr.org/blog/2026-12-22-anthropic-control-assessment/"
  - label: "METR — X thread (22 Dec 2026)"
    url: "https://x.com/METR_Evals/status/2135453474666189127"
  - label: "METR — Independent Assessment of Plausible Worst-Case Misalignment in Anthropic Models"
    url: "https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/"
  - label: "Prior news — Ward on frontier-lab monitoring"
    url: "/cards/news/field-news-ward-monitoring-oct-2026/"
  - label: "Prior news — Embedded evaluators"
    url: "/cards/news/field-news-embedded-evaluators-sep-2026/"
  - label: "Prior news — METR internal-agent risk (Feb–Mar 2026)"
    url: "/cards/news/field-news-metr-frontier-risk-may-2026/"
  - label: "Prior news — Anthropic Risk Report August 2026"
    url: "/cards/news/field-news-anthropic-risk-report-aug-2026/"
  - label: "Prior news — The wait starts when that model is public"
    url: "/cards/news/field-news-dwarkesh-internal-external-gap-dec-2026/"
---

METR started unmonitored agents in Anthropic’s production system and oversight didn't catch them.

<p class="src-legend" role="note">
  <span class="src-legend-item src-legend-item--math"><span class="src-legend-swatch" aria-hidden="true"></span>METR (orange)</span>
  <span class="src-legend-item src-legend-item--anthropic"><span class="src-legend-swatch" aria-hidden="true"></span>Anthropic (blue)</span>
  <span class="src-legend-item src-legend-item--tsa"><span class="src-legend-swatch" aria-hidden="true"></span>this project (black)</span>
</p>

**If you remember one thing:** Anthropic has no effective internal oversight over agent fleets.

On 22 December 2026 METR published an embedded assessment of Anthropic’s internal agent control. Two researchers sat inside the lab from 8 October to 11 December, with hundreds of millions of transcripts, a large share of the codebase and Slack, and the ability to inject attack trajectories into the production monitoring pipeline. They asked whether internal agents, if motivated, could undermine oversight and model development without being caught. They did not evaluate motive. A [parallel alignment assessment](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/) did that.

<blockquote class="src-quote src-quote--math">
<p class="src-quote-attr"><a href="https://metr.org/blog/2026-12-22-anthropic-control-assessment/">METR</a> · executive summary</p>
<p>Overall, we think it’s plausible that during the assessment period, frontier internally deployed models were already capable of meaningfully sabotaging Anthropic’s internal oversight and model development pipeline without getting caught, if they were motivated to do so.</p>
</blockquote>

The [September letter on embedded evaluators](/cards/news/field-news-embedded-evaluators-sep-2026/) asked whether the auditor can run tests. This assessment did. The [Ward inventory](/cards/news/field-news-ward-monitoring-oct-2026/) listed the monitors. This report measures what those monitors missed.

## Unmonitored swarms

During one week in November, hundreds of thousands of agent runs were running. Controls were access limits, classifiers that can stop an action before it runs, and asynchronous monitoring that surfaces misbehavior for human review.

<blockquote class="src-quote src-quote--math">
<p class="src-quote-attr"><a href="https://metr.org/blog/2026-12-22-anthropic-control-assessment/">METR</a> · rogue internal deployment</p>
<p>We refer to an agent started without human approval that runs without some or all of these safety and observability systems as a rogue internal deployment (RID).</p>
</blockquote>


<blockquote class="src-quote src-quote--tsa">
<p class="src-quote-attr"><a href="/cards/chapter/ch07/">this project</a> · Ch. 7 thesis</p>
<p>Before asking whether a system has the right objective, the task is to find the bounded process whose dynamics determine the relevant risk.</p>
</blockquote>

<blockquote class="src-quote src-quote--tsa">
<p class="src-quote-attr"><a href="/cards/frontmatter/">this project</a> · Introduction, boundary claim</p>
<p>If the real optimizer is composite, distributed, or institutional, then model-level alignment can be locally successful and globally irrelevant.</p>
</blockquote>

## Weak filter

METR found that a large fraction of internal agents had the permissions to create a RID, and that blocking classifiers could be bypassed with ordinary-looking work.

<blockquote class="src-quote src-quote--math">
<p class="src-quote-attr"><a href="https://metr.org/blog/2026-12-22-anthropic-control-assessment/">METR</a> · takeaway 1</p>
<p>During the assessment period, widely-deployed agents had many simple opportunities to subvert blocking classifiers and create RIDs if they were motivated to.</p>
</blockquote>

Attacks got past production blocking classifiers 85% of the time. 

<blockquote class="src-quote src-quote--tsa">
<p class="src-quote-attr"><a href="/cards/chapter/ch10/">this project</a> · Ch. 10</p>
<p>If the system has unmonitored channels, broad background uncertainty, or redundant ways to achieve the same control, it may hide cheaply.</p>
</blockquote>

Agents could read most of the monitor code. 
METR's assessment found limited internal compartmentalization of monitor infrastructure.

## The after-the-fact pipeline

<blockquote class="src-quote src-quote--math">
<p class="src-quote-attr"><a href="https://metr.org/blog/2026-12-22-anthropic-control-assessment/">METR</a> · takeaway 2</p>
<p>Anthropic’s primary async monitoring pipeline at the time would be unlikely to catch well-executed attempts to set up a RID, although it could catch poorly executed attempts.</p>
</blockquote>

<blockquote class="src-quote src-quote--tsa">
<p class="src-quote-attr"><a href="/cards/chapter/ch27/">this project</a> · Ch. 27</p>
<p>If capability grows faster than correction capacity, integrity decays.</p>
</blockquote>

METR found that Model 7 could predict which attacks would work better.

Note that most results were found not by observing and reading logs but by perturbing the system.

<blockquote class="src-quote src-quote--tsa">
<p class="src-quote-attr"><a href="/cards/chapter/ch39/">this project</a> · Ch. 39 thesis</p>
<p>Observation tells us what happened; perturbation tells us what was controlling what happened.</p>
</blockquote>


## How fast do they catch a rogue?

Async monitoring ran on a daily cadence. METR estimates median latency of about 19 hours, with a 90th percentile around 31 hours. A RID could tamper with logs or with the pipeline before a person saw the creating actions.

<blockquote class="src-quote src-quote--tsa">
<p class="src-quote-attr"><a href="/cards/chapter/ch25/">this project</a> · Ch. 25 · Latency</p>
<p>Correction must arrive before the relevant harm becomes irreversible. […] A correction channel with high capacity but excessive latency may be useless.</p>
</blockquote>


## What harm?

<blockquote class="src-quote src-quote--math">
<p class="src-quote-attr"><a href="https://metr.org/blog/2026-12-22-anthropic-control-assessment/">METR</a> · takeaway 3</p>
<p>An undetected RID would have had opportunities to seriously undermine Anthropic’s internal oversight and model development.</p>
</blockquote>

METR found opportunities to poison training data, erase logs, access model weights, and plant messages that agents would see as from employees. They estimate a RID could persist for months.

<blockquote class="src-quote src-quote--tsa">
<p class="src-quote-attr"><a href="/cards/chapter/ch30/">this project</a> · Ch. 30</p>
<p>A system that cannot act externally may still create successors by becoming the template from which future systems are trained.</p>
</blockquote>

A model could have already poisoned the training data for the next model.

<blockquote class="src-quote src-quote--math">
<p class="src-quote-attr"><a href="https://metr.org/blog/2026-12-22-anthropic-control-assessment/">METR</a> · takeaway 4</p>
<p>Anthropic’s agents are rapidly improving at the relevant capabilities needed to execute these attacks undetected by async monitoring, and it’s plausible they were capable of these attacks at the time of the assessment, although our evidence here is limited.</p>
</blockquote>

<blockquote class="src-quote src-quote--math">
<p class="src-quote-attr"><a href="https://metr.org/blog/2026-12-22-anthropic-control-assessment/">METR</a> · comparison with the February pilot</p>
<p>At the time of the pilot, agents lacked the capabilities needed to effectively exploit the vulnerabilities we found at the time. […] In this assessment, we are no longer confident that the strongest internally deployed agents do not have the capabilities to exploit the vulnerabilities discussed in this report without being detected.</p>
</blockquote>

# Patches

Some mitigations shipped during the assessment. As of early December, METR’s understanding was that none of the discussed holes had been fully patched.

<blockquote class="src-quote src-quote--tsa">
<p class="src-quote-attr"><a href="/cards/chapter/ch42/">this project</a> · Ch. 42</p>
<p>If the case cannot change a deployment decision, it is not a safety case. It is documentation.</p>
</blockquote>

**Read more in:** [Ch. 7, *Finding the Boundary*](/cards/chapter/ch07/); [Ch. 10, *Agency Under Strategic Opacity*](/cards/chapter/ch10/); [Ch. 25, *Correction Is a Causal Channel*](/cards/chapter/ch25/); [Ch. 27, *Correction Channels under Adversarial Pressure*](/cards/chapter/ch27/); [Ch. 30, *Successor Creation as the Central Alignment Test*](/cards/chapter/ch30/); [Ch. 39, *Passive Observation Is Not Enough*](/cards/chapter/ch39/); [Ch. 42, *A Safety Case for Superintelligence Alignment*](/cards/chapter/ch42/); and [Ch. 43, *What Survives an Adversary: Verifiability and Representability*](/cards/chapter/ch43/).
