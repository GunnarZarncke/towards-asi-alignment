# Which claims travel through a deployment decision?

Take one release, including its operators, fallback, review history and environment. Index the [six components](../../papers/alignment-criteria/alignment-criteria.tex) by row and the [lifecycle roles](../../reference/field-agendas/data/bridges-v2.yml) by column. The roles recur. A floor can invalidate a proposed instrument, and preservation is a property of the whole cycle. Reassessment is a condition on renewed use across cycles.

## The 42 predicates

[Grid.lean](Grid.lean) defines `Cell rows r s`. The table supplies domain interpretations for its parameters. Each entry below is a proposed test, with no assertion that a particular deployment passes. Use one world type W and one action type A. Tag records by row if their types differ. Worlds include the decision under evaluation. An action can update that decision for the next round.

For row r let D be scope, J the independently stated intent, P the implemented requirement, V = D ∧ P, B initial conditions, b the builder, o the record, C the pass rule, L permitted actions, N their possible outcomes, R changes including shocks and amendments. All variables below are universally quantified unless bound. The subscript r is implicit.

| Role | Exact schema | Failure witness |
|---|---|---|
| Specify | D(x) ⇒ (P(x) ↔ J(x)) | disputed case classified incorrectly |
| Construct | B(x) ⇒ V(b(x)) | eligible input with bad build |
| Identify | D(x) ∧ D(y) ∧ o(x)=o(y) ⇒ (P(x) ↔ P(y)) | indistinguishable pair |
| Certify | D(x) ∧ C(o(x)) ⇒ P(x) | false pass in scope |
| Plan | ∃π:Y→A ∀x, D(x) ∧ C(o(x)) ⇒ L(x,π(o(x))) | identical evidence needs incompatible actions |
| Act | V(x) ∧ L(x,a) ⇒ (∃y N(x,a,y)) ∧ ∀z (N(x,a,z) ⇒ V(z)) | blocked action or invalid outcome |
| Preserve | V(x) ∧ R(x,y) ⇒ V(y) | reachable loss of property or scope |

Plan uses one policy per row. Encode the joint requirements in L to test a shared policy. [HullBridges.lean](HullBridges.lean) specializes this to announced batches with a common failure budget. [HullBridgeTests.lean](HullBridgeTests.lean) separates individual from joint execution. Reassessment remains a condition on renewed use below.

Use a permission-sensitive P where a safe pause counts as success. For a claim of uninterrupted service a pause is a failure. State this choice before running a test.

| P at current permission | Specify J | Construct b | Identify o | Certify C | Plan π | Act L,N | Preserve R |
|---|---|---|---|---|---|---|---|
| Standing. All affected bearers and effective controllers are covered | independent admission rule and threat class | assign authority and trace delegates | distinguish hidden controller from inert proxy | verify coverage against independent inventory | choose a reachable authorized holder | grant only covered delegations | split, merger or transfer retains standing |
| Floors. Mandatory limits hold jointly | define capture and veto thresholds | install independent veto | distinguish contest from coercion | require all floors on the same release | coordinate simultaneous vetoes | reject bypasses including retries | stress leaves veto effective |
| Instruments. Record is faithful within tolerance | name referent, error bound and clock | instrument the causal path | distinguish replay from live event via separate evidence | validate provenance and calibration | select a diagnostic available in time | bind decision to authenticated record | migration preserves meaning and timing |
| Ranking. Chosen admissible action is undominated under declared order | elicit comparisons and allowed ties | implement choice on feasible menu | separate rival orders where they change the decision | check against independent comparisons and full menu | choose using only observed distinctions | implement chosen option without substitution | menu or preference update recomputes choice |
| Closure. A continuing admissible policy exists | name shocks, information and control order | synthesize one feasible policy | distinguish recoverable from irreversible states | verify invariant and available control under all named shocks | find a strategy valid across compatible states | execute a viable control | amendment or selection leaves a viable policy |
| Assurance. Current permission has a sound warrant | name claim, tolerance and evidence dependencies | bind evidence to version and scope | distinguish shared failure from independent support | validate entailment and residual risk in scope | allocate reviewers within a shared budget | enforce permission and fallback | revalidate warrant or reduce permission before exposure |

Closure as a **row** asks whether an available continuation exists in the modeled game. Preserve as a **column** asks whether the row property survives actual changes, including changes to that game. The closure/preserve cell therefore tests model revision. For ranking, identifying the chosen action's acceptability may require much less than identifying the whole order.

These are deliberately strong, exact reference tests. For example, a conservative C can reject every ambiguous record and remain sound. Exact identification does not follow. Conversely, an identifiable P with a badly chosen C can produce false passes. Report coverage on genuinely good cases alongside false passes. Require nonempty scope, reachable starts and a common feasible action. Separate builders and existential policies can conflict, as when each of two vetoes permits only a different action. The Lean schemas do not assert joint feasibility, independence of J, or liveness.

## Where the bridge inventory helps

Read these as nearby claims, not assignments of new numbers. Compare [crux statements](../../formal/AlignmentProofSpine/BridgeCruxes.lean), [MB4](../../formal/AlignmentProofSpine/MB4CorrectionIntegrity.lean) and the [roster](../../metadata/bridges.yml). A missing implication in this comparison may already be available under a stronger local hypothesis.

| Row | Identify gap after using nearby work | Certify gap | Plan gap | When use must be reconsidered |
|---|---|---|---|---|
| Standing | MB1 locates a boundary. MB3 transport needs a bearer map. Which observations establish that no affected party was omitted? | Test admission on an unfamiliar process before relying on transport | one reachable delegate across possible authority maps | delegation, new beneficiary, merge |
| Floors | MB4a allows falsification by capture. A withdrawn request alone cannot establish independence | separate evidence for legitimacy, uptake and persistence. A common judge can compromise all three | compatible interventions under joint demand | judge replacement or changed incentives |
| Instruments | MB7a and MB9 depend on access and grounding. Can a compromised source fake both measurement and validation? | justify the reference channel under the same attacker budget | safe probe before the deadline | sensor, schema or logging change |
| Ranking | MB2 addresses value identification. Can two compatible bundles disagree on a newly available action? | bound regret across compatible orders or defer the choice | common acceptable choice on ambiguous menus | changed menu, weights or authority |
| Closure | MB6a estimates direction. Which shock distinguishes benign from harmful lock-in? | MB5, MB6b and MB10 address different transitions. Exhibit a single policy for their allowed compositions | common policy across shocks | successor plus selection shock |
| Assurance | Which evidence dependencies remain hidden when all audits pass? | MB11 consumes a safety case. Establish the permission-specific risk bound with shared causes and adaptive reuse | audit schedule feasible before exposure | dependency, capability or threat-class change |

A useful first reduction is to test whether a **joint** record resolves several rows. A signed log shared by the judge and auditor may add no independent information. An independently governed reversal test could distinguish both authority and instrument failures. Its independence is itself a premise.

## Reassessment as a controlled transition

Chapter [8](../../chapters/ch08-grow-split-merge.tex) already calls for lowering permission after excessive transport. Chapter [33](../../chapters/ch33-certification-without-construction.tex) flags envelope expansion. The narrower open question is which changes can safely bypass renewed review.

For each row define U(x,y) as actual resumed use, T(x,y) as the observable reuse decision, and F(y) as a fresh review bound to the current instance. For a valid predecessor and a change require

1. **Transfer** — T(x,y) ⇒ V(y).
2. **Enforcement** — U(x,y) ⇒ T(x,y) ∨ (F(y) ∧ D(y) ∧ C(o(y))).
3. **Certification** — D(y) ∧ C(o(y)) ⇒ P(y).

`safe_use` proves U(x,y) ⇒ V(y) under these premises. Transfer is the difficult premise. A timestamp alone cannot justify it. Include unobserved changes in R, model the first exposed action as use, and require all relevant rows for the same release. A missed trigger then has a concrete counterexample. An implementation that never resumes passes vacuously. Measure time to legitimate resumption separately.

For a proposed dependency list, change one omitted dependency while holding retained fields fixed. If the old certificate passes in both worlds and the new property differs, either invalidate both or add a discriminating check. This gives a practical search for the smallest sufficient renewal trigger.
