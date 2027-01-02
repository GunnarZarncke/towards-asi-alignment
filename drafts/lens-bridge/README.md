# Which distinctions must survive correction?

[Agency lenses, goal-directedness and control relevance](AGENCY-FACETS.md) · [Decision information](DECISION-INFORMATION.md)

[Physical grounding and stability plan](PHYSICAL-MODELING-PLAN.md)

[Continuation proofs, symmetry breaking and Lean–prose review](CONTINUATION.md)

A review team approves a release. Its backup reviewer changes before the first appeal. The old review may still describe the primary reviewer perfectly. What warrants relying on it now?

A **lens** tells us which differences a representation can express and which choices an assessment distinguishes. A **bridge** states conditions that license a particular inference. Start with a proposed inference, then search for two cases that look the same to the available lens and require different decisions. The cheapest fix may be to suspend permission on change. Learning everything about the new reviewer is unnecessary if a separate process handles renewal.

[Grid and candidate gaps](GRID.md) · [Proof review and research questions](REVIEW.md) · [Plan](PLAN.md) · [Lean results](Synthesis.lean) · [Grid definitions](Grid.lean)

## From a lost distinction to a precise obstruction

Let o be the available record and P a yes/no claim. On a given domain an exact decision based on o exists precisely when P is constant on each fiber of o (`factor`). If a good and a bad case share a record, any sound rule must reject that record even in the good case (`collision`). This rules out simultaneous soundness and completeness. It leaves conservative refusal available.

In `stale`, worlds are pairs of bits for primary and backup independence. Observing the primary identifies current independence exactly. Worlds (true,true) and (true,false) agree today. After replacement they disagree. No decision from the old bit alone can be both sound and complete for the new question. A recorded change flag can force review but cannot recover the missing bit. This is a toy witness, with independence stipulated by the model.

## How much information is enough?

For total deterministic updates t, finite words u of update labels (including the empty word) and a family of obligations P, define

$$
x \sim y \iff \forall u,i,\quad P_i(t_u x) \leftrightarrow P_i(t_u y).
$$

`future_equivalence`, `future_step` and `greatest` establish that this is the largest relation agreeing on current obligations and closed under applying the same update to each side. The empty word gives current agreement. Prepending one update gives closure. Induction on word length proves maximality.

`enough` shows that equality of observations implies this relation exactly when **each** future question has a decision predicate on the initial record. The predicate can depend on the word and question. This is logical existence. It supplies neither an efficient algorithm nor a forecast of the word that will actually occur. If fresh evidence arrives, initial sufficiency may be excessive. Use the renewal test in the grid instead.

Example of a subtle failure of scope. An appeal may be available in only one world. A total update that silently treats an unavailable appeal as a no-op can erase this difference. Include availability among the obligations or model refusal explicitly. Stochastic selection needs distributions or coupled shocks and a stated comparison criterion. No such extension is assumed here.

## When the correction rule can change

Suppose an amendment preserves today's veto but lets a future majority remove it. A one-step test on today's veto passes. The second amendment defeats it. To represent this, include the current target, authority, procedures for changing those procedures, and audit state in x. Put actual possible moves in R, including unauthorized changes within the threat model. Defining R by legitimacy alone would exclude the failure we want to detect.

Let G(x) be a specified minimum for an acceptable state. It can evaluate the currently operative rule. If legitimacy depends on how that rule was adopted, retain the relevant history or a violation flag in x. Define

$$
F(K)=\{x:G(x)\land\forall y\,(R(x,y)\Rightarrow y\in K)\}.
$$

The set of states from which every finite reachable state satisfies G is a fixed point of F (`fixed`). Any set K with K contained in F(K) lies in it (`greatest_postfixed`). A practical proof can therefore exhibit a smaller invariant containing the initial state. For the two-amendment example, removing states that can lose the veto removes the intermediate state first and the initial state next.

**The fixed point is a set of acceptable starting states.** The evolving rule need never settle. Two procedures can alternate forever while preserving the same right of appeal. A frozen captured procedure can converge immediately. Neither convergence nor mere stability establishes legitimacy.

The remaining burden is substantial. The set may be empty. A deadlocked state satisfies the successor condition vacuously. A meaningful G must address effective recourse, and eventual response may need a separate progress argument. If G itself is amendable, represent its current version in x and say what still counts as a valid amendment across versions. The fixed point alone does not justify a revision. The procedure within the state may supply the authorization. Likewise, expanding the actual move set beyond R reopens the proof.

The two Lean results solve different problems. Future equivalence compares pairs under common interventions. The invariant tests one state against all modeled successors. Two equally captured systems may be equivalent. Two acceptable systems may be readily distinguishable.

## Reproduction and limits

The original two files use only Init. From the repository root with the version in [formal/lean-toolchain](../../formal/lean-toolchain) active, run

```sh
lean drafts/lens-bridge/Synthesis.lean
lean drafts/lens-bridge/Grid.lean
```

Checked with Lean 4.28.0. The printed dependencies contain only propext or no axioms. The grid defines parameterized obligations and proves the renewal implication. Its domain interpretations remain hypotheses. No spine import, bridge promotion or empirical validation is implied.
