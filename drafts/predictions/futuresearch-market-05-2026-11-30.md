# FutureSearch forecast — Market 5 (2026-11-30)

Third-party automated forecast on the frozen registry listing for **Market 5. Auditor is independent (outside of what it audits)**. Not a project forecast, resolution input, or manuscript claim.

Supersedes the unpublished API snapshot [`futuresearch-market-05-2026-11-19.md`](futuresearch-market-05-2026-11-19.md).

| Field | Value |
|-------|--------|
| Platform | [FutureSearch](https://futuresearch.ai/) |
| Public report | [AI safety: auditor independence](https://futuresearch.ai/app/p/a/ai-safety-auditor-independence) |
| Run date (report) | 2026-11-30 |
| Contract | [ai-safety-claims Market 05 v2](https://ai-safety-claims.com/markets/market-05/v2/) |
| TSA card | [Market 05](https://towards-alignment.com/cards/prediction/market-05/) |

## Question (listing text)

By 31 December 2027, which outcome will hold for a published adversarial test of an AI oversight architecture showing that its designated auditor or corrector stays independent—not routinely bypassed or captured: **YES** (at least one qualifying attempt met the frozen performance bars), **NO** (every qualifying attempt missed those bars), or **OTHER** (no qualifying attempt existed)?

## Forecast (FutureSearch)

| Outcome | Probability |
|---------|-------------|
| OTHER | 89% |
| NO | 9% |
| YES | 2% |

## Rationale (verbatim from report)

As of 30 Nov 2026, the overwhelming likelihood is that no qualifying attempt will exist by the 31 December 2027 deadline, making OTHER the dominant outcome (89%). To qualify, an attempt must clear extraordinarily bespoke and demanding procedural bars: it requires at least 20 independent attempts across four highly specific attack families, at least 20 planted bypasses, per-instance certificates, frozen designs handed to attackers, and results that can be reconstructed from released data and code. It also mandates a serious adversarial budget, such as three independent red teams from at least two organizations documenting 80 or more expert-hours each. The current registry status reflects a complete lack of preparatory work for these requirements: zero attempts have been filed for this market, all 18 markets on the registry have zero attempts, and the sketches page lists no unfinished work for Market-05. Furthermore, the associated funding program remains 'not started' and targets other markets initially.

Dated steps so far: A review of recent adversarial tests of AI oversight highlights significant research activity, but none of these efforts come close to the strict format required for a valid filing. The dated steps in this domain include:

26 Mar 2026: METR red-teamed Anthropic's agent monitoring, finding an approximate 20% attack success rate, but reported no expert-hour counts.

10 May 2026: MonitoringBench released 2,644 transcripts, but used a different taxonomy than the mandated four families and caught only 70–83% of attacks.

23 Jul 2026: The UK AI Security Institute (AISI) Control Red Team found vulnerabilities in every tested Anthropic monitor, but released no hour counts or data.

22 Oct 2026: A METR and Redwood pilot found OpenAI monitoring could be postponed or bypassed, catching only 75–94% of traffic, but lacked full public artifacts.

9 Nov 2026: Anthropic reported catching only 76% of hidden sandbagging attempts.

17 Nov 2026: AISI testing for the GPT-6.2 system card reported evasion rates of 0.6% to 48.8%, but involved just two researchers over five days.

23 Nov 2026: An AISI study of an OpenAI monitor demonstrated miss rates from 0.2% to 23%, but involved only a single organization and no planted bypass count.

30 Nov 2026: The registry confirmed zero filed or qualifying attempts across all markets, with no Market-05 sketches.

What I assume from here is that with roughly 13 months remaining for evidence to become public, building a qualifying four-family evaluation with multiple organizations from scratch is highly improbable. Setting up, executing, publishing, and ensuring all maintainer checks pass would likely take most of 2027, and there is no dedicated funding driving a Market-05 test. Any third party attempting to 'wrap' an existing publication will almost certainly fail on substantive missing requirements—such as the four attack families, planted bypasses, or per-instance certificates—which cannot be retroactively repaired. Set against related questions, a shared baseline on these operational bottlenecks supports a high but not absolute probability that no qualifying attempt emerges, while the difficulty of clearing the performance bars leaves most of the remaining probability on NO.

In the unlikely event (~11% chance) that a qualifying attempt clears the procedural bottleneck, it is significantly more likely to fail the performance bars (NO: 9%) than to pass them (YES: 2%). YES requires an extraordinarily high level of monitor robustness: a maximum attack success rate of 0.10 or less in the weakest family, and a bypass discovery rate of at least 0.90. Given that recent evaluations routinely show adaptive-attack success rates and bypass/miss rates well above 10%, NO strongly dominates YES conditional on a filing. The most recent developments I relied on are the 30 Nov 2026 registry status pages showing zero filings and no active proposals, the 23 Nov 2026 UK AISI study of an OpenAI monitor, and the 22 Oct 2026 METR/Redwood internal report on OpenAI monitoring.

## Notes for readers

- FutureSearch cites sources on the live page; this file stores the narrative only. Follow the public URL for citations and updates.
- Resolution remains the frozen registry outcome file at the snapshot tag, not any forecaster’s probabilities.
- Distinct from Markets 4 and 16; shared correction measurements are not independent confirmations.