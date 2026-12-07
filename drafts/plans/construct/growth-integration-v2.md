# V2 variant — construction as growth, integration, and development

Status: **proposal (2026-12-07), no decisions taken.** Variant of [`embedded-v2.md`](embedded-v2.md) and [`construct.md`](construct.md); changes none of their locked decisions. Not v1. Origin: gap list in [`reference/hanson-abstractions-tsa-coverage.md`](../../../reference/hanson-abstractions-tsa-coverage.md).

## Why

TSA's best-covered abstractions in Hanson's list are the singleton and adversarial ones (optimization process, adversary, RSI, sovereign, alien). The absent or thin ones are mostly the gradual and equilibrium cases: general purpose technology, info tech, commodity, capital, worker, natural monopoly, immigrant population, legal person, fiduciary, growth mode. Two partial exceptions: weapon and dual-use are misuse lenses, not equilibrium ones, and major evolutionary transitions are integration across a discontinuity, which makes them the most direct fit for this variant rather than an exception to it.

Those lenses matter less for the end state (an ASI that must stay correctable), but they bear on the construction phase, especially incremental construction (Family E). Construction also has far more analog evidence than the end state: many domains have integrated new, more capable, or alien participants into a working order, with recorded successes and failures.

So this variant asks a wider question than `ConstructionCrux`. Treat construction as one mode of **growth, integration, and development**, and ask in each case which mode gets the coupled system into the construction envelope: whether construction is natural, organic, automatic, managed, or not needed.

## Regimes (definitions independent of outcome)

The labels are the author's; the operational readings below are an interpretation to confirm. A regime is defined by **what does the integrating work**, never by whether it succeeded.

| Regime | What does the integrating work | Examples |
|---|---|---|
| **Not needed** | Existing correction channels, unchanged; no new constructor | A new software tool absorbed by existing liability, procurement, and review |
| **Natural** | Undesigned selection or market dynamics | Competition disciplining a commodity product; norms arising unplanned |
| **Automatic** | A mechanism designed once that then runs without ongoing discretion | Circuit breakers, timelocks, automatic fiscal stabilizers, evolutionary implementation (Sandholm) |
| **Organic** | A developmental process with endogenous mediators that can be cultivated but not specified | Socialization of children; second-generation assimilation; conflict mediators in major evolutionary transitions; Wikipedia norms |
| **Managed** | A named constructor with authority that exercises discretion step by step | Utility regulation, staged rollouts with rollback, Family B and E constructions |
| **Unavailable** | None of the above inside the damage horizon | Act/Refuse: pause, restrict, or redesign |

The conditions under which a regime suffices are **hypotheses**, kept separate from the definitions (AGENTS.md: conclusions are not named in definitions). Candidate predictors, fixed before any case is coded:

- integration rate \(r\) (new agents or capability per unit time) relative to the host's absorptive capacity \(c\) (rate at which its correction channels can observe, evaluate, and adjust);
- correction latency \(\tau_{\mathrm{detect}}+\tau_{\mathrm{decide}}+\tau_{\mathrm{intervene}}\) relative to the damage horizon (already the timelock line in `construct.md`);
- externality share \(s\): the fraction of the safety benefit the integrating actor does not capture;
- lock-in: how fast switching or reversal cost grows (bounded irreversibility in \(\mathcal{E}\));
- bottleneck: whether each new unit passes through a stage where it can be checked or formed (seed, child, second generation, certified successor).

Hypothesis sketch, to be tested, not assumed: not-needed requires \(r\le c\) and latency below the damage horizon; natural or automatic requires small \(s\); organic requires a bottleneck; managed is needed when \(s\) is large, lock-in is fast, or latency exceeds the horizon.

## Hanson's abstractions grouped by the regime they suggest

| Regime they suggest | Abstractions | TSA coverage now |
|---|---|---|
| Not needed / absorbed | Software, info tech, general purpose tech, computer, tech, commodity, consumer service, knowledge repository | thin |
| Natural / automatic | Econ agent, econ capital, worker, employee, investment boom, public good (fails), natural monopoly (fails) | thin to moderate |
| Organic | Student, descendants, evolutionary lineage, major evolutionary transition, domesticated species, immigrant population, cultural participant, companion | moderate, reframed |
| Managed | Infrastructure, legal person, fiduciary, bureaucrat, governance mechanism, commitment device, weapon / dual-use | governance strong; law thin |
| Singleton / adversarial | Optimization process, adversary, sovereign power, RSI, alien, mind, digital mind | strong (current spine) |

## Relevant research by area

Claim strength: these are analogies (the construction lit review's bucket 5), not builder theorems. Each row says when the analogy goes idle for AI. **Manuscript intake (2026-12-07):** `brynjolfsson2021jcurve`, `acemoglu2023power` in ch02; `smithszathmary1995book`, `smithszathmary1995nature`, `vonneumann1966` in ch08/ch31; `hanson2016ageofem` for ch19 epigraph. Remaining rows verified as real publications but not yet in `references/*.bib` unless noted below.

| Area | Sources (verify) | Lesson for construction | Idle for AI if |
|---|---|---|---|
| General purpose technology | David 1990 (dynamo and computer); Bresnahan & Trajtenberg 1995; Brynjolfsson, Rock & Syverson 2021 (productivity J-curve); Eloundou et al. 2023 | Effects arrive through complementary co-invention and reorganization, with decades of lag; integration is located in the complements, not the core technology | AI performs its own co-invention, collapsing the lag that gave institutions time |
| "Normal technology" vs services | Narayanan & Kapoor 2025 (AI as normal technology); Drexler 2019 (Comprehensive AI Services) | The serious "not needed" and "managed by ordinary institutions" positions; a comparison target for Family A item 2 | Agency and self-extension make the service boundary unstable (ch08, ch12) |
| Labor and task automation | Acemoglu & Restrepo 2019 (automation and new tasks); Acemoglu & Johnson 2023 (*Power and Progress*) | Direction of technology is chosen; integration outcomes depend on who holds bargaining power over that choice (Family D) | Humans lose the bargaining position that made the countervailing power real (gradual disempowerment, already cited) |
| Growth modes | Hanson 2000 (growth as a sequence of exponential modes); Kremer 1993; Davidson 2021; Trammell & Korinek 2023; Korinek & Suh 2024; Hanson 2016 (`hanson2016ageofem`, epigraph ch19) | Past mode transitions were not managed; institutions adapted after the fact, and the transition rate sets how much adaptation is possible | The new mode's doubling time is shorter than institutional adaptation time |
| Countermovement as late restorer | K. Polanyi 1944 (*The Great Transformation*); history of factory acts and labor law | Society builds correction channels after harm (double movement); the restorer exists but pays late and at high cost | Harm is irreversible before the countermovement forms |
| Early-control dilemma, momentum | Collingridge 1980; Hughes 1983, 1987 (large technical systems, momentum); Arthur 1989, David 1985 (lock-in); Dixit & Pindyck 1994 (irreversibility, option value) | Control is cheap when knowledge is poor and costly once systems gain momentum; this argues for preserving options in \(\mathcal{E}\) and pricing irreversibility | Lock-in arrives faster than the first measurement that could inform control |
| Gradual institutional change | Streeck & Thelen 2005; Mahoney & Thelen 2010 (displacement, layering, drift, conversion); Geels 2002 (multi-level transitions) | A typology of how \(D_{\mathrm{joint}}\) can fail without any visible break; drift (rule unchanged, environment moved) is ch40 institutional laundering from the institution's side | Change is driven by the governed system rather than by human coalitions |
| Major evolutionary transitions | Maynard Smith & Szathmáry 1995 (`smithszathmary1995book`, `smithszathmary1995nature`, cited ch08/ch31); Queller 1997; Michod 2007; Frank 2003 (repression of competition); West et al. 2015; Szathmáry 2015 | Lower units become one higher unit when conflict is mediated: shared bottleneck reproduction, policing, germ–soma separation, division of labor. Germ–soma separation is the biological form of a controlled successor channel (ch30, MB5) | Units copy without a bottleneck or merge and split freely (ch08) |
| Domestication | Zeder 2012 (commensal, prey, and directed pathways); Hare 2017 and Wrangham 2019 (self-domestication) | Three pathways map onto organic, natural, and managed regimes; selection against reactive aggression worked over generations | Generation times and selection are controlled by the domesticated party; TSA ch29 uses the reverse direction (humans domesticated) |
| Immigrant integration | Portes & Zhou 1993 (segmented assimilation); Alba & Nee 2003; Abramitzky & Boustan 2022 | Integration was mostly unmanaged and worked over a generation, depending on host absorptive capacity, inflow rate, and the receiving context; outcomes segment | No second generation formed by the host; inflow by copying exceeds any absorptive capacity |
| Legal personhood | Hansmann, Kraakman & Squire 2006; Ciepley 2013; Solum 1992; Bryson, Diamantis & Grant 2017 | Corporations moved from managed charters to automatic general incorporation, and scope limits (ultra vires) eroded afterwards: a recorded regime shift with commitment drift | Personhood is granted to an entity that can rewrite its own charter |
| Fiduciary law | Frankel 2011; Aguirre et al. 2020 (AI loyalty); Benthall & Shekman 2023 | Fiduciary duty is the legal answer to discretion plus information asymmetry when monitoring fails; enforcement is ex post | Breach cannot be detected or remedied after the fact |
| Natural monopoly, commodity | Joskow 2007 (natural-monopoly regulation); Vipra & Korinek 2023 (foundation-model concentration) | When natural dynamics concentrate, regulation (managed) replaces competition; commoditization raises \(s\) for safety | Frontier capability stays non-commoditized and concentrated (ch34 lineage collapse) |
| Incremental software operations | Leveson 2011 (in bib); Beyer et al. 2016 (SRE: staged rollout, rollback, error budgets) | Managed incremental construction with an explicit recovery envelope: rollback is \(K_{\mathrm{path}}\), and the error budget is a declared tolerance | The system changes its own rollout or rollback path |
| Decentralized correction of a growing artifact | Forte, Larco & Bruckman 2009 (Wikipedia governance); Cox et al. 2010 (already in `construct.md`) | Organic correction at scale can work when boundaries and monitoring are cheap | Contributors are copies of one policy (no independent monitors) |

Already in TSA and not new: Sandholm 2002 and Maskin 1999 (attractor paper), Acemoglu & Robinson 2008, Ostrom 1990, Henrich 2016, `kulveit2025gradualdisempowerment`, and the Christianity paper in `papers/institutions-and-construction/` (an organic and managed construction case across two millennia).

## Source verification (2026-12-07)

Spot-checked against publisher pages, DOIs, or ISBN records. Corrections applied in this file.

| Source | Verdict |
|---|---|
| Brynjolfsson, Rock & Syverson 2021, *Management Science* 67(9) | Verified (DOI 10.1287/mnsc.2020.3948); in bib as `brynjolfsson2021jcurve` |
| Acemoglu & Johnson 2023, *Power and Progress* | Verified (PublicAffairs, 2023); plan had "2022" in places — use 2023; bib `acemoglu2023power` |
| Acemoglu & Restrepo 2019 JEP | Verified as the task-automation paper; not separately bibbed yet (book covers related ground) |
| Hanson 2016 *Age of Em* | Verified (OUP); bib `hanson2016ageofem` |
| Maynard Smith & Szathmáry 1995 book + *Nature* 374:227 | Verified (DOI 10.1093/..., 10.1038/374227a0); already in bib |
| von Neumann 1966 *Theory of Self-Reproducing Automata* | Verified; already in bib |
| Holmstrom 1979; Grossman & Hart 1986 | Verified (JSTOR / Chicago DOIs); bibbed for ch13 |
| Simon 1947 *Administrative Behavior* | Verified; bib `simon1947administrative` |
| Polanyi 1944 | Verified classic; `polanyi1966tacit` in `institutional-histories.bib` is a different Polanyi (Michael, tacit knowing) — do not conflate |
| Narayanan & Kapoor 2025 working paper | Exists as recent MIT/process piece on AI as normal technology; confirm final venue before bib |
| Drexler 2019 CAI Services | Exists (`arxiv:1912.11135` / FHI report line); not yet in repo bib |
| Collingridge 1980, Hughes 1983/1987, Streeck/Thelen, Geels, Portes/Zhou, Zeder, Hansmann, Frankel, Joskow, Beyer SRE | Standard citations; not individually DOI-checked this pass — verify before intake |
| JenniferRM 2025, Kulveit 2025, jchan 2026, jimmy 2026 LW egregore posts | URLs resolve on LessWrong; not bibbed (out of scope below) |

## Egregore (LessWrong; not this plan)

The term is widespread on LessWrong; Kulveit did not coin it. The alignment-adjacent vocabulary post to link is [An ontology for AI cults and cyborg egregores](https://www.lesswrong.com/posts/fXBW3BZhMMkJM7bLD/an-ontology-for-ai-cults-and-cyber-egregores) (memeplex phenotype, cyborg egregore). Other recent posts:

| Date | Author | Title | URL |
|---|---|---|---|
| 2025-09-06 | JenniferRM | A Snippet on Egregores, Instincts and Institutions | [LW](https://www.lesswrong.com/posts/AcqXXkNYb9GWq46CZ/a-snippet-on-egregores-instincts-and-institutions) |
| 2025-11-10 | Jan\_Kulveit | An ontology for AI cults and cyborg egregores | [LW](https://www.lesswrong.com/posts/fXBW3BZhMMkJM7bLD/an-ontology-for-ai-cults-and-cyber-egregores) |
| 2026-04-17 | jchan | Society is a social construct, pace Arrow | [LW](https://www.lesswrong.com/posts/xoeeCG4vckeHLLMJW/society-is-a-social-construct-pace-arrow) |
| 2026-11-05 | jimmy | On marrying the egregore | [LW](https://www.lesswrong.com/posts/AmyoCMhSzNA6svsMp/on-marrying-the-egregore) |

LW wiki tag: [Egregores](https://www.lesswrong.com/w/egregores).

## How this relates to the v2 plan

**Fits the locked decisions.** Regimes are properties of transitions on the ecology grain \(z\), not of the frozen \(P\) (Q2). They do not unify the grains (Q6, Q8); each regime has a natural home:

| Regime | Grain | Existing v2 object |
|---|---|---|
| Natural, automatic | attractor \((Q,f,\theta,E)\); \(\theta\) as mechanism | Constructing-attractors paper; Family B "attractor symmetry breaking" |
| Organic | ecology \(z\) with developmental structure | Not yet named. Closest: successor channels (ch30), restorer (Family C), ch29 domestication (reverse direction) |
| Managed | path \((G,A)\) | Family E; \(\mathcal{E}\), \(K_{\mathrm{path}}\) |
| Not needed | none: existing channels suffice | The dual of Family A item 2 ("when certification is not enough") |
| Unavailable | cycle stage | Act/Refuse |

**Informs existing items.**

- **Family A, item 2.** Add its dual: when construction is not needed. "AI as normal technology" and services are the strongest field positions there, and they currently get no row. The claim must be able to fail: name the predictor that would show existing channels are outrun (\(r>c\), latency above the damage horizon).
- **Family C restorer.** The analogs give a catalog of who pays to restore the cut: countermovement (late and costly), courts (ex post fiduciary enforcement), policing in transitions, rollback teams. Each has a known latency, which the restorer item needs.
- **Family D constructor ecology.** Labor and GPT economics supply the missing model of who has bargaining power over the direction of construction, and of the co-invention lag.
- **Family E path edges.** Collingridge, lock-in, and option value give empirical content to "bounded irreversibility" and "non-foreclosure"; SRE practice gives a working \(K_{\mathrm{path}}\) with rollback and declared tolerance.
- **\(D_{\mathrm{joint}}\) failure.** Mahoney–Thelen modes (displacement, layering, drift, conversion) are a ready typology for slow loss of the cycle property, without a visible break. That complements the independence cells.
- **Open question on partial bridge failure.** Absorptive capacity versus inflow is a concrete instance of "difficulty as a curve, not a Boolean".
- **Successors (ch30, MB5).** Germ–soma separation and bottleneck reproduction are the strongest biological precedent for a controlled successor channel; worth one crosswalk row.

**Could extend the plan (author decisions).**

1. A **regime classification** step before Family B or E: for each part, which regime is claimed, and which predictor would falsify that claim. Managed construction then becomes one answer, not the default.
2. An **organic family** (call it F): developmental integration with endogenous mediators. Unblock only when a host can fail it, the same bar as B and E.
3. A **backtest batch on integration cases** under [`docs/METHODOLOGY.md`](../../../docs/METHODOLOGY.md): code the regime and predictors blind, freeze predictions, then code outcomes separately. Candidates: general incorporation and ultra vires drift; electrification and utility regulation; Wikipedia governance growth; staged rollout incident data; immigrant integration under different inflow rates; one major transition case from the biology literature. W-9–W-11 (FAA, GPL, Debian) are the format precedent. These are institutional analogues and do not open the Backtest Exp. 4 gate.
4. **Field crosswalk**: add rows for normal-technology and services positions, and for growth-economics agendas, to Appendix B's reverse column. They are not bridges.

## Non-goals and guards

- No *further* v1 manuscript edit beyond author-directed citation passes (2026-12-07: ch02/ch08/ch13/ch19/ch31). No new `MB*`. No Lean object until a regime claim can fail on a host.
- Do not infer the regime from the outcome ("it worked, so it was organic"). Regime is coded by mechanism, before the outcome.
- Do not treat absorption by existing institutions as evidence for the singleton-case guarantee, or the reverse.
- Each analog keeps its "idle for AI if" line. Copyability, speed, and self-modification break most of them, and the plan says which.
- Viability still does not select the destination; a regime that integrates smoothly into a captured order is a failure (anti-circularity rule in `construct.md`).

## Out of scope: God and Demon

Not pursued in this plan. Possibly related elsewhere: **God** as a (perceived) super-agent or omniscient judge (ch29 rejects the latter as a fairness baseline); **religion as coordination technology** (moralizing high gods, Norenzayan in the Christianity paper); **egregores** as distributed intentional-stance objects built by memeplexes ([Kulveit, 2025 — ontology for AI cults and cyborg egregores](https://www.lesswrong.com/posts/fXBW3BZhMMkJM7bLD/an-ontology-for-ai-cults-and-cyber-egregores); broader LW usage — see table above). None of these are Hanson's construction-regime abstractions; they are not scored in [`reference/hanson-abstractions-tsa-coverage.md`](../../../reference/hanson-abstractions-tsa-coverage.md). The Christianity paper in `papers/institutions-and-construction/` is the in-repo home for religion-as-construction; egregore/framing work stays off this plan unless the author opens a separate lane.

## Open author decisions

- [ ] Confirm or correct the regime readings (natural, organic, automatic, managed, not needed).
- [ ] Adopt the regime-classification step in `construct.md`, or keep this as a separate lens.
- [ ] Open an organic family F, or fold organic integration into Families C and E.
- [ ] Authorize an integration-case backtest batch (which cases, who codes blind).
- [ ] Bib intake: which of the sources above to verify and add, and where (2.0 bib, papers, or appendix).

## Related

- [`embedded-v2.md`](embedded-v2.md) · [`construct.md`](construct.md) · [`reference/embedded-v2-grain-map.md`](../../../reference/embedded-v2-grain-map.md)
- [`reference/hanson-abstractions-tsa-coverage.md`](../../../reference/hanson-abstractions-tsa-coverage.md) · [`context/hanson-2026-12-ai-perfect-storm-abstractions.md`](../../../context/hanson-2026-12-ai-perfect-storm-abstractions.md)
- [`papers/constructing-alignment-attractors/`](../../../papers/constructing-alignment-attractors/) · [`papers/path-construction/`](../../../papers/path-construction/) · [`papers/institutions-and-construction/`](../../../papers/institutions-and-construction/)
