# TSA pulse: SUMMARY

This is the first summary in this feed, so it is written to stand on its own. Everything here has more detail in the public repository [towards-asi-alignment](https://github.com/GunnarZarncke/towards-asi-alignment) and on the companion site [towards-alignment.com](https://towards-alignment.com/).

**Epistemic status:** a status report. Items marked `[assumed]` are about plans that may have moved since.

## Usage

Read this summary before the LOG. The feed is a curated pulse for collaborators and funders; it links to the public host repo and site and is not a second task list or database.

## Forwarding

**None.** Imported bubble feeds and other `knowledge-import/` material stay in the host repository and are not repeated here.

---

## What the project is

*Towards Superintelligence Alignment* (TSA) is a book plus a set of supporting artifacts. Its question: as AI systems get more capable, can people still change what those systems do when they are wrong?

The book treats this as several separate problems rather than one. Alignment work is often described as "make the system point at the right thing". That hides four different questions:

1. What should be tracked, and what kind of object is the target?
2. How do we build a system that tracks it?
3. How do we tell that a given system still does?
4. If it stops, can recovery still happen before harm becomes irreversible?

The book mostly develops the first and third. It does not claim a general method for building aligned systems.

Around the book sit:

- a **formal check** of the argument's logic, written in the Lean proof assistant;
- **simulations** and **backtests** that try to make the proposed checks fail;
- a **field map** that relates the book's problems to other research agendas;
- dated **prediction questions** for 2027;
- the companion website.

Most manuscript text is drafted by AI under my direction and revised by me. The site marks which sections are mine, AI-drafted, or mixed.

### Sibling and related repositories

<!-- tsa-related-repos:start -->
TSA is the host repository for the book, Lean spine, in-repo sims, and companion site. Much of the intellectual lineage lives in **sibling repos** (separate git histories, same research program) or in **adjacent repos** (registry, external collaborators). PDFs and extracts are often mirrored under `context/` in the host tree; the host does not vendor full sibling trees.

Canonical catalog: [`docs/RELATED_REPOS.md`](https://github.com/GunnarZarncke/towards-asi-alignment/blob/main/docs/RELATED_REPOS.md).

**Experiment and testbed lines** (detail in [experiments narrative](https://github.com/GunnarZarncke/towards-asi-alignment/blob/main/docs/EXPERIMENTS.md)):

| Repository | Role relative to TSA |
|------------|----------------------|
| **[agency-detect](https://github.com/GunnarZarncke/agency-detect)** | Boundary discovery from raw time series without a prior agent ontology; handle-UAD and intervention tests. Precursor to in-repo toy/embedded lines (`AD-` findings). Grounds MB1-style boundary work. |
| **[deployment-pipeline-simulator](https://github.com/GunnarZarncke/deployment-pipeline-simulator)** | Hidden self-preservation in a release pipeline, seen only through logs and perturbations (`DP-`). Precursor to lab-sim and ET-4 secret-loyalties material. |
| **[value-detect](https://github.com/SJ-Beard/value-detect)** (external) | Passive value-structure detection on agency-detect's world; TSA mentor/eval only, not maintained here. |

In-repo build order after those precursors: toy → embedded → goal-agent → lab → graded-lab, plus external-transfer annexes and **backtests** on histories TSA did not write.

**Research and field-map siblings** (source canon; cited from the book and [field hub](https://towards-alignment.com/field/)):

| Repository | Role relative to TSA |
|------------|----------------------|
| **[brain-to-values](https://github.com/GunnarZarncke/brain-to-values)** | Neuroscience-angled theory of **value bundles**, caring units, free-energy loops, and embedded value formation. Feeds value-bundle and bearer language in the manuscript (MB2/MB3 neighborhood). Not a runnable sim inside TSA; backtests **refused** its papers as hosts where public per-person time series are unavailable. |
| **[anthropics](https://github.com/GunnarZarncke/anthropics)** | Formal work on **anthropic completion** (SSA/SIA/Sleeping Beauty selectors and betting fault lines)—load 1 in TSA's [anthropic vs acausal taxonomy](https://github.com/GunnarZarncke/towards-asi-alignment/blob/main/reference/field-agendas/anthropic-acausal-taxonomy.md). Lean sibling to Appendix F Meta hygiene. **Not** the frontier lab “Anthropic” and **not** predictor “anthropic capture” (ch10); spelling is a known homograph risk. |
| **[ai-safety-interventions](https://github.com/GunnarZarncke/ai-safety-interventions)** | Roughly ninety named alignment interventions as a field index ([LessWrong post](https://www.lesswrong.com/posts/6Sf9KMMDMFSauDe85/ai-safety-interventions) + extended PDF). Feeds Appendix B's intervention coverage map: how each cluster relates to the book's preservation-layer scope, not an endorsement list. |

**Prediction registry** (split from the book repo so resolution can be audited at a git tag):

| Repository | Role relative to TSA |
|------------|----------------------|
| **[ai-safety-claims](https://github.com/aintelope/ai-safety-claims)** | Canonical **contracts and outcomes** for catalog bridge-prediction markets 1–13 and 15–18 ([registry site](https://ai-safety-claims.com/)). TSA's [predictions hub](https://towards-alignment.com/predictions/) holds question text and UX; YES/NO/OTHER for those markets comes from filed attempts adjudicated here, not from crowd judgment on the site. Host is **not yet independent** of the book project; attempts by me or aintelope are excluded until transfer. |
| **[ai-safety-claims-workbench](https://github.com/aintelope/ai-safety-claims-workbench)** | Runnable evaluation scaffolds (freeze, run, export sketches) that implement or probe registry contracts—e.g. CIRIS C2 access, Orbit monitors. Contrib paths under `contrib/` map to individual markets. |
<!-- tsa-related-repos:end -->

**Registry asks (urgent).** The contracts are written; what is missing is **independent custody** and **people who can run them**. I am looking for:

- **Contributors** to [ai-safety-claims](https://github.com/aintelope/ai-safety-claims) and [ai-safety-claims-workbench](https://github.com/aintelope/ai-safety-claims-workbench): new market sketches, adjudication tooling, documentation, and qualifying evaluation attempts filed under the frozen rules.
- An **independent host** for the registry (maintainer + infrastructure separate from me, TSA, and aintelope). This is blocking fair resolution: until transfer, self-attempts stay excluded and the markets cannot mean what they say.
- **Introductions to frontier labs and eval organizations** (safety, red-team, or benchmark groups) that might host, co-adjudicate, or run blind attempts against named public bars.

If you can help with any of the above, open an issue on the registry repo or contact me through [aintelope](https://www.aintelope.net/) or the [TSA GitHub](https://github.com/GunnarZarncke/towards-asi-alignment) (lab intros especially welcome).

## Words used below

- **Correction channel.** The path by which people, through controls they actually hold, change what a system does later. The book's central worry is that this channel can look intact while no longer working.
- **Bridge.** A condition the argument depends on but cannot prove: an empirical or philosophical premise. Example: "this measurement of where the acting system ends really tracks where it ends." The formal check states each bridge as an explicit, labeled assumption, so it is visible which conclusions depend on it. Most bridges are open research problems.
- **Formal spine (Lean).** A machine-checked skeleton of the argument. It shows which conclusions follow *if* the bridges hold. Where a naive claim fails, it records small counterexamples. It does not show that any real system is aligned.
- **Simulation.** A test world I built myself, used to see whether a detection or audit method works when I control the ground truth.
- **Backtest.** A safety check frozen in advance and then run on a real history I did not write, such as git and code-review records, Wikipedia logs, court votes, or public datasets. The question is whether the check would have stayed green while things were actually going wrong. Example: on Linux, a `Reviewed-by` tag was present on about 17,000 of 60,000 commits later labeled as introducing bugs. A "was this reviewed?" check would have passed them. Outcomes are recorded as **fail**, **null**, **refuse** (the data or units do not fit the question), or **stop** (the data cannot answer it). The protocol is not retuned afterwards.
- **Negative result.** An experiment that did not show what I hoped. These are kept in ledgers, not dropped, and they limit what the book may claim.
- **Prediction question (market).** A dated, resolvable question about 2027, for example whether a named method meets a public bar. Each resolves YES, NO, or OTHER. A YES would be evidence, not proof that the underlying problem is solved.
- **Field map.** A crosswalk from the book's problems to existing agendas (RLHF, debate, interpretability, AI Control, corrigibility work, and so on). It records where the same word names different problems.

---

## Working on

- **Backtests.** A series of frozen checks on outside histories is done and scored ([results ledger](https://github.com/GunnarZarncke/towards-asi-alignment/blob/main/experiments/backtest/results/FINDINGS.md)). The latest ran on Moltbook, a public social network of AI agents. It asked whether a coordination detector would join two accounts that outside reporting attributes to one operator.
  - The detector found both accounts and kept both in its analysis, but it did not merge them into one unit.
  - The relevant activity was pure broadcast posting with no reply threads. That is outside what the detector measures, so the frozen protocol **stopped** rather than reporting a fail.
  - That is the intended behavior. Tuning the detector until it produces the expected answer would defeat the point of freezing it.
- **Checking chapters against the formal spine.** Each chapter's load-bearing sentences are turned into records and compared with what the Lean check actually establishes, so that the prose does not claim more than the logic supports.
  - Chapter 1 now ends with a stopping rule for how big "the system" under study should be: enlarge it only as far as that changes the failure you predict.
  - **Next:** bring Chapter 7, which picks up that question, in line with Chapter 1.
- **Prediction questions.** The question texts, scoring rules, and a safety-case calculator are done ([predictions hub](https://towards-alignment.com/predictions/)). Frozen test protocols live on a separate claims registry ([ai-safety-claims](https://github.com/aintelope/ai-safety-claims)) for independent hosting and resolution. All **18** catalog markets carry dated third-party [FutureSearch](https://futuresearch.ai/) snapshots on the hub until public listing; see LOG 2026-12-01.
  - **Next:** Metaculus (or similar) listing, transfer to an independent host, and an archival copy (Zenodo).
- **Version 2.0 planning** `[assumed]`. Version 2.0 is the planned next version of the book: it moves from "how do we tell a system is still aligned" toward "how do we build one". It also asks whether people will actually build the kind of system that would pass the checks, rather than describe their system in alignment language. I call that **constructibility**. This is plan-stage only and not in the current book ([plan](https://github.com/GunnarZarncke/towards-asi-alignment/blob/main/drafts/plans/construct/construct.md)).
- **Ongoing:** field map upkeep, short "field news" cards on the site relating new papers and posts to the book, and the companion site itself.

## Blockers

- **No construction chapters until a backtest makes a real check fail.** Chapters on *building* aligned systems wait until a backtest makes a proposed check fail on a real history in a way that would matter for deployment. Without that, construction chapters would be untested advice.
- **Independent evaluation for most prediction questions.** Most 2027 questions can only resolve fairly if someone funds a hidden benchmark, an independent reproduction, or an adversarial test. Listing them before that would mostly price the missing evaluation, not the research. See Funding.
- **Independent host for [ai-safety-claims](https://github.com/aintelope/ai-safety-claims) (urgent).** Registry governance still sits too close to the book author and aintelope. Without a transferred host, accepted attempts stay narrow and OTHER stays the default. Contributors and lab contacts are wanted now; see *Registry asks* above.
- **Field-map update from an outside contributor.** A [pull request](https://github.com/GunnarZarncke/towards-asi-alignment/pull/3) updates the entry for CIRIS, an open-source accountability stack for AI agents. I sent back an editorial counter-proposal and am waiting for a reply before merging.
- **One chapter needs a human pass.** A monthly self-check (see Errors) flagged Chapter 15. By the project's own rule, that pass comes before new feature work.

## Funding

The proposals are public on the [funding page](https://towards-alignment.com/funding/). Full applications are kept offline. Most are open and unfunded. The two most directly tied to current work:

- **[Alignment Crux Map](https://towards-alignment.com/cards/funding/alignment-crux-map/)** ($16k minimum, $50k ideal, about nine months).
  - The problem: words like "corrigibility", "deception", or "evals" each name several different problems. "Corrigibility" can mean "the off switch works" or "humans can still correct it". Funders and researchers follow the words, so a portfolio can look complete while the harder version goes unworked.
  - The map separates those meanings, adds evaluation criteria, and includes a simulated AI lab where each problem can be inspected.
- **[Independent evaluation for the 2027 predictions](https://towards-alignment.com/cards/funding/prediction-evaluation-program/)** ($50k to $250k, about twelve months).
  - Pays for freezing protocols and running hidden and adversarial tests, so that the prediction questions can resolve fairly.
  - Funding does not buy a YES. Failed bars and nulls get published too.

Non-funding paths matter too: volunteer contrib on the claims registry and workbench, or an institution willing to **host** [ai-safety-claims](https://github.com/aintelope/ai-safety-claims) as neutral infrastructure. Lab introductions are welcome even when no grant is in play.

Other open proposals cover detecting agents inside complex systems without assuming where they are, shared tooling for recording and analyzing multi-agent traces, testbeds for labs competing under selection pressure, and measuring corrigibility in real deployment pipelines.

## Ideas

- **Target composition for 2.0** `[assumed]`. Tentative: keep "can people still correct it" as the running reference, but stop forcing every target into that shape. Separate three things: where we want to end up, what constraints the path must respect, and an independently specified way to recover if the path goes wrong. A system that keeps itself viable can still be heading the wrong way. Viability does not settle direction.
- **Interest matching between researchers**, using feeds like this one. First cross-subscription: the host repo imports the [AI Safety Observatory](https://aisafetyobservatory.com/) bubble pulse ([knowledge-observatory](https://github.com/AntoniaFi/knowledge-observatory)) for private orientation; the companion site links to their public literature layer without republishing it.
- **Proxy forecasting questions.** I submitted four questions to the ACX 2027 prediction contest. They track nearby, easier-to-resolve signals:
  - how many of five frontier labs will publicly blame a delay or access limit on a behavior-related condition in their own safety framework;
  - whether METR or the UK AI Security Institute withdraws an evaluation because the model broke the evaluation rules;
  - whether a public report counts successful attacks where the forbidden action never reached the monitor;
  - the highest bounty a frontier lab offers for a reproducible jailbreak.
- **Formalizing an agreement result.** A 2025 paper ([Nayebi, arXiv:2502.05934](https://arxiv.org/abs/2502.05934)) bounds how much communication agents need before they agree within a tolerance. It is now cited where the site discusses scoring states with a single number. Proving those bounds in the Lean check is a to-do, not started.

## Errors and negative results

Recorded rather than buried. A selection:

- **Chapter 1 claimed too much.** An earlier draft promised a score and a list of invariants that the chapter did not actually deliver. Both were withdrawn, together with an earlier decision about what Chapter 1 establishes. Chapter 1 now gives only the stopping rule and leaves the score to Chapter 7.
- **A retired argument.** An earlier route assumed that a process converging on humanity's extrapolated values could stand in for ongoing correction. It is no longer on the live proof path. Extrapolated values remain a possible *target*, not a substitute for correction.
- **Backtest nulls and refusals.** Two backtests returned nulls, recorded without retuning:
  - a held-out dataset of risky choices, where the book's proposed value geometry predicted worse than simple baselines;
  - a mock agent stack, where no effect on the world was shown after the system deferred.
  
  Several others refused because the data or units did not fit the question. Overall, the backtests show that frozen checks can return honest failures instead of green dashboards. They do **not** show that the book's measurements reliably identify aligned systems.
- **Transfer to outside substrates.** One test of my detectors on an external multi-agent benchmark was **stopped**: the detector correctly found agents sharing the same script, but the benchmark could not test hidden coordination. Another came back **null**.
- **Simulation negatives.** The simulation lines keep explicit ledgers, for example the [embedded-simulation negatives](https://github.com/GunnarZarncke/towards-asi-alignment/blob/main/experiments/embedded-simulation/results/NEGATIVE_RESULTS.md).
- **A miss on myself.** The project runs checks on its own process. In one monthly check I am shown text excerpts and must say whether each is the current version or an older one. I mislabeled a Chapter 15 excerpt that was a high-priority section. If I cannot tell a priority section's current text from its old text, the revisions may not have changed what matters. That triggers the human pass listed under Blockers.

## Insights

- **Some watchdogs fail at founding, not through decay.** If one body both promotes a technology and polices its safety, capture does not need to happen later; the conflict is in the charter. Examples:
  - The US Atomic Energy Commission held both mandates until Congress split it in 1974.
  - Arthur Andersen audited Enron while selling it consulting.

  The consistent remedy is separation at founding (different bodies, funding, and appointment paths), not auditing the combined body harder. Parts of current AI governance repeat the combined arrangement:
  - labs evaluate systems they are racing to deploy;
  - safety institutes sit in growth-mandated ministries;
  - evaluators get model access on the developer's terms.

  [Card](https://towards-alignment.com/cards/concept/institutional-dual-mandate-genesis/).
- **Capability has a feedback signal that alignment lacks.** AI capability can improve itself against proxies that can be checked: benchmarks, tests, compute efficiency. Alignment has no comparable checkable signal, so the two do not improve at the same rate by default. This came out of reading recent public interviews and essays; see [field news](https://towards-alignment.com/news/).
- **Alignment criteria conflict in four distinct ways.** Rewards rank outcomes, prohibitions exclude acts, viability guarantees constrain dynamics, and safety cases warrant a deployment. Treating them as terms of one objective hides where they conflict. A spin-out paper (*Combining Alignment Criteria*) sorts the conflicts into four classes, and each forces a different design order. One consequence: a hard floor cannot be just one more term in a trade-off. The repo has the [source](https://github.com/GunnarZarncke/towards-asi-alignment/tree/main/papers/alignment-criteria).
- **A frozen check that stops is useful.** In the Moltbook backtest, what reporting describes as one operator with two accounts looked like two separate actors to every signal the detector measured. The acting unit sat outside the measured data. Stopping there, rather than retuning until the expected answer appears, is what makes the result trustworthy.

## Updates

- **Latest release:** [v1.8.0](https://github.com/GunnarZarncke/towards-asi-alignment/releases/tag/v1.8.0) (2026-12-02). Every chapter has been drafted and reviewed at least once. Depth varies by chapter, and nothing is final.
- **November 2026 so far:**
  - an appendix on how safety institutions are founded, kept alive, and fail, now including the dual-mandate pattern;
  - citations from a two-month scan of LessWrong posts added to several chapters;
  - field-news cards on recursive self-improvement and on Paul Christiano's "building the plane as you fly it";
  - the agreement-bounds citation;
  - this feed;
  - bubble import of the Observatory knowledge feed and outbound pointers on the site plus Appendix B (30 Nov).
- **Process:** project session logs no longer record personal data about identifiable people.
- **Where to follow:** the [site updates page](https://towards-alignment.com/updates/), [field news](https://towards-alignment.com/news/), and this feed.
