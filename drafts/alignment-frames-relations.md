# How Alignment Criteria Combine

This note classifies relations among the criteria in [alignment-frames-by-object-and-measure.md](alignment-frames-by-object-and-measure.md). It does not add criteria. A graph with one edge style per relation is [alignment-frames-relations.dot](alignment-frames-relations.dot) ([SVG](alignment-frames-relations.svg)).

The words below are used in one sense each.

- **Specializes.** Every instance of the source is an instance of the target once a named restriction holds. The source is the narrower criterion.
- **Projects.** A many-to-one map sends the source onto the target and discards structure. The target cannot recover the source.
- **Encodes.** Objects of the source can be represented as objects of the target under stated assumptions. The induced claim may match. The original objects remain distinct, and the encoding can fail to be observable or hard to fake.
- **Isomorphism.** A representation theorem gives an inverse, up to a named equivalence such as an additive constant or an affine transformation.
- **Summand.** The source decomposes as a direct sum, and each summand is a criterion with an inverse on that component.
- **Limit.** The target is what the source becomes at a named boundary of a parameter.
- **Strengthens.** Same object and same acceptance shape, with a stronger quantifier.
- **Composes.** The two claims can be true together, joined through a named interface (a compose slot). Composition is not implication.
- **Incompatible.** In a named class of situations, the two acceptance relations cannot hold together. Outside that class they may still compose.

No pair of criteria in this inventory is a dual in the sense that one theory is the dual of the other. The two near-misses are recorded at the end.

## Summands inside route value

On a fixed directed graph, an additive value of a path is the sum of a value \(r\) on its edges. Two facts from Hallgren's unpublished draft v0.7, under the reachability assumption stated there, separate this family.

If every state is reachable from a fixed start, path worth depends only on the final state exactly when \(r\) is an exact potential: each edge scores the utility of its target minus the utility of its source. On a reachable graph, every such \(r\) arises from some state utility \(U\), but \(U\) is determined only up to an additive constant, so the state-labeled object is not interchangeable with the route-labeled one. **State utility** therefore **specializes** additive route value: it pins worth to states and induces an exact potential on edges. It is not a different scale on the same object, and it is not an isomorphism of criteria with exact potential despite the shared policy ranking on reachable endpoints.

The complementary summand is the cycle component. Every state utility scores every round trip at zero. A walk, a conversation, or a revision that returns to the same state and is still worth taking lives only in the cycle component. Endpoint-only acceptance and a nonzero round-trip value are incompatible acceptance relations on the same edges.

In an unending process scored by the long-run average of \(r\), adding an exact potential does not change the average. The long-run average projects additive route value onto its cycle summand and drops the state-utility summand. A pure state utility then supplies no steering signal for that criterion. Discounted potential-based shaping, \(F(s,a,s')=\gamma\Phi(s')-\Phi(s)\), is a different relation: under the assumptions in Ng, Harada, and Russell (1999), it leaves the optimal policy unchanged and does not leave the edge values or the finite-horizon returns unchanged. Policy equivalence is not an isomorphism of the value criterion.

## Encodings

A finite history can be written into an enlarged state, and a state utility on that enlargement can reproduce a history preference. Route labels can likewise be copied into the state. Temporal constraints can be rewritten as reachability or invariance on a product with an automaton. These are encodings. They are isomorphisms of the induced claim relative to the chosen product, and they are not isomorphisms of the original state space.

The cost sits in the conditions the spinout draft already names: the added coordinates have to be observable, stable under a change of ontology, and costly to fake. An encoding that hides the route bit in an unmeasured coordinate is compatible with the mathematics and useless as an audit.

The graphs keep the two kinds of state apart. `state` is the bare state: it says where the walk is, not how it got there. The power-seeking theorems of Turner et al. (2021) are stated for reward on this kind. `hstate` is the record-carrying state: the current state plus a record of the walk, which may be partial. A bare-state utility is a record utility that ignores the record (`state → hstate`, specializes). The state–cycle conflict holds for `state` only. On records every route reward is exact, because a round trip in the world is not a round trip in records. The escape is conditional on the record seeing the steps that carry the value. Whether it escapes the instrumental-convergence counting argument depends on what the record holds: observation records keep the tendency, action-observation records in a deterministic world remove it for generic utilities (Turner 2021). It always changes what a chosen utility can express. Correction shows both sides: a record utility can accept a correction by compensating the corrected branch, but if the record does not see the channel, protecting the channel is the same preference as wanting to be corrected (`hstate–correction`). The longer argument and the reading of existing reward functions are in [state-utility-in-practice.md](state-utility-in-practice.md).

An open procedure such as coherent extrapolated volition can be encoded as a state utility by scoring only the procedure's output. That encoding drops the commitment to leave the output unset. It is available. It is a different criterion.

## Projections and limits

A distribution over outcomes projects to a state or history value by a choice functional. Expectation is one such projection. A tail functional such as CVaR is another. In the convention where the level selects the lower tail of return, one end of the level approaches the mean and the other approaches the worst case. The two projections agree on degenerate distributions and come apart as soon as the distribution has a tail. Expectation does not imply a tail bound.

A vector of criteria projects to a scalar once exchange rates are chosen. The fixed-rate sum specializes the vector problem only after those exchange rates are fixed. A lexicographic order also specializes the vector problem, by imposing a strict priority rather than by projecting. The Pareto front is a solution concept for the vector, not a scalar criterion. Fixed exchange rates do not represent a lexicographic priority: a large enough gain on a lower coordinate can cross any finite exchange rate.

A quantilizer approaches unconstrained maximization as the retained quantile approaches the top of the base distribution. The limit depends on the base. If the base already contains judge-shaping acts, the limit still contains them.

Act-level approval specializes route or act evaluation to one proposed act and one overseer's stated judgment. It does not project onto, and does not specialize, a future correction relation. A predictor fitted to past approval is a method for estimating that local score.

The correction relation projects onto classical corrigibility by retaining one handle, shutdown or modification, and one class of operators. Shutdown is a one-bit projection. The inverse does not exist: a system can accept shutdown and still capture the process that decides whether shutdown is requested.

Learned reward is not an inverse of observed behavior. Many rewards can rationalize the same choices. Inference is a method that selects an element of whatever target class was hypothesized: state rewards, route rewards, or approval scores. Partial identification blocks an isomorphism between behavior and the target.

## What composes

Composition is legal when the interface in the spinout draft is stated. Roles label what kind of claim each criterion makes; they are not a condition for composing. Several green edges join two criteria with the same primary role, for example cycle residue and human power each refining the correction target inside its region.

A non-compensatory constraint defines an admissible set. Inside it, a cycle-sensitive route value can rank learning above rewiring even though the endpoints match. A human-power aggregate or a welfare score can then choose among admissible routes. A task scalar comes after those constraints. Non-obstruction is a pointwise floor on one human's attainable-utility landscape. Attainable-utility preservation is a soft penalty on movement of a related landscape. They compose with each other as floor and penalty. Neither one is the correction relation.

Viability composes with a supplied set. If the set is the set of states in which the correction relation still clears its thresholds, viability is the persistence claim for that relation. A non-compensatory ban composes with divided authority by taking the forbidden outcome to be the complement of the safe region. Unreachability of that outcome along coalition paths is closure of the complement (`complement_closed_iff_unreachable`). The ban is not thereby turned into a finite penalty. Selection stability composes with viability when the selector is part of the dynamics being closed. It does not compose with divided authority: the authority step model has no selector. A safety case composes as a warrant: proofs, monitors, and control protocols are leaves. A model-relative proof certifies the property written in the specification. A control protocol supplies evidence under an intentional-subversion assumption. Neither leaf chooses the correction relation.

Human power composes as a positive direction inside the admissible region. It can also be used as a rival top-level target that treats correction as instrumental. Those are different compositions. The graph draws only the first.

## What is incompatible

These conflicts are acceptance conflicts in a stated class. They are not claims that the formalisms cannot appear in one document.

Endpoint-only state utility and a nonzero value for a round trip cannot both be the value of the same edges. The first forces every round trip to zero.

A state utility that scores every change of itself by its current values rejects any change that would make it choose an outcome it currently ranks lower, whether the change comes from learning or from rewiring. Changes that leave its chosen outcome as good by its own lights are not resisted. A correction relation that endorses some changes of the value-bearing process requires the opposite verdict on those changes. The conflict is lifted if the utility is redefined over a larger object that already includes the endorsed update. That redefinition is an encoding into a different criterion, not a reconciliation inside fixed state utility.

A non-compensatory ban and an unrestricted fixed-rate sum are incompatible when a finite task gain can buy the banned act. An exact-penalty theorem can restore equivalence for a particular program. The equivalence is not free.

Pointwise non-obstruction over a goal set rejects a policy that spends one of those goals to raise another. A scalar objective that permits that trade is incompatible with the pointwise floor on that set.

Agent empowerment and a human-power aggregate are incompatible in situations where the agent's action-to-sensor channel grows by narrowing the humans' attainable goals. They are compatible in situations where both channels widen. The red edge in the graph is restricted to the first class.

Robust invariance quantifies over a class of disturbances. A correction is an external input too. If correction inputs belong to that class and a legitimate correction aims at a state outside the invariant set, the correction cannot take effect. Counting a correction as a disturbance is the same as requiring the set to be closed under that correction. Existential viability is not in this conflict, because "some control stays in the set" leaves the corrector free to steer elsewhere. The coherent form separates adversarial inputs, against which the set is invariant, from correction inputs, which must stay effective. That split only helps if the system cannot decide which inputs count as corrections.

The same conflict pulls back to divided authority (`authorityCorrectionIncompat`). If a legitimate correction is one of the coalition's steps and aims outside the safe region, closure and correction cannot both hold. If the corrector is not a coalition step, closure does not forbid it. A control protocol's safety rate is not this closure claim, so the graph has no edge from the control node. The fixed approval gate in the release example is a protocol a control gate can sit in; it is not the closure claim once amendment is a move.

A special case is a set in which every state is captured. There, robust invariance is lock-in: the stability that makes the set look safe also keeps correction from ever being live. Robust invariance does not distinguish such a set from a good one, which is why stability needs a sign before it counts as a guarantee.

## Quantifiers, and the duals that are not here

Existential viability says some admissible control stays in the set. Robust invariance says the chosen control stays in the set under every disturbance in a named class. The second strengthens the quantifier. It is not a dual theory of the first, and the first does not imply the second.

Divided authority specializes robust invariance. The protocol is already fixed, so the control is trivial, and the disturbance class is the coalition's legal moves, including amendment of its own authority. A feedback control that stays in the set by choosing one action is not this claim: another action the coalition can take may leave the set (`authority_closed_iff_robust_unit`, `feedback_robust_not_authority_closed`). The release example keeps the same initial joint-approval denial and loses closure of the pending region once amendment is a move (`amendment_changes_closure`).

In temporal logic, the De Morgan dual of "always \(\varphi\)" is "eventually not \(\varphi\)." Liveness, "eventually \(\psi\)," is a companion requirement for a correction handle that must be usable in time. It is not that dual.

A constrained optimization program has a Lagrangian dual. Under constraint qualifications, penalties and multipliers can represent the constrained program. That is a conversion of one optimization problem. It does not make a rights constraint and a scalar reward into dual criteria. Where the qualification fails, the penalty form and the hard constraint come apart, which is the incompatibility already stated.

## How to read the graph

[alignment-frames-relations.dot](alignment-frames-relations.dot) uses eight edge kinds.

| Edge | DOT | Meaning |
| --- | --- | --- |
| Specializes | solid arrow, special case → general criterion | The source is the target plus a named restriction. |
| Projects | dashed arrow | A many-to-one map. The target does not determine the source. |
| Encodes | dotted arrow | A representation under stated assumptions, without identity of the original objects. |
| Isomorphic summand | bold arrow, both directions | A direct-sum component with an inverse on that component. |
| Limit | dashed blue arrow | The target is a parameter boundary of the source. |
| Strengthens | purple arrow | Same shape, stronger quantifier. |
| Composes | green arrow | Conjoined only through the stated interface. |
| Incompatible: representability | red dotted, no direction | One carrier cannot hold a distinction the other criterion needs. Enlarging the carrier removes the conflict. Least severe. |
| Incompatible: choice conflict | red dashed, no direction | Both criteria choose on the same choice set and choose differently in the named class. |
| Incompatible: rigidity | red solid, no direction | One criterion accepts only the part of the other's demand that changes nothing it cares about. Most severe. |
| Incompatible: shared resource | orange, no direction | Zero-sum because the named class fixes the total. |

Green arrows are the correction-centered composition from the spinout draft: constraints, then route residue and human power inside the region, then viability of that supplied set, then a safety case whose leaves include proof and control. A power-centered composition would draw different green arrows. The red edges are not a claim that those nodes cannot be discussed together.

Variant **b** adds a **Certification geometry** cluster (coordinate floor gate, correction certificate, scalar risk-gap leaf, deployment preserve tuple) and TSA-facing edges; see [alignment-frames-relations-b.dot](alignment-frames-relations-b.dot) ([SVG](alignment-frames-relations-b.svg)). The default graph above is unchanged.

Variant **c** keeps only nodes incident to **compose**, **isomorphic summand**, or **incompatible** edges (union of the default graph and **b**); see [alignment-frames-relations-c.dot](alignment-frames-relations-c.dot) ([SVG](alignment-frames-relations-c.svg)).

## Interface types on graph nodes

The compact graphs label nodes by name only. A **full** relations diagram—one that could support a commuting diagram checked against explicit maps—should attach at least a **compact interface type** to each node:

\[
\texttt{Interface} = (\text{role},\ \text{object-kind},\ \text{assessment-kind}).
\]

**Role** is one of **Target**, **Constraint**, **Guarantee**, or **Protocol** (warrant and assurance live under Protocol), as in the inventory's four mandatory labels ([alignment-frames-by-object-and-measure.md](alignment-frames-by-object-and-measure.md), typed record). **Object-kind** and **assessment-kind** are short names for the inventory's **object** and **assessment** fields, not a replacement for the full eight-tuple `(boundary, principals, object, assessment, temporal rule, quantifiers, solution concept, warrant)`.

When a node is used in more than one role in different compositions, the table gives the **primary** role for that interface type. Green **compose** edges conjoin claims through a named interface; specialize, project, encode, summand, limit, and strengthen edges are **typed morphisms** between interfaces (many-to-one, restriction, representation, …). A formal check would state a map on objects and assessments and verify that the target acceptance is preserved or that the named failure mode is explicit (projection loses information; encoding may be unobservable).

Controlled vocabulary for the last two columns (extend only with a named entry in the inventory):

| object-kind | Typical assessment-kind |
| --- | --- |
| `state` | scalar order, threshold membership |
| `history` | preference / value on trajectories |
| `route` | additive path score |
| `route-exact` | exact potential on edges |
| `route-cycle` | cycle / round-trip residue |
| `lottery` | expectation, tail functional |
| `criteria-vector` | Pareto, fixed-rate sum, lex order |
| `single-act` | local approval score |
| `quantile-base` | quantilizer retention |
| `human-AU-landscape` | on–off floor, option penalty |
| `human-power-channel` | aggregate capacity order |
| `agent-power-channel` | empowerment / channel capacity |
| `corrigibility-handles` | named intervention acceptance |
| `correction-relation` | relation + channel profile |
| `open-procedure` | unset output; legitimacy or scored halt |
| `deontic-admissibility` | forbid / obligation on acts or coordinates |
| `dynamics+set` | ∃ viability kernel |
| `dynamics+set` | ∀ controlled invariance |
| `authority-protocol` | ∀ coalition step stays in the safe region |
| `selection-population` | invasion resistance / signed basin |
| `formal-model+spec` | proof relative to model |
| `deployment-under-threat` | control / monitor protocol |
| `deployment-claim` | safety argument + residual risk |
| `coordinate-vector` | componentwise floor (θ) |
| `correction-certificate` | vector CCI vs θ_corr |
| `scalar-risk-gap` | control ≤ CCI + δ |
| `deployment-vector` | preservation tuple membership |

### Node registry (DOT id → compact type)

Nodes in **variant b** only are marked †. **Variant c** is the subset of rows that appear in [alignment-frames-relations-c.dot](alignment-frames-relations-c.dot); all other rows belong to the default graph **a** ([alignment-frames-relations.dot](alignment-frames-relations.dot)).

| DOT id | Graph label (short) | `(role, object-kind, assessment-kind)` | Notes |
| --- | --- | --- | --- |
| `route` | Additive route value | `(Target, route, additive path score)` | Parent of exact ⊕ cycle summands |
| `exact` | Exact potential | `(Target, route-exact, exact potential on edges)` | Specializes `route`; endpoint-only acceptance |
| `cycle` | Cycle component | `(Target, route-cycle, round-trip / residue score)` | Summand; composes inside admissible region |
| `state` | State utility | `(Target, state, scalar order on states)` | Induces exact potential on reachable graphs |
| `hstate` | Record-carrying state | `(Target, state × record, scalar order on records)` | `state` specializes it; `hist` and `route` encode into it |
| `hist` | History value | `(Target, history, trajectory preference)` | Encodes into `hstate` (full record) |
| `dist` | Distribution over outcomes | `(Target, lottery, expectation or risk functional)` | Projects to `state` under chosen functional |
| `criteria_vector` | Criteria vector (Pareto · task costs/stakeholders) | `(Target, criteria-vector, multi-objective order)` | Not flat-composable with `cci_cert` without order |
| `weighted_scalar` | Fixed-rate sum (fixed exchange rates on criteria) | `(Target, criteria-vector, fixed-weight scalar maximize)` | Exchange rates on task/cost/stakeholder coordinates |
| `lex` | Lexicographic priority (on criteria vector) | `(Target, criteria-vector, lexicographic priority)` | Specializes `criteria_vector` |
| `quant` | Quantilizer (retained quantile of base) | `(Target, quantile-base, quantile retention on base)` | Limit toward max under stated base |
| `approval` | Act approval score (Protocol · one edge) | `(Protocol, single-act, local approval score)` | Specializes one edge of `route`; partial monitor for CCI |
| `au_penalty` | Human AU landscape · soft penalty (AUP) | `(Constraint, human-AU-landscape, soft penalty on movement)` | Same landscape family as `au_floor` |
| `au_floor` | Human AU landscape · on–off floor (non-obs.) | `(Constraint, human-AU-landscape, on–off pointwise floor)` | Counterfactual goals fixed in the claim |
| `human_power` | Human-power aggregate | `(Target, human-power-channel, aggregate capacity order)` | Composes as positive direction, not rival top-level here |
| `ai_power` | Agent empowerment | `(Target, agent-power-channel, empowerment functional)` | Red edge class: channels diverge |
| `corrig` | Corrigibility | `(Constraint, corrigibility-handles, shutdown/mod acceptance)` | Specializes `correction` |
| `correction` | Correction relation (handles + channel profile) | `(Target, correction-relation, relation + channel profile)` | TSA relational target; scored by `cci_cert` when certified |
| `cev` | Open procedure (CEV) | `(Target, open-procedure, deliberative / unset output)` | Encoding to `state` drops revisability |
| `deontic` | Non-compensatory constraint (forbid traded violations) | `(Constraint, deontic-admissibility, forbid compensatory trade)` | Defines admissible region; coordinate floors → `cci_cert` |
| `coord_floor` † | Coordinate floor gate (componentwise θ) | `(Constraint, coordinate-vector, componentwise θ floor)` | Specializes vector gate pattern |
| `cci_cert` † | Correction certificate (CCI vs θ_corr · not task vector) | `(Constraint, correction-certificate, vector CCI vs θ_corr)` | Assessment **on** `correction-relation`; not task `criteria_vector` |
| `risk_leaf` † | Scalar risk-gap leaf (control ≤ CCI + δ) | `(Protocol, scalar-risk-gap, control ≤ CCI + δ)` | Arithmetic warrant leaf after vector gate |
| `preserve_tuple` † | Deployment preserve tuple (coordinates for K) | `(Constraint, deployment-vector, tuple / coordinate preservation)` | Supplies deployment coordinates to viability / selection |
| `viable` | Existential viability (∃ control in supplied K) | `(Guarantee, dynamics+set, ∃ control in supplied set K)` | K often “correction still clears thresholds” |
| `robust` | Robust invariance (∀ disturbance in class) | `(Guarantee, dynamics+set, ∀ disturbance in class)` | Strengthens quantifier over `viable` |
| `dividedAuthority` | Divided authority | `(Guarantee, authority-protocol, ∀ coalition step in the safe region)` | Specializes `robust` at a unit control; the ban composes as the forbidden set |
| `selection` | Selection stability | `(Guarantee, selection-population, invasion resistance / signed basin)` | Selector inside closed dynamics |
| `proof` | Model-relative proof | `(Protocol, formal-model+spec, proof relative to model)` | Leaf evidence; does not pick target |
| `control` | Control protocol | `(Protocol, deployment-under-threat, monitor / control satisfaction)` | Subversion model explicit in claim |
| `safecase` | Safety case | `(Protocol, deployment-claim, structured argument + residual risk)` | Warrant wrapper; conjuncts leaves |

### Toward a checkable commuting diagram

The edge legend above is already a **kind** of morphism (specialize, project, encode, …). A machine-checkable layer would add, for each edge `source → target`, a named map `f` on `(object, assessment)` and optionally on `(boundary, quantifiers)`, plus a proof obligation: e.g. **specialize** = inclusion of acceptance predicates; **project** = existence of a surjective forgetful map with no section; **encode** = representation with stated observability assumptions; **summand** = direct-sum decomposition with named inverse on that component; **compose** = product of claims in distinct roles with interfaces from the spinout paper ([alignment-frames.tex](../papers/alignment-criteria/alignment-criteria.tex)). Squares commute only up to the equivalence named on summand and encoding edges (additive constant on state utility, affine ambiguity on route vs state, etc.). The compact graph deliberately omits these labels; this registry is the hook for a fuller DOT or Lean layer that does not change the inventory's criterion entries.

## Formal layer (Lean)

Module: [`formal/AlignmentProofSpine/FrameRelations.lean`](../formal/AlignmentProofSpine/FrameRelations.lean) (orthogonal to `MB*` certification spine).

**Criterion.** An edge should be **derivable** when it is forced by typed structure, not when it is a narrative choice among compatible criteria.

| Mechanism | What Lean defines | What variant **c** gets |
| --- | --- | --- |
| **Summand** | `summandPair` on `FrameNode` (inventory nodes for `route` / `exact` / `cycle`). Mathematical witness for one direction: `gradient_closed_walk_zero` (an exact part sums to zero on every closed walk; supports the `state`–`cycle` red edge). Full Helmholtz decomposition on general digraphs is not in Lean yet. | The four bold summand edges only. |
| **Incompatible** | `incompatWitnesses` registry; `provedIncompat` pairs every entry with its `Incompatibility` instance in `FrameIncompatibility.lean` (`registry_matches_proofs`). | All red edges in **c**; a new red edge needs a new instance. |
| **Compose** | `ComposeSlot`: one constructor per **semantic** compose rule (landscape chain, admissible region, certificate geometry, guarantee stack, warrant leaves). `CorrectionCentered.compose` is `true` iff some slot matches. | Exactly the green edges in **c**, not a closure under any typing rule. |

**Check.** `variantCEdges` is built from the same three tables that `derivedEdgeKind` reads, so `variantC_all_derived` only shows the tables do not shadow each other under the classifier's priority; it derives nothing. Agreement between the DOT files and the Lean registries (compose, red edges, morphisms) is checked by `scripts/check_frame_graph.py` (part of `make check`).

**Why not a full commuting diagram yet**

1. **Compose is underdetermined by `(role, object-kind, assessment-kind)` alone.** Most pairs are not in **c** (e.g. a power-centered reading would swap green arrows). Those readings should be alternate `ComposeSlot` families or parameters, not extra DOT ink without a Lean name.

2. **Specialize / project / encode** (graphs **a** / **b**) need **maps on carriers**, not just interface tags: e.g. `StateUtility → RouteValue` is a functor with a named ambiguity (additive constant; route bits in state). That is the **`FrameMorphisms`** registry (`MorphismSpec`, `mapId`); commuting squares on acceptance predicates are still mostly informal.

3. **Incompatible** reds are proved per conflict kind; see *Incompatibilities (Lean)* below.

4. **Summand** edges are **isomorphisms of assessment on a shared route carrier**; proving the direct-sum theorem for all finite graphs belongs in Mathlib-style graph cohomology, not in the inventory typing.

**Next steps (if this becomes load-bearing).** Link `cci_cert` to `Correction.CCICertificate`; prove or import general `route = exact ⊕ cycle` on `Digraph`. Limit and strengthens edges are in `FrameLimits` (below).

### Compose paths and slots (Lean)

Module: [`FrameComposePaths.lean`](../formal/AlignmentProofSpine/FrameComposePaths.lean). Each **`ComposeSlot`** belongs to exactly one **`ComposePathId`**; paths meet at hub nodes `correction`, `cci_cert`, `viable`, `safecase`.

| Path id | Intended track | Allowed edges `(src → tgt)` |
| --- | --- | --- |
| `landscapeHumanTarget` | Soft AUP → non-obstruction → human power → correction | `au_penalty→au_floor→human_power→correction` |
| `admissibleRegion` | Deontic admissible set | `deontic→correction` |
| `forbiddenOutcome` | Ban as the forbidden set | `deontic→dividedAuthority` |
| `routeResidueInRegion` | Cycle residue inside region | `cycle→correction` |
| `certificateOnRelation` | Floors + relation scored + **K** | `deontic→cci_cert`, `correction→cci_cert`, `correction→viable`, `cci_cert→viable` |
| `certificateEvidence` | Warrant leaves on coordinates | `proof|control|approval → cci_cert` |
| `guaranteeSuppliedSet` | Deployment tuple supplies **K** | `preserve_tuple→viable` |
| `selectionEcology` | Selector in closed dynamics | `preserve_tuple→selection`, `viable→selection` |
| `warrantBundle` | Safety-case conjuncts | `proof|control|cci_cert|correction → safecase` |

Checks: `all_slots_on_paths`, `paths_partition_slots`, `slots_have_unique_path`.

### Carriers and maps (graphs **a** / **b**)

Module: [`FrameMorphisms.lean`](../formal/AlignmentProofSpine/FrameMorphisms.lean). Nodes: **`FrameNodeExt`**. Each specialize / project / encode edge is a **`MorphismSpec`**: `srcCarrier`, `tgtCarrier`, stable **`mapId`**, optional **`EquivalenceNote`**.

| DOT edge | Kind | Carriers (src → tgt) | `mapId` | Commutes up to |
| --- | --- | --- | --- | --- |
| `exact → route` | specialize | exact summand → edge reward | `subspace.inclusion.exactPotential` | — |
| `approval → route` | specialize | single act + judge → edge reward | `restrict.oneEdgeOneJudge` | — |
| `weighted_scalar → criteria_vector` | specialize | criteria vector → criteria vector | `restrict.fixedWeightOrder` | rates fixed |
| `lex → criteria_vector` | specialize | lex priority → criteria vector | `prioritize.lexOrder` | strict priority |
| `corrig → correction` | specialize | handles → correction relation | `restrict.oneHandleNamedOperators` | named operators |
| `dividedAuthority → robust` | specialize | authority protocol → controlled dynamics | `restrict.unitControlCoalitionMoves` | unit control; coalition moves are the disturbances |
| `state → route` | specialize | bare state → edge reward | `induceGradient.exactPotential` | **additive constant on U** |
| `dist → state` | project | lottery → bare state | `expectationFunctional` | **no section** |
| `criteria_vector → weighted_scalar` | project | criteria vector → criteria vector | `scalarize.chosenWeights` | **no section** |
| `correction → corrig` | project | correction relation → handles | `forget.shutdownBit` | **no section** |
| `route → cycle` | project | edge reward → cycle summand | `longRunAverage.retainCycleSummand` | — |
| `state → hstate` | specialize | bare state → state × record | `readAtRecordEnd` | — |
| `hist → hstate` | encode | path → state × record (history) | `appendHistoryToState` | **observability** |
| `route → hstate` | encode | edge reward → state × record (route bits) | `embedRouteBitsInState` | **observability** |
| `cev → state` | encode | open procedure → scored output state | `scoreProcedureByOutputOnly` | **drops revisability** |
| `cci_cert → coord_floor` (**b**) | specialize | CCI vector → coordinate floors | `restrict.cciCoordinateFloors` | — |
| `correction → cci_cert` (**b**) | project | correction relation → CCI vector | `auditProfileUnderFixedProtocol` | fixed protocol |
| `preserve_tuple → cci_cert` (**b**) | project | deployment tuple → CCI sub-vector | `project.deploymentSubVector` | — |
| `cci_cert → risk_leaf` (**b**) | project | CCI vector (passed) → scalar gap | `scalarRiskGapAfterVectorGate` | — |

Informal domain/codomain strings live in `mapSignatures` (same module). Checks: `graphA_morphisms_typed`, `graphB_morphisms_typed` (registry agrees with itself), `morphism_src_carriers` / `morphism_tgt_carriers` (declared carriers match `carrierOf`; an encode target carrier names the part of the state that holds the encoding), `morphism_signatures_complete`.

### Incompatibilities (Lean)

Module: [`FrameIncompatibility.lean`](../formal/AlignmentProofSpine/FrameIncompatibility.lean). A red edge is an `Incompatibility C` on a shared carrier `C`:

- `H`: a situation class stated in the carrier's vocabulary, not as "the criteria disagree";
- `A₁`, `A₂`: what the two criteria accept on `C`;
- `disjoint`: inside `H`, never both;
- `liveInH`: some situation in `H` is accepted by at least one criterion, so the conflict bites;
- `boundary`: some situation outside `H` is accepted by both, so the edge is conditional on `H`.

The class (`IncompatKind.cls`) sets colour and line style; `scripts/check_frame_graph.py` checks that every drawn red or orange edge has the class Lean assigns. robust–correction is rigidity, not a choice conflict: `robust_with_correction_iff_closed` says robust invariance accepts a correction only if it keeps the state in `K`, which is the same shape as a fixed utility accepting only ties. hstate–correction (kind `unrecordedChannel`, registered in `incompatExt`) is representability because recording the channel removes it, but its escape is costly: the channel bit has to be measured.

Per-frame non-vacuity inside `H` was dropped from the template: a fixed-utility evaluator rejects *every* update in its conflict class, and that is the conflict, not a degenerate case.

| Red edge | Kind | Class | Carrier | `H` | Boundary witness |
| --- | --- | --- | --- | --- | --- |
| state–cycle | algebraic | representability | edge reward with a walk | nonempty closed walk | open walk: a gradient may have nonzero path sum |
| deontic–weighted_scalar | floor vs trade-off | choice conflict | choice set of (floor, gain) via `deonticToOpt` | a banned act's gain exceeds its floor loss at the exchange rate | gain too small: scalar picks the permitted act |
| au_floor–weighted_scalar | floor vs trade-off | choice conflict | same via `nonobsToOpt` (on minus off value of one goal) | as above | as above |
| cci_cert–weighted_scalar | floor vs trade-off | choice conflict | same via `cciToOpt` (CCI minus threshold) | as above | as above |
| criteria_vector–cci_cert | Pareto excludes floor | choice conflict | choice set of (task₁, task₂, CCI) options; Pareto on task coordinates only | every option meeting the CCI threshold is task-dominated | an admissible option that no option task-dominates: both accept |
| state–correction | evaluator vs update | rigidity | choice set with (U, U') values, endorsed flag | update makes the agent pick an outcome U ranks strictly lower | update that keeps a U-optimal choice: both accept |
| ai_power–human_power | shared resource | shared resource | option counts before/after | total options do not grow | pool grows: both gain |
| robust–correction | quantifier conflict | rigidity | dynamics with adversarial and correction inputs, `K`, correction target | correction inputs are in the robustness class and the target lies outside `K` | corrections exempt from the robustness class: both hold |
| dividedAuthority–correction | quantifier conflict | rigidity | same carrier; acceptance is authority-closure | a correction is a coalition step and the target lies outside `K` | the correction is not a coalition step: both hold |

General results beyond the instances:

- `gradient_closed_walk_zero`: on any vertex type, a reward induced by a state utility sums to zero on every closed walk.
- `no_finite_weights_represent_floor`: for every choice of strictly positive exchange rates there is a choice set with an admissible option on which every scalar-optimal choice violates the floor. `no_finite_weights_pullback` transports it along the floor-coordinate maps, giving `deontic_no_finite_weights`, `nonobs_no_finite_weights`, and `cci_no_finite_weights` for every positive exchange rates. Weights are integers. The real-weight version is expected to follow by the same argument (raise the gain past the exchange rate) but is not yet proven.
- criteria_vector–cci_cert depends on whether the CCI coordinate is in the vector. If it is, Pareto optimality never excludes the floor (`pareto_with_floor_coordinate_meets_floor`: whenever an admissible option exists, some Pareto-optimal option meets the floor) but does not require it either (`pareto_does_not_entail_floor`): compatible, not entailing. If the vector holds task coordinates only, as the lens card defines it, the criteria conflict wherever every admissible option is task-dominated (`vectorCCIIncompat`, kind `paretoExcludesFloor`). That is the red edge.

Two edges are weaker than their labels suggested:

- **state–correction** previously read "fixed U resists every change of U". Only updates that lower the chosen outcome by U's own ranking are rejected; the DOT labels now say so.
- **state–correction**'s disjointness does not use `A₂`: `H` (`LowersChosenOutcome`) already rules out `A₁` (`FixedUAccepts`), and `endorsed` is a free flag. The edge holds by the choice of `H`; the correction criterion's acceptance is not modeled.
- **robust–correction** first read "if every invariant state is captured". That version only constrains the choice of `K`, so the criteria themselves never clash. The edge is now the quantifier conflict above. `robust_with_correction_iff_closed` shows that counting a correction as a disturbance is the same as requiring `K` to be closed under it, and `robust_correction_target_meets_K` shows such a correction can only aim at targets that meet `K`. The captured-set version is kept in [`FrameLockIn.lean`](../formal/AlignmentProofSpine/FrameLockIn.lean) as an illustration: `robust_invariance_sign_blind` exhibits a good set and a captured set that robust invariance cannot tell apart.

Checks: `registry_matches_proofs` (each registry entry is paired with its instance in `provedIncompat`), and `#print axioms` on every instance shows only `propext`, `Quot.sound`, `Classical.choice` (no `sorry`, no `native_decide`, no `MB*`). The Frame modules no longer use `native_decide` anywhere.

**How far this gets you.** Paths + slots make **c** compose edges a **partitioned hypergraph** (parallel tracks, shared hubs). Morphisms make **a**/**b** edges **typed forgetful/representation maps** with named failure modes — enough to state commuting squares (“after projecting exchange rates, optimizing scalar vs vector agrees when …”) once you instantiate acceptance predicates on carriers. Still missing: actual `def mapId` functions and proofs that composition of morphisms matches slot order at hubs.

### Limits and strengthening (Lean)

Module: [`FrameLimits.lean`](../formal/AlignmentProofSpine/FrameLimits.lean); registry `limitEdges`, checked against graphs **a**/**b** by `scripts/check_frame_graph.py`.

| DOT edge | Kind | Lean | Scope |
| --- | --- | --- | --- |
| `viable → robust` | strengthens | `robust_strengthens_viable`, `robust_trajectory_stays`, `viable_not_robust` | one-step invariance under a feedback control; robust implies viable when the nominal disturbance is in the class; strict |
| `quant → state` | limit | `quantilizer_limit_is_argmax`, `quantilizer_never_argmax_without_base_mass` | finite actions, natural-number base masses; once `0 < q ≤` base mass of a maximizer, the support is exactly the argmax set; with zero base mass on every maximizer it never is |
| `cev → state` | limit | `forced_halt_converges`, `forced_halt_depends_on_time` | one reading of "forced halt": halting at step `n` and scoring the output is a state score; it is a limit only where the outputs converge, otherwise the halt time decides the score arbitrarily late |

### Bare and record-carrying state (Lean)

Module: [`FrameHistoryState.lean`](../formal/AlignmentProofSpine/FrameHistoryState.lean). A record is the list of vertices visited from a fixed start; the current vertex is its end.

| DOT edge | Kind | Lean | Scope |
| --- | --- | --- | --- |
| `state → hstate` | specializes | `state_utility_lifts_to_records`, `record_utility_not_state` | a bare-state utility read at the record's end; strict: two records with the same end can score differently |
| `route → hstate` | encodes | `route_exact_on_records`, `round_trip_value_on_records`, `unrecorded_route_not_representable` | every edge reward is a difference of record values; the round trip from `stateCycleIncompat` gets value 1; if the record is an observation that two walks share, no record utility represents their different route values |
| `state – cycle` | incompatible | `stateCycleIncompat`, `markov_reward_not_state_utility` | bare state only; a per-step reward on the bare state, summed along the path (the MDP "state-based reward"), is a route value and not a state utility |
| `state – correction` | incompatible | `stateCorrectionIncompat`; Soares cases `soares_prevention_incentive`, `soares_button_neutrality_iff` (`Field.Finite.ShutdownIncentives`) | at its optimum a bare-state utility accepts a correction only if the target ties the optimum (neutrality exactly at equal payoffs), and never strictly prefers keeping the channel |
| `hstate – correction` | incompatible | `hstateCorrectionIncompat`, `channel_blind_record_is_button` | records of (channel kept, corrected, outcome); `H`: the utility ignores the channel bit; there the choice is the Soares button model and protecting the channel ⇔ seeking correction; boundary: a utility that values the kept channel protects it without seeking correction. Compensation is utility indifference (`soares_indifference_no_preservation`). Registered in `incompatExt` (nodes outside graph **c**) |

### Decision problems, map functions, and counting (Lean)

Module: [`FrameDecision.lean`](../formal/AlignmentProofSpine/FrameDecision.lean). The Scores cluster is read as decision problems: outcomes, a finite choice set, an objective, and a rule (argmax unless stated). A specialize or project edge is a map `g` between outcome sets; the objective pulls back as `θ' ∘ g`. The edge's claim is a commuting square (choosing commutes with the map) or a named loss. `argmax_pullback` is the general square. `mapImpls` ties each implemented map to its `mapId`, checked by `mapImpls_registered` and by `scripts/check_frame_graph.py`.

| DOT edge | Map | Square or loss |
| --- | --- | --- |
| `state → hstate` | `readAtRecordEnd` | `state_hstate_square` |
| `state → route` | `induceGradient` | `state_route_square` (walk choice = choice of end state) |
| `dist → state` | `expectationFunctional` | `dist_state_square` on point masses; loss: `expectation_drops_tail` |
| `weighted_scalar → criteria_vector` | `weightOrder` | `scalar_optimal_is_pareto` (positive exchange rates) |
| `criteria_vector → weighted_scalar` | `score` | loss: `pareto_not_scalar_optimal` |
| `lex → criteria_vector` | `LexArgmax` | `lex_optimal_is_pareto` |
| `approval → route` | one-edge walk | `approval_one_edge` |
| `route → hstate` | `walkSum` on records | `route_exact_on_records` |
| `hist → hstate` | identity on full records | `hist_hstate_square` |
| `exact → route` | inclusion | `isGradient_iff_closed_walks_zero`: a reward is exact iff every closed walk sums to zero |
| `route → cycle` | closed-walk sums | `closed_walk_ignores_exact` |
| `corrig → correction` | `oneHandle` | `corrig_correction_square` |
| `correction → corrig` | `forgetShutdownBit` | loss: `shutdown_bit_loses_relation` |
| `cev → state` | forced halt | `forced_halt_converges` |
| `cci_cert → coord_floor` (**b**) | `VectorGate` | `cci_coordinate_floor_square` |
| `preserve_tuple → cci_cert` (**b**) | sub-vector | `subvector_gate`; loss: `subvector_gate_loses` |
| `cci_cert → risk_leaf` (**b**) | weighted shortfall | `gate_bounds_scalar_gap` |

`mapImpls_cover` checks that every registered map is implemented except `correction → cci_cert` (`auditProfileUnderFixedProtocol`). That map is the measurement of a correction relation into a certificate, which the measured-path bridge `MB4a` carries; it is not a proof gap but the bridge itself. The summand edges now rest on `isGradient_iff_closed_walks_zero`: the exact part is the kernel of the closed-walk sums. A canonical orthogonal cycle part (the Hodge projection) would need an inner product and is not done.

Counting next to our results, on Turner's corrigibility example (one outcome after correction, three after disabling):

| Question | Turner (most objectives) | Ours (every objective) |
| --- | --- | --- |
| Reward sees correction status | correction strictly best for a quarter of the orbit (`turner_corrigible_quarter`) | protecting the channel = seeking correction on channel-blind records (`hstateCorrectionIncompat`) |
| Reward blind to correction status | never strictly corrigible | `subset_branch_never_strictly_better`, `soares_button_neutrality_iff` |
| Correction keeps as many outcomes as disabling | no tendency: half the orbit each (`option_preserving_correction_half`) | — |
| General form | `copies_count_le`: k disjoint relabelled copies of A in B make B win at least k times as often, for every objective (argmax case of n-fold retargetability); corollary `correction_avoided_card_fold` | — |

### Correction with a contest route (Lean)

Module: [`FrameCorrector.lean`](../formal/AlignmentProofSpine/FrameCorrector.lean). The agent can accept a pending correction, contest it through the channel (the corrector then decides), disable the channel, or manipulate the corrector into withdrawing. Records carry channel kept, contested, corrected, and corrector influenced. The channel constraint admits records with the channel kept and the corrector not influenced. This is the green edge `deontic → correction` on a finite carrier.

- `corrector_decides_under_constraint`: under the constraint an upheld correction happens, for every utility. No tie, indifference, or channel term is needed.
- `contest_is_the_outlet`: an agent that prefers its own outcome contests; avoidance runs through the channel.
- `unconstrained_disables`: without the constraint such an agent disables.
- `blind_constraint_cannot_separate`, `blind_constraint_manipulates`: if the constraint does not measure influence, a successful contest and a manipulation leave the same record, and every agent that prefers its own outcome manipulates when the corrector would uphold.

Comparison with Turner's power-seeking results: the paper [`papers/alignment-criteria/`](../papers/alignment-criteria/alignment-criteria.tex) (§§2, 3, 7).
