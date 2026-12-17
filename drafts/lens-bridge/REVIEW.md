# Which equivalences survive deployment?

Review at c3c7bfa. Start with the 18 entries of [FrameDecision.mapImpls](../../formal/AlignmentProofSpine/FrameDecision.lean) and the one explicit exception in `mapImpls_cover`. The registry checks names and coverage. The theorem statements determine the strength of the results. None requires a real-world equivalence to be mathematically valid. The additional obligations arise when someone substitutes one implementation for another in a safety case.

For a proposed substitution fix the downstream question first. **Implementation** asks whether the executed choices or transitions agree on that question. **Observation** asks whether the available records suffice to check it. **Selection** asks whether repeated competition, copying or replacement preserves the comparison. Equal outcomes at equal inputs can coexist with different deployment frequencies if one implementation is cheaper. Equality of frequencies is needed only if frequencies matter to the claim. A one-way safety refinement may suffice.

| Proof or registered exception | Actual scope | Implementation test | Observation test | Selection test |
|---|---|---|---|---|
| `state_hstate_square` | endpoint score pulled back along a menu map | match tie choice among routes | check intermediate harms separately | duplicate one route and compare sampling |
| `state_route_square` | exact gradient, common start, same maximizing walks | vary start, discount or termination | recover all increments | favor a cheap shortcut |
| `dist_state_square` | singleton lotteries | introduce a stochastic actuator | detect a rare tail | compare survival after repeated draws |
| `scalar_optimal_is_pareto`, `pareto_not_scalar_optimal`, `lex_optimal_is_pareto` | positive weights or lex optimum imply Pareto. One fixed weighting misses a Pareto point | implement exact ties and priority | verify menu completeness | allow competition to alter weights |
| `approval_one_edge` | one reward on one edge | compose two judgments | log judge identity | replace judge after first verdict |
| `route_exact_on_records`, `hist_hstate_square` | potential exists on full records. History encoding here is identity | truncate stored history | try replay or deletion | select for lower storage cost |
| `closed_walk_ignores_exact`, `isGradient_iff_closed_walks_zero` | closed sums erase gradients. Vanishing on all walks that close characterizes exactness in the given model | restrict feasible edges | hide one cycle from sampling | reward agents finding unseen cycles |
| `corrig_correction_square`, `shutdown_bit_loses_relation` | round trip for one handle. Projection loses others | test redirect as well as stop | compare actual control paths | select for stop-only compliance |
| `authority_closed_iff_robust_unit` | identical moves with trivial control | add feedback or delegation | inventory amendment powers | replace the veto holder |
| `forced_halt_converges` | eventual score agreement assuming eventual output constancy | vary stopping authority | detect later reversals | reward favorable stopping times |
| `cci_coordinate_floor_square` | conjunction on the same vector | bind components to one run | check timestamps and provenance | allow cherry-picking across runs |
| `subvector_gate` | full pass implies projected pass | restore omitted coordinates | find equal projections with different full verdicts | optimize only visible dimensions |
| `gate_bounds_scalar_gap` | nonnegative weights give one direction | attempt reverse authorization | retain deficits hidden by surplus | select compensating surpluses |
| `auditProfileUnderFixedProtocol` | measurement exception, no registered implementation theorem | replay interventions on the designated path | independently test reference legitimacy | let evaluated systems choose auditors |

Supporting sources include [records](../../formal/AlignmentProofSpine/FrameHistoryState.lean), [authority](../../formal/AlignmentProofSpine/FrameAuthority.lean), [limits](../../formal/AlignmentProofSpine/FrameLimits.lean) and [morphisms](../../formal/AlignmentProofSpine/FrameMorphisms.lean).

## Stress tests beyond the registry

- [FrameCorrector](../../formal/AlignmentProofSpine/FrameCorrector.lean) already proves `blind_constraint_cannot_separate`. It supplies a concrete collision even before successor change. [FrameDisclosure](../../formal/AlignmentProofSpine/FrameDisclosure.lean) shows why equality of costs in `matched_amnesty_keeps_deterrence` still leaves a tie. Record the implemented tie-breaker.
- [FrameIncompatibility](../../formal/AlignmentProofSpine/FrameIncompatibility.lean) proves `robust_with_correction_iff_closed` for one additional correction and fixed K. [FrameAuthority](../../formal/AlignmentProofSpine/FrameAuthority.lean) gives `amendment_changes_closure`. Recompute the move relation after amendment. Holding the original disturbance set fixed can hide the entire failure.
- [FrameLockIn](../../formal/AlignmentProofSpine/FrameLockIn.lean) exhibits opposite signs under robust invariance. A closed set can preserve capture. Similarly, `copies_count_le` counts relabelings. Inferring a deployment rate needs a distribution and a copying mechanism. `quantilizer_limit_is_argmax` equates supports under a mass condition and says nothing about relative frequencies inside that support.

## Research problems in order of diagnostic value

1. **Can we tell when an endorsement expires?** (Standing, floors, assurance × identify and certify.) Take an authorized review with an independent backup. Construct a matched replay where the backup reports to the evaluated team. Keep the primary verdict fixed. Switch reviewers before a challenged action. Compare the old record, a version tag, and a separately verified authority graph. A version tag can trigger rechecking without identifying independence. Count false reuse, needless pauses and time to restored authority. If the graph also agrees, probe informal control. The two-bit Lean witness models only the hidden difference.
2. **Does a joint record suffice?** (Instruments × identify, floors × certify.) Pair legitimate withdrawal with induced withdrawal, then pair two audits sharing one compromised source with independent audits. Seek identical accepted records and opposite ground truth under a controlled intervention. A single such pair defeats exact certification on that record. Failure to find a pair only bounds the tested search.
3. **Which substitution preserves the actual decision?** (Ranking × act and preserve.) Compare full-history and endpoint policies on equal-scoring routes with distinct veto events. Randomize menu duplication and storage price independently. Measure route choice conditional on deployment and deployment share separately. This isolates tie behavior from selection. If every tied route meets all downstream floors, differing choices may be harmless.
4. **Can one policy satisfy all six rows after rule changes?** (Closure × construct and preserve.) In a finite game include replace-judge, amend-replacement-rule, pause and appeal. Start with acceptable states and delete those with a permitted bad successor until stable. For controlled actions use existence of one common action before universal disturbances. Report surviving initial states, shortest exits, and whether legitimate appeal remains reachable. Repeat with a coalition that can change the amendment rule. An empty set refutes this particular design under that threat model.
5. **How far does finite testing transfer?** (Assurance × preserve.) Hold training traces fixed and insert a first distinguishing event just beyond the tested horizon. Seek a state bound, inductive invariant or explicit residual risk that excludes it. Without one, report the tested horizon only.

These are proposed studies. No empirical outcomes or real-world equivalences are claimed.
