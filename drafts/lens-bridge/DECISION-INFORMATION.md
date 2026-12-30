# How much must a correction policy distinguish?

Research note for the correction hull. This extends the observation test in
[HullBridges](HullBridges.lean) without changing the spine.

## Fixed task and interface

Fix a nonempty finite domain, shared observation z, and acceptance S(w,a).
An action may be an entire contingent plan. On each nonempty observation
class F, let m(F) be the least number of actions whose success sets cover F.
If a world has no acceptable action, no amount of reporting solves the task.
Otherwise put M = max_F m(F). Assume a nonempty action type.

The minimum extra alphabet is M. A decoder's outputs must cover each class.
Conversely number each cover, reuse the numbers across classes and send a
successful index. The minimum fixed report width is ceil(log₂ M).
This is one-shot zero-error coordination (Abroshan, Gohari, & Jaggi, 2015,
[§5.1](https://arxiv.org/pdf/1505.01110#page=6)). The encoder has ideal
access to w. Shared observations and any information used inside the plan
are outside this communication budget.

For a construction changing the available means while holding the domain,
observation and intended outcomes fixed, compare M₀ and M₁. The reduction
in log alphabet size is log₂(M₀/M₁). Fixed-width savings are the difference
of the two rounded costs. For example, 4 to 3 messages saves no whole bit.
A uniform implementation of every old action preserving success guarantees
no increase. Weakening an obligation can reduce cost too, so comparing the
numbers alone cannot establish that the construction preserves the task.

## What separate lenses miss

On n possible faults, safety permits stopping or isolating the faulty site.
Continuity permits leaving everything alone or isolating the faulty site.
Each separately has a constant solution. Their intersection requires n
different commands. Taking n = 2^b gives arbitrary b even with individual
costs zero. The same action must work for both criteria.

A sufficient condition for an additive bit bound is a computable combiner
that accepts two successful commands and returns a jointly successful one
in every world where those inputs succeed. Send the pair of indices and
merge the decoded commands. This condition is stronger than necessary.
For particular codes it suffices to find a common action on each occupied
pair of message classes.

## Construction and lower bound

There are gk sites indexed from zero, one faulty. Disconnect one contiguous
interval and keep every healthy service running. A bypass can carry k−1
healthy services from the disconnected interval. Assume reliable switching,
a correct block alarm and automatic service continuity up to that capacity.

Send floor(w/k) and disconnect the corresponding block of k sites. It
contains the fault and exactly k−1 healthy sites. Conversely, faults at
0,k,...,(g−1)k require distinct reports because a successful interval has
width at most k. Even overlapping intervals cannot improve on g messages.
With no spares the minimum is gk. Thus the log gain is log₂ k for positive
g,k. For 1,024 sites and 15 spares the alarm for fault 731 is 45, triggering
isolation of sites 720 through 735. The report shrinks from ten bits to six.

This proves a control law under a plant contract. The next physical proof
would derive that contract from switch, alarm and bypass dynamics, including
the fault model. If the alarm can confuse blocks, test each possible alarm's
entire preimage for a common valid command. If the bypass needs the exact
fault identity, include that channel when assessing total information.

## Lean map

- [DecisionInformation.lean](DecisionInformation.lean) proves cover and
  sideInfo for each budget, transport and monotone, conjunction and unbounded,
  optimalBlocks, blockGain, trade and combineBits. GainRatio stores the exact
  numerator and denominator. Real logarithms are an interpretation. The
  executable controller and combine use no classical choice.
- [DecisionInformationTests.lean](DecisionInformationTests.lean) proves
  reportCover and zeroReport for the hull, specializes to simultaneous batch
  correction and checks the numerical example. The arbitrarily large gap is
  proved for generic acceptance relations. Realizing every such example by
  the hull's specific branch semantics remains a separate question.

From this directory with Lean 4.28.0 run

```sh
export LEAN_PATH=.
for f in CorrectionHull HullBridges DecisionInformation DecisionInformationTests
do
  lean -o "$f.olean" "$f.lean" || exit 1
done
```
