---
title: "Quantilizer"
type: "lens"
status: "framework"
summary: "Sample from a high quantile of a base distribution instead of maximizing."
related:
  - "subsumption-quantilization"
  - "lenses/state-utility"
  - "lenses/lenses-and-frameworks"
  - "field-agendas/miri"
  - "field-agendas/google-deepmind-safety"
external:
  - label: "LessWrong tag: Quantilization"
    url: "https://www.lesswrong.com/w/quantilization"
---

**Role.** Target. Graph node `quant`.

### Model

**Given.** A base distribution over actions (the distribution an ordinary source of actions would produce), a score on actions, and a quantile q between 0 and 1. The top fraction q means the actions whose score is high enough that the base assigns them total weight q.

**Rule.** Sample an action from that top fraction, using the base's own weights inside the fraction. The claim is relative to the base, to q, and to how often the draw is used. A bound on one draw does not carry over to many repeated draws. When q shrinks to the base-weight of a maximizer, the fraction is exactly the set of maximizers of the score, which is ordinary maximization of a [state utility](/cards/lens/state-utility/) or of an action score. If the base puts no weight on any maximizer, the draw never becomes that maximizer.

**Leaves open.** The base and the quantile. Both are inputs.

> A quantilizer is a proposed AI design that aims to reduce the harms from Goodhart's law and specification gaming by selecting reasonably effective actions from a distribution of human-like actions, rather than maximizing over actions.
>
> — LessWrong tag: Quantilization

Taylor (2016): the guarantee is relative to the base, the quantile, and the use pattern. One-shot bounds do not imply safety under repeated deployment. The orange edge to [state utility](/cards/lens/state-utility/) is a **limit**: quantile → maximum recovers ordinary maximization. Lean (`quantilizer_limit_is_argmax`): once the quantile is no larger than a maximizer’s base mass, the support is exactly the argmax set; if the base puts no mass on any maximizer, it never is.
