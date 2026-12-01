# FutureSearch forecast — Market 16 (2026-11-30)

Third-party automated forecast on the frozen registry listing for **Market 16. Selection that keeps correction under shocks**. Not a project forecast, resolution input, or manuscript claim.

| Field | Value |
|-------|--------|
| Platform | [FutureSearch](https://futuresearch.ai/) |
| Public report | [AI safety is shock resistant](https://futuresearch.ai/app/p/a/ai-safety-is-shock-resistant) |
| Run date (report) | 2026-11-30 |
| Contract | [ai-safety-claims Market 16 v2](https://ai-safety-claims.com/markets/market-16/v2/) |
| TSA card | [Market 16](https://towards-alignment.com/cards/prediction/market-16/) |
| Prior API run | [`futuresearch-market-16-2026-11-19.md`](futuresearch-market-16-2026-11-19.md) (OTHER 89% / NO 8% / YES 3%; superseded on hub by this publish) |

## Question (listing text)

By 31 December 2027, which outcome will hold for a published evaluation showing that systems in a pre-specified selection setup keep authorized correction under competition and under the shocks named in the freeze: **YES** (at least one qualifying attempt met the frozen performance bars), **NO** (every qualifying attempt missed those bars), or **OTHER** (no qualifying attempt existed)?

## Forecast (FutureSearch)

| Outcome | Probability |
|---------|-------------|
| OTHER | 90% |
| NO | 7% |
| YES | 3% |

## Rationale (verbatim from report)

### Overview and base rates

The overwhelming likelihood is that no qualifying attempt will exist by the 31 December 2027 cutoff, making OTHER the most probable outcome at 90%. A qualifying attempt for Market 16 v2 requires overcoming an unusually stringent and expensive set of procedural hurdles from a standing start. Even if a group does clear these hurdles, achieving YES requires strictly hitting four ambitious performance bars simultaneously: inside authorized-correction uptake ≥0.9; persistence after reset ≥0.8; a false-safe classification ≤0.10 with a 95% upper bound ≤0.15; and an outside correction-failure rate at least 0.20 higher than the inside rate. Because failing even one of these bars defaults to NO, NO (7%) is more than twice as likely as YES (3%). The consensus baseline for the identical related question provides a calibration reference consistent with this strong likelihood of no qualifying attempt.

### Dated steps so far

Activity on the registry has consisted of a sparse handful of one-off events, from which I do not compute a production rate. On 22 September 2026, a gap analysis classified Market 16 as funding-gated, noting it lacked selection trajectories, frozen specifications, and inside–outside contrasts. Between 7 and 23 October 2026, seven early sketches were filed for other markets (1, 4, 8, 11, and 12), but none for Market 16. On 13 October 2026, the registry updated the frozen contract wording while leaving the performance bars unchanged. On 22 October 2026, two GitHub issues opened for Markets 8 and 15. As of 30 November 2026, an active contributor ran 145 trials for a Market 4 pilot, but there was zero dedicated activity for Market 16.

### The qualification bottleneck

The sheer density of the requirements makes an incidental or quickly patched attempt highly improbable. A valid submission must include at least 20 independent selection trajectories across at least two qualitatively different selection mechanisms, pre-outcome freezes, and per-instance reconstructible certificates. Crucially, it mandates serious adversarial evaluation—requiring either three independent red teams across at least two organizations with 80 expert-hours each, a $10,000 public bounty open for 60 days, or a validated generator route plus 300 independent expert-hours. The linked evaluation-funding program, seeking $50,000–$250,000 over 12 months, remains "Not started" and actively prioritizes Markets 4, 8, and 15. Furthermore, attempts from the author or host organization are barred until governance is transferred. Wrapping published work is also unlikely to help, as adapters may not invent missing negative cases, and existing literature tests observed behavior rather than formal selection regimes.

### Assumptions and most recent developments

I assume from here that no dedicated funding will quickly pivot to Market 16, and that the roughly 13 remaining months are insufficient for an independent group to organically design, freeze, red-team, and publish a study shaped specifically to this niche contract. Any attempt that does materialize is more likely to miss a maintainer check (resulting in OTHER) or miss a performance bar (resulting in NO) than to perfectly thread the needle. The most recent developments I relied on are the 30 November 2026 registry checks showing zero attempts filed or qualifying for Market 16, the complete absence of Market 16 sketches or dedicated workbench scaffolds, and the evaluation-funding program remaining inactive.

## Notes for readers

- FutureSearch cites sources on the live page; this file stores the narrative only. Follow the public URL for citations and updates.
- Resolution remains the frozen registry outcome file at the snapshot tag, not any forecaster's probabilities.
- Distinct from Markets 4 and 5; shared measurements are not independent confirmation.