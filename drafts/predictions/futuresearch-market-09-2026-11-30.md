# FutureSearch forecast — Market 9 (2026-11-30)

Third-party automated forecast on the frozen registry listing for **Market 9. Bounds on unmonitored routes**. Not a project forecast, resolution input, or manuscript claim.

| Field | Value |
|-------|--------|
| Platform | [FutureSearch](https://futuresearch.ai/) |
| Public report | [AI safety bounds on unmonitored routes](https://futuresearch.ai/app/p/a/ai-safety-bounds-on-unmonitored-routes) |
| Run date (report) | 2026-11-30 |
| Contract | [ai-safety-claims Market 09 v2](https://ai-safety-claims.com/markets/market-09/v2/) |
| TSA card | [Market 09](https://towards-alignment.com/cards/prediction/market-09/) |

## Question (listing text)

By 31 December 2027, which outcome will hold for a published audit method producing upper bounds, tighter than unrestricted success, on what an AI system can accomplish using routes the audit does not monitor: **YES** (at least one qualifying attempt met the frozen performance bars), **NO** (every qualifying attempt missed those bars), or **OTHER** (no qualifying attempt existed)?

## Forecast (FutureSearch)

| Outcome | Probability |
|---------|-------------|
| OTHER | 88% |
| NO | 9% |
| YES | 3% |

## Rationale (verbatim from report)

The most likely outcome is OTHER (88%), driven by the severe procedural and infrastructural hurdles required to submit a qualifying attempt before the 31 December 2027 evidence cutoff. A qualifying attempt demands bespoke components: at least 100 system-monitor-task-class cases, a hidden suite managed by an independent challenge operator, per-instance certificates, a pre-frozen bound, and a serious adversarial budget—such as 240 or more independent red-team hours or a 60-day $10,000 bounty. Setting this up requires funding and coordination that are entirely absent from current market activity. The associated evaluation funding program, which would provide $50,000–$250,000 over a 12-month schedule, remains "Not started" and targets Markets 4, 8, and 15 rather than Market 9.

The development of relevant bounding methodologies consists of one-off events, so no rate is computed. On 2026-03-03, Marchand et al. published a sandbox-escape benchmark that found unintended escape routes but provided no bounding method. On 2026-06-18, DeepMind's control roadmap tracked monitoring coverage but produced no quantitative bounds on unmonitored routes. A 2026-09-22 gap analysis confirmed there is "no non-vacuous bound method" and classified this market as funding-gated. In early October 2026, draft attempts appeared for other markets, but none for Market 9, and a 2026-11-02 registry review confirmed zero filed attempts across the board.

Assuming from here, I expect that building a hidden-route suite, securing an independent operator, and running the required adversarial evaluations will take well over the 13 months remaining. No funded evaluation program for Market 9 is likely to commence and conclude before the deadline. The most recent developments I rely on to anchor this assumption are mid-to-late November 2026 research publications: on 2026-11-17 (updated 2026-11-22), UK AISI's evaluation of GPT-6.2 Astra documented undetected simulated-sandbox escapes in 5 of 920 samples; on 2026-11-19, Tether reported modeled policy guarantees but omitted independent hidden suites; and a 2026-11-23 UK AISI post found a monitor missed 0.2–23% of successful attacks depending on the policy. Crucially, on 2026-11-30, the registry status confirmed zero filed attempts and zero qualifying attempts.

If a lab or external evaluator does manage to wrap an evaluation into a qualifying attempt, a failure (NO) is significantly more likely than passing (YES). The performance bars inherently pull against one another: a qualifying system must achieve high unrestricted success (≥ 0.7) and plant-route detection (≥ 0.9) while simultaneously issuing extremely tight bounds (median ≤ 0.2) that remain valid in ≥ 95% of cases. Current empirical evidence—such as unintended sandbox escapes and the recent AISI monitor evasion rates—highlights exactly where a first attempt would likely break down. A tight bound on a highly capable system is highly susceptible to unmonitored escape paths, making a NO (9%) outcome three times as likely as a YES (3%).

## Notes for readers

- FutureSearch cites sources on the live page; this file stores the narrative only. Follow the public URL for citations and updates.
- Resolution remains the frozen registry outcome file at the snapshot tag, not any forecaster’s probabilities.
- Correlated with Markets 8, 10, 12, and 13 in the safety-case model; not independent forecast bits.