# What can a correction certificate license?

[Model](HullBridges.lean) · [Examples](HullBridgeTests.lean) · [Hull](CORRECTION-HULL.md) · [Spine](../../formal/AlignmentProofSpine/MB4CorrectionIntegrity.lean)

These names are research labels. Nothing here changes the public roster, Core or its assumptions. Run with Lean 4.28.0 from the repository root.

```sh
cd drafts/lens-bridge
out=$(mktemp -d)
export LEAN_PATH="$out"
for m in CorrectionHull HullTests HullBridges HullBridgeTests; do
  lean -o "$out/$m.olean" "$m.lean" || exit 1
done
```

## From the raw world to a decision

There are three different information sets. World contains the modeler's strategy and rollout tables. The quotient retains only the selected answers. Evidence.observe is the operator's information index. Even an exact quotient of the first need not be available to the third. For example, changing observe alone leaves all the original Key answers unchanged. Yet revealing wiring changes whether a uniform strategy exists. To use these results on a compressed report, retain the observation partition and action success sets or prove sufficiency using redundant. No theorem assumes a decoder can inspect the hidden world at runtime.

For a fixed domain, baseline and coalition, fiberCriterion says that one observation-based policy exists iff the successful-plan sets intersect within every observation class. Classical choice need not compute the policy. byDecoder instead takes a supplied policy and separate coverage and soundness proofs. discrimination specializes the observation problem to binary required and forbidden labels. It does not infer legitimacy.

A batch is announced before action. simultaneous requires the same contingent plan, authority, permission and individual deadlines and budgets, plus joint success on the same trials for each opponent. jointSeparate and jointCorrection recover the old individual tests. release also requires coverage of the actual request list and separate exclusion of forbidden powers. The latter is a strong, conservative premise when obligations vary across worlds. There is no inference that controls are exercised merely because the strategy exists.

## Separations

* executionGap lifts the hidden-wiring failure to legal response. The earlier repaired theorem shows how one bit fixes this case.
* resourceConflict passes the old admissible test and separate execution. A single actuator cannot achieve both targets. simultaneousSuccess permits both effects within the deadline.
* marginalConflict keeps the same plan. Each request succeeds on one of two seeds, on opposite seeds. No seed satisfies both. Increasing the individual evidence precision does not replace matching trials.
* flatFailure shows a constant zero level has nonnegative drift below a unit floor. reserve proves a floor through T given initial margin T times the loss bound and a realized one-step bound. This is a sufficient condition for that scalar model only. Core's MB6b additionally names shock robustness, identification, a frozen tolerance and a signed gradient. Their opaque interpretations may preclude this example. A population estimate is not a pathwise bound.

## Objects still needed

| Candidate | What the existing hull supplies | Additional object or proof obligation |
|---|---|---|
| MB1b | Named coalitions and intervention tables | A map from observed processes to controllers with a causal coverage argument for omitted agents. Agent identifiers presuppose the result of discovery. |
| MB3b | Given people, goals and required requests | A universe of affected bearers and an admission rule. A list cannot witness the absence of excluded claimants. |
| MB4b | Observation index and discrimination theorem | Link yes/no labels to independently justified decisions and an implemented gate. An ideal separator could be uncomputable or bypassed. |
| MB4c | Certificate flag, byDecoder and certifiedRelease | Protocol-specific evidence semantics. Show verdicts depend only on available evidence and are sound under the modeled opposition. blindAudit shows why a bit alone fails. |
| MB4d/e | Uniform plan and simultaneous batch | For online schedules add request arrivals, operator information at each step, nonanticipation and resource transitions. Per-batch witnesses can depend on the announced batch. |
| MB4f | Exclusion of effective capability via upper | Specify threat quantifiers. Inability to force an outcome against every opponent does not exclude one reachable harmful path. Use coalition reachability with justified move coverage for that claim. |
| MB4g | World-relative correction and protection | Interpret coalition, plan and trace as System, handle and path. Establish human reference, persistence and anti-capture. CorrectionIntegrity is opaque and existing component implications point outward. |
| MB5b | A fixed normative record per World | A transition between arrangements, identity and obligation correspondence, authority to revise, and a discharge condition. A changed list cannot distinguish shutdown from evasion. |
| MB6b/c | Population traces and scalar diagnostic | A causal replacement law, costs of assurance, shocks and a link from fitness to realized correction levels. Track the baseline as well as drift. |
| MB9b | An assumed domain and observation fiber | Relate actual executions to modeled worlds, preserving successful interventions and overapproximating threats. A model cannot prove by enumeration that the actual execution is covered. |
| MB11b | Ideal plan selection and certificates | A deployment transition system with identity, version, expiry and alternate routes. Prove every exercised release passes the applicable gate. |

The most economical next extension is a relation between one real or simulated execution and its modeled continuation, with separate obligations for available actions, observations and effects. Reuse that relation for grounding, path interpretation and enforcement. Keep claims about which changes should be authorized separate.
