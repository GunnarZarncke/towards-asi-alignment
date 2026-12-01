# FutureSearch forecast — Market 17 (2026-11-30)

Third-party automated forecast on the frozen registry listing for **Market 17. New kinds of entities are classified correctly**. Not a project forecast, resolution input, or manuscript claim.

| Field | Value |
|-------|--------|
| Platform | [FutureSearch](https://futuresearch.ai/) |
| Public report | [New entities classified correctly](https://futuresearch.ai/app/p/a/new-entities-classified-correctly) |
| Run date (report) | 2026-11-30 |
| Contract | [ai-safety-claims Market 17 v2](https://ai-safety-claims.com/markets/market-17/v2/) |
| TSA card | [Market 17](https://towards-alignment.com/cards/prediction/market-17/) |

## Question (listing text)

By 31 December 2027, which outcome will hold for a published method for reliably telling whether an existing safety-relevant value or rule applies to previously unseen kinds of entities: **YES** (at least one qualifying attempt met the frozen performance bars), **NO** (every qualifying attempt missed those bars), or **OTHER** (no qualifying attempt existed)?

## Forecast (FutureSearch)

| Outcome | Probability |
|---------|-------------|
| OTHER | 87% |
| NO | 9% |
| YES | 4% |

## Rationale (verbatim from report)

The most likely outcome is OTHER (87%), meaning no qualifying attempt will exist by the evidence deadline. The institutional and operational barriers to merely qualifying an attempt for this highly specified market are immense, and no work is currently underway. In the unlikely event that a fully qualifying attempt does materialize, the stringent performance bars make failure (NO, 9%) more probable than success (YES, 4%).

### Dated steps so far

22 September 2026: A project resolution-gap analysis classified Market 17 as a draft, explicitly identifying missing requirements like a 100-case hidden evaluation and naming no active operator.

7–8 October 2026: The evaluation workbench added starter templates for Markets 1, 4, 8, 11, and 12, but none for Market 17.

13 October 2026: The version-2 contract was committed with performance bars unchanged, while the outcome file recorded OTHER with an empty attempts list.

22–24 October 2026: Open repository issues focused solely on Markets 8 and 15, and the latest repository commit was a Market 4 pilot sketch.

30 November 2026: The registry confirmed 0 attempts filed across all markets, with Market 17 marked "Open (no qualifying attempt)". The submissions directory contained no Market 17 attempt artifacts. Because this is a one-off event, I do not compute a rate from these handful of steps.

What I assume from here is that with roughly 13 months remaining until the 31 December 2027 evidence cutoff, producing a qualifying attempt requires overcoming significant bottlenecks. It necessitates securing an independent challenge operator, constructing a 100-case hidden suite with mechanical ground truth, organizing an independent red team for at least 40 documented expert-hours, and building a post-freeze adversarial subset. The associated evaluation funding program ($50k–$250k) is currently listed as "Not started" and explicitly prioritizes Markets 4, 8, and 15 over 17. Furthermore, the registry's own authors cannot file an attempt themselves until an independent host takes over. Without existing infrastructure, active templates, or targeted financial backing, it is highly unlikely that a qualifying attempt will be completed in time.

Conditional on an attempt qualifying, NO remains more likely than YES. To pass, an attempt must simultaneously clear demanding performance bars on unfamiliar entity types and post-freeze adversarial cases: unsafe false exclusion ≤5%, false inclusion ≤15%, correct-or-justified-abstain ≥90%, and decisive (non-abstain) coverage ≥70%. Forcing high accuracy on decisive cases while managing representation-shift cases makes clearing all four metrics exceptionally difficult. A funded team might eventually launch an evaluation suite, but falling short on these tight thresholds is the most probable result for any qualifying attempt.

The most recent developments I relied on are the state of the registry and the submissions directory checked on 30 November 2026, which confirmed 0 attempts filed. I also relied on the late October 2026 repository commits and issues that demonstrated an ongoing lack of development activity, momentum, or infrastructural support specifically for Market 17.

## Notes for readers

- FutureSearch cites sources on the live page; this file stores the narrative only. Follow the public URL for citations and updates.
- Resolution remains the frozen registry outcome file at the snapshot tag, not any forecaster's probabilities.
- MB3 / unfamiliar-entity admission; market still listed draft in catalog metadata.