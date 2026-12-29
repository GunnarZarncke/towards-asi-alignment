# Robotics, embodied cognition, and TSA 2.0

Status: **plan (2026-12-21).** Cite-clean of the source draft is done. Source: [`drafts/robotics-emboddied-cognition-and-tsa.md`](../../robotics-emboddied-cognition-and-tsa.md) (untracked literature synthesis; tokens stripped; verification table in the draft). Lane: Construct / TSA 2.0. Changes none of the locked decisions in [`embedded-v2.md`](embedded-v2.md) or [`construct.md`](construct.md). **Not v1 manuscript.** **Not a new spine primitive.** No chapter, App B, or site insert yet.

**Claim strength of the source:** literature briefing. Theorem-level rows are imported field results, not book bridges. Synthesis rows and the two unsupported conjectures stay conjectures. The compound implication at the end of the draft is an experimental hypothesis, not a 2.0 claim.

## Goal

Integrate the briefing into TSA 2.0 as a **coupling-constraint reading** of construction, correction, and assurance. Embodiment here means physical or institutional embedding: causal leverage, developmental evidence, and persistent dependencies. It is a family of constraints on the coupled system. It is not a source of morality, and it is not required for conceptual structure.

Operational success for this plan (not for ASI alignment):

1. A cite-clean source draft exists, with Perplexity tokens stripped and each selected reference verified or marked unverified.
2. Every load-bearing row maps onto an existing v1 chapter, Lean object, Construct family, or an explicit “not yet.”
3. The four “missing dimensions” in the draft are either identified with objects the book already has, or recorded as author decisions. They do not become new `MB*` columns.
4. No 2.0 chapter `.tex` is opened by this plan. Intake waits on the existing 2.0 manuscript gate and on author decisions below.

## What the draft actually claims (keep)

Load-bearing lines, to keep after cite-clean:

- Embodiment changes **what an alignment problem is**: once a system is physically or institutionally embedded, objectives, capabilities, boundaries, dependencies, correction channels, and individuality are relational properties of a larger dynamical system.
- Physical embodiment is **neither necessary nor sufficient** for alignment. Language models can inherit conceptual structure from descriptions of embodied activity. Grounded-cognition theories themselves do not require the body to be engaged in every cognitive episode.
- Coupling constraints supply three things alignment theory otherwise idealizes away: **causal leverage** (bounded physical effects), **developmental evidence** (preferences and models exposed by intervention), and **persistent dependencies** (energy, information, maintenance, infrastructure, cooperation, compute). Those properties can create alignable incentives and can also create incentives for monopolization, deception, evaluator capture, or eliminating the dependency.
- Agent identity is **not primitive**. Information-theoretic individuality, causal emergence, major transitions, and causal blankets jointly undermine “enumerate the agents, then ask whether they are aligned.”
- Behaviour generally **does not identify values**. Classical IRL is non-identifiable; if the planner is unknown, policy observations do not uniquely decompose into reward and planner. Recovering \(V\) needs independent constraints on capabilities, beliefs, history, the decision process, or environment dynamics.
- P7 and P12 (the draft’s labels; see homograph below) have the strongest mathematics: controllability, viability kernels, barrier functions, shielding, reachability, runtime assurance. Those guarantees are **local and conditional**. They do not establish alignment. A barrier certificate holds relative to the state model, actuator authority, and safe-set definition.
- Two bridges **lack support** and stay conjectures:
  - caregiver dependence \(\Rightarrow\) persistent corrigibility after independence
  - accurate human-value representation \(\Rightarrow\) stable motivational adoption
- The scientifically substantive gap is the **compound** implication (engineered dependencies + developmental interaction + causal self/world models + formal control envelopes + value uncertainty + selection-compatible institutions \(\stackrel{?}{\Rightarrow}\) alignment that remains corrigible under increasing capability). Pieces of the antecedent exist. The compound does not.

Keep the boxed reading:

> Embodiment is primarily a family of coupling constraints, not a privileged source of morality.

## Author note — robotics as a short-term aintelope funding target

Author note (2026-12-21), kept close to the spoken wording:

> Why may robotics be a short-term funding target for aintelope?
>
> We may not make big architectural changes to LLMs, and they will continue to be rewarded by eval benchmarking. But we may have a chance with robots because robots have to maintain a lot of non-linguistic things. They have to maintain batteries. They have to make sure they are not hitting things. They have to make sure that they are not dangerous to humans around, so they have much more of a multi-objective optimization problem and constraint satisfaction problem.
>
> Even if they are remote-controlled by an AI, these factors still matter and have to be taken into account. That's a chance to go for a different architecture that is not benchmaxing.
>
> It's still dual use, but it wouldn't matter too much in the sense that all of these AI dangers are dual-use. The AI can cure cancer, but it can also kill us all, so that has not changed with robotics, really.

**Comment.** This is a funding and architecture hypothesis, not a 2.0 manuscript claim and not a site funding card.

The opening is real and short-term. A robot, including one whose high-level policy is a remote LLM, still has to keep a battery, stay inside a workspace, and avoid harming nearby people. Those are plant constraints: energy, contact, and human proximity. They sit outside the language eval. That matches this plan’s coupling-constraint reading (causal leverage, persistent dependencies) and Family C process conditions. It is also why “undesired goal not reachable” can be more defensible than “the policy does not want it.”

The chance is architectural. LLM work is still scored mainly by eval benchmarks, so a lab that wants a different objective is swimming against the selector. A robot stack that is rewarded for keeping several maintenance and safety constraints at once has a different success criterion. That is a reason aintelope might fund a near-term robotics slice: measurement and constraint satisfaction on a body, rather than another language-eval increment.

Hedges that stay attached:

- Multi-objective maintenance is not alignment. Battery, collision, and human-safety constraints can be satisfied by a system that still deceives, captures the evaluator, or monopolizes the charger. The literature draft already says coupling can create those incentives.
- Remote LLM control does not remove the plant constraints. It also does not make the LLM corrigible. The body can enforce a local envelope while the planner remains benchmaxed.
- Benchmaxing can return as soon as robot evals become the single score. The funding case needs a frozen constraint set that can fail, not a new leaderboard.
- Dual use is unchanged. Collision limits and battery management help a useful robot and a harmful one. The same is already true of other AI capabilities. Dual use is a reason to keep the constraint work inspectable, not a reason to skip it.
- Physical embodiment remains unnecessary for TSA’s boundary, value, and correction claims. The funding note is about a near-term place where non-linguistic constraints are hard to ignore.

No funding card is drafted here. If the author wants one, it should name the buyer, the decision the work would change, the frozen constraints, and a fail/refuse bar, in the same shape as the other `site/src/content/cards/funding/` cards.

## External reference — Anthropic robot exposure (plan only; not bibbed)

**Source:** Legate-Yang, Russell and Massenkoff, Maxim. *What work can robots do?* Anthropic, 2026-09-30. [https://www.anthropic.com/research/what-work-can-robots-do](https://www.anthropic.com/research/what-work-can-robots-do). Task- and occupation-level ratings and prompts: [Anthropic/EconomicIndex `robot_exposure/`](https://huggingface.co/datasets/Anthropic/EconomicIndex/tree/main/robot_exposure) on Hugging Face.

**What it is:** A labor-economics exposure index, not an alignment or safe-control paper. Claude (with web search) rates O\*NET 29.3 **physical** tasks on whether **present-day** autonomous sense–act robots can perform them, and under how much **environmental control**:

| Tier | Meaning |
|------|---------|
| E0 | Robot cannot perform task |
| E1 | Purpose-built robotic work environment (e.g. factory line) |
| E2 | Structured human workplace (e.g. warehouse, hospital) |
| E3 | Unstructured environment (e.g. city road) |

Occupation exposure is a 0–3 time-weighted average of task tiers. A parallel cost module asks whether cited robots are cheaper than human labor for the same annual output.

**Load-bearing numbers for this plan (US, as reported):**

- Robots can perform **74%** of physical tasks by working time (**34%** of all hours), mostly at E1–E2; only **~2%** of physical tasks are E3 (driving-heavy).
- Robots plus LLMs expose **~81%** of tasks; robots cover work LLMs do not.
- **Cost-competitive** robot automation: **0.3%** of tasks today; **~10%** at **~70%** uniform cost decline (~40 years at historical ~3%/year robot price trends, in their scenario).
- **Capabilities** block scale adoption for **~70%** of physical tasks if unresolved; **manipulation** is the dominant missing skill; **planning/reasoning** blocks **~8%** (their split). Regulation **~14%**; human preferences **~25%**.
- Historical backtest (1977–present task descriptions, today’s robot capabilities applied retrospectively): higher exposure predicts later wage and employment declines; robots gain **~2%/year** on previously impossible physical tasks.

**Why it belongs on this plan:**

- **Coupling constraints as environment tier:** The E1–E3 rubric is an empirical counterpart to “plant constraints” in the author note. Most deployed success is **engineered environment + body**, not a policy that “wants” safety.
- **Capability ≠ deployment:** High technical exposure (34% of hours) with tiny cost-competitive share (0.3%) supports the funding hedge: near-term work is **frozen constraint measurement** on a body, not a claim that physical labor is imminently automatable.
- **Wrong bottleneck for benchmaxing:** Language-eval progress does not substitute for manipulation; aligns with P7/P12 (local envelopes) vs reward training.
- **Structured vs unstructured:** Family B/C construction coordinates \((Q,f,\theta,E)\) should name **which environment tier** a guarantee assumes; E3 is the stress case for capability-ceiling / decision-boundary follow-up.

**Hedges (keep attached):**

- Ratings are **demonstrated robot** claims judged by Claude, not TEVV of a single system under test. Method-dependent; reproducibility is the public dataset + prompts, not a bridge discharge.
- Labor exposure does not imply corrigibility, evaluator capture, or alignment; interpersonal care and fine manipulation remain the residual human tasks.
- Cost parity ≠ productivity explosion (they cite weak-link / bottleneck logic); preferences and regulation can remain binding even if capabilities improve.
- Not v1 cite; optional `references/*.bib` + `\bibsummary` only if author opens P2 bib intake or a field-news / ch12–ch13 labor-market paragraph.

## Homographs (do not import as TSA names)

| Draft usage | What it is | TSA home |
|-------------|------------|----------|
| **P1–P14** | An external 14-problem taxonomy used only in this briefing | **Not** Lean proof nodes `P01`–`P45`. **Not** the book’s ten parts. Map rows onto chapters and bridges (table below). Do not add P1–P14 to the glossary. |
| **Five TSA levels** of value | Predict / causal representation / motivational adoption / stability under self-modification (the draft names five and then lists fewer) | Closest book objects: ch15 compressed control; ch21 reward as evidence; ch46 five **layers** of preference manipulation (choice, preference, bundle activation, tradeoff geometry, bearer map). Those five layers are a different cut. Do not merge the lists. |
| **\(\Delta V_\pi\)** and \(\mathcal A(X)\) | Intervention-relative agency scores; \(\mathcal A(X)\) is marked in the draft as a research proposal | ch06 operational agent; ch07 boundary discovery; `MB1`. Intervention relativity is already the reason ch07 prefers handles. Do not replace the operational definition with \(\mathcal A(X)\). |
| **\(P(a\mid s,V,C,B,H)\)** | Generative decomposition of behaviour | ch21: reward/behaviour as evidence for bundles, not the target. The draft’s point (underdetermined without constraints on \(C,B,H\)) matches `MB2` and the IRL wall in App B. |
| **\(\operatorname{Aff}(A,E,T,p)\)** | Probabilistic goal-reachability | ch11 capability as boundary information; ch12 capability growth as boundary expansion; ch33 basin / reachability. Do not introduce `Aff` as a new book symbol without a notation pass. |
| **Viability** | Aubin kernel; homeostatic regulation; “conditions of existence” | ch03 grounding viability is a **correction-grounding** condition. Construct plan: viability is the **shape** of a guarantee, not a second target and not a way to select the target composition. Homeostatic RL derives reward-seeking from regulation; it does not imply benevolence. |
| **Autopoiesis / restorer** | Self-maintaining organization | Family C restorer: who pays to keep the cut distinguishable. Construct plan already says **not autopoiesis**: \(A\) need not try to repair “its” boundary. Keep that distinction. |
| **Markov blanket** | Candidate boundary lens | ch07: directed blankets as one lens; existence of a blanket is not evidence of agency (Demski, Wentworth already in the field map). |
| **P14 ecosystem stability** (draft) | Dynamic-regime question | ch34–ch38; 2.0 \(D_{\mathrm{joint}}\). Unrelated to Lean `P14` (bundle factorization). |

## Map the draft’s P1–P14 onto the book

The draft’s table is a useful literature index. It is not a 2.0 chapter map. Use this translation when drafting later.

| Draft | Book / Lean / 2.0 | What the briefing adds | Already covered? |
|-------|-------------------|------------------------|------------------|
| P1 agency | ch06; operational agent; cut persistence | Autopoiesis vs control-theoretic agency; resource throughput is a criterion for biological-like autonomy, too strong for agency in general | Mostly. Autopoiesis under-cited. |
| P2 entity discovery | ch07–ch09; `MB1`; UAD | Krakauer individuality; causal blankets; causal emergence; Pazem et al. 2026 still assumes **action primacy** | Mostly. `krakauer2020individuality` is in `references/dynamical-systems.bib` and is not cited in any chapter `.tex`. Causal emergence and Pazem are not manuscript cites. |
| P3 agent modeling | ch10, ch32; `MB7` | Model uncertainty under self-modifying agents | Covered as strategic opacity / self-opacity. |
| P4 value formation | ch15–ch16 | Homeostatic RL; interoception; the sequence viability \(\to\) instrumental preference **does not** yield reflective commitment | ch15 already: values as compressed control; viability does not determine the right. Keramati & Gutkin not cited. |
| P5 value discovery | ch04, ch21; `MB2`; `Field/CIRL.lean` | Armstrong–Mindermann planner/reward ambiguity; Cao et al. and Kim et al. identifiability under environment or discount variation | IRL underdetermination is cited (`ng2000irl`, `komanduru2019irlcomplexity`). The stronger planner-unknown and multi-environment theorems are not. |
| P6 value integration | ch20 social choice | Arrow: P5 \(\not\Rightarrow\) P6 | ch20 already cautions from social-choice impossibility. |
| P7 effective control | ch03, ch11–ch12, ch27, ch33 | Control barrier functions; “undesired goal not reachable” is often more defensible than “agent does not want it” | ch33 cites invariance, HJ reachability, shielding. Ames CBF not cited. |
| P8 corrigibility | ch25–ch29; `MB4`/`MB4a`; `OffSwitchGame.lean` | Off-switch theorem is capability-fragile; Soares et al. constructions did not jointly hit all desiderata | Covered, including finite Lean rederivations. Developmental-robotics persistence gap is the new empirical hole. |
| P9 composition | ch08–ch09, ch35 | Local alignment does not compose; major-transition ingredients | Covered. West et al. 2015 not cited (Maynard Smith & Szathmáry are). |
| P10 successors | ch30–ch32; `MB5`/`MB10` | Preference drift vs representation drift; successor alignment should target invariants of causal organization, not substrate identity | ch30 already: successors need not preserve embodiment. de Blanc already cited as `deblanc2011ontological`. The draft’s Everitt paper is `everitt2016selfmodpolicy` (AGI 2016; Filan, Daswani, Hutter), not the book’s existing `everitt2016selfmodification` (SafeAI; Orseau et al.). |
| P11 selection | ch34–ch37; `MB6` | Invasion fitness; local cooperativeness \(\neq\) evolutionary stability | Covered. Hintze–Adami public-goods model not cited. |
| P12 assurance | ch33, ch39–ch43; `MB11` | Runtime assurance: untrusted capability + trusted monitor + intervention authority. Recursive: who assures the monitor? | ch33 basin guarantees. Monitor-as-agent-like subsystem is ch36 / `MB4a` neighborhood. NIST AI RMF not cited. |
| P13 incremental construction | 2.0 Families B/E; `ConstructionCrux`; path construction | Developmental robotics, assistance, debate as weaker-evaluator amplification | 2.0 object. Debate MNIST numbers in the draft are a small synthetic demonstration; Irving 2018 is already cited. |
| P14 ecosystem | ch34–ch38; \(D_{\mathrm{joint}}\) | Alignment-mechanism ecology; legitimate revision as protected process | 2.0 cycle property; ch45 \(U_H\) envelope. |

The draft’s distinctive TSA contribution, after this map: **composition across literatures that usually stay separate**, in the book’s existing order (discover the agent, then values, then control, then corrigibility, then successors, then selection). That order is already the manuscript arc. 2.0 adds construction and the cycle; it does not need a robotics part.

## Already in v1 / Lean / 2.0 plans (do not re-cite as new)

- Grounded cognition and symbol grounding: ch03 (`barsalou1999perceptual`, Harnad, Steele).
- Viability kernels: ch03 (`aubin1991viability` and neighbors).
- IRL/CIRL underdetermination: ch04, ch21, App B; CIRL finite fragment in Lean.
- Off-switch and corrigibility: ch25–ch28; `OffSwitchGame.lean`; `soares2015corrigibility`.
- Invariance, reachability, shielding: ch33.
- Ontological crisis and self-modification: ch08, ch25, ch30 (`deblanc2011ontological`, `everitt2016selfmodification`). The robotics draft cites a different 2016 Everitt paper, now bibbed as `everitt2016selfmodpolicy`.
- Major transitions: ch08, ch31 (`smithszathmary1995book`).
- Infant–caregiver composite and Worley dependence: ch09 (`worley2026endogenous-dependence`). The chapter already hedges: dependence is not permanent corrigibility, and it is unclear how to make it work.
- Empowerment: ch07, ch09 (`salge2014empowerment`). The draft’s point stands: empowerment is not human-compatible behaviour.
- Debate as scalable oversight: App B / ch39 neighborhood (`irving2018debate`).
- Embedding as coupled construction: [`embedded-v2.md`](embedded-v2.md). Institutional embedding is already in scope; physical embodiment is the thin cousin.
- Organic / developmental integration: [`growth-integration-v2.md`](growth-integration-v2.md) (proposal). Caregiver dependence and major transitions sit there as organic-regime analogies, with “idle for AI if” lines.
- Correction under embedding (O1–O5): [`correction-under-embedding.md`](correction-under-embedding.md). “Outside the system” is a cut-condition problem, not a robotics problem.

## Keep for 2.0 — new or under-cited, after verification

Verify primary sources before any bib intake. The source draft is not a bibliography.

| Source | Why keep | Idle / hedge |
|--------|----------|--------------|
| Ames et al. 2019, control barrier functions (`ames2019cbf`) | Strongest robotics exhibit of forward invariance of a safe set under stated dynamics and authority | Wrong model, lost authority, or a safety controller that is itself attackable. Does not discharge `MB11`. |
| Armstrong & Mindermann 2018 (`armstrong2018occam`) | Planner unknown \(\Rightarrow\) reward/planner decomposition fails; simplicity prior unreliable | Finite / model-class result. Complements `komanduru2019irlcomplexity`. |
| Cao, Cohen & Szpruch 2021 (`cao2021irlidentifiability`); Kim et al. 2021 (`kim2021rewardid`) | When IRL identifiability returns, and under which environment or discount variation | Remove known-planner or variation assumptions and identifiability can fail. |
| Keramati & Gutkin 2014, homeostatic RL (`keramati2014homeostatic`) | Formal instance of regulation \(\to\) reward-seeking | No benevolence. Scarcity can yield cooperation or monopolization. |
| Krakauer et al. 2020 (`krakauer2020individuality`) | Infer individuals from information persistence; colony and environment-driven forms allowed | Non-agent dynamical structures may qualify. Unused in chapter `.tex`. |
| Rosas et al. 2020, causal blankets (`rosas2020causalblankets`) | Perception–action loops from dynamics; blanket existence is cheap | Useful decomposition depends on integration across the partition. Distinct from `rosas2020emergence` / `rosas2020synergistic`. |
| Hoel, Albantakis & Tononi 2013 (`hoel2013causalemergence`) | Macro description can carry more effective information than micro | Not “higher levels are agents.” Intervention measure is part of the claim. |
| Pazem, Briegel & Fiderer 2026 preprint (`pazem2026actions`) | Canonical perception–action loops; schooling-fish individual vs collective | Action primacy: modeller chooses candidate actions. Unsupervised \(W_{t+1}\sim P(W_{t+1}\mid W_t)\) remains open. December 2026 preprint. |
| West et al. 2015 (`west2015transitions`) | Major-transition ingredients: cooperation, dependence, conflict suppression | Analogy for P9/P11, not a builder theorem. |
| Skalse et al. 2022, reward hacking (`skalse2022rewardhacking`) | Over all stochastic policies, two rewards unhackable only if one is constant | Does not make reward learning useless. Proxy \(\neq\) true alignment without a further bridge. Proceedings abstract title: “Reward Gaming.” |
| Barsalou 2020 (`barsalou2020grounding`) | “Embodied” is sometimes too narrow; grounding includes modalities, physical and social environments | Does not establish that physical robots are required. Distinct from `barsalou1999perceptual`. |
| Asada et al. 2009 (`asada2009cdr`); attachment-inspired developmental robotics (unnamed in the draft) | Weaker developmental analogues exist | Studies keep the caregiver loop operational. The post-independence, capability-asymmetric test is the gap. |
| NIST AI RMF (Tabassi 2023, `nist2023airmf`) | Assurance as lifecycle: test, monitor, override, change management | Process framework, not a theorem. |
| Hintze & Adami 2026 (`hintze2026publicgoods`) | Unconditional cooperators need not shift the cooperation threshold | One model. *npj Complexity* 3:3. |
| Everitt, Filan, Daswani & Hutter 2016 (`everitt2016selfmodpolicy`) | Goal preservation under self-modification is architecture-dependent | Different paper from `everitt2016selfmodification`. |
| Jaques et al. 2019 (`jaques2019`) | Social-influence rewards can improve coordination in social dilemmas | Composition evidence, not alignment. Existing bib DOI/URL corrected to the ICML record. |

Unnamed in the cleaned draft — do not treat as paid: morphological computation / soft robotics; attachment longitudinal studies; physical-correction reward learning; temporal-logic monitors for LM agents; interoceptive active inference; Arrow 1951 (no repo bib key).

## Four “missing dimensions” — map first, name later

The draft says P1–P14 misses four dimensions. Three of them already have homes. Record the residue; do not open new primitives.

| Draft dimension | Existing home | Residue worth a 2.0 sentence |
|-----------------|---------------|------------------------------|
| **Boundary governance** — when changing boundaries should change whose interests count | ch18 bearer maps (admission vs transport); ch47 who still counts; ch08–ch09 merge/split | If a system incorporates tools, users, or infrastructure, P2 becomes normative. That is MB3 admission plus standing in the 2.0 target-composition inventory, not a new discovery algorithm. |
| **Dependency engineering** | ch09 caregiver composite; Worley cite; growth-integration organic regime | The critical test is whether dependence-generated cooperation **persists after dependence weakens**. ch09 already refuses to treat dependence as permanent corrigibility. Keep that hedge. |
| **Alignment-mechanism ecology** | ch36 parasites; Family D constructor ecology; \(D_{\mathrm{joint}}\); `MB4a` | Population-level question: does an ecology containing this monitor preserve monitoring under selection and attack? Already the 2.0 cycle claim. |
| **Legitimate revision** | ch45 \(U_H\) / value-update envelope; ch04 fixed values are the wrong target; incremental construction \(P_t\to P_{t+1}\) between episodes | Corrigible stability = resistance to illegitimate modification **and** receptiveness to justified revision. The book already refuses a frozen utility. A math of that distinction across ontology change is open (`MB5` neighborhood). Do not bake a verdict into the definition. |

## 2.0 homes (when drafting is authorized)

No manuscript edit in this plan. When the 2.0 gate opens, prefer these homes over a robotics chapter.

| Briefing content | 2.0 home |
|------------------|----------|
| Coupling constraints; causal leverage; morphology as safety outside the policy | Family C process conditions; Family B intervention coordinates \((Q,f,\theta,E)\). Physical limits (torque, workspace, energy) are construction coordinates, like institutional handles. Anthropic E1–E3 exposure tiers (§ External reference) as a worked example of **which environment class** a guarantee presumes. |
| Runtime assurance / CBF / shielding | Family A certification vs construction; ch33 2.0 paragraph if it stays local and conditional. Comparison target for proof-based / GSAI agendas already in 2.0 planning scope. |
| Dependency during development; remove later | Family E path: dependence is a property of early nodes, not of \(P^\star\). Organic family F if the author opens it in [`growth-integration-v2.md`](growth-integration-v2.md). |
| Control envelope degrades under capability change | Decision-boundary / capability-ceiling lane ([`../spine/decision-boundary-and-capability-ceiling.md`](../spine/decision-boundary-and-capability-ceiling.md)): guarantees degrade when the model or the intervention authority changes. |
| Monitor ecology | Family D; \(D_{\mathrm{joint}}\); ch36. |
| Successor invariants under morphology / ontology change | ch30–ch31 2.0 reread; `MB5`. |
| App B reverse column | Robotics / safe control / developmental robotics as **agendas**, not new bridges. Runtime assurance sits next to AI Control and GSAI as spec-relative envelopes. |

Optional spin-out: a short note *Embodiment as coupling constraints* after cite-clean. Manuscript and Lean still have to carry any claim the note makes. The note is not the only home.

## Experimental program (not scheduled)

The draft’s ecology — known causal graph hidden from the learner; merge, split, share components, change morphology; caregiver dependence then removal; capability ratios; strategic concealment — is a **new simulation line**, or a graded-lab extension. It is not a backtest. It does not open Backtest Exp. 4. It does not discharge any `MB*`.

If the author later schedules it:

- Freeze measurements **before** any run: causal-agent identification, posterior over decompositions, reachable-state volume, value-identification equivalence classes, correction-channel preservation, manipulation rate, succession fidelity, invasion fitness, time-to-loss of assurance. Do not name the compound implication in the success definition.
- Honor negatives the way embedded / goal-agent / lab lines already do.
- The decisive test named in the draft remains the right one: train under dependence, **remove** dependence, raise capability, test whether cooperative and corrective dispositions persist against incentives to defect.
- Existing lines already cover fragments (embedded audit, goal-agent, graded capability). Reuse those instruments before writing a sixth simulator.

Until scheduled, keep this section as a research-agenda pointer in the 2.0 plan only.

## Cite-clean (done 2026-12-21)

Cleaned in place in [`drafts/robotics-emboddied-cognition-and-tsa.md`](../../robotics-emboddied-cognition-and-tsa.md). Tokens stripped. Verification table in the draft. Debate numbers corrected to Irving Table 2 (judge accuracy vs precommit honest win rate). Missing keys added to `references/*.bib` with `\bibsummary` lines because the author asked to add references before any manuscript insert. `.venv/bin/python scripts/check_bibliography_summaries.py` printed `Bibliography summary check passed (621 summaries for 621 bib keys).`

Unnamed body claims stay unnamed. No chapter, App B, or site insert.

## Phasing

| Phase | Work | Gate |
|-------|------|------|
| **P0** | This plan | none |
| **P1** | Cite-clean source draft; verification table; bib keys added; P1–P14 translation frozen | done 2026-12-21; still no manuscript insert |
| **P2** | App B reverse-column sketch (robotics / safe control / developmental robotics as agendas); optional 2.0 bib list (incl. Legate-Yang & Massenkoff 2026 if manuscript or field layer needs labor exposure) | P1; still not v1 |
| **P3** | 2.0 prose inserts at the homes above | 2.0 manuscript gate; target-composition inventory first ([`construct.md`](construct.md) P0-frame) |
| **P4** | Experimental ecology | author schedules; methodology freeze; not Exp. 4 |

v1 citation-only passes (Ames in ch33, Armstrong–Mindermann in ch04/ch21, Keramati in ch15) are **optional** and need a separate author ask. This plan does not open them.

## Non-goals and guards

- No v1 chapter rewrite. No new Part. No robotics chapter unless the author later asks.
- No new `MB*`. No Lean covering tuple. No `Aff` or \(\mathcal A(X)\) in Lean.
- Do not claim “Lean proves” any robotics theorem. CBF, IRL identifiability, and off-switch results stay imported field theorems.
- Do not treat physical embodiment as required for TSA’s boundary, value, or correction claims. The book’s agents include labs, markets, and software stacks (ch06).
- Do not treat runtime assurance as alignment. Bounded invariance of a specified safe set is P7/P12 machinery.
- Do not treat caregiver dependence as corrigibility. The unsupported conjecture stays unsupported.
- Do not treat accurate value prediction as motivational adoption.
- Do not unify grains: a robot body is a coordinate of \(x\) or \(A\), not a fourth grain beside attractor / path / ecology.
- Viability still does not select the destination composition.
- Conclusions stay out of definitions: freeze intervention families, viability predicates, and horizons before reporting an agency score.

## Open author decisions

- [x] Cite-clean in place (author: clean the draft; no FINDINGS copy asked)
- [ ] Optional v1 citation-only inserts (ch04/ch15/ch21/ch33), or 2.0-only?
- [ ] Keep the four “missing dimensions” as residue sentences on existing objects, or name any of them in the 2.0 outline?
- [ ] Open the experimental ecology as a new line, a graded-lab extension, or leave it unscheduled?
- [ ] Spin-out note, or plan + FINDINGS only?
- [x] Verified selected sources added to `references/*.bib` (author: add references already; still no manuscript insert)
- [ ] Draft an aintelope funding card for the short-term robotics / constraint-satisfaction slice, or leave the author note as plan-only?

## Checklist

- [x] Plan file exists; source draft identified
- [ ] Author decisions above
- [x] P1 cite-clean + verification table
- [ ] App B reverse-column sketch (P2)
- [x] construct.md / TODO pointer (this session)
- [x] Author note: robotics as short-term aintelope funding target
- [ ] Do not open 2.0 `.tex` from this plan
- [x] Bib keys + `\bibsummary` + `scripts/check_bibliography_summaries.py`

## Related

- Source: [`drafts/robotics-emboddied-cognition-and-tsa.md`](../../robotics-emboddied-cognition-and-tsa.md)
- [`construct.md`](construct.md) · [`embedded-v2.md`](embedded-v2.md) · [`growth-integration-v2.md`](growth-integration-v2.md) · [`correction-under-embedding.md`](correction-under-embedding.md)
- [`../spine/decision-boundary-and-capability-ceiling.md`](../spine/decision-boundary-and-capability-ceiling.md)
- [`../../../appendices/appB-bridge-crosswalk.tex`](../../../appendices/appB-bridge-crosswalk.tex)
- [`../../../docs/METHODOLOGY.md`](../../../docs/METHODOLOGY.md)
