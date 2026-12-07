# AI: A Perfect Storm of Abstractions — Robin Hanson

**Author:** Robin Hanson  
**Published:** 2026-12-06 ([Overcoming Bias](https://www.overcomingbias.com/p/ai-a-perfect-storm-of-abstractions))  
**Newsletter title (live):** *AI: A Perfect Storm of Conflicting Abstractions*

**Status:** Project context extract. Scores are **medians across five LLMs** (0–100 each for Match and Power), as in the post. **Ma\*Po** ≈ round(Match × Power / 100). Rows sorted by Ma\*Po descending.

## Post text (excerpt)

When we want to understand something new, where we don’t have so much directly relevant data, we usually try to see it as an example of more general category, and then use accepted patterns about that to make predictions. However, this approach can fail when that something new can be seen as an example of an unusually wide range of diverse categories. In this case, when different people base their analyses on different categories, they can end up with quite different conclusions.

This has happened in our recent world re the topic of future human-level AI (artificial intelligence). I collected 59 abstractions which one might see as relevant, and asked five LLMs to, for each, score it in 0-100 in terms of two factors:

- **Match** — How well does future “human level” AI seem to match this abstraction, to make predictions using that abstraction be reliable.
- **Power** — How much do we know about things that fit this abstraction, so that we can predict well about them.

Here is a list of these categories, sorted by Match\*Power:

It seems to me that AI risk folks with a high P(doom) today rely mostly on just a few particular ones of these, and ones that are mostly not rated especially high on here. Of course we should most want to listen to polymaths who have mastered a great many of these abstractions, enough to understand how to judge between them when they give conflicting predictions. Alas, our world doesn’t have many such folks, and such foxes are usually neglected relative hedgehogs who focus on just one main abstraction.

**Published addendum (not in excerpt above).** Hanson also asked the five LLMs which abstractions high P(doom) analysts rely on more; the post highlights the **top nine** by median rating **in red** in the figure. Those nine are flagged in the table column `high_p_doom_lens` below.

## Abstraction scores (median Match, Power, Ma\*Po)

| Abstraction | Match | Power | Ma*Po | high_p_doom_lens |
| --- | ---: | ---: | ---: | :---: |
| Software | 95 | 85 | 81 | |
| Info tech | 90 | 85 | 77 | |
| General purpose tech | 85 | 85 | 72 | |
| Computer | 90 | 80 | 72 | |
| Stat learner/predictor | 90 | 80 | 72 | |
| Tech | 95 | 75 | 71 | |
| Worker | 80 | 88 | 70 | |
| Automation | 85 | 80 | 68 | |
| Econ capital | 80 | 85 | 68 | |
| Agent (vs principal) | 80 | 80 | 64 | yes |
| Prediction tech | 80 | 80 | 64 | |
| Econ agent | 75 | 85 | 64 | |
| Dual-use tech | 80 | 75 | 60 | |
| Human cognitive exten | 80 | 75 | 60 | |
| Optimization process | 85 | 70 | 60 | yes |
| Employee | 75 | 75 | 56 | |
| Infrastructure | 75 | 75 | 56 | |
| Advisor | 75 | 70 | 53 | |
| Rational agent | 65 | 80 | 52 | yes |
| Consumer service | 75 | 65 | 49 | |
| Investment boom | 75 | 65 | 49 | |
| Servant | 65 | 75 | 49 | |
| Commodity | 60 | 80 | 48 | |
| Student | 60 | 80 | 48 | |
| Knowledge repository | 75 | 60 | 45 | |
| Companion | 65 | 65 | 42 | |
| Communication media | 60 | 70 | 42 | |
| Cultural artifact | 60 | 70 | 42 | |
| Weapon | 60 | 70 | 42 | |
| Natural monopoly | 55 | 75 | 41 | |
| Public good or commo | 50 | 75 | 38 | |
| Evolutionary lineage | 55 | 65 | 36 | |
| Oracle | 55 | 65 | 36 | |
| Compressor or distille | 70 | 50 | 35 | |
| Adversary | 55 | 60 | 33 | yes |
| Cultural participant | 65 | 50 | 33 | |
| Bureaucrat | 50 | 60 | 30 | |
| Intellectual property | 50 | 60 | 30 | |
| Simulator | 75 | 40 | 30 | |
| New civ growth mode | 65 | 45 | 29 | |
| Mind | 70 | 40 | 28 | yes |
| Descendants | 50 | 55 | 28 | |
| Fiduciary | 50 | 55 | 28 | |
| Governance mechanis | 50 | 55 | 28 | |
| Digital Mind | 75 | 35 | 26 | yes |
| Immigrant population | 40 | 65 | 26 | |
| Domesticated species | 45 | 55 | 25 | |
| Mirror | 60 | 40 | 24 | |
| Commitment device | 35 | 60 | 21 | |
| Invasive species | 40 | 50 | 20 | |
| Legal person | 35 | 55 | 19 | |
| Sovereign power | 45 | 40 | 18 | yes |
| Tech that recursively s | 65 | 28 | 18 | yes |
| Major evolutionary tra | 45 | 35 | 16 | |
| Moral patient | 50 | 30 | 15 | |
| Alien | 45 | 30 | 14 | yes |
| Successor civilization | 40 | 28 | 11 | |
| God | 25 | 10 | 3 | |
| Demon | 15 | 10 | 2 | |

**Truncated labels** in the post figure (verbatim above): `Human cognitive exten`, `Public good or commo`, `Compressor or distille`, `Governance mechanis`, `Tech that recursively s`, `Major evolutionary tra`.

**High P(doom) lens set (red in post):** Agent (vs principal); Optimization process; Rational agent; Adversary; Mind; Digital Mind; Sovereign power; Tech that recursively s; Alien.

## Manuscript hooks (informal)

- Ch. 1 boundary / abstraction choice: many admissible enlargements; conflicting category predictions when object spans heterogeneous analogies.
- Ch. 5 assumptions ledger: which abstraction an analyst treats as primary is a hidden premise.
- Foxes vs hedgehogs; polymath weighting when Match\*Power scores diverge across lenses.

**TSA coverage per abstraction:** [`reference/hanson-abstractions-tsa-coverage.md`](../reference/hanson-abstractions-tsa-coverage.md). **Companion site (draft card):** `/cards/hanson-abstractions-evaluation/` ([`site/src/content/cards/hanson-abstractions-evaluation.md`](../site/src/content/cards/hanson-abstractions-evaluation.md)).

**BibTeX:** not yet in `references/*.bib`; cite URL + this extract if needed before a formal entry exists.