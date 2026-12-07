---
title: "On Hanson's AI Abstractions"
type: "concept"
status: "draft"
summary: "How Robin Hanson’s AI lenses does this project cover?"
decision: "When doing a gap review, there is no approach you can use that is working on a higher abstraction level than Robin Hanson's."
external:
  - label: "Rerun scores and variance"
    url: "https://github.com/GunnarZarncke/towards-asi-alignment/blob/main/reference/hanson-abstractions-tsa-reruns.json"
  - label: "Hanson — Perfect Storm of Abstractions"
    url: "https://www.overcomingbias.com/p/ai-a-perfect-storm-of-abstractions"
  - label: "Full 59-row table (repository)"
    url: "https://github.com/GunnarZarncke/towards-asi-alignment/blob/main/reference/hanson-abstractions-tsa-coverage.md"
  - label: "Hanson median scores (repository context)"
    url: "https://github.com/GunnarZarncke/towards-asi-alignment/blob/main/context/hanson-2026-12-ai-perfect-storm-abstractions.md"
bookChapters:
  - "ch01"
  - "ch02"
  - "ch06"
  - "ch13"
  - "ch28"
  - "ch34"
  - "ch42"
related:
  - "field-map-starting-points"
  - "what-not-claiming"
  - "what-tsa-fails-to-represent"
  - "six-thesis-claims"
  - "detecting-composite-agents"
  - "dynamical-guarantee"
  - "correction-channel-integrity"
  - "successor-stability"
  - "bridge-assumptions"
---

Software tops [Robin Hanson’s list of ways to think about human-level AI](https://www.overcomingbias.com/p/ai-a-perfect-storm-of-abstractions). In *Towards Superintelligence Alignment* (TSA), optimization gets the highest score. The difference results from how you ask the questions: Hnaso probably ask: How quickly will firms adopt a tool? This project would ask: What happens when the firms that give a tool/software more authority outcompete those that can still stop it?

Hanson’s **Match × Power** asks how well a lens fits future AI and how much is known about things that fit it. Maybe using this approach to discover gaps in this project. So, how much of each lens’s literature does this project draws on (**coverage**)? And how precisely it uses that lens to derive claims (**model use**)? 

## Main observations

1. **The rankings barely line up.** Spearman rank correlation with Hanson’s scores was 0.084 and 0.035 across the two reruns (sample variance 0.0012). That compares what the book uses with what Hanson’s raters thought would be useful for prediction. It doesn’t tell us which lens predicts better.
2. **The high-doom lenses still get more use.** The nine lenses Hanson highlights averaged 28.2 versus 8.3 for the others in one rerun, and 37.5 versus 18.1 in the other. The raters differed on the absolute levels, but the gap was 20.0 versus 19.3 points (sample variance 0.20 points²).
3. **The book often changes the question.** Recursive self-improvement becomes a question about [what survives a successor change](/cards/concept/successor-stability/), not how fast takeoff will be. [Software assurance](/cards/chapter/ch42/) counts as real use of the software lens for one rater in particular: 17.5 versus 37.1 (variance 191.1 points²). [Chapter 2](/cards/chapter/ch02/) cites diffusion and labor work without attempting a forecast of adoption or wages.

Where the book declines a framing:

- **Servant:** [Obedience is not enough](/cards/chapter/ch28/). People must still be able to revise a command after seeing its effects.
- **Passive oracle:** A predictor can become part of a [loop that changes what it predicts](/cards/chapter/ch10/).
- **Legal person:** [What acts](/cards/chapter/ch06/) and [whose interests count](/cards/chapter/ch18/) need not track legal status.
- **God or demon:** To be discussed separately.

## Strongest TSA-side scores

These are the five highest mean combined scores across the two reruns. Variance is in squared score points.

- **Optimization process — 57.4 (variance 2.6).** [Deployment selection](/cards/chapter/ch34/) and [mesa-optimization](/cards/chapter/ch44/) separate what training rewards from what keeps spreading after deployment. Both raters found explicit mechanisms and proxy failures.
- **Adversary — 53.0 (77.5).** [Correction under pressure](/cards/chapter/ch27/) asks whether evidence stays trustworthy when a system can benefit from misleading its overseer. The book gives finite formal examples and controlled simulation results, not a general detection guarantee.
- **Statistical learner or predictor — 52.5 (8.4).** The [readout bound](/cards/chapter/ch17/) asks how much evidence a learner needs once a representation is given. That is a narrower result than showing how to learn the representation itself. This lens rose substantially from the original pass.
- **Rational agent — 48.7 (7.1).** [Corrigibility](/cards/chapter/ch26/) uses decision-theoretic models to ask when an agent has incentives to accept or resist intervention. The formal examples depend on their assumptions; they do not establish that deployed systems maximize expected utility.
- **Evolutionary lineage — 45.7 (51.0).** The [selection model](/cards/chapter/ch34/) uses fitness and drift to ask which variants persist, including whether a rare variant can spread. Toy experiments probe the mechanism; they do not measure its strength in deployed AI.

## Data table

Pooled **Coverage**, **Models**, and **C×M** from the enforced blind reruns (rounded mean ± sample stdev across raters), with Hanson **Match**, **Power**, and **Ma×Po** and the nine **doom** lenses he highlighted. Per-run and original-pass columns: [full coverage table](https://github.com/GunnarZarncke/towards-asi-alignment/blob/main/reference/hanson-abstractions-tsa-coverage.md) and [rerun JSON](https://github.com/GunnarZarncke/towards-asi-alignment/blob/main/reference/hanson-abstractions-tsa-reruns.json).

## Footnotes

Scores are 0–100; table cells show rounded pooled means with ± rounded sample stdev when **n** &gt; 1. **C×M** = round(Coverage × Models / 100) per rater, then pooled like the other columns. Manuscript, appendices, Lean spine, bibliography, and experiment findings only; v2 construction planning excluded.

± is sample stdev across reruns with complete scores (enforced: Sonnet, `gpt-6.2-sol`, Gemini 2.5 Flash on OpenRouter when merged). Earlier Opus/Sol **Cursor Task** runs remain in the JSON for audit.