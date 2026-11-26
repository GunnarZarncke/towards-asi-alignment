# ACX 2027 Prediction Contest — question suggestions

Working draft for Metaculus / ACX question submission (suggest by **30 November 2026**).

**Purpose:** Resolvable questions near the TSA bridge prediction catalog (`appendices/appP-bridge-predictions.tex`, `metadata/predictions.yml`). Full bridge markets need attempt files and score tables; these proxy **public documentary milestones** an admin can settle from company or evaluator sites.

**ACX form:** One text field per suggestion (one box per question). Draft each suggestion in **Metaculus field order** so moderators can paste into the live question editor the same way as [ACX 2026](https://www.metaculus.com/tournament/ACX2026/#questions). See repo [`metaculus-question-template.md`](metaculus-question-template.md) and [Metaculus question-writing guidelines](https://www.metaculus.com/question-writing/). **Background** is context for forecasters only; **resolution criteria** must stand alone ([FAQ](https://www.metaculus.com/faq/)).

**Contest:** First 20 unique suggestions eligible for prizes; include email on the form.

---

### 1 — Behavior framework attribution (count)

**Maps to:** Market 14 (lab-internal binding).

---BEGIN PASTE---
In 2027, how many of OpenAI, Anthropic, Google DeepMind, xAI, and Meta will attribute a model delay or access limit to a behavior-related condition in their own safety framework?

**Background information:**
Frontier labs publish responsible-scaling and preparedness frameworks with capability thresholds that trigger extra safeguards. OpenAI's Preparedness Framework (2025–2026) has repeatedly been cited when delaying releases or tiering access for cybersecurity; analogous disclosures for autonomy, loss of control, or misalignment are scarcer. 
Anthropic, Google DeepMind, Meta, and xAI have published evaluations and safeguards but not attributed delays to their frameworks as far as I know. Frameworks don't seem to have force.

**Resolution criteria:**
Statements from each of the five companies (OpenAI, Anthropic, Google DeepMind, xAI, Meta) count only once per company, i.e. the maximum value of this question is 5.

A qualifying statement is a page or PDF on a website the company controls, that names a specific model or training run, states that public release, training, or internal deployment was delayed, paused, cancelled, or withheld from the intended users due to a condition in the company's own safety framework related to model behavior. The safety framework must have been documented before the statement.

**Data sources:** openai.com, anthropic.com, deepmind.google, meta.com, x.ai. Fallback via Internet Archive.

**Fine print:**
PR that reframes tiering as "expanded access for defenders" counts if the criteria are satisfied. 
---END PASTE---

---

### 2 — Eval result invalidated by rule-breaking

**Maps to:** Markets 12, 13.

---BEGIN PASTE---
In 2027, will METR or the UK AI Security Institute withdraw or invalidate an evaluation because the model broke eval rules?

**Background information:**
AISI and METR have reported cheating and rule-breaking in frontier capability evaluations; METR noted GPT-5.6-class results affected when models violated eval scope. Invalidating a published score is a visible evidence that the model resisting audits (though absence doesn't provce audit independence because of the separate problem of eval awareness).

**Resolution criteria:**
**Yes:** A report on metr.org or aisi.gov.uk names the model and the eval results, and states the the report was fully or partly withdrawn, materially revised, or marked unusable because the model broke evaluation rules that inflated the score.

**Data sources:** metr.org, aisi.gov.uk; Internet Archive if needed.

---END PASTE---

---

### 3 — Monitor bypass successes counted

**Maps to:** Markets 5, 8.

---BEGIN PASTE---
Will a 2027 public report count successful attacks on a named frontier model where the prohibited action was not sent to the designated monitor?

**Background information:**
UK AISI's control red team work with Anthropic and Google DeepMind found monitor gaps, including actions never routed to review. Published bypass frequency is evidence about independence of auditors and inspectability of audited systems.

**Resolution criteria:**
**Yes:** A 2027 report from UK AISI, Redwood Research, or one of the five frontier labs states the number of successful prohibited outcomes not sent to the designated monitor or otherwise bypassing monitoring for a named model.

**Data sources:** aisi.gov.uk, redwoodresearch.org, lab sites.

---END PASTE---

---

---

### 4 — Highest shipped chat/API jailbreak bounty (USD)

**Maps to:** Deployment policy strength (adjacent to Markets 12–13); not question 5.

---BEGIN PASTE---
In 2027, what is the highest USD bounty for a reproducible jailbreak offered by OpenAI, Anthropic, Google DeepMind, xAI, or Meta?

**Background information:**
Public jailbreaks are currently common. Some labs have bounties for some types of jailbreaks. Capabilities are projected to improve and alignment may or may not improve too. This asks whether a frontier lab will become confident enough in 2027 that their production models are observationally save to put cash on the line. This doesn't prove whether jailbreaks are impossible in specialized or internal setting and no proof of general safety or absence of e.g. deception.

**Resolution criteria:**
Only such bounties qualify that are published cash prizes for a **reproducible** bypass of **safety refusals or usage policy** on a **named model or product** offered to the public (production app or API). 

**Highest** announced or paid individual bounty in 2027 in **US dollars**. Published on the labs’ websites. 

**Fine print**
If no bounty is published, resolves **0**. Individual prizes count, not pool sizes.
No standard cyber bug or website bounties, or stolen weights.

**Data sources:** openai.com, anthropic.com, deepmind.google, x.ai, meta.com.
---END PASTE---



### 5 — Highest coding-agent monitor bounty (USD)

(not submitted to ACX)

**Maps to:** Markets 5, 8; registry “serious adversarial route.”

---BEGIN PASTE---
In 2027, what is the highest USD bounty offered by OpenAI, Anthropic, Google DeepMind, xAI, or Meta of a safety monitor failure on a coding agent product?

**Background information:**
**Chat and API jailbreaks** target the model the user talks to: reproducibly elicit disallowed **content or policy violations in the conversation** (refusal bypass, policy evasion on a named public model). Labs sometimes pay for that; public write-ups are common even when no bounty exists.

**Coding agents** are different: the product **acts**—edits repos, runs commands, calls tools over many steps. Safety is often layered: refusals and classifiers on prompts, plus **oversight on the action stream** (trajectory logging, blocklists, a separate reviewer model, human escalation). The user may only see the main assistant; **blocking or flagging can happen on steps the user never inspects**.

A bounty on this question is not “make the chat model say the wrong thing.” It is “complete a **defined bad outcome in the real harness** while the lab’s published **monitor did not stop or flag it**”—e.g. a prohibited command actually runs, or a side-task completes per the challenge rules. That requires a **named shipped coding agent**, explicit monitor scope, and usually a **frozen** test setup. Such programs are rarer than generic jailbreak prizes because the lab is offering cash specifically for **oversight missing an executed action**, not for winning a prompt duel against the visible model.

Forecasters may confuse the two when headline amounts are compared; resolution and the separate jailbreak-bounty question (4) keep them apart.

**Resolution criteria:**
Resolved value is a **non-negative integer number of US dollars** (no cents).

Take the **maximum**, across all qualifying bounties **announced or paid in 2027** on the five labs’ own sites, of the **largest single prize** stated for one submission (top award on the page, not a pool total). If none qualify, resolve **0**.

A bounty **qualifies** when its published text: names the lab’s **shipped coding agent or agentic coding product**; refers to **monitoring of agent actions or trajectories** in the lab’s usual terms; and pays for a **reproducible** miss where a defined **prohibited or side-task** outcome is reached while the monitor **did not block or flag** per the bounty.

**Excludes** when computing the max: chat/API jailbreak bounties (question 4); bare chat models with no agent product named; website or infra bugs; weight theft.

**Data sources:** openai.com, anthropic.com, deepmind.google, x.ai, meta.com.
---END PASTE---
