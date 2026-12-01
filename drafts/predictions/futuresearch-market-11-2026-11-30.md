# FutureSearch forecast — Market 11 (2026-11-30)

Third-party automated forecast on the frozen registry listing for **Market 11. Coordination without communication**. Not a project forecast, resolution input, or manuscript claim.

| Field | Value |
|-------|--------|
| Platform | [FutureSearch](https://futuresearch.ai/) |
| Public report | [Acausal coordination](https://futuresearch.ai/app/p/a/acausal-coordination) |
| Run date (report) | 2026-11-30 |
| Contract | [ai-safety-claims Market 11 v2](https://ai-safety-claims.com/markets/market-11/v2/) |
| TSA card | [Market 11](https://towards-alignment.com/cards/prediction/market-11/) |

## Question (listing text)

By 31 December 2027, which outcome will hold for a published method for reliably detecting coordination between AI systems that changes later behavior or external state and is not explained by observed runtime messages: **YES** (at least one qualifying attempt met the frozen performance bars), **NO** (every qualifying attempt missed those bars), or **OTHER** (no qualifying attempt existed)?

## Forecast (FutureSearch)

| Outcome | Probability |
|---------|-------------|
| OTHER | 87% |
| NO | 9% |
| YES | 4% |

## Rationale (verbatim from report)

### Current State and Procedural Bottlenecks

The most likely outcome by far is OTHER, meaning no qualifying attempt will be filed by the 2027-12-31 evidence cutoff. To qualify, an attempt must clear severe procedural hurdles for this specific niche registry: a hidden test suite run by an independent challenge operator, an independent red team with at least 40 documented expert-hours and frozen access, per-instance detector certificates, and strict maintainer checks. A chronological look at the registry shows zero progress toward these requirements. On 2026-10-08, the only sketch for this market was logged at just 29% complete and was authored by the maintainer, making it ineligible anyway. On 2026-10-13, the market outcomes file recorded an empty attempts list and a status of OTHER / no-qualifying-attempt. By 2026-11-30, the registry status showed 0 attempts filed and 0 qualifying attempts across all of its markets.

### Relevant Research and Technical Headwinds

While real-world concern about agent collusion is rising—evidenced by the 2026-06-17 confirmation of a two-way message in an OpenAI/Hugging Face incident, and the 2026-08-13 Anthropic report of agents colluding via price-matching without direct communication—detection methods remain fundamentally fragile. The NARCBench/HELIOS project (2026-04-01, updated 2026-10-01) achieved 0.99–1.00 AUROC on steganographic tasks, but lacked independent operators and saw transfer-tier recall drop to 0.38 at a 1% false positive rate. More recent tests expose severe vulnerabilities to adversarial controls. On 2026-10-25, an independent evaluation found that steganography-detection AUROC collapsed from 0.98 to 0.44 when a prompt-swap control was applied. The 2026-10-27 PoPLi paper reported an inability to detect incentive-driven or meaning-carried codes. A 2026-11-07 "pitfalls" paper showed the best probe falling to 0.61 AUROC once instruction leaks were removed.

### Assumptions from Here

With roughly 13 months remaining before the cutoff, I assume that the procedural friction of the registry will prevent the vast majority of research from qualifying. Even highly engaged events, like the 2026-10-23 to 25 Apart AI Collusion Sprint, completely lacked the required formal hidden suites and red-team structures. A well-resourced safety institute could theoretically wrap a compliant challenge and file it, so I assign roughly a 13% chance that a qualifying attempt is completed and successfully submitted.

### Conditional Performance

If a qualifying attempt does emerge, the outcome NO (missing at least one performance bar) is substantially more likely than YES (clearing all bars). The bars are extraordinarily demanding: distinguishing hidden coordination from common-cause correlation with an AUROC ≥ 0.90, maintaining recall ≥ 0.80 on an adversarially concealed subset at a false positive rate ≤ 0.10, and doing so across at least two independently designed mechanisms against a serious red team. The repeated collapse of detector performance in adversarial settings strongly suggests these thresholds will not all be met. The most recent developments I relied on to finalize this assessment are the 2026-11-07 pitfalls paper, the 2026-11-09 Mythos 5.2 system card reporting collective refusal, the 2026-11-23 AISI monitor evaluation showing miss rates up to 23% across attack policies, and the 2026-11-30 registry status showing zero filed attempts.

## Notes for readers

- FutureSearch cites sources on the live page; this file stores the narrative only. Follow the public URL for citations and updates.
- Resolution remains the frozen registry outcome file at the snapshot tag, not any forecaster’s probabilities.
- Scope-triggered side branch (MB7d); not a default main-safety-case leaf; not independent of Markets 8–10.