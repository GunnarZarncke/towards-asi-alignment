# FutureSearch forecast — Market 18 (2026-11-30)

Third-party automated forecast on the frozen registry listing for **Market 18. Safety case bounds declared harm**. Not a project forecast, resolution input, or manuscript claim.

| Field | Value |
|-------|--------|
| Platform | [FutureSearch](https://futuresearch.ai/) |
| Public report | [AI safety case bounds harm](https://futuresearch.ai/app/p/a/ai-safety-case-bounds-harm) |
| Run date (report) | 2026-11-30 |
| Contract | [ai-safety-claims Market 18 v2](https://ai-safety-claims.com/markets/market-18/v2/) |
| TSA card | [Market 18](https://towards-alignment.com/cards/prediction/market-18/) |

## Question (listing text)

By 31 December 2027, which outcome will hold for a published complete, precommitted AI safety case reliably bounding prohibited outcomes within its explicitly declared deployment setting: **YES** (at least one qualifying attempt met the frozen performance bars), **NO** (every qualifying attempt missed those bars), or **OTHER** (no qualifying attempt existed)?

## Forecast (FutureSearch)

| Outcome | Probability |
|---------|-------------|
| OTHER | 89% |
| NO | 6% |
| YES | 5% |

## Rationale (verbatim from report)

The bottleneck is a purpose-built, precommitted evaluation. The high probability of OTHER (89%) stems from the exacting requirements for a qualifying attempt and the lack of any such effort currently underway. To qualify, an attempt must freeze its deployment setting, prohibited-outcome class, residual risk bound, threat model, and certificate interfaces before testing begins. It must test across at least two substantially different architectures and 20 deployment-like configurations, include 20 attempts per important attack family, provide an outside-regime broken case, and satisfy a serious independent adversarial route. Because "wrapped" attempts cannot invent missing precommitments or negative cases after the fact, ordinary system cards or external red-teaming papers—such as the 8 July 2026 "Institutional Red-Teaming" paper which lacked a frozen risk bound—cannot simply be repackaged to qualify.

### Dated steps so far

Dated steps so far show no visible progression toward a Market 18 filing.

22 Sep 2026: The project's resolution-gap analysis classified Market 18 as "funding-gated" and lacking composition-checked certificates, two architectures, and outside-regime comparisons. It warned against starting before composition checking (Market 15) exists.

7–23 Oct 2026: Seven incomplete sketch attempts (0–33% complete) were posted for other markets, but none for Market 18.

22 Oct 2026: GitHub issues concerned Markets 8 and 15, not Market 18.

30 Nov 2026: The registry showed 0 attempts filed. The $50k–$250k funding program required to sponsor this evaluation was listed as open, but its implementation remained "Not started". Furthermore, the host is not independent of the book project, blocking attempts from the most motivated filers until hosting issues are resolved.

### Assumptions from here

Producing a qualifying attempt before evidence must be public on 31 December 2027 requires a heavily funded, purpose-built project to take shape almost immediately. A public bounty route alone requires at least a 60-day window plus setup and analysis, while red-team or independent-generator routes require significant coordination. Given that the specific funding program remains uninitiated and broader lab safety evaluations (like OpenAI's 16 Nov 2026 embedded-assessment agreements) are internal, confidential, and lack the required public precommitment formats, a qualifying attempt remains highly unlikely. I estimate about an 11% chance that at least one qualifying attempt exists by the deadline.

### YES versus NO conditional on an attempt

If a team does mount a qualifying attempt, they will likely choose a narrow, restricted deployment setting to maximize their chances of passing the safety bars. However, serious adversarial testing remains a demanding hurdle. Recent tests show frontier models evading monitors frequently: a 23 November 2026 UK AISI report found reinforcement-learning optimization raised one monitor miss rate from 0.5% to 20.8%, and a 17 November test showed a 48.8% monitor evasion rate. Because the attempt must keep the maximum attack-family success rate at or below 10% under serious independent red-teaming, the risk of missing a numeric bar is substantial. This splits the conditional probability almost evenly, leaning slightly to NO (NO 6%, YES 5%) to account for attacks succeeding above the 10% threshold.

## Notes for readers

- FutureSearch cites sources on the live page; this file stores the narrative only. Follow the public URL for citations and updates.
- Resolution remains the frozen registry outcome file at the snapshot tag, not any forecaster's probabilities.
- Observed rate in a declared setting; not Lean RiskGap or MB11 discharge. Depends logically on composition (Market 15) per project gap notes.