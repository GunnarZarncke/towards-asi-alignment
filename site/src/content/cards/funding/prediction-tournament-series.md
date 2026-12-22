---
title: "Tournament series for the 2027 bridge predictions"
type: funding
status: framework
summary: "Public prize rounds for the prediction markets. The independent claims host adjudicates."
fundingState: open
doneState: not_started
costUsd: 60000
costUsdMax: 480000
durationMonths: 24
fte: 1
fteMax: 4
dependsOn:
  - funding/claims-registry-host
bookChapters: ["appP"]
roles:
  - Tournament director
  - Harness engineer
  - Independent protocol reviewer
  - Adjudicator liaison
related:
  - funding/claims-registry-host
  - funding/prediction-evaluation-program
  - predictions/overview
  - external-services/ai-safety-claims
  - chapters/appP
---

## Problem

The 2027 contracts ask whether published methods meet frozen bars. Several of those bars need a hidden suite or an adversarial battery that does not exist yet. A single contracted evaluation can close one gap. What is still required is a shared task, a public score, and a reason to try the challenges behind the markets.

This grant buys that series. 

Prizes pay for qualifying submissions: a frozen metric, a reproducible run, and raw counts. A separate prize pays for the best documented failure. Failed bars, nulls, and incompatibilities stay publishable.

## What the grant buys

The series will:

- freeze the scoped certificate (system, version, monitor, scope, abstention) once, before the first round;
- freeze each round's system, benchmark, threat model, denominators, and analysis before entries open;
- hold hidden sets and planted controls with the organizers, not with the contestants;
- score every entry that meets the submission rule, including failures;
- publish raw counts, code or a sufficient protocol, and a review memo from someone who did not compete;
- file attempts with the claims registry. The independent host adjudicates. Until that host grant is in place, a winning submission is not a qualifying attempt.

A community host may list a round and recruit teams when that listing is funded. A forecasting site may run a companion question about whether any submission clears the bar. 

The staffed [evaluation program](/cards/funding/prediction-evaluation-program/) is a separate and independently valuable grant for contracted work on markets 1, 4, and 15. If that program has already frozen a harness, the prize round independentöy validates it instead of building a second one.

### Order

The tournaments will be run in multiple waves. The rough order is an order of the dependency of the bridges that motivated the markets. This is not required, but useful because it informs later changes. Waves are those markets that make sense to tackle in parallel. 

**Wave 0.** Certificate format and registry filing. Not a market.

**Wave 1, in parallel.** Markets 1 (MB1, hidden system suite), 2 (MB2), 3 (MB3 transport), 4 (MB4, correction battery), 12 (MB9), and 17 (admission, beside MB3). Markets 1 and 4 build the two harnesses later waves reuse.

**Wave 2, in parallel.** Market 8 on the market 1 suite (MB7a, omitted routes). Market 5 on the market 4 episodes (MB4a). Market 6 once the property list is frozen: control locus from market 1, bearer from market 3 (MB5).

**Wave 3, in parallel.** Markets 9 (MB7b) and 11 (MB7d), both on the market 8 access model.

**Wave 4, in series.** Market 7 (MB6a) after a market 11 coupling measurement and a correction outcome from the market 4 battery. Market 16 (MB6b) after the market 7 estimator. The graph draws coupling into the gradient, then the gradient into the basin.

**Wave 5.** Market 10 (MB7c) after markets 9 and 16 have frozen results for the same system, version, monitor, and threat class. The contract's own entry rule is a market-4-style correction bar plus a market-9-style hidden-route bound. This series also waits for market 16, because population integrity under selection is a separate claim the composition still needs.

**Wave 6, in parallel.** Market 13 against the frozen seven-property audit from market 6 (MB10). Market 15, a checker on planted incompatible bundles, once the certificate families those bundles cite have frozen types: control, trade-offs, bearer, correction, measured path, access, filters and hidden routes, grounding, and successor.

**Wave 7.** Market 18 after a market-15-passing case. One declared setting, one prohibited-outcome class, observed harm against a bound frozen first.

## Funding bands

**USD 60,000: first public wave, six months.** Wave 0 and wave 1. Prize pool USD 25,000 across the six scoreboards, with the larger shares on markets 1 and 4. The rest builds and holds the hidden sets, pays reviewers, and pays one community listing. Later waves stay closed. Draft-market tracks are pilots.

**USD 220,000: through the first forks, fourteen months.** Waves 0–3. About USD 30,000 in prizes per wave. Market 8 reuses the market 1 suite. Markets 9 and 11 reuse the market 8 access model. Market 5 reuses the market 4 battery. Market 6 uses the frozen property list.

**USD 480,000: full series, twenty-four months.** Waves 0–7, through market 18. Same prize scale. Adds the selection pair (7, then 16), market 10, the audit and composition rounds (13 and 15), and market 18.

Large experiments that would settle an entire bridge remain separate projects. This grant runs bounded public rounds against the frozen bars. It does not pay for a favorable finding or move a threshold.

If, at the point the grant is awarded, it turns out that there are already existing projects that can be wrapped as attempts these will be eligible for the prize too.

## Milestones

At the full tier:

1. **Months 1–2:** certificate format; conflict checks; wave 1 protocols frozen; hidden sets built.
2. **Months 3–4:** wave 1 entries, scores, memos, filings.
3. **Months 5–8:** waves 2 and 3 on the reused harnesses.
4. **Months 9–14:** wave 4 in series (markets 7, then 16), then wave 5 (market 10).
5. **Months 15–20:** wave 6 (markets 13 and 15), then wave 7 (market 18).
6. **Months 21–24:** raw release for every opened round, resolution reason codes, limitations, and a revised gap analysis.

The smaller bands stop at the end of wave 1 or wave 3 and still publish what they ran.

## Success criteria

- Every opened round has a named frozen protocol before entries, and a review memo from someone who did not compete.
- Prize rules pay qualifying submissions and documented failures. 
- Reporting preserves the contract's units, denominators, abstentions, and dependence structure.
- No result is described as proving an MB bridge or certifying a frontier deployment.
- Missing reporting or adversarial validation is OTHER (no qualifying attempt), not NO. NO is only a missed performance bar on qualifying attempts.
- The USD 60,000 tier completes wave 1. The USD 220,000 tier completes through wave 3. The full tier opens every round through market 18.

## If it works

Later markets are scored on harnesses the earlier rounds already built, in an order a reader can check against the spine. Prices refer to contracts that received more than one independent attempt. The published record includes the rounds nobody won.
