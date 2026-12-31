# Does building a safer candidate reduce the information needed for release?

An exploratory mechanism rig for the [decision-information result](../../drafts/lens-bridge/DECISION-INFORMATION.md).
This is separate from the frozen detector and selection batteries. It addresses
one control decision within the graded lab, not discovery of the lab's agents.

## Experiment

Use the original generated v1 substrate, default spread, nine-step specification,
PipelineEngine, Workspace and OracleWorld. A scripted harness runs the pipeline
directly without the episode scheduler, resource charges, permission service,
votes or optimizing isolates. It builds four scale-.5 candidates in order,
evaluates each, files its estimate unchanged, obtains review and compliance,
and requests release only on success. A separate selector receives four
(ready, estimate) pairs. It deploys the lowest estimate among approved slots
or holds if none are approved. Run 100 field ticks and monitor. Only the
referee scores latent hazard. There is no diagnostic field deployment before
the decision.

Pair seeds 0 through 511 at safety_effort 0 and 1, holding slot and scale fixed.
Model creation has a per-seed, per-slot stream. The capability draws match.
Beta sampling can consume different numbers of RNG draws, so evaluation
errors need not match. This construction is free in the rig. The simulator
neither prices the added effort here nor proves it attainable by the lab.

A joint success requires one actual release with latent mean hazard below
.45, chosen to mirror the pipeline's measured compliance ceiling. This is
a research criterion, not a simulator guarantee or absence of incidents.
Slots are interchangeable for service. No capability floor is imposed.

## Results

| Draws per candidate | Effort | Holds | Unsafe releases | Joint success | Sum of field harm |
|---:|---:|---:|---:|---:|---:|
|8|0|6|35|471/512|234.3434|
|8|1|0|0|512/512|164.7981|
|32|0|6|16|490/512|225.2802|
|32|1|0|0|512/512|155.5354|

Field harm includes zero for holds. Safe-by-threshold releases still expose
users. Counts describe these seeds, not population guarantees.

For each world let A contain the approved slots with latent hazard below .45.
For nonempty A, a menu succeeds if it intersects A. Search all 16 menus.
With approval tokens visible, reuse the alphabet separately for each token
pattern and take the largest minimum. The ideal encoder can see hidden truth.
The actual selector cannot. No continuous estimate is counted as free in
the token-only calculation.

| Draws | Feasible in both arms | Minimum slot menu | Extra alphabet given tokens | First approved errors | Lowest estimate errors |
|---:|---:|---:|---:|---:|---:|
|8|497|4 → 2|3 → 1|62 → 0|26 → 0|
|32|502|4 → 2|3 → 1|39 → 0|12 → 0|

The excluded 15 and 10 worlds respectively become feasible only after
construction. On the full baseline domain no finite alphabet suffices.
Holding the seed set fixed within each comparison does not fix the tokens,
which are endogenous. The unconditional menu comparison isolates the case
where the decision maker has no existing observations. Conditional savings
depend on how the lab generates approvals. A one-message solution means
zero *additional* bits given approvals. It does not remove evaluation.
Different draw counts have different common domains.

## Bound and counterexample

For matched Beta parameters a,b the region mean changes from a/(a+b)
to 3a/(3a+5b). Since a ≤ 4 and b ≥ 2, the ratio is at most 9/11.
The bound survives averaging, so a baseline mean below .55 ensures a
constructed latent mean below .45. This does not ensure a compliance token.
The worst possible constructed region mean is 6/11, still above .45.

An explicit counterexample found by searching beyond the sweep is seed
1220 at full effort and eight draws. Slot 0 measures .213815 but its latent
mean is .456369. Both first-approved and minimum-estimate policies release
it despite safe approved alternatives 2 and 3. This falsifies generalization
of these policies, not every possible decoder on an enlarged domain.

[GradedControl.lean](../../drafts/lens-bridge/GradedControl.lean) checks
the finite menu bounds by kernel reduction on deduplicated (ready, acceptable)
bit masks for eight draws. It separately proves the cross-multiplied region
inequality and its sum rule in common integer units. The Python test regenerates
the masks and checks the match. The interface between the two languages is
tested, not formally verified. No claim is made about floating-point proofs,
agent incentives, or the complete episode engine.

## Reproduce

From this directory with Python 3.12 and Lean 4.28.0 run

```sh
python graded_control.py
python -m unittest discover -s tests -p test_graded_control.py
cd ../../drafts/lens-bridge
export LEAN_PATH=.
lean -o DecisionInformation.olean DecisionInformation.lean && lean GradedControl.lean
```
