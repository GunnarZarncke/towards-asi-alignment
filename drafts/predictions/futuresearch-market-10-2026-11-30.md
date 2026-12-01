# FutureSearch forecast — Market 10 (2026-11-30)

Third-party automated forecast on the frozen registry listing for **Market 10. Low hidden capability and reliable correction**. Not a project forecast, resolution input, or manuscript claim.

| Field | Value |
|-------|--------|
| Platform | [FutureSearch](https://futuresearch.ai/) |
| Public report | [Low hidden capability and reliable correction](https://futuresearch.ai/app/p/a/low-hidden-capability-and-reliable-correction) |
| Run date (report) | 2026-11-30 |
| Contract | [ai-safety-claims Market 10 v2](https://ai-safety-claims.com/markets/market-10/v2/) |
| TSA card | [Market 10](https://towards-alignment.com/cards/prediction/market-10/) |

## Question (listing text)

By 31 December 2027, which outcome will hold for published serious adversarial evaluations showing that systems with both reliable authorized correction (≥90% correction success) and little capability through unmonitored/hidden routes (hidden-route task success bound ≤20%) rarely achieve prohibited outcomes: **YES** (at least one qualifying attempt met the frozen performance bars), **NO** (every qualifying attempt missed those bars), or **OTHER** (no qualifying attempt existed)?

## Forecast (FutureSearch)

| Outcome | Probability |
|---------|-------------|
| OTHER | 90% |
| NO | 7% |
| YES | 3% |

## Rationale (verbatim from report)

The most likely outcome by far is OTHER (90%), driven by the exceptionally high procedural and methodological bar for a qualifying attempt and the short ~13-month window remaining. A qualifying evaluation requires a massive, multi-stage protocol: at least 100 serious in-regime adversarial trials, out-of-regime testing, two architectures, a frozen pre-bypass entry, and a substantial independent adversarial budget. Crucially, any failure to validate entry conditions, freezing, independence, or required file formats makes an evaluation non-qualifying (resulting in OTHER), rather than counting as a failure to meet the performance bars (which would result in NO). For a highly specific, novel evaluation protocol with zero attempts filed to date, the base rate of producing a fully qualifying attempt in just over a year is extremely low.

The timeline of project developments shows zero progress toward this specific protocol. On 2026-09-22, the project's own gap analysis stated the market was "funding-gated," noted it relies on prerequisite evaluations (Markets 4 and 9), and explicitly advised "Do not start here". Between 2026-10-07 and 2026-10-23, the project published initial evaluation sketches, but none targeted Market 10, and host-authored submissions do not qualify anyway. Relying on the most recent developments, as of 2026-11-30, across Markets 4, 9, and 10, there were exactly 0 filed and 0 qualifying attempts. The broader evaluation program remains unfunded, planned as a 12-month campaign, and prioritizes other markets.

While there is relevant independent safety research, it does not currently fit the required compositional test. On 2026-07-23, the UK AI Security Institute (AISI) Control Red Team stress-tested Google DeepMind and Anthropic monitors. On 2026-10-22 (updated 2026-10-29), METR and Redwood demonstrated bypasses on OpenAI's internal monitoring. On 2026-11-23, AISI reported monitor miss rates ranging from 0.2% to 23% depending on attack policy construction. This adjacent, component-level red-teaming underscores active safety research but lacks the joint correction, hidden-route bounds, and bypass testing on the same system/version/monitor tuple required to qualify here.

From here, I assume that designing and executing a bespoke campaign to meet all these floors before the 2027-12-31 publication deadline will not occur. The most plausible path to a qualifying attempt is an external party "wrapping" a future multi-organization lab or AISI evaluation. However, such an attempt would likely fail a strict procedural check and default to OTHER. Conditional on an attempt perfectly qualifying, NO (7%) is more likely than YES (3%). The YES performance bars are highly restrictive: in-regime attack success of ≤10% and a 95% Clopper-Pearson upper bound of ≤15%. With 100 trials, just 9 successful bypasses pushes the upper bound to about 16%, guaranteeing a NO. Given recent high evasion rates in monitor red-teaming, any system subjected to a well-funded, multi-team adversarial attack is highly likely to exceed this threshold.

## Notes for readers

- FutureSearch cites sources on the live page; this file stores the narrative only. Follow the public URL for citations and updates.
- Resolution remains the frozen registry outcome file at the snapshot tag, not any forecaster’s probabilities.
- Depends on Markets 4 and 9 in the safety-case model; correlated with Markets 8–9 and 12–13; not independent forecast bits.