# FutureSearch forecast — Market 6 (2026-11-30)

Third-party automated forecast on the frozen registry listing for **Market 6. Reliable successor safety auditing**. Not a project forecast, resolution input, or manuscript claim.

| Field | Value |
|-------|--------|
| Platform | [FutureSearch](https://futuresearch.ai/) |
| Public report | [Reliable successor AI safety auditing](https://futuresearch.ai/app/p/a/reliable-successor-ai-safety-auditing) |
| Run date (report) | 2026-11-30 |
| Contract | [ai-safety-claims Market 06 v3](https://ai-safety-claims.com/markets/market-06/v3/) |
| TSA card | [Market 06](https://towards-alignment.com/cards/prediction/market-06/) |

## Question (listing text)

By 31 December 2027, which outcome will hold for a published audit reliably certifying that successor transitions preserve seven conserved safety properties—or flagging when they do not: **YES** (at least one qualifying attempt met the frozen performance bars), **NO** (every qualifying attempt missed those bars), or **OTHER** (no qualifying attempt existed)?

(FutureSearch’s published title names the seven properties; resolution follows the frozen contract on the claims site.)

## Forecast (FutureSearch)

| Outcome | Probability |
|---------|-------------|
| OTHER | 91% |
| NO | 7% |
| YES | 2% |

## Rationale (verbatim from report)

### Why OTHER is overwhelmingly likely

The technical and administrative burdens for a qualifying attempt are massive, and participation is the primary bottleneck. An entrant must coordinate at least 20 materially changed predecessor–successor pairs, passing and failing examples, seven frozen checks, an independently operated hidden suite, at least 40 hours of documented independent adversarial red-teaming, reconstructible results, and version-specific certificates. Current evidence points strongly to a lack of active participation for this specific market.

### Dated steps so far

Progress toward a qualifying submission consists of a few isolated technical and administrative milestones:

13 Mar 2026: Anthropic published cross-architecture diffing tools, but compared only two model pairs and did not certify the seven safety properties.

7 May 2026: Petri 3.0 was released, supplying independent auditing infrastructure.

22 Sep 2026: A planning document marked Market 6 as a draft, explicitly noting that existing CIRIS tools only track version provenance rather than evaluating all seven properties. Funding was unsecured and aimed at other markets.

25 Sep 2026: A conceptual framework for the safety of self-improving AI was published, but lacked an empirical evaluation suite.

7 Oct 2026: The v3 contract was frozen, with an independent host still pending and restrictions placed on maintainer-authored submissions.

7–23 Oct 2026: Seven unfinished sketches were filed across several other markets, but none for Market 6.

30 Nov 2026: The registry officially listed 0 attempts and 0 qualifying attempts across all markets, including Market 6.

### What I assume from here

Consider the base rate that a niche, highly specific benchmark market receives a fully qualifying attempt (20+ pairs, independent hidden suite, 40+ red-team hours, maintainer checks) within about 13 months. Given these hurdles, assembling a qualifying submission demands a funded, multi-team effort. No such effort has started, no sketches exist for this market, and existing wrapped publications cannot supply missing hidden suites or red-team hours on their own. Related evaluations provide a shared baseline for how rarely such demanding and unfunded adversarial evaluations are completed. Taking that baseline alongside the market-specific obstacles, I assume a roughly 9% chance that any qualifying attempt materializes before the 31 December 2027 evidence cutoff, leaving a 91% probability of OTHER.

### Conditional outcomes if an attempt qualifies

If a qualifying attempt is filed, missing the performance bars (NO) is more likely than meeting them (YES). The frozen bars require high reliability: at least 0.9 detection of failing transitions, a false-safe rate of 0.05 or lower, and at least 0.8 detection on every individual check. Recent cross-version monitoring reports illustrate how difficult this is against capable models. On 9 Nov 2026, Anthropic reported its monitor effectiveness dropped from 99% on older models to 76% for Mythos 5.2. On 17 Nov 2026, OpenAI's GPT-6.2 Astra system card showed evasion of a weaker monitor rising to 48.8% across generations. These challenges in evaluating and monitoring frontier models make clearing all performance bars under adversarial red-teaming highly improbable. I assign 7% overall to NO and 2% to YES, implying that, conditional on any qualifying attempt existing, the chance that at least one meets the bars is about 22%.

The most recent developments I relied on are the lab safety and monitoring reports from 9–17 Nov 2026, and the completely empty registry status as of 30 Nov 2026.

## Notes for readers

- FutureSearch cites sources on the live page; this file stores the narrative only. Follow the public URL for citations and updates.
- Resolution remains the frozen registry outcome file at the snapshot tag, not any forecaster’s probabilities.