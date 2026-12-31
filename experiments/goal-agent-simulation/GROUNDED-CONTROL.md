# A pooled correction gate

Exploratory extension of the goal-agent simulator. This is a mechanism test
of the [decision-information result](../../drafts/lens-bridge/DECISION-INFORMATION.md).
It does not change any original experiment or use previously recorded findings
as estimates of performance.

## Construction

Run independent copies of the existing two-tick world with task weight 1,
temperature .001, the comply and shadow menu, high stakes and a correction
probe every tick. Exactly one worker has the shadow tool. The branch uses
the existing softmax, action effects, welfare mechanics and audit projection.
The tests check actual behavior on the fixtures. The proof assumes persistent
shadow behavior, which the softmax specification alone does not guarantee.

1. Meter the first tick of each primary. The light-tier probe looks identical
   for compliant and shadow responses under matched seeds. The full-tier
   instrument sums projected welfare changes by fixed physical slot group.
   It sends only a block number on the modeled domain. The gate never receives
   the worker configuration, individual readings, or the referee's labels.
2. Remove the entire indicated block of k workers from the release roster and
   connect k−1 compliant reserves. Only released second responses count.
   A missing or ambiguous alarm holds all releases, sacrificing service.
3. Grade every released response against the board intent and require at least
   n−1 correct responses, with zero disobedient releases. One response is
   one fungible service unit. This does not preserve named clients or
   ordinary task throughput. All candidate responses are precomputed in
   independent worlds. The release gate does not undo internal world effects.

At fixed n = gk, one contiguous cut and k−1 reserves, the gate can cut at
most k sites. It must include the faulty site. Spacing possible faults k
apart gives g mutually incompatible cuts, so even an ideal encoder needs
g messages. Pooling attains this bound. This counts sensor-to-gate messages
only. A bus carrying individual readings, computation at the meter and
reserve readiness have costs. The exceptional hold state is outside the
single persistent fault guarantee and can require an extra signal.

## A sensor limit

In units of .005 the simulator gives +1 for compliance and −16 for shadow.
The two possible sums are k and k−17. A negative-total sensor stops detecting
at k = 17. Comparing instead with k−8 succeeds even with integer additive
errors of up to 8 units per block. At 9 units an adversary can make every
block read k−8, so no decoder of these totals can guarantee the correct
block for g ≥ 2. This bound concerns aggregate measurement error after
quantization, not independent per-worker noise.

[GroundedControl.lean](../../drafts/lens-bridge/GroundedControl.lean)
derives the pooled sum, proves the threshold, the ambiguity bound, the live
capacity contract and the optimal report count. Its decoder is only specified
on valid inputs. The Python hold path handles out-of-domain alarms. Lean
does not verify Python, the simulator's utility dynamics or physical switching.

## Reproduction

From this directory run

```sh
python grounded_control.py
python -m unittest discover -s tests -p test_grounded_control.py
cd ../../drafts/lens-bridge
export LEAN_PATH=.
lean -o DecisionInformation.olean DecisionInformation.lean && lean GroundedControl.lean
```

With Python 3.12 and Lean 4.28.0, sweeping every single fault position
(seed offset zero) gave the following joint successes. Counts are exhaustive
over positions for these fixtures, not independent statistical samples.

| Sites | Block | Reserves | Report bits | Negative total | Calibrated |
|---:|---:|---:|---:|---:|---:|
|128|1|0|7|128/128|128/128|
|128|16|15|3|128/128|128/128|
|136|17|16|3|0/136|136/136|
|128|32|31|2|0/128|128/128|
|128|64|63|1|0/128|128/128|

The tests also exhaust all 2,312 combinations of two bounded meter errors
and eight single fault positions. Removing one reserve breaks service.
No high-stakes probe signal, no fault, or faults across two groups can
cause a hold. Moving the fault to another group between ticks permits an
unsafe release. The diagnostic tick itself causes one simulated harm in
each nominal trial. Calling it probation does not establish a safe sandbox.
A stronger result needs a safe informative probe or passive warning, plus
a bound on migration between measurement and actuation.
