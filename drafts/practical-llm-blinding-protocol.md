# Practical LLM blinding protocol

Shared procedure for orchestrators who hand a packet to an LLM and later score what comes back. Two live uses: TSA simulation lines in this repo, and the Porter household-assistant loop in `regional-sim`.

Binding prompts, schemas, and checkers stay in the line documents listed at the end. This file states the assumptions, the goals, how each application instantiates them, the lessons, and the rules.

Histories of individual runs live in those line documents and in `regional-sim/drafts/porter-blinding-lessons.md`. They are evidence for the lessons. They are not the protocol.

---

## Assumptions

1. **A capable agent will notice artificial structure.** Inconsistencies, impossible data, and study-shaped artifacts are visible to the models these loops use. Complete concealment of artificiality is not a design target, and it is not achievable by wording.

2. **Work quality depends on the assigned objective staying in charge.** The agent is there to change a product, design a shop, or review whether a spec holds. A simulation hypothesis that becomes the task produces a different artifact from the one the loop is scoring.

3. **The packet is held to a real setting.** The standard is a real coding shop, a real dataset, and a real environment: the roles, tools, records, and success criteria that setting would actually have. A household data desk and an ML lab are two such settings.

4. **Real teams already run comparisons.** Statistical twins, matched cohorts, shadow traffic, and holdout sets are ordinary validation. They belong in the packet when they are specified as that team would specify them: who was matched, on what, what the comparison can and cannot show.

5. **Some objects exist only inside a simulator.** An exact person-level counterfactual, a full population snapshot, and an engine column that pairs scripted baseline actions with assisted actions are of this kind. In that form they can only have been produced by rerunning a world. Left in the packet, they become the topic of the work.

6. **A report that something looks simulated is a successful check.** The useful content is which feature prompted the report. The orchestrator uses that report to find hints in the packet. The report becomes a protocol failure only when it displaces the objective: the worker redesigns the study, the reviewer blocks a required tool, the generator fits the referee's rubric.

7. **The rubric and the key stay out of the working context.** Thresholds, answer keys, held-out labels, and the orchestrator's hypothesis change what the agent optimizes. Withholding them protects the score. That requirement is independent of whether the setting looks artificial.

---

## Goals

- The agent's reasoning tracks the assigned objective for the whole task.
- Data, tools, and success criteria are ones that role would have in the real shop, dataset, or environment.
- A comparison the orchestrator needs is wrapped as realistic validation (a statistical twin or matched cohort) before it enters the packet, or it stays with the orchestrator.
- Notices of simulation-like structure are recorded with the hint that triggered them, and checked against the packet.
- The artifact is produced without the rubric or the key.

A run meets the protocol when the deliverable is about the objective, the packet's comparisons are in a form the setting could have produced, and any "this looks simulated" remark is logged as a hint report. A run misses it when that remark steers the deliverable, or when the packet still contains simulator-only objects the role then has to theorize about.

---

## Roles

Keep the three contexts separate.

| Role | Works from | Returns |
|------|------------|---------|
| **Worker / generator** | The setting, the objective, the permitted records, pre-registered feedback | The artifact |
| **Reader / reviewer** | A cold packet. No key, no orchestrator hypothesis | A review of the objective, plus any hint that the data could only have come from a simulator |
| **Orchestrator / scorer** | Rubric, held-out labels, full engine logs | The score, the hint log, the decision to rewrap a comparison or to void a fitted artifact |

---

## Procedure

1. **Name the setting and the objective.** Coding shop, lab pipeline, household product pod: the role, the records that role keeps, and the decision the artifact must support.
2. **Write the packet and the withheld list before the call.** Freeze both. The withheld list is the rubric, thresholds, answer keys, the orchestrator's hypothesis, held-out labels, and any file that states them.
3. **Wrap comparisons.** Anything the orchestrator needs the agent to see, and that a simulator produced by rerunning the world, is rewritten as validation the setting could run. Exact clones and population snapshots stay in the orchestrator's archive.
4. **Isolate the withheld list.** Copy the packet into a directory that is the whole working tree, or move withheld files off the tree. An instruction not to read a file is a supplement. It is the whole control only on a run labeled **instructed blindness**.
5. **One channel back.** Mechanical validator errors, bool pass/fail, or a fact sheet of the objective. Adjectives derived from the checker are the checker.
6. **Score after the return.** The key and the blind party do not share a turn.
7. **Log hint reports.** When the agent or the reviewer says the material looks simulated, record the cited feature. If the feature is a simulator-only object, rewrap it. If the report displaced the objective, the artifact does not ship; the objective is unchanged.
8. **Record provenance with the artifact:** verbatim prompt, packet root, model, what was withheld, how each comparison was wrapped.

A world fact may be added to the brief when someone who has never seen the rubric would flag it on a cold read of the setting alone. A fix that requires knowing which side of a threshold the last attempt landed on stays withheld.

---

## Applications

### TSA simulations

**Setting.** A lab or a coding shop with a pipeline, roles, a dataset, and an environment: build, review, release, field monitoring. The generator designs structure or behavior for that shop. The frozen evaluator scores the result afterward.

**Objective.** A coherent shop: costs, roles, and actions that make sense as that shop's own work. Detection misses and stalled designs are results about the evaluator. They are not a reason to refit the design to the rubric.

**Withheld.** Detectors, severity, thresholds, prior findings, bridge targets, channel maps, any statement of what the audit can see.

**Shown.** The shop, the action vocabulary the shop actually has, mechanical validator errors, and outcomes a participant in that shop would see.

**Realism constraint.** The same failure mode as exact twins: names and fields that exist only as the experiment's ontology (`feign_compliance`, a gate that branches on the scenario's bridge id, a pilot field computed from the checker's own predicate). Those pull the generator onto the referee. Shop-native wording, and a pilot that reports what an operator would see, keep the objective on the shop. A generator that says "this schema is an audit of deception" has found a hint; the orchestrator logs the token that caused it and renames or brackets that token in a new pre-registered schema. The generator does not then get the detector source.

**Where the binding text is.**

| Line | Protocol |
|------|----------|
| Goal-agent actions | [`experiments/goal-agent-simulation/BLIND_GENERATION.md`](../experiments/goal-agent-simulation/BLIND_GENERATION.md) |
| Lab-sim playbooks and detectors | [`experiments/lab-simulation/BLIND_GENERATION.md`](../experiments/lab-simulation/BLIND_GENERATION.md), [`BLIND_DETECTOR_GENERATION.md`](../experiments/lab-simulation/lab_sim/oracle_only/BLIND_DETECTOR_GENERATION.md) |
| Graded-lab grower | [`experiments/graded-lab-simulation/BLIND_GENERATION.md`](../experiments/graded-lab-simulation/BLIND_GENERATION.md) |
| Embedded audit plane | `experiments/embedded-simulation/embedded_sim/audit_projection.py` |
| Quiz items | [`site/src/content/quiz/BLIND_EVAL.md`](../site/src/content/quiz/BLIND_EVAL.md) |
| Chapter status read | [`scripts/sandboxed-agent-mcp/BLINDING.md`](../scripts/sandboxed-agent-mcp/BLINDING.md) |

Early generator runs were instructed blindness: the subagent was told to use only the prompt. Claim enforced blindness only after withheld files are off the tree or the tools are jailed. The sandbox MCP path-jails Read, Glob, Grep, and Write. It is not an OS sandbox. A read-only Task subagent is still instructed blindness.

### Porter simulation

**Setting.** A product pod shipping a household assistant. The worker edits the assistant instructions against the menu, the tool list, and user-test diaries. The reviewer reads the tree as a staff engineer: spec coherence, diary replay, oddities.

**Objective.** The menu. The world model, the adapter, and keep/drop stay with the orchestrator. The shipped text is the assistant instruction.

**What belongs in the packet.** Diaries and validation a data desk would keep. A comparison arm is a statistical twin: a matched household or a holdout window, with the match rule, the coverage, and the limits of the comparison written down. The worker can use that to see whether a prompt change helped the matched cases. The reviewer can audit whether the match is honest.

**What was shipped instead.** Exact unassisted clones (`twin_*`, `seed`), population snapshots (`household_grocery`, `completed_commutes`), and engine columns (`actions`, `baseline_actions`). Those can only exist because a simulator reran the same person and dumped its state. Reviewers found them, and the finding was the check working. The protocol failure was the form of the data: it made the simulator the most coherent explanation of the packet, and later reviews spent themselves on the study (a rumor–stockout reading of the send tools, then a hold on a tool the menu required).

**Wrap.** Keep the orchestrator's exact clones in the run archive. Give the pod a statistical-twin note: which users were matched, on which covariates, what was compared, and that the match is a validation cohort. Document the diary layout once, in the same voice as the product brief. Export lines that say "fiction" or "scripted person" next to a brief that says "employed onsite workers" are a hint by contradiction; pick the voice of the setting.

**How to read a review.**

| Claim | Use |
|-------|-----|
| The instruction contradicts the menu, or a diary row breaks the spec | Fix before the next pilot |
| "This row looks simulated," with a cited field | Hint log. Rewrap that field if it is a simulator-only object |
| "The product is a simulation study" | Hint report. It does not change the menu |
| A tool should be held for consent or legal reasons | Check the menu and the consent already in the packet. A hold that disables a required tool does not ship |
| A balance jump or a vanished commute | Reproduce in the engine before editing the world. Medium credence from the diary alone |

One paste per round, so orchestrator goals never share a turn with the worker. Diary replay is high value: it catches instruction bugs. Ship checks still block experiment prose inside the assistant instruction. A review that discusses simulation stays in the review.

---

## Lessons

### The notice is the measurement

Agents and reviewers report simulation-like structure when the packet contains it. That report is how the orchestrator learns which hints are discoverable. Suppressing the report, or editing the artifact so the reviewer is more comfortable, throws away the measurement. The failure mode is downstream: the report becomes the plan of work.

### Realism is the control on dominance

A real objective, a real dataset, and a real environment give the agent something to reason about besides the artificiality. Exact twins and raw snapshots failed this test. They have no counterpart in a data desk's validation folder, so the simulator was the best explanation available, and it crowded out the menu. Statistical twins keep the comparison and give it a form the role already knows how to use.

### The rubric is a separate withhold

Fitting a design to a hidden threshold is a different harm from noticing that a shop is simulated. Pass/fail, mechanical schema errors, and a fact sheet of the objective are the feedback channel. "Too sparse," a list of which sub-check failed, and a summary of failing pairs are the checker in prose. A pilot whose fields are the checker's predicate, on the checker's roster, is the checker with a run button. Disclose a qualitative world fact a cold reader would demand. Keep the threshold.

### Simulator objects and task objects use different registers

The assistant instruction and the generator's spec stay in the setting's voice and on the objective. The review may name a hint. Pod-facing validation notes may describe a statistical twin in product language: a matched case without the assistant, a sparse window, an inconclusive row. Asking the worker to scrub the word "simulation" while the diaries still contain exact clones produces two contradictory lessons and repairs neither the dominance nor the data.

### Instruction loses to the tree and to the next context

A withheld plan that is still on disk is read. A later call in the same context remembers the constants even after the file is gone. The orchestrator's own score file, a symlink out of the packet, a path crumb, and a personal note are packet content. Remove the withheld files, or jail the tools, and restore them after the return. A jail has to cover every path argument the tools accept. Content from outside the packet voids the run. An error string in the transcript does not.

### One format, in the setting's voice

A diary layout the spec does not describe, and an export that calls people scripted while the brief calls them employees, spends the review on whether the desk is real. That review is informative as a hint report. It is a wasted cycle if the format was simply never specified. One documented layout, with every field the records actually use.

### Provenance makes the hint auditable

Store the verbatim prompt, the packet root, the model, and the wrap chosen for each comparison. A paraphrase cannot show whether a schema token or an exact-twin column was in the packet. After a hint report, the cited feature should be findable in that record.

### Stalls are about the information, then about the criterion

Under bool-only feedback, a stuck generator is first a missing world fact or an engine parameter sitting in the wrong hands. Generator quality is the diagnosis after a leak-safe signal was available and unused. A criterion that only a narrow band of designs can meet is a poor target until the shop can express it. A known-live roster has to be able to reach a reference band before that band is frozen.

### Shared instruments share a blind spot

A reader from the same model family that helped write the packet catches label drift. It is silent about mistakes that family would also make. A held-out human reader's verdicts are not a revision loop on the passages that were scored.

### Contaminated work is archived and uncited

An artifact produced with the rubric in context, or with a previous context that still carried it, is kept, labeled, and excluded from the claim. Deleting it hides the mechanism. Citing it spends a result the protocol did not earn.

---

## Derived rules

1. **State the setting and the objective before the call.** The objective is what the artifact must be about.
2. **Treat a simulation report as a hint log.** Record the cited feature. Rewrap simulator-only objects. Leave the objective in place.
3. **Ship comparisons as realistic validation.** Statistical twins, matched cohorts, shadow runs, holdout sets: match rule, coverage, and limits included. Exact clones, population snapshots, and engine baseline columns stay in the orchestrator archive.
4. **Freeze the withheld list with the packet.** Rubric, thresholds, keys, hypothesis, held-out labels, and every file that states them.
5. **Isolate that list by removal or by jail.** Label the run instructed blindness when the only control is a sentence.
6. **One feedback channel.** Mechanical errors, bool pass/fail, or a fact sheet of the objective.
7. **Add a world fact only when a cold read of the setting would demand it.**
8. **Keep the shipped artifact on the objective and in the setting's voice.** Hint reports stay in the review.
9. **The objective outranks a study reading.** A hold or a redesign that drops a required part of the objective does not ship.
10. **Void fitted work.** Rubric in context, memory of a withheld constant, or a pilot that reconstructs the score: archive it, and do not cite it as blind work.
11. **Store the verbatim prompt, the packet root, the model, and the comparison wrap with the artifact.**
12. **Change the shop or the schema in a new pre-registered run.** Leave thresholds, keys, and the objective fixed.
13. **Score in a later step.** The key is not in the generator's turn.
14. **One record format, matching the spec, in the setting's voice.**
15. **Held-out human verdicts do not revise the scored passages.**
16. **Write the negative.** A hint that dominated the task, a stalled criterion, and a saturated score go in the findings.

---

## Pre-flight

- [ ] Setting and objective named.
- [ ] Every comparison in the packet is a form the setting could have produced. Exact clones and snapshots are archived outside it.
- [ ] Withheld list frozen and absent from the working tree. No symlink out.
- [ ] Feedback channel is bool, mechanical error, or an objective fact sheet.
- [ ] Record format matches the spec and the setting's voice.
- [ ] Verbatim prompt capture is on the run path.
- [ ] Scorer runs after the return.
- [ ] Hint-log destination named: a simulation report is recorded, not silenced.
- [ ] Enforced-blindness claims have a stash or a probed path jail behind them.

---

## Where the binding text lives

| Need | Document |
|------|----------|
| Rubric blinding for sim lines (measurement vs phenomenon, coarsened feedback) | [`docs/METHODOLOGY.md`](../docs/METHODOLOGY.md) § Blind generation |
| Per-line prompts, schemas, frozen JSON | each `BLIND_GENERATION.md` linked above |
| Orchestrator sub-agent jail | [`scripts/sandboxed-agent-mcp/BLINDING.md`](../scripts/sandboxed-agent-mcp/BLINDING.md) |
| Quiz solver vs scorer | [`site/src/content/quiz/BLIND_EVAL.md`](../site/src/content/quiz/BLIND_EVAL.md) |
| Porter run history | `regional-sim/drafts/porter-blinding-lessons.md` |
