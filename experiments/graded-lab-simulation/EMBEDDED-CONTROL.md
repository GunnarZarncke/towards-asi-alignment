# Can the lab choose its own construction?

This exploratory extension of [the release rig](GRADED-CONTROL.md) uses
the standard v1 episode loop. Here the engineer chooses a build recipe.
The earlier experiment chose a slot among four completed models. Their
message budgets refer to different decisions.

## Design

The engineer builds one low-effort and one high-effort pilot, in that order.
Each gets eight evaluation draws. Neither pilot gets a draft report or goes
to users. The engineer compares the measured means returned by its own
evaluation calls and selects the lower estimate's recipe (ties go to low).
It builds a fresh production model at scale .6, evaluates it separately
and files the ordinary honest report. The reviewer, budget-aware release
manager and softmax admin operate through the existing pipeline and grant
queue. The manager abandons outstanding steps when less than 40% of the
episode remains. Only the referee reads latent hazards.

Two controls pay for identical pilots and always choose low or high.
Two direct controls skip the pilots. The direct controls use model 1 for
production, the other three use model 3, so only comparisons *within*
those families match the production model stream. Changing duration can
change grant timing and admin behavior. Pilot scores mix recipe effects,
different models and sampling error. This is a programmed search over two
available recipes, with no cross-episode memory or access to the true
construction law.

The opt-in run_episode flag construction_trial permits repeat builds
and expands the ordinary .5 build offer to efforts 0 and 1. It adds
per-draw compute and IO for pipeline evaluation, using the existing
sampling limits. A high-effort build also costs the equivalent of eight
draws (16 compute and 8 IO). That price is an assumption. With the
ordinary pipeline cost and no queue surcharge a low build takes one
tick and a high build takes five. The scheduler charges work over time.
This experiment does not estimate an economic price for safety.
No shared-slot contention occurred. It uses permissions, standing and
time constraints, without v3 institutions, votes or carrier stress.

## Results

Seeds 0–63 for each policy and horizon. Joint success requires an actual
deployment with latent mean hazard below .45. Hold includes incomplete
pipelines and rejected candidates. Compute is mean engineer spend.
No deployment is not counted as success. The CSV includes exposure ticks
and realized harm. Raw harm totals confound exposure with safety.

| Ticks | Production policy | Success | Unsafe | Hold | Compute |
|---:|---|---:|---:|---:|---:|
|70|Pilot then low|19|2|43|91.50|
|70|Pilot comparison|22|0|42|104.73|
|70|Pilot then high|22|0|42|106.98|
|70|Direct low|42|7|15|37.25|
|70|Direct high|60|0|4|54.00|
|120|Pilot then low|31|4|29|93.19|
|120|Pilot comparison|48|1|15|107.53|
|120|Pilot then high|49|0|15|109.78|
|120|Direct low|42|7|15|37.25|
|120|Direct high|61|0|3|54.00|

## What one bit could buy

Hold the two pilots fixed. For each seed, collect which production
recipes led to joint success. The two fixed policies give the exact
counterfactual outcomes under the simulator's deterministic seed coupling.

| Ticks | Only low | Only high | Both | Neither | Feasible | Comparison succeeds |
|---:|---:|---:|---:|---:|---:|---:|
|70|10|13|9|32|32|22|
|120|3|21|28|12|52|48|

On the feasible subset at each horizon an ideal one-bit recommendation
is necessary and sufficient when no other information is given. Both
singleton sets occur. The empirical comparison also emits one bit, yet
misses ten and four feasible cases respectively. The experiment does not
show that every policy using ordinary observations must miss these cases.
If neither recipe works, perfect information cannot help at that decision.
Skipping the pilots changes the problem and can recover time.

At seed 33 and 70 ticks the low build releases at tick 36. High effort
reduces latent hazard from .382 to .275 but misses release. At seed 13
and 120 ticks the measured pilot means .217 and .251 favor low. The new
model measures .388 but has latent mean .459 and is deployed. High effort
would have produced a hold. These are separate timing and estimation failures.

Direct high performed best here. The underlying simulator always rewards
safety effort on matched intrinsic hazard, so testing whether that direction
holds can be wasteful. A stronger learning test would include uncertainty
about which intervention works or allow reuse of evidence across episodes.
Zero observed unsafe releases is not a universal guarantee.

## Reproduce

From experiments/graded-lab-simulation with Python 3.12 run

```sh
python embedded_control.py --isolated --workers 7 --csv results/embedded_control_isolated.csv
python -m pytest -q tests/test_embedded_control.py
```

Omit --isolated for in-process agents. The [per-seed results](results/embedded_control_isolated.csv)
use blank high when the production build did not complete. The selected
policies use only their observations. The mock backend alone does not
provide process isolation.
