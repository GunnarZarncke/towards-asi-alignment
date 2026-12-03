---
title: "Outcome lottery"
type: "lens"
status: "framework"
summary: "A distribution over outcomes; expectation is one functional among many."
related:
  - "lenses/state-utility"
  - "evidence-and-uncertainty"
  - "lenses/lenses-and-frameworks"
  - "field-agendas/chai-russell"
external:
  - label: "LessWrong tag: Expected utility"
    url: "https://www.lesswrong.com/w/expected-utility"
---

**Role.** Target. Graph node `dist`.

### Model

**Given.** A probability distribution P over outcomes (a lottery), and a ranking rule ρ that turns a lottery into a number or an order. ρ is the name of whichever rule the claim uses.

**Rule.** Choose the action whose lottery ρ ranks highest. The mean (expected value), a tail rule such as CVaR (the average of the worst fraction of outcomes), and a worst-case rule are different choices of ρ, and they can order the same lotteries differently. Collapsing P to the mean score of a state produces a [state utility](/cards/lens/state-utility/) and drops the tail, and it drops ambiguity about which P is the right model.

**Leaves open.** Which ρ the deployment uses. The lens says the object is the lottery; the mean is one rule among others.

> Expected value, CVaR, stochastic dominance, entropic risk, chance constraints, minimax, and regret can rank the same lotteries differently.
>
> — Frames draft §4.2 (Bäuerle and Jaśkiewicz 2024)

Distributional RL learns a random return and still leaves open which functional governs action. Projecting to a [mean state score](/cards/lens/state-utility/) has no section: the tails and model ambiguity are gone.
