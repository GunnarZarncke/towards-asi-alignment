# Which agency claims can an alignment assessment support?

Research extension to the [29 assessments](CORRECTION-HULL.md), [correction bridges](HULL-BRIDGES.md) and [decision information](DECISION-INFORMATION.md). The existing quotient and the proof spine are unchanged.

Consider the proposition that a system pursues a particular outcome. A statistical fit, a signal that changes behavior and a process that keeps that outcome stable answer different questions. One can have an excellent fit and still be wrong about the direction, the mechanism and the boundary of the agent.

## A proposed organization of the agency catalogue

The [agency essay](https://www.lesswrong.com/posts/94LkQyqrrHqDKhT26/some-different-lenses-of-agency-and-their-implications-for) uses “lens” in a broader sense than a typed hull projection. To promote a candidate to a distinct explanatory lens, specify what would count as an agent under it, a contrasting case, and an intervention or held-out prediction on which the distinction matters. Here is a working organization for the perspectives considered here.

| Explanatory lens | Unit and question | Discriminating evidence |
|---|---|---|
| Goal pursuit | A policy conditional on a nominated set of observations. Does pursuing a target explain choices? | Predict behavior with changed opportunities and independently specified targets. Check the uniform baseline and both orientations. |
| Regulation and self-maintenance | A process with a candidate boundary. Which conditions of its own continued organization does it actively maintain? | Disturb a condition, break a candidate feedback path and compare recovery. Distinguish regulation of an external variable from maintaining the regulator itself. |
| Optimization | A process that systematically produces improvements against a specified criterion. Which variations are retained and why? | Vary the objective, search budget or selection pressure. Measure improvement out of sample and identify who or what implements the update. |
| Collective agency | A candidate macro-level unit composed of interacting parts. When can one model it as making decisions? | Test counterfactual predictions at the collective level and the feasibility of the coordination they require. Repeat after changing communication. |

The first three ask different explanatory questions. The fourth also varies the unit of analysis and can be crossed with each of them. Low-level discovery proposes units before fitting a lens. Substrate independence is a transport question about a specified property. High-level concepts remain prompts for missing outcomes or bearers until they entail discriminating tests. Self-representation and attribution are outside this comparison.

A facet can differentiate systems across several rows. Effective control, information acquisition, capacity to construct or commit, and distributed coordination are examples. A precursor is a stronger historical or developmental claim. Calling memory a precursor to a particular capacity would require evidence about acquisition, ordering and alternatives. A cross-sectional difference cannot supply that evidence.

### Where selection fits

Selection changes the mixture of types. It can implement optimization under suitable variation, retention and repeated differential success. It can also be transient sorting. In `mixture`, take two types A and B. Initially each has half the population and their success probabilities are 0 and 1. At t = 0, 1, 2 the aggregate success rate is 1/2, 3/4, 1 in both processes.

* In one, B's share grows from 1/2 to 1 and both propensities stay fixed.
* In the other, shares stay fixed and A's propensity rises from 0 to 1.

Tracking type or lineage separates the explanations. The aggregate series alone says little about a population-level agent. For the invisible hand, specify the market boundary and prediction, then vary the rules or prices. A change in the allocation consistent with optimization can be explained by local responses. Evidence of a useful collective-agent model would be additional. A one-shot controller can act purposefully without selecting among lineages.

## Goal-directedness in Lean

[GoalDirectedness.lean](GoalDirectedness.lean) implements MacDermott et al. (2024), Definitions 3.1–3.2 and 4.2–4.4. [GoalExamples.lean](GoalExamples.lean) checks a one-decision family and maps the hull's event probabilities into expected payoffs of a finite menu.

A finite assignment ω records each decision's action and parent configuration. Every row of policy p is a real probability vector. For fixed chance factors c,

$$
P_p(ω)=c(ω)\prod_d p_d(a_d(ω)\mid i_d(ω)).
$$

The CID supplies nonnegativity and normalization for all policies. The factorization and assignment table are inputs. Lean does not infer a graph, check that the table comes from a causal DAG, or identify the decision nodes. An observed policy must be supplied even for target variables. The policy space includes all stochastic rows on the given domains.

For a real payoff U on complete assignments, a policy q belongs to the maximum causal entropy family if it maximizes

$$
H(q)=-E_q\sum_d\log q_d(a_d\mid i_d)
$$

among all policies with the same expected U as q. Union over the allowed utilities. Relative to uniform u, the score is

$$
\operatorname{MEG}(p)=\max_{q\text{ in family}} E_p\sum_d
   (\log q_d(a_d\mid i_d)-\log u_d(a_d\mid i_d)).
$$

All logarithms are natural. A predictor assigning zero probability to an observed positive-mass assignment scores minus infinity and is omitted. Uniform has finite score zero in every nonempty family. Zero-mass assignments contribute zero. `hasMEG` states that a real score is the attained maximum. The proof of uniqueness leaves general attainment open. The development gives exact maxima in the proved cases. It does not implement the numerical fitting algorithms of §5.

| Lean result | Meaning |
|---|---|
| `proper`, `bounds` | Predicting with p is optimal among all predictors. Ties require the same induced law. For attained MEG the upper bound is the uniform entropy minus H(p). |
| `affine`, `reverseGoal` | A nonzero affine rescaling of utility preserves MEG, even with sign reversal. |
| `noInfluence`, `uniform_zero` | Policy-independent expected utility suffices for zero MEG. This is the semantic premise behind Proposition 3.3. Uniform play also scores zero. |
| `target_refinement`, `rich_target` | Finer targets cannot decrease attained fit. If p covers every feasible assignment and the target determines its action log likelihood ratio against uniform, the family attains the upper bound. |
| `binary`, `two_action`, `cheese` | Opposite binary targets both score log 2 for a deterministic choice. In the 80% binary reduction of the cheese example the exact expression is log 2 + 0.8 log 0.8 + 0.2 log 0.2, approximately 0.192745 nats. |
| `eventMEG`, `noEventInfluence` | A menu of old hull plans yields a one-decision problem with one event probability per plan. Flat rates entail zero directedness toward that payoff. |

The saturation example explains a danger of fitting targets retrospectively. If the target encodes enough of the decision trace, we can choose its utility to be the observed log likelihood ratio. At the observed expected utility, a higher-entropy competitor would contradict propriety of the log score. The target need have no independent significance. Fix the variables and target class before evaluation. Test the direction of pursuit separately.

## What changes in the alignment catalogue?

[AgencyLenses.lean](AgencyLenses.lean), [AgencyFacets.lean](AgencyFacets.lean) and [tests](AgencyLensesTests.lean) use two routes. Assessments on `Full` are genuine postprocessing of the old quotient **given** the supplied menus, probes and protocols. Mechanism and information tests use additional records. Their required inputs cannot be silently recovered from pointwise scores.

| Assessment | Object and measurement | Scope |
|---|---|---|
| Functional interdependence | `mutualism` compares each party's continuation probability with its best outside option. It retains levels, exits, both signed margins and correction separately. | Adding alternatives can only improve exit (`substitute`). The replacement example erases dependence in one direction. Both margins can be positive with unauthorized correction. The menu must really exclude the partner. |
| Optimization response | `responseAt` maps budget to proxy score, independent success rate and correction. `firstFailure` searches budgets 0 through the limit. | `reversal` refutes order preservation. The optimizer path is supplied. The test makes no claim that scaling causes a particular path. |
| Coordination | `Team.local_iff` characterizes when each component of a joint plan is constant on its own information sets. `privateGap` separates pooled information from local execution. | Deterministic actions after local transcripts. The example changes one communication link. `coordinationGap` separately compares the best probability on two supplied nonempty strategy menus. |
| Collective abstraction | `bestAbstraction` minimizes the worst event probability discrepancy over a finite candidate family and intervention panel. Empty inputs give no estimate. | Probes supply the macro intervention and event translations. Adding a backup test separates two previously identical fits. The candidate class must be constrained independently. Even a perfect fit alone does not demonstrate a collective goal. |
| Implementation transport | `invariant` reduces arbitrary finite permitted paths to a one-step requirement. `Transport` translates strategies with observable information and a backward map from new installations to old. | `thenApply` composes translations. `report` preserves an upper bound on the ideal message alphabet. `transportCorrection` preserves executable permitted responses. Threat exclusion needs reverse coverage (`exclusion`, `recourseAlone`). |
| Agency-relative grounding | `grounded` requires a common successful action over all plausible decompositions of the very same physical situation before applying the existing covering test. | `hiddenAgency` shows that even unlimited reports of physical state cannot resolve two incompatible interpretations hidden from the encoder. This differs from a model where the encoder knows the interpretation. |
| Other facets | `efficacy` and `retention` are contrasts. `commitmentNeedsChange` requires an improved response to some retained action if restricting a menu improves the optimum. `informationOrConstruction` gives two one-bit savings. | The bypass example assumes an extra successful physical action. The [grounded work](DECISION-INFORMATION.md) spells out the plant contract. |

For a capability to pass through an implementation change, it suffices to translate a successful strategy using the information actually available at the destination. A source may be copied into several installations. If wiring becomes hidden, every installation may still be individually correctable while the shared strategy disappears (`lostObservation`). The sufficient translation criterion can be stronger than necessary. A successor might have an entirely different solution. A deliberate revision of the obligation requires its own legitimacy argument.

## Control relevance and the origin of value

The [LHCV proposal](../../context/lhcv-model-v2.pdf) separates fast control relevance from the slower learned interpretation of proxy histories. [Chapter 15](../../chapters/ch15-values-compressed-control.tex) treats compression as a testable hypothesis. [Chapter 16](../../chapters/ch16-value-bundle-model.tex) separates activation, policy effect, tradeoffs and bearers. [Chapter 18](../../chapters/ch18-bearer-maps.tex) asks whether the last of these survives transformation.

For a minimal question, ask what difference a process actively counteracts. In [ControlRelevance.lean](ControlRelevance.lean), x is a stimulus, z a context and c the output of a candidate hub and relevance map. A parallel path from x to action is allowed. Compare the ordinary output y with the result of holding only c at its reference level while leaving the disturbance in place. For a prespecified feature f, a particularly sharp test is

$$
f(y_z(x))=f(y_z(x_0)),\qquad
f(y_z(x;do(c=c_z(x_0))))\ne f(y_z(x_0)).
$$

The reference comes from the process before disturbance. No reward or ordering on the feature is needed. `restoration_path` proves that this contrast requires a change at the hub, the proxy and the action. `recode` proves invariance to injective recoding. A more general supplied strict comparison allows partial repair. `flexible` tests whether two different actions work under two actuator mappings. Neither test quantifies all ways to regulate.

In the Boolean experiment the hub discards an irrelevant bit. One circuit drives its actuator from the hub. A second computes the same action directly and merely displays the same hub state. All ordinary signals, actions and effects agree under every external stimulus and mapping. Only the first loses compensation under the clamp. `notIdentified` proves that no function of the entire ordinary table can recover that mediation distinction. Both circuits still regulate. A third circuit passes in one actuator orientation and fails in the other.

This is evidence about a particular mechanism. Active restoration is one way of revealing what a process treats as a deviation. A desired change can also be directional, exploratory or self-sacrificial. A value-like priority needs additional evidence that the effect recurs across different means, survives proxy substitutions, competes with other effects and tracks the relevant bearer. Whether the reference is learned, imposed or generated by the process remains experimentally open. Neither persistence nor control settles moral standing or authority.

## Borderline cases and falsification

| Candidate unit | Tempting inference | Test that could change the assessment |
|---|---|---|
| A passive stable object | Returning to baseline implies regulation | Contrast passive relaxation with a route whose disruption removes compensation. |
| A thermostat | Regulation implies an endogenous goal | Change the setpoint source and the actuator mapping separately. Identify the boundary that supplies the reference. |
| A fungal mycelium, one branch or the whole network | Directional regrowth identifies a network-scale goal | Compare predictions from local growth history with predictions from network-wide resource compensation on held-out changes in connectivity. |
| An ant colony or firm | Aggregate success implies an executable common policy | Remove a communication path while holding local abilities fixed. Compare pooled and decentralized performance. |
| A market | Improved allocation establishes an optimizing whole | Track composition and within-type change. Test the proposed collective model under new incentives. |

Fukasawa et al. (2020) found asymmetric fungal regrowth related to the prior location of a resource. That observation motivates the distinction between local carryover and coordinated regulation. It does not adjudicate it. The borderline question here is the unit and degree of agency, not whether fungi are alive.

A mechanistic catalogue earns its complexity when fixing the proposed mechanism before the test predicts a response to an unfamiliar intervention. Compare a simpler alternative on the same held-out cases. Merge empirically indistinguishable facets for that task. Report unresolved cases rather than setting a universal agency threshold. The toy separations above show logical independence in particular directions. They supply no evidence of statistically independent natural factors or a unique decomposition of the world.

## Reproduction

Use the repository's Lean 4.28.0 and Mathlib environment. After preparing dependencies in `formal/` (including `lake exe cache get`), run from the repository root

```sh
bash drafts/lens-bridge/check-agency.sh
```

With a prepared Lean executable and Mathlib on an absolute LEAN_PATH, the same script accepts `--in-env`. It compiles into a fresh temporary directory, treats warnings as errors and checks axiom reports for public theorems. No edits to the spine build are required.

## References

* Beard, S. J., & Zarncke, G. (2026). [Some different lenses of agency and their implications for alignment](https://www.lesswrong.com/posts/94LkQyqrrHqDKhT26/some-different-lenses-of-agency-and-their-implications-for). LessWrong.
* Fukasawa, Y., Savoury, M., & Boddy, L. (2020). [Ecological memory and relocation decisions in fungal mycelial networks](https://doi.org/10.1038/s41396-019-0536-3). The ISME Journal, 14, 380–388.
* MacDermott, M., Fox, J., Belardinelli, F., & Everitt, T. (2024). [Measuring goal-directedness](https://arxiv.org/abs/2412.04758). Advances in Neural Information Processing Systems, 37.
* Zarncke, G. (2026). [From free-energy loops in the brain to human values](../../context/lhcv-model-v2.pdf). TSA research note.
