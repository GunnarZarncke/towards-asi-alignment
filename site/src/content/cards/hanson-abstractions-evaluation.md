---
title: "On Hanson's AI Abstractions"
type: "concept"
status: "draft"
summary: "How Robin Hanson’s AI lenses does this project cover?"
decision: "When doing a gap review, there is no approach you can use that is working on a higher abstraction level than Robin Hanson's."
external:
  - label: "All complete runs (JSON)"
    url: "https://github.com/GunnarZarncke/towards-asi-alignment/blob/main/reference/hanson-abstractions-tsa-reruns.json"
  - label: "Hanson — Perfect Storm of Abstractions"
    url: "https://www.overcomingbias.com/p/ai-a-perfect-storm-of-abstractions"
  - label: "Original pass table (markdown)"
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

Software tops [Robin Hanson’s list of ways to think about human-level AI](https://www.overcomingbias.com/p/ai-a-perfect-storm-of-abstractions). In *Towards Superintelligence Alignment* (TSA), optimization gets the highest score. The difference results from how you ask the questions: Hanson probably ask: How quickly will firms adopt a tool? This project would ask: What happens when the firms that give a tool/software more authority outcompete those that can still stop it?

Hanson’s **Match × Power** asks how well a lens fits future AI and how much is known about things that fit it. Here: how much of each lens’s literature does TSA draw on (**coverage**)? How precisely does it use that lens’s models to derive claims (**model use**)?

## Main observations

1. **The rankings barely line up.** Spearman ρ between Hanson’s Ma×Po and TSA a·b is about 0.074, 0.099, and 0.072 on the three enforced blind runs (mean 0.081; sample variance 0.00024 across those ρ values). ρ on pooled means across lenses is about 0.11. That compares what the book uses with what Hanson’s raters thought would be useful for prediction; it does not say which lens will predict better.
2. **The high-doom lenses still get more use.** On the enforced pool, mean a·b on Hanson’s nine highlighted lenses is about 30.9 versus 13.6 on the other 50 (gap about 17.3 points; sample variance of the per-rater gaps about 18.6). Absolute levels differ by rater (GPT highest, Claude lowest), but doom lenses rank higher in every enforced arm.
3. **The book often changes the question.** Recursive self-improvement becomes [what survives a successor change](/cards/concept/successor-stability/), not takeoff speed. [Software assurance](/cards/chapter/ch42/) reads as strong software-lens use to one rater and thin field citation to another (pooled C×M about 29 ± 16). [Chapter 2](/cards/chapter/ch02/) cites diffusion and labor-direction work with an explicit non-sufficiency sentence, not an adoption or wage forecast.

Where the book declines a framing:

- **Servant:** [Obedience is not enough](/cards/chapter/ch28/). People must still be able to revise a command after seeing its effects.
- **Passive oracle:** A predictor can become part of a [loop that changes what it predicts](/cards/chapter/ch10/).
- **Legal person:** [What acts](/cards/chapter/ch06/) and [whose interests count](/cards/chapter/ch18/) need not track legal status.
- **God or demon:** To be discussed separately.

## Strongest TSA-side scores

Five highest mean **C×M** across the three blind reruns. Parenthetical values are sample variance of the three per-rater products (squared score points).

- **Statistical learner or predictor — 52.0 (247).** The [readout bound](/cards/chapter/ch17/) and ELK-related formal work; raters disagreed on how much representation learning is in scope.
- **Rational agent — 50.0 (133).** [Corrigibility](/cards/chapter/ch26/) and decision-theoretic examples; not a claim that deployed systems are expected-utility maximizers.
- **Optimization process — 49.3 (156).** [Deployment selection](/cards/chapter/ch34/) and [mesa-optimization](/cards/chapter/ch44/); mechanisms and proxy failure modes, partly stress-tested in simulation.
- **Adversary — 47.3 (560).** [Correction under pressure](/cards/chapter/ch27/); one rater scored much lower than the other two on the same passages.
- **Governance mechanism — 39.3 (361).** Institutions, certification, and appendices on policy translation; spread across raters on depth of governance literature.

Many of Hanson’s highest-rated lenses---software, information technology, general-purpose technology, worker, economic capital---fit **growth, integration, and construction** (diffusion, product life cycles, labor and capital allocation) more than this project's alignment-spine focus.
THis suggests additional considerations for a [later v2 revision](https://github.com/GunnarZarncke/towards-asi-alignment/blob/main/drafts/plans/construct/growth-integration-v2.md).


## Data table

Pooled **Coverage**, **Models**, and **C×M** from the three enforced blind reruns (rounded mean ± sample stdev across raters), with Hanson **Match**, **Power**, and **Ma×Po** and the nine **doom** lenses he highlighted.

Per-lens **original** scores plus **claude**, **gpt**, and **gemini** enforced rows (`where`, `bib`, `how`): [rerun JSON](https://github.com/GunnarZarncke/towards-asi-alignment/blob/main/reference/hanson-abstractions-tsa-reruns.json) (`protocol.complete_runs`). Narrative original pass: [coverage table](https://github.com/GunnarZarncke/towards-asi-alignment/blob/main/reference/hanson-abstractions-tsa-coverage.md).

## Footnotes

Scores are 0–100; table cells show rounded pooled means with ± rounded sample stdev when **n** &gt; 1. **C×M** = round(Coverage × Models / 100) per rater, then pooled like the other columns.

Enforced blind arms (complete 59×59): Claude Sonnet 5-5, OpenAI `gpt-6.2-sol`, Gemini 2.5 Flash Lite on OpenRouter via `run_sandboxed_agent`. Earlier non-binding runs stay in the JSON for audit only.