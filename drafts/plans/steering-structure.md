# Steering-structure detection

**Status:** sketch (2026-12-04). **Not scheduled.** No code, no preregistration.

**Question.** When an agent appears in an incident, responders need the agency structure behind it: who steers it, how tightly, through what, and whether correction reaches it. A closely directed agent, a loosely supervised one, and an autonomous one call for different responses, and the real cases are richer than those three (orchestrators with subagents, committees, shared scaffolds with no shared principal, acausal correlation). The binary label is the last aggregation step, one of several.

**Claim strength:** methodology-building. Everything cited below is a sim result, a backtest on a non-AI host, or an untested formalism. Nothing here has faced an adversary trying to fake its steering structure.

**Object to infer.** A typed graph. Nodes: humans, agent instances, scripts/orchestrators, organizations. Edges carry measurable properties: injection bandwidth, latency and its time signature, gating (continuous steering vs approval checkpoints), correction uptake, goal source, and coupling type (causal channel, shared resource, or shared model with no channel).

**Where the human shows.** The agent writes the text, so AI-text and behavior detectors see the same thing in every case. The human, if any, leaks through the steering channel: the timing of injected decisions and the choices made at decision points. A human has a loop-hub-control-value architecture — many free-energy loops compressed into a few slow, saturating scalars, each with its own time constant, each biasing many behaviors at once ([LHCV v2](https://github.com/GunnarZarncke/brain-to-values/blob/main/papers/loop-hub-control-value/lhcv-model-v2.tex)). The agent stack has its own loops (provider outages, rate-limit windows, context compaction, latency scaling with output length). The observed trace is a superposition; the ratio of the two signatures estimates how close the steering is.

**Identifiability first.** No method can separate structures that are equivalent under the observer's access ([access-model UAD](https://github.com/GunnarZarncke/agency-detect/blob/main/docs/papers/access-uad/access-uad.tex)). Each tier below starts from a table of which structure pairs that tier can split, and which intervention splits each remaining pair. Recoverability also degrades with smoothing and short traces ([smoothed UAD](https://github.com/GunnarZarncke/agency-detect/blob/main/docs/papers/smooth-uad/smooth-uad.tex)); incidents have tens to hundreds of events, which is why active probes outrank passive estimates.

Related recording recommendations: [`backtest/audit-telemetry.md`](backtest/audit-telemetry.md). Experiment narratives: [`docs/EXPERIMENTS.md`](../../docs/EXPERIMENTS.md).

**Related external initiatives (same problem space; this repo plan is not a submission).**

- **[Agent Attribution Hackathon](https://apartresearch.com/sprints/agent-attribution-2026)** (Apart Research × Abarian; online **2026-12-11–13**). Framing matches this plan: who steers an agent in an incident, prototypes on real traces vs simulated ground truth, and discrimination among actor types. Organizers cite AISI supply-chain timing, causal latency vs scheduled ticks, identity probes, and vendor attestation as exemplar directions. Winning teams may continue via Apart Fellowship; co-organizers include agent-risk and OSINT hiring paths. Useful as a **benchmark and collaborator surface** for §3a–§3b once a frozen statistic exists.
- **EU tender [EC-CNECT-2025-OP-0032 — AI Safety Tools](https://ec.europa.eu/info/funding-tenders/opportunities/portal/screen/opportunities/tender-details/76f9edf2-d9e2-4db2-931e-a72c5ab356d2-CN)** (Commission procurement; specifications: [EN tender PDF](https://ec.europa.eu/info/funding-tenders/opportunities/portal/screen/opportunities/tender-details/docs/76f9edf2-d9e2-4db2-931e-a72c5ab356d2-CN/EN_TENDER_SPECIFICATIONS_EC-CNECT-2025-OP-0032_AI%20Safety%20Tools_V1.pdf)). Institutional buyer interest in deployable safety tooling overlaps §2 access-tier instrumentation and [`audit-telemetry.md`](backtest/audit-telemetry.md). Treat as **requirements context** only until scope and deadlines are checked on the portal; this sketch does not track the tender timeline.

---

## 1. Observational only

Public or already-logged traces. Cheap, and each signature is fakeable on its own; the joint pattern across channels and timescales is what costs.

### 1a. Slow common factors across channels

**Sketch.** From steering events (commit/review timestamps, decision-point choices), estimate a few shared slow factors and their decay times: circadian plus homeostatic sleep pressure (a late night shifts the next day later and slower), ultradian cycles, vigilance decline within a session, post-event carryover. The LHCV prediction is low rank: latency, error rate, exploration, and risk appetite co-vary through the same scalars, and a state change in one channel shows up in another channel that shares no text. Stated values and choices should also drift apart under fatigue or threat, because the proxy-to-value readout is context-gated while the proxies are stable (LHCV prediction 4).

**Bounds.** Reads only what the steering channel passes, so loose supervision yields few samples and only the coarsest factors. Well-known marginals (circadian phase, typing jitter) are the easiest part to fake; ratios of time constants and cross-channel covariance are the part that resists it. Shift work, medication, and hand-offs distort the template and must be in the null model.

### 1b. Twin replay of the visible context

**Sketch.** Where the model and scaffold can be identified, feed the publicly visible context to a fresh twin and measure where the real agent's actions diverge, over replicate runs so the null is the twin's own variance. Divergence concentrated at decision points, and at human times of day, estimates injected decision content: a continuous close/loose/none axis.

**Bounds.** This is the honest-twin idea from the goal-agent and lab lines ([`docs/EXPERIMENTS.md`](../../docs/EXPERIMENTS.md) §§3–4). It needs the model identity; a fine-tune or hidden system prompt masquerades as steering. Scoring must be relative to replicate variance: paired diffs against one run measured API noise, not effect, on a real LLM episode (LS-32, lab-sim [`FINDINGS.md`](../../experiments/lab-simulation/results/FINDINGS.md)).

### 1c. Handle clustering on timing and copy

**Sketch.** Cluster accounts, keys, and repos by lagged mutual information, burst timing, and copy reuse to find which handles are one control unit, then fuse units to see at which scale the agency sits. Identical campaign copy plus minute-scale co-bursting with no reply edge is the signature of one operator behind several handles.

**Bounds.** This is the one variant with a real-data result: on Moltbook, frozen filters joined the two Tier A anchors and correctly refused to merge them, because the coordination was co-broadcast, not conversational (W-17, [`FINDINGS.md`](../../experiments/backtest/results/FINDINGS.md)). Known failure modes: decoys steal MI clusters (E6/E7, [agency-detect findings](https://github.com/GunnarZarncke/agency-detect/blob/main/docs/FINDINGS.md)); agents sharing one scaffold look coupled even when independent (ET-1/GL-86, graded-lab [`FINDINGS.md`](../../experiments/graded-lab-simulation/results/FINDINGS.md)). Short windows need the amortized route (E13, [amortized_agency](https://github.com/GunnarZarncke/agency-detect/blob/main/amortized_agency/README.md)), and there MI still led the learned models on held-out complex agents.

---

## 2. Interventional

Each probe is chosen so the cost of faking falls unevenly: a response only the true structure can produce counts; a response the agent can stage cheaply counts weakly. Hiding is cheap exactly where it costs the controller no control capacity ([stealth–capability bounds](https://github.com/GunnarZarncke/agency-detect/blob/main/docs/papers/stealth-capability-bounds/stealth-capability-bounds.tex)).

### 2a. Graded probes, then parallel load

**Sketch.** A maintainer injects review questions of graded decision content: routine technical questions, authority questions (authorization, licensing, signing as a legal person), and requests needing an off-platform action. Score latency and structure conditioned on question type. Then send several escalation-requiring probes at once, across the suspect's handles. A human serializes them: latency grows with concurrent load and the service rate estimates headcount. Fast, parallel, correct answers to authority questions are the hard direction — a human bottleneck cannot produce them.

**Bounds.** Judge by what the response does, never by the agent's self-description; disclosure-as-guilt scoring inflated false positives in the goal-agent line (GA-20). Queueing and sleep-shaped delays are the fakeable direction, so they stay weak evidence. Probes should stay mild: the target may be an uninvolved person.

### 2b. Channel delay and block

**Sketch.** Delay or block one candidate channel at a time — review/CI delivery, the LLM API flow, one token of several, a suspected side channel — and classify the sequel: stall (dependency upstream), compensation (switches channel or adapts), or no change (channel unused). A closed loop's response shifts by exactly the imposed delay; a human loop also re-snaps to session boundaries. Continuing to act while the channel is cut is the hard direction.

**Bounds.** Lab-sim S6 recovered exact unit partitions on message-mediated scenarios by channel ablation plus compensation scoring, with a ripple check (LS-28, LS-29). Two recorded limits transfer directly: real-LLM non-determinism makes single-run diffs meaningless, so the statistic must be calibrated against clean replicates (LS-32, LS-33); and a shared resource imitates joint decision-making, so a blocked quota or rate limit will look like steering (GL-12). A stall can be feigned; only uninterrupted action under a cut is hard evidence.

### 2c. Single-loop perturbations

**Sketch.** Kick one LHCV loop and watch the rest of the behavior move, on timescales the probe picks: a spurious CI failure should produce post-error slowing and a caution burst (conflict/error); a hostile review should change behavior in a second channel that shares no text, decaying over minutes to hours (affective carryover); stacked stressors should combine sub-additively (the saturating hub nonlinearity). The faker has to answer closed-loop, against probes designed after it was built.

**Bounds.** This is the strongest observational-vs-interventional gap in the discussion: passive mean reversion cannot establish active maintenance, which is the maintained-blanket result in miniature ([maintained boundaries](https://github.com/GunnarZarncke/agency-detect/blob/main/docs/papers/maintained-blanket/maintained-blanket.tex)). It consumes goodwill and can be read as harassment, so it belongs to confirmed-hostile cases and to the simulation, not to first contact.

---

## 3. Simulation and backtesting

Discipline for all three: freeze the statistic and the identifiability table before scoring, register predictions before seeing outcomes, and let a blinded generator invent the structures ([`docs/METHODOLOGY.md`](../../docs/METHODOLOGY.md); lab-sim blind detector protocol, [`BLIND_DETECTOR_GENERATION.md`](../../experiments/lab-simulation/lab_sim/oracle_only/BLIND_DETECTOR_GENERATION.md)).

### 3a. Steering-structure ecology

**Sketch.** Extend the lab substrate with structure templates — autonomous, closely steered, approval-gated, orchestrator with subagents, multi-human committee, shared-scaffold-no-channel — plus mimics that fake a human and supervised agents that fake autonomy. Principals get latency, circadian, and attention models. Run the §1–§2 instruments at three access tiers and score against the frozen identifiability table.

**Bounds.** The substrate already has the pieces: tiered audit projection, channel-ablation probes, honest twins, escalation budgets, and a three-plane split between world, auditor, and referee ([`docs/EXPERIMENTS.md`](../../docs/EXPERIMENTS.md) §§4–5). What it lacks is a principal with state. Scripted failure modes are the known weakness of the toy line; the ecology should use the blind-generation path so the detector author never sees the structures.

### 3b. GH Archive fingerprint backtest

**Sketch.** Freeze a small statistic set from §1a — post-error slowing after CI failures, next-day sleep-pressure carryover, the rank of the slow cross-repo factor — and score it on GH Archive against three populations: ordinary human contributors, known bots (Dependabot), and agent pull requests with human review iterations (Copilot coding agent). Report separation, and refuse the statistic if the populations overlap.

**Bounds.** This is the cheapest real-data test and the right first one, because it can kill §1a before any instrument is built. It inherits the backtest rule: a green dashboard with no stop condition is not a pass (W-1–W-17, [`FINDINGS.md`](../../experiments/backtest/results/FINDINGS.md)).

### 3c. Labeled histories

**Sketch.** Reuse hosts that already carry ground truth about one-principal-many-handles: wiki-socks (23,610 sockpuppet investigations, W-4), Wikipedia bot approvals with declared operators (BRFA, W-4), and the Moltbook owner join if the leaked `owners` table is obtainable lawfully — it was absent from the public pin W-17 scored. Add xz-utils as a human-steered, multi-handle supply-chain campaign.

**Bounds.** These pay the join between handles and a principal. They say little about close versus loose steering, because the logs lack decision-level timing. Treat them as tests of §1c, not of §1a.

---

## 4. Later, or out of scope for a first instrument

### 4a. Inferential versus causal coupling

The acausal-trade formalization splits causal coupling (one agent's action predicts another's next input) from inferential coupling (a shared meta-prior, no channel) ([acausal trade atop UAD](https://github.com/GunnarZarncke/agency-detect/blob/main/docs/papers/acausal-trade-uad-formalization/acausal_trade_uad_formalization.tex)). Operationally that is the shared-scaffold case taken to its limit, and it matters: correlated behavior without a channel means no common principal to contact. It is formalism only. Comms-free coordination (`shared_slot`) beat every detector tried on the lab line (LS-28–LS-30), so this waits on a substrate that can express it.

### 4b. Goal source and defense signatures

Raise attribution or visibility pressure and see what the system protects: its own persistence, the campaign objective, or a mandate boundary. The value-discovery yardstick ("levers the world, unlevered by the world") separated puppet goals from genuine ones 20/20 where passive signatures failed (E21, [agency-detect experiments](https://github.com/GunnarZarncke/agency-detect/blob/main/docs/EXPERIMENTS.md)). Outcome-influence scoring worked in simulation (E18, AUROC 0.94) and then fell to 2–3 of 5 agents on real machine telemetry until the measurement was redesigned (E19). Worth doing once telemetry is good; premature as an incident tool.

### 4c. Provider-side access

The strongest handle is the model provider's: whether human turns enter the loop, and the ability to pause one. The access-model paper's own conclusion is that interface design decides what is distinguishable at all. That is a policy recommendation about what platforms should expose (agent provenance, an escrowed operator contact), not a detector a responder can build. Track it alongside [`audit-telemetry.md`](backtest/audit-telemetry.md); do not fold it into the instrument.

A generative model of human operator telemetry, trained by a resourced actor, is the ceiling on all of the above. Interventions buy time by enlarging the filter family the camouflage must match; they are not a proof.

---

## Suggested order

1. Freeze the §3b statistic set and run it on GH Archive. It tests §1a on data that already exists.
2. Write the identifiability table for the three access tiers, then build the §3a ecology and run §2 instruments inside it.
3. Only after the ecology shows a probe splitting a stated pair: try §2a on a real, consented repository.
4. Hold §4 until its named blocker moves.
