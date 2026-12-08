_Auto-generated from `metadata/related-repos.yml`; linked from `knowledge-export/tsa/index.md`. Do not edit by hand._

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
