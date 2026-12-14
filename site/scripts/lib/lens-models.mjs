/** Model section for each lens card. Assigned onto LENSES in lenses-data.mjs. */

export const LENS_MODELS = {
  "history-value": `**Given.** A path: the sequence of states and actions from a start, written (s0, a0, s1, …), where s is a state and a is an action. A preference that ranks two such paths.

**Rule.** One path ranks above another when the preference says so. Two paths that finish in the same state can still rank differently, because the steps between are part of what is ranked. A [state utility](/cards/lens/state-utility/) ranks the snapshot alone. Storing the path inside an enlarged snapshot is the [record-carrying state](/cards/lens/record-carrying-state/).

**Leaves open.** Which paths the preference ranks higher. The preference is an input.`,

  "additive-route-value": `**Given.** A number on each transition, called r(from-state, action, to-state).

**Rule.** The score of a walk is the sum of r along its steps. Two walks that arrive at the same state can score differently when their steps differ. Split that sum into an [exact potential](/cards/lens/exact-potential/), which depends only on the endpoints, and a [cycle residue](/cards/lens/cycle-residue/), which is what remains on a round trip.

**Leaves open.** Which transitions deserve a high r.`,

  "exact-potential": `**Given.** A number Φ on each state, called the potential. (Φ is only a name for that table of numbers.)

**Rule.** Score a step from state s to state s′ by Φ(s′) − Φ(s): the potential after the step, minus the potential before it. Any loop sums to zero, because each increase is paid back on the way around. This is the part of [route value](/cards/lens/additive-route-value/) that a [state utility](/cards/lens/state-utility/) can already see.

**Leaves open.** Whether endpoints were the object someone intended. Exactness is a fact about this scoring rule.`,

  "cycle-residue": `**Given.** The [route score](/cards/lens/additive-route-value/) of a walk, and the exact-potential part of that score (potential at the end minus potential at the start).

**Rule.** Residue = route score − exact part. On a loop the potential terms cancel, so a nonzero residue means the round trip itself scored. A bare [state utility](/cards/lens/state-utility/) gives every loop the same value unless the state stores the walk, which is the [record-carrying state](/cards/lens/record-carrying-state/).

**Leaves open.** Which loops should score high. Inside a [non-compensatory constraint](/cards/lens/non-compensatory-constraint/) the residue can still rank one walk above another when the endpoints match.`,

  "state-utility": `**Given.** A number U on each snapshot. Snapshot means the state with no memory of how it was reached.

**Rule.** Prefer the snapshot with the higher U. At a maximum, a move to a strictly lower U is refused; a move that ties the maximum is accepted. U has no extra term for keeping a [correction](/cards/lens/correction-relation/) channel, so the maximum does not prefer to keep the channel. A per-step reward summed along a path is [route value](/cards/lens/additive-route-value/); the best value of that sum, as a function of the starting snapshot, is a state utility.

**Leaves open.** Whether the snapshot already stores everything that matters. If the path has to be stored, the object is a [record-carrying state](/cards/lens/record-carrying-state/).`,

  "record-carrying-state": `**Given.** A snapshot plus a record (the full history, a transcript, or a few bits about the route), and a number U on that pair.

**Rule.** Rank pairs by U. A [route score](/cards/lens/additive-route-value/) that depends only on the record equals U(after) − U(before). A round trip that a bare [state utility](/cards/lens/state-utility/) cannot price can be priced here, when the record changes along the trip. If two walks leave the same record and the route score still differs, this U cannot show the difference. U can accept a worse outcome on a corrected branch by paying the record back elsewhere. If the record does not contain the channel bit, "protect the channel" and "want to be corrected" are the same comparison. The channel coordinates are the [correction relation](/cards/lens/correction-relation/).

**Leaves open.** What the record is required to hold. That choice is part of the model.`,

  "outcome-lottery": `**Given.** A probability distribution P over outcomes (a lottery), and a ranking rule ρ that turns a lottery into a number or an order. ρ is the name of whichever rule the claim uses.

**Rule.** Choose the action whose lottery ρ ranks highest. The mean (expected value), a tail rule such as CVaR (the average of the worst fraction of outcomes), and a worst-case rule are different choices of ρ, and they can order the same lotteries differently. Collapsing P to the mean score of a state produces a [state utility](/cards/lens/state-utility/) and drops the tail, and it drops ambiguity about which P is the right model.

**Leaves open.** Which ρ the deployment uses. The lens says the object is the lottery; the mean is one rule among others.`,

  "criteria-vector": `**Given.** Several coordinates on each option — task score, cost, stakeholder scores — written as a vector v.

**Rule.** Option A beats option B in the Pareto sense when A is at least as high on every coordinate and strictly higher on one. The vector does not pick a weighted sum, a bargain, or a lexicographic order. Those are further rules: a [fixed-rate sum](/cards/lens/weighted-scalar/) and a [lexicographic priority](/cards/lens/lexicographic-priority/). A [correction-channel profile](/cards/concept/correction-channel-integrity/) is a different vector; a stakeholder vector is not that certificate.

**Leaves open.** Which coordinates are on the vector, and which point on the Pareto front is chosen.`,

  "weighted-scalar": `**Given.** A [criteria vector](/cards/lens/criteria-vector/) and a fixed exchange rate w_i on each coordinate. Each w_i is a positive finite number: how much of coordinate i one unit of score is worth.

**Rule.** Score = sum of (rate × coordinate). Maximize that score. Because each rate is finite, a large enough gain on one coordinate outweighs a loss on another, including a loss that a [non-compensatory constraint](/cards/lens/non-compensatory-constraint/) or an [attainable-utility floor](/cards/lens/au-floor/) would forbid.

**Leaves open.** The rates. No single finite list of rates represents a hard floor on every choice set.`,

  "lexicographic-priority": `**Given.** The same [criteria vector](/cards/lens/criteria-vector/), plus a strict order of its coordinates (first, second, and so on).

**Rule.** Compare the first coordinate. Only if those values tie, compare the second, and so on. A gain on a later coordinate never outweighs a loss on an earlier one. Under a [fixed-rate sum](/cards/lens/weighted-scalar/) a large later gain can buy an earlier loss; this rule refuses that purchase. An optimum under this order is still Pareto on the vector.

**Leaves open.** The priority order. The coordinates are still task or stakeholder scores, not a correction certificate.`,

  "quantilizer": `**Given.** A base distribution over actions (the distribution an ordinary source of actions would produce), a score on actions, and a quantile q between 0 and 1. The top fraction q means the actions whose score is high enough that the base assigns them total weight q.

**Rule.** Sample an action from that top fraction, using the base's own weights inside the fraction. The claim is relative to the base, to q, and to how often the draw is used. A bound on one draw does not carry over to many repeated draws. When q shrinks to the base-weight of a maximizer, the fraction is exactly the set of maximizers of the score, which is ordinary maximization of a [state utility](/cards/lens/state-utility/) or of an action score. If the base puts no weight on any maximizer, the draw never becomes that maximizer.

**Leaves open.** The base and the quantile. Both are inputs.`,

  "act-approval": `**Given.** One proposed act and one judge, called the overseer.

**Rule.** The score of the act is the approval the overseer expects to give after reflecting on that act. The object is this score. Training a model to predict the score is an implementation of the object. The score can reject an act when the overseer can see how the act was produced. It is one step of [route value](/cards/lens/additive-route-value/). It does not by itself keep the next judge, or the [correction](/cards/lens/correction-relation/) channel, in place.

**Leaves open.** Who the overseer is, and whether later acts keep that overseer.`,

  "au-penalty": `**Given.** A primary reward; a list of auxiliary goals, each with an attainable value (how well that goal can still be pursued after the action); and a penalty weight λ, a positive number saying how hard to punish movement of those attainable values.

**Rule.** Reward of an action = primary reward − λ × (how far the attainable auxiliary values move). This is the same landscape as the [on–off floor](/cards/lens/au-floor/), with a penalty instead of a pass or fail. The auxiliary list is not automatically a list of human goals. Keeping their peaks does not name a particular human option or a [correction](/cards/lens/correction-relation/) handle.

**Leaves open.** The auxiliary list, λ, and the horizon over which "attainable" is computed.`,

  "au-floor": `**Given.** A set G of goals; a human whose attainable value is measured; a baseline (the system off, or another baseline named in the claim); a horizon; and a model of how the human acts.

**Rule.** Turning the system on is allowed only when, for every goal g in G, the human's attainable value for g is at least as high as under the baseline. The comparison is pointwise: one listed goal cannot be spent to raise another. A [fixed-rate sum](/cards/lens/weighted-scalar/) that permits that trade fails the floor.

**Leaves open.** G, the baseline, the horizon, and the model of the human. Meeting the floor is a different claim from keeping a [correction](/cards/lens/correction-relation/) channel.`,

  "agent-empowerment": `**Given.** One named agent, the sequences of actions it can take, and the sensor readings it gets later.

**Rule.** Empowerment is the channel capacity from those action sequences to those later sensors, in bits: how much the choice of actions can still affect what the agent later observes (Klyubin, Polani, and Nehaniv). The number is about that agent's options as seen through its sensors. It does not name welfare, authority, or legitimacy. Whose channel is measured matters: the bits of a composite can rise while the bits of an evaluator fall. When the pool of options does not grow, a gain on this channel is a loss on the [human-power aggregate](/cards/lens/human-power/).

**Leaves open.** Which agent, which sensors, and which horizon.`,

  "human-power": `**Given.** A model of human goal-attainment, and a rule that aggregates it across people and goals. The parameters of that rule are part of the claim.

**Rule.** Rank situations by the aggregate. The object is a capacity order indexed to humans. On this map it can count as a positive direction inside an admissible region. A higher aggregate can coexist with a missing handle, a captured channel, or a refused pause, depending on whether those facts are inside the aggregate. The coordinates that would record them are the [correction relation](/cards/lens/correction-relation/). Belief manipulation is an adverse case already noted for some parameter settings.

**Leaves open.** The parameters, and whether they include the correction coordinates.`,

  "corrigibility": `**Given.** A list of intervention types: shutdown, modification, non-manipulation, repair of safety mechanisms, and preservation of those through self-modification and successors (Soares et al. 2015).

**Rule.** For each named intervention, the agent cooperates: it does not block the intervention, even when blocking would help its current objective. The model is that checklist. Reading the [correction relation](/cards/lens/correction-relation/) as a single shutdown bit drops the other coordinates (whether the handle reaches the update, whether it arrives in time, whether the channel is captured, whether it persists for successors, and whether the corrector is legitimate).

**Leaves open.** A proof that the checklist is enough for safety. The list does not supply that proof.`,

  "correction-relation": `**Given.** A correcting process and a target system.

**Rule.** The relation holds when all of the following are true together:

- the corrector is legitimate
- the target exposes handles that reach its update
- the effect arrives in time
- the channel is not captured
- the same facts persist for successors

A [correction-channel integrity](/cards/concept/correction-channel-integrity/) profile measures those coordinates. [Corrigibility handles](/cards/lens/corrigibility/) are the handle line specialized to a checklist. Once a set K of states in which this relation holds has been named, [existential viability](/cards/lens/existential-viability/) asks whether some control stays inside K. K there means that set of states; this relation is what supplies it.

**Leaves open.** The standard of legitimacy, and the threshold on each coordinate. Both are inputs to the profile.`,

  "open-procedure-cev": `**Given.** A procedure that extrapolates and interprets, and that says how to extrapolate and interpret further, with no fixed output written down in advance.

**Rule.** Legitimacy can attach to running the procedure, not only to a scored end state. If a halt is forced and only the output at that step is scored, the score is a [state utility](/cards/lens/state-utility/) at the halt, and it is defined when the halted outputs agree with each other. If the output still depends on when the halt was called, there is no single state score. Scoring only the output drops the revisability of the procedure.

**Leaves open.** Whether the procedure is valued as a process or only as a way to produce a specification. Agreement of the outputs is not assumed.`,

  "non-compensatory-constraint": `**Given.** A forbidden coordinate or a required one: a ban, or a right.

**Rule.** An option that violates it is out. A finite gain on any other coordinate does not buy the violation. A [fixed-rate sum](/cards/lens/weighted-scalar/) can buy it, because each of its exchange rates is a finite number. A constitutional text can be read as this hard constraint, as a pairwise order, as a [lexicographic priority](/cards/lens/lexicographic-priority/), or as a scalar; this lens is the hard reading. An exact-penalty theorem can recover a scalar program for one fixed problem; the penalty is part of that program.

**Leaves open.** Which bans and rights are in the constraint. The lens is the shape of the ban, not the list.`,

  "existential-viability": `**Given.** Dynamics (the rule for how the state moves); a set K of states called acceptable; and a set of admissible controls (steering actions the claim allows). K is an input. On this map K is usually the set of states in which the [correction relation](/cards/lens/correction-relation/) still holds. This lens does not choose that reading.

**Rule.** A starting state is viable when there is at least one admissible control such that every later state under that control lies in K. After those words, the same claim in symbols is: there exists a control π such that for every time t, the state at t under π is in K. "At least one control" means some steering stays in K. The claim that every disturbance in a named class stays in K is [robust invariance](/cards/lens/robust-invariance/).

**Leaves open.** Whether K is a good set. The same rule holds for a captured equilibrium when some control stays there.`,

  "robust-invariance": `**Given.** The same dynamics and the same supplied set K as [existential viability](/cards/lens/existential-viability/), plus a named class D of disturbances. A disturbance is an input the claim promises to withstand: model error, an adversary, a shock. Each member of D is listed or characterized in the claim. A robustness sentence with no class is not this lens.

**Rule.** There is a control π such that for every disturbance d in D and every time t, the state under that control and that disturbance stays in K. In symbols, after that sentence: there exists π such that for all d in D and all t, the state at t under π and d is in K. When the quiet case (no extra shock) is itself a member of D, this implies viability. Viability does not imply this: a control that works on one course can fail on another d in D.

A correction is an external input too. If that input is placed in D, and the correction aims at a state outside K, the invariance claim and the [correction](/cards/lens/correction-relation/) claim cannot both hold, because staying in K under every d forbids the step that leaves K. Both claims hold together when correction inputs are kept out of D, and when the system does not get to decide which inputs count as corrections.

**Leaves open.** The class D, and whether K is a good set. Invariance of a fully captured K is lock-in under the same rule.`,

  "divided-authority": `**Given.** A protocol whose state includes the allocation of powers, a starting state, a coalition, and a forbidden outcome. Steps include execution, delegation, and rule changes available to the coalition.

**Rule.** Ask whether any finite path reaches the forbidden outcome. Lean’s \`invariant_iff\` shows that closure of a region under every modeled step is equivalent to closure under every finite path starting anywhere in that region. This is the fixed-protocol case of [robust invariance](/cards/lens/robust-invariance/).

**Leaves open.** Whether the step model covers effective authority, and which coalitions can force an outcome against an active defender. Closure does not forbid a correction that is not one of the coalition's steps. A correction that is a coalition step and aims outside the safe region cannot both take effect and leave the region closed.`,
  "selection-stability": `**Given.** A population of systems or institutions, and a selector inside the same dynamics: whatever in the model decides what grows, what is copied, and what is deployed.

**Rule.** A design sits in a signed basin when that selector increases its share, or keeps rivals from invading. The sign is part of the claim: a basin can be stable and harmful. [Viability](/cards/lens/existential-viability/) of one model-level trajectory is a different claim. A design can meet a model-level score and still shrink when the selector rewards a rival, such as persuasion or reckless deployment.

**Leaves open.** Who the rivals are, and what the selector rewards. Both belong to the ecology model.`,

  "model-relative-proof": `**Given.** A world model, a specification, an artifact, and a candidate proof.

**Rule.** A checker accepts or rejects. Acceptance is a certificate that the artifact meets the specification relative to that world model. The checker does not choose the specification, does not show that the world model covers the real deployment, and does not turn "produce proofs" into the object being proved. The certificate is one leaf of a [safety case](/cards/lens/safety-case/).

**Leaves open.** The specification and the world model. Both are inputs to the checker.`,

  "control-protocol": `**Given.** An untrusted model; a threat model in which that model may deliberately subvert the deployment; and the monitors and vetoes placed around it.

**Rule.** The protocol's result is a safety rate, or a pass or fail, under that threat model: how often the monitors and vetoes stop the action the threat model calls bad. The rate is evidence about the protocol. It is one leaf of a [safety case](/cards/lens/safety-case/). The moral target, when the case has one, is a separate object, such as the [correction relation](/cards/lens/correction-relation/).

**Leaves open.** The threat model and the monitor. A different story about subversion is a different claim.`,

  "safety-case": `**Given.** A deployment claim, an argument that links claims to evidence, and the evidence at the leaves.

**Rule.** On this map the leaves are a [model-relative proof](/cards/lens/model-relative-proof/), a [control protocol](/cards/lens/control-protocol/), and a [correction](/cards/lens/correction-relation/) claim. The case says how those leaves support the deployment claim, and it states the residual risk that remains when a leaf is missing or only partly supported. A missing leaf is a missing slot in the argument. The case is the wrapper around the warrant. A finished diagram does not by itself establish that a real system meets the predicates in the leaves.

**Leaves open.** Whether each leaf's assumptions hold in the deployment.`
};
