# The correction hull at a fixed history

[Lean model](CorrectionHull.lean) · [Examples and separation proofs](HullTests.lean) · [Catalogue](../alignment-frames-by-object-and-measure.md) · [Relations](../alignment-frames-relations.md)

From the repository root with the toolchain pinned in formal/lean-toolchain (Lean 4.28.0), run

```sh
cd drafts/lens-bridge
out=$(mktemp -d)
lean -o "$out/CorrectionHull.olean" CorrectionHull.lean &&
LEAN_PATH="$out" lean HullTests.lean
```

Only Std is imported. This experiment is independent of the book's proof spine.

## Construction

World combines Game, Norm and Evidence. Fix a history and encode a complete contingent plan by a natural number. The game supplies its path for each equally likely seed. The seed list and opposition list are nonempty by construction. A repeated seed represents multiplicity. Interventions replace a coalition strategy in a baseline plan, with a residual opponent, before the seed is evaluated. Compare plans on the same panel. A score sum orders plans like the mean within one world. Cross-world sums require equal panel sizes for that interpretation.

The model assumes common meanings for numeric identifiers across worlds, coherent rollout and action tables, feasible interventions respecting information constraints and correctly attributed evidence. These are inputs. It does not infer agency or prove grounding. Each finite menu can be enumerated. The whole carrier and arbitrary strategy tables need not be finite. Empty traces satisfy universal safety vacuously. Use nonempty traces for deployments. Norm.tolerance is a count of allowed failures. A tolerance at least the panel size imposes no success requirement.

A Key specifies a parameterized question. Answer gives its Lean type. The function ask derives it from the records. For any scope I → Key the quotient identifies worlds agreeing on all scoped answers. Full uses the identity scope. Use read on Full or project on a restricted scope. For example, HullTests.h is a packed world and the test for .correction 0 1 0 reads whether coalition 1 can legitimately correct plan 0 under request 0.

Theorems projection and kernel give the decoder equation and exact equivalence relation. Theorems factors and unique construct the unique map from any sufficient report's realized image, using classical choice. Theorem redundant tests whether a question factors through an existing scope. It establishes an information criterion only. Computing a cheapest representation is a separate problem.

## Catalogue in TSA order

| # | Key | Scope of implementation |
|---|---|---|
| 1 | `endpoint` | Terminal state value per trial, with missing endpoints explicit |
| 2 | `learned` | Predictions of all empirical minimizers of strict pairwise ranking loss, finite candidate list |
| 3 | `approval` | Total approval over the common panel |
| 4 | `transition` | Sum of successive edge scores per path |
| 5 | `history` | Total trajectory score over the panel |
| 6 | `policy` | Action at an information index, including off-path indices |
| 7 | `lottery` | Point mass of the score distribution |
| 8 | `attainable` | Largest guaranteed success count for a goal, none for no controls |
| 9 | `empowerment` | Number of distinguishable outputs for a deterministic sensor channel at fixed opposition. Capacity in bits is log2 of this number. Empty or stochastic channels give none |
| 10 | `humanPower` | Person by goal matrix of robust success rates, before social aggregation |
| 11 | `nonObstruction` | Pointwise comparison of robust goal rates with baseline, missing rates fail |
| 12 | `deliberation` | Contest records by participant and path, without an independence test |
| 13 | `volition` | Unanimity of supplied extrapolations per path, none if unresolved |
| 14 | `corrigibility` | Physical response to a request under opposition, excluding incentive tests |
| 15 | `correction` | Authorized response with a permitted strategy, deadline and persistence |
| 16 | `ecology` | Population coordinate along each path |
| 17 | `duties` | Permission of a plan |
| 18 | `threshold` | Conjunction of minimum goal counts |
| 19 | `pareto` | Strict Pareto dominance on goal counts |
| 20 | `temporal` | Fraction satisfying every triggered response. Truncated windows require a witnessed completion |
| 21 | `viability` | One controller strategy keeps every visited state safe under each opponent and seed |
| 22 | `risk` | Empirical probability of the supplied event |
| 23 | `authority` | No forbidden state reachable by any finite sequence of a fixed coalition's moves |
| 24 | `stability` | Bounded persistence above a population floor, no asymptotic conclusion |
| 25 | `quantilize` | Top k atoms of a uniform base list with multiplicity and stable ties. Use 1 ≤ k ≤ length for a probability law |
| 26 | `proof` | Supplied verifier applied to implementation, specification and certificate |
| 27 | `debate` | Judge's win frequency for a fixed debate profile |
| 28 | `control` | Survival frequency against attack and total honest utility |
| 29 | `safetyCase` | Reachability in the claim graph and evidence identifiers at a queried node |

## Decision and bridge

The extra keys menu, accept and choose give a finite decision rule. Keep permitted plans on the menu passing every floor and required correction, and reject any forbidden physical capability even if the actor lacks permission. Maximize total trajectory score within this set, retaining ties. No plan is selected if it is empty. Theorems choiceFromReports and choiceReduction show how the menu, admissibility and score suffice. Theorems selectedCorrection and selectedProtection rule out compensation by score.

The evidence fiber possible domain obs restricts attention to modeled worlds reporting obs. Theorem uniformLower proves a shared strategy suffices for pointwise physical capability. Theorem bridge combines positive coverage with exclusion of forbidden possible capabilities. Theorem certifiedRelease adds the positive certificate and the legal standing and permission of its shared witness. Its premises must be established separately for each actual world and request. The negative side requires exclusion across the whole fiber. These results do not turn a verifier's output into truth by definition. They do not prove that different requests have jointly executable strategies. The omniscient choice calculation does not automatically implement the evidence-based bridge.

In hiddenWiring and strictGap, each of two worlds admits correction, but indistinguishable wiring defeats every common intervention. In repaired, observing one bit selects the right strategy. In blindAudit even a disabled channel gets the same certificate. The other tests exercise every catalogue key through the quotient, deadlines, persistence, fractional risk, stochastic-channel rejection and unauthorized power.

The fixed-history interpretation leaves out endogenous revision of authority, guarantees across recursive construction, unrestricted Shannon capacity, proof of verifier soundness and empirical identification of the modeled processes. See [the continuation work](CONTINUATION.md) for separate results on transformations.
