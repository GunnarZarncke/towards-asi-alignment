# Who can change the conditions for the next correction?

[Continuation.lean](Continuation.lean) imports the branch's Core directly. Each theorem has a docstring describing its motivation, derivation and scope. No new axioms or numbered bridges. With Lean 4.28.0 from the repository root, run

```sh
cd formal
lean -o AlignmentProofSpine/Core.olean AlignmentProofSpine/Core.lean
LEAN_PATH=. lean ../drafts/lens-bridge/Continuation.lean
```

Use a temporary checkout for these commands if avoiding build products in the source tree.

## Implementation review

| Claim in the discussion | What Lean establishes | Remaining difference |
|---|---|---|
| An audited correction can be exercised | effective_live lifts a choice for each request and checks every live outcome. veto_gap removes one action. capture_blocks applies the actual Core handle predicates. | pathGame accepts the projections of a CorrectionPath. It assumes every link is required. The protocol is a macro action. Latency, observation restrictions, coordination of handles, coverage and absence of bypass still need evidence. The veto example does not produce a positive TSA certificate. |
| Safe succession preserves the value process | envelope_step uses the actual seven witness fields and six envelope components. | Links is sufficient and likely too strong. A transparency policy alone may fail to carry robustness. Control locus alone may fail to carry stability. Test joint premises before accepting any link. P27 requires every successor step to meet the hypothesis, so use an audited relation or prove coverage. |
| Scalar improvement carries integrity | scalar_gap separates two numerical inequalities from independent capture in a finite model. | The sample capacity is a proxy. Actual penalized CCI and its vector audit could detect capture. This is no independence proof for Core. |
| Local authorization makes revisions legitimate | history_gap separates equal endpoints by ballot provenance. threshold_change lets a successful amendment change the next vote. | Authenticity is supplied. The flag is ground truth. If endpoints include history the collision disappears. Neither result decides whether a threshold reduction is wise. |
| Closure suffices for continued control | mono and fixed cover feasible authorized choices against all modeled outcomes. exercise adds a gate for actual use. retirement and delay_gap probe termination and progress. | The gate assumes exercised choices win. No synthesis, incentive compatibility, fair scheduling or eventual recovery follows. Endorsement is local and independent of the candidate set of futures. Set-dependent endorsement could destroy monotonicity. |
| A signature permits skipping review | reuse_bound characterizes the greatest sound rule for a fixed signature over reachable changes from valid predecessors. | A universal check over a fiber may cost more than fresh review. No runtime saving or competitive advantage follows. |

## Where symmetry breaks

Suppose two groups with separate vetoes build a joint successor. Each accepts a short period of delegated control. Who may extend that period? The answer selects which histories are equivalent for alignment.

| Choice | What settles a disagreement | Discriminating case |
|---|---|---|
| Retain the founding floor | Original holders keep a veto over each subsequent act | Rejects the one-vote amendment in threshold_change even after authorized reform |
| Follow the current rule | Earlier authorization gives the new procedure standing | Accepts the same vote. Repeated delegation may eliminate recourse |
| Require concurrent assent | Old and incoming holders both authorize the handover | Protects each party but a disappearing holder can block a merger indefinitely |
| Permit bounded delegation | Holders authorize a deadline and a fallback before giving up control | Allows a temporary loss. An extension voted solely by the delegate defeats the safeguard |
| End the mandate | Authorized retirement discharges this process's obligations | Appropriate for a stopped subsystem only if surviving obligations have a destination |

The last two options depend on what survives. Distinguish the retiring service, the affected holders and the joint institution. Rerun the same transition with each as carrier. An end state for one can be an ordinary step for another. The terminal predicate in Lean ends the obligation to exhibit a move. It does not prove that physical effects stop.

**Most informative result.** In delay_gap even the permissive handover can return, but it can also stay delegated forever. Viability accepts both models. If the participants insist on recovery, record an outstanding obligation at delegation and require a decreasing deadline on every unresolved step. Decide who may reset it. Letting the beneficiary reset it without assent recreates the self-loop. A permanent merger might instead discharge the obligation by establishing equivalent recourse in a new institution. The original interface need never return.

No external legitimizer is assumed by the mathematics. The choice of admissibility, terminal status and evidence of authorization remains an input. An internal procedure may supply them. Its construction and the reasons participants initially recognize it remain open. Historical adoption can break symmetry without proving future adequacy.

## Next discriminating experiment

Hold the joint successor, vote totals and current control measures fixed. Vary only who authorized an extension and whether the losing party can invoke a fallback before irreversible use. Check whether MB4 path evidence and MB5 transport records distinguish the histories. If they do, try deriving the needed joint link. If they do not, identify the omitted observation before proposing a new bridge. Include MB6 when the cost of retaining fallback changes which institutions survive.
