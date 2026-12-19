# Physical grounding and stability research plan

The first target is a finite joint handover with delayed signals, imperfect observations, shared disturbances and physical construction. Ask whether the participants can keep the probability of irreversible harm below a scoped budget or recover to a region with stable recourse. The system can fail. The model should say how a failure gets into the bound and when the bound stops applying.

## Checked first model

[PhysicalModel.lean](PhysicalModel.lean) uses Lean 4.28.0 and Std. From the repository root run

```sh
lean drafts/lens-bridge/PhysicalModel.lean
```

| Result | Scope of the proof |
|---|---|
| `tooLate` | Each listed route has a summed lower bound. Impossibility follows for correction issued after the common start time if the route family covers all actual arrivals. |
| `hiddenChoice` | Two identical observations induce the same distribution over mutually exclusive successful actions. At least one success probability is at most one half. |
| `jointFailureBound`, `sharedShock`, `sharedIsLaw` | The joint failure mass is at most either marginal. Two valid laws keep the marginals fixed and attain p and p² respectively. The shared event also suppresses notification. |
| `riskTransfer` | One finite coupling transfers the model risk plus the probability of scope escape. The joint law, its interpretation as the actual marginals and the harm implication are supplied. |
| `handoverHarm`, `pendingTail`, `recoveryBasin` | Per-history bounds yield h/(h+q) for harm by any finite horizon, a geometric pending tail and a lower bound on recovery. Pending successors can carry the full history. The proof uses no independence between rounds. |
| `physicalBasin`, `physicalRecovery25` | In a timed example, a pending round constructs shared wiring and advances the clock. A shared shock can disable two fallback routes and hide the notice. With the toy laws, probability of harm by any horizon is at most 1/201 and the probability of recovery by round 25 is at least 99%. |
| `persistentBlindSpot` | A 20% initial recovery chance can coexist with 80% pending probability forever. A failed trial in the example reveals a persistent fault. |
| `stableModesUnstableSwitching` | Both fixed modes clear the state in two steps. The alternating sequence grows as 4ⁿ. |
| `commonDrift`, `scoreTail`, `geometricDecay` | A common drift condition gives the finite-horizon expected-score bound and a bound on probability above a threshold. With zero disturbance the geometric factor decays to zero. The quantitative proofs work at arbitrary finite horizons. |
| `survivalBound` | Geometric survival upper bound for any finite exposure count given the conditional-hazard recurrence. Counting exposures and establishing the recurrence are inputs. |

The numerical handover models confirmation as a timely successful signal, an armed local timeout and the availability of at least one route. It treats round outcomes as a finite joint event and post-resolution states as absorbing for the first-exit computation. The hazards are test inputs. Neither the toy transition nor the general mass proof establishes that a real notice witnesses recourse, that the timeout remains powered, or that each wiring changes according to the stated timing and dependency model. The checked recovery bound describes entry, and the draft has no retention claim about the concrete recovered state. Infinite-horizon interpretations of the finite bounds require a consistent process and the appropriate limit argument.

## 1. What this establishes about grounding and embeddedness

An interface proof has two grounding obligations. **Semantic grounding** identifies concrete referents and says what would count as successful correction, damage or recovery. **Causal grounding** justifies the modeled response to actions on those referents, including actions that alter the apparatus used to observe or intervene. Agreement on passive traces is compatible with disagreement after a handover. For instance, an indicator can track a switch perfectly while an alternative power source still lets the machine run. Test the switch together with the actual cessation criterion.

Represent reference, observation, calibration and authorization as physical and institutional processes in the same model. Their descriptions can use an analytical viewpoint without giving any actor global access. Auditors and corrective actors use only available histories, time and resources. They can be delayed, influenced, replaced or disabled. A certificate about an interface requires independent evidence for the assumptions it consumes. If the certificate is used to establish the independence of its own only evidence source, identify a prior warrant or an invariant of jointly maintained evidence, and test the initial case separately.

Model the agent boundary as a candidate cut for a claim and horizon. Bound the consequence of omitted cross-cut influence under interventions and future reconfiguration. A small nominal flow or sparse connection graph alone says little about control when an occasional signal can authorize an irreversible move. If two candidate cuts support the same claim, there may be no need to identify a unique agent. If the allowed construction distinguishes them, retain the distinction or restrict the scope. Finite propagation constrains causal influence even in an embedded model. It gives a lower bound on transmission time under the stated geometry. It supplies no upper bound on delivery and does not erase correlations due to shared prior events.

In TSA terms, this supplies proposed semantics and tests for MB1 and MB9. A faithful boundary model and a grounded operational predicate can be proved relative to explicit coverage and calibration premises. The physical model alone cannot discharge those premises. Grounding is preserved across a change only when the old referent is carried forward, a new one is legitimately adopted with a justified map, or the obligation is discharged. MB4a and MB5 become relevant when the authority or process supporting that judgment changes. A statistical statement about hardware cannot settle standing or value revision.

## 2. Minimal formal model

1. **Timed execution.** Begin with finite event times and bounded runs. State contains components, their connections, resources and authority, in-flight signals, monitor state and outstanding obligations. Each event has enabling conditions and possibly multiple consequences. A channel carries lower delay bounds and, when warranted, upper bounds. Permit loss, silence, stale readings, and asynchronous ordering. Give strategies actor-local histories. The scheduler and strategic actors get their own explicit access.
2. **Computation and construction.** Computational steps read and update through the current interfaces. Construction steps can add, remove, move or reconnect components, reassign resources or authority, and change monitoring, leakage and future action availability. Make intermediate construction states and in-flight messages explicit. Include a verification gate, containment during construction, and a response to a new unmodeled interface. Never assume that old evidence follows a newly built channel by default.
3. **Effects across interfaces.** Represent a physical event once and jointly apply all its outcomes. A shared resource loss can stop two actuators, delay notification and suppress the evidence that would trigger review. A reconfiguration can create leakage while also changing permissions and timing. Preserve the same event identity in each interface projection. Model a joint admissible distribution family or conditional bounds. Factor it only when the required independence holds under the actions, observations and construction history. Effects can propagate through chains of events and feedback, not just simultaneous updates.
4. **Residual effects.** Maintain an explicit class of out-of-envelope trajectories, including failed detection of missing couplings. Record how its probability is bounded, under which policy and horizon, and after which changes the bound expires. Residual effects can be placed in a conservative disturbance class if the capability and timing of that class can be defended. An unbounded residual may make the final risk bound vacuous.
5. **Harm and recovery.** Let adverse events include irreversible failures, loss of reference or effective recourse, and false assurance followed by exposure. Specify which are recoverable and by when. Recovery can restore the old interface, establish equivalent recourse in a new institution, or retire a subsystem with surviving obligations transferred. Give each option a concrete test of legitimate discharge.

## 3. Prove a bounded-risk transfer theorem first

For the same observation-based policy in scope, seek a coupling of real and modeled executions with a good event G. On G the timed physical abstraction is valid, including during construction, and every real harmful history maps to an abstract harmful history. Require the model-side marginal to be in the defended family of joint laws. If the modeled worst-case probability of harm by T is ε and the probability of the complement of G is at most δ, conclude

    Pr_real(harm by T) ≤ min(1, ε + δ).

The δ term includes scope escape, semantic mismatch and invalid physical refinement as applicable. A statistical confidence level about a fitted δ is a separate statement about the evidence procedure. An abstract proof must quantify over the allowed schedulers and strategic responses while implementing one feasible policy. Excluding hostile histories from the probability model needs a justified physical or institutional constraint. Qualitative trace inclusion alone gives no probability transfer. Matched laws or conservative conditional probability bounds do.

Use finite distributions and a single common-shock counterexample first. With two fallback channels each failing marginally with probability p, an independence model predicts both fail with probability p². A single shared failure can make it p. Keep marginal calibration fixed while changing the dependency at construction. Confirm that a joint-law proof covers both, and that off-scope risk is charged once as an event with multiple consequences.

## 4. Distinguish exposure, recovery and convergence

- **Finite-horizon exposure.** Prove a barrier or bounded first-hit probability through the construction and reassessment sequence. A nonnegative supermartingale that is at least one on the stopped bad set can supply a threshold bound if its initial expectation and conditional drift are established under all allowed successors.
- **Positive stability basin.** Specify a nontrivial initial set B, a region C of operational recourse and an observation-based policy. Ask for a uniform lower bound on reaching C by T before irreversible harm, then a quantitative bound on staying in or returning to C under shocks. Include pending obligations and evidence availability in C. MB6b concerns a separate correction-supporting basin predicate. Prove any link explicitly.
- **Long-run behavior.** Test drift toward C outside C, a rate or tail for recovery, and a bound on subsequent exits. With persistent disturbances it can be appropriate to prove recurrence or concentration near C. Convergence of histories, convergence in distribution and bounded recovery times are different conclusions. A system can recover rapidly on each excursion and still eventually suffer a rare irreversible failure. Check the lifetime bound separately. Repeatable conditional risk bounded below at every exposure can force eventual failure, whereas a summable sequence of upper bounds can give a meaningful lifetime bound. Report expected frequency or occupation when those are the claims the evidence supports.

Risk, legitimacy and stability need a common carrier. A locally successful policy that preserves operation by losing the humans' power to correct can look stable under the wrong state predicate. Test all three claims on the same histories.

## 5. Work order and exit criteria

| Stage | Deliverable | What would force a revision |
|---|---|---|
| A. Finite model | Checked toy kernel. Next make policy observations, each in-flight signal and intermediate construction step explicit. Tie confirmation to a recourse test and quantify over declared schedulers. | Hidden-state action choices, instant feedback, omitted construction states or stale certificates that remain usable by definition. |
| B. Separations | Checked same-marginal joint effects and hidden-choice examples. Next hold a concrete TSA audit fixed across distinct intervention histories and test which existing field sees the difference. | Lens already distinguishes the pair, or the allegedly physical transition violates the declared constraints. |
| C. Transfer | Checked the finite coupling implication. Next instantiate it with a concrete and abstract handover and defend bounds on missed scope escape and calibration error. | Independent marginal certificates cannot bound joint exposure. A scope escape consumes the risk budget before the planned operation. |
| D. Stability | Checked entry, drift and survival bounds and switching and persistence separations. Next add post-entry retention and compare mandatory recovery, indefinite delegation and legitimately authorized permanent transfer. | Safety at each step permits indefinite delay, or recovery provably relies on observations or resources the actors lack. |
| E. TSA interfaces | Compare conclusions with MB1, MB9, MB4/4a, MB5 and MB6. Use physical counterexamples to test the seven conserved fields and joint vector CCI constraints. | Existing premises are too weak or refer to different carriers, histories or permissions. Record the exact adapter, new evidence obligation or proposed theorem change. |

Estimate or bound channel delays, interference, shared failure modes, review capacity and detection latency using measurements, physical constraints or justified conservative bounds. Include interventions and topology changes in evidence collection. Record the tested operating range. Where empirical data cannot constrain a parameter, report sensitivity and the break-even bound needed for the claim. Move beyond finite models only when a specific missing effect or proof obligation requires it.
