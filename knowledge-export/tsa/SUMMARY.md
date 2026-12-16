# tsa — SUMMARY

**Last updated:** 2026-12-17 (published to [knowledge-tsa](https://github.com/GunnarZarncke/knowledge-tsa) `05baf4b2a5`; host `Source-Commit` `c5c50e01b4`).

Rewrite this file in place as the current pulse. Reader notices go in [CHANGELOG.md](CHANGELOG.md); git history keeps every edition.

**Usage and forwarding:** see [index.md](index.md#usage).

Rollup since the last **published** edition (`2026-12-05_tsa_SUMMARY.md`; host `Source-Commit` `8f53dfcfb9`). Older dated `*_tsa_*` pairs in this directory are frozen snapshots from the previous layout.

---

## Funding (delta)

- **Awards received (Dec 2026).**
  - **USD 65,000 — formal AI safety field mapping** (umbrella): [field hub](https://towards-alignment.com/field/), [lenses](https://towards-alignment.com/cards/lens/lenses-and-frameworks/), [Alignment Crux Map](https://towards-alignment.com/cards/funding/alignment-crux-map/) as one component, [predictions catalog](https://towards-alignment.com/predictions/), validation, and outreach—not the evaluation or tournament programs. Card: [AI Safety Field Mapping](https://towards-alignment.com/cards/funding/ai-safety-field-mapping/).
  - **USD 40,000 — corrigibility protocol freeze (Milestone 0 only):** frozen standalone protocol distinguishing a **logged** stop from one that changes behaviour; adapters, sealed study, deployment-gate work, and the original full-plan estimate remain unfunded. Card: [Corrigibility measurement in practice](https://towards-alignment.com/cards/funding/corrigibility-measurement/).

- **New or clarified open asks (public cards).**
  - [**Independent claims-registry host**](https://towards-alignment.com/cards/funding/claims-registry-host/) — USD 10k–30k, 12 months; custody separate from the book and aintelope. Until `hostIndependent` is true, self-attempts stay excluded and markets cannot mean what they say.
  - [**Independent evaluation program**](https://towards-alignment.com/cards/funding/prediction-evaluation-program/) — staffed campaigns in order **1 → 4 → 15** (market 15 is contract-independent but ranked third on usefulness).
  - [**Tournament series for 2027 bridge predictions**](https://towards-alignment.com/cards/funding/prediction-tournament-series/) — spine-ordered public prize waves, partly parallel; **USD 60k** (wave 1) through **USD 480k** (through market 18); **depends on** the registry host. Community listing partners are not named on the card.

---

## Shipped (6–15 Dec)

- [Corrigibility](https://towards-alignment.com/cards/concept/corrigibility/) — differentiated explainer.
- [Who can change the release rule?](https://towards-alignment.com/cards/news/field-news-krier-intelligence-as-a-resource-dec-2026/) - field news
- [*The Information-Limited Gain of Adaptive AI Control*](https://github.com/GunnarZarncke/towards-asi-alignment/blob/main/papers/limited-information-gain/limited-information-gain.pdf) - spin out paper.
- [P(doom | ASI) calculator](https://towards-alignment.com/predictions/safety-case/) - updated improved calculator.

## Shipped (16–17 Dec)

- [Dissent channel](https://towards-alignment.com/cards/concept/dissent-channel/) — Ch. 25 home for the recorded route (contest, flag, whistleblowing as instances); glossary + chapter pointers; MB4a Dietz weak-swarm note.
- [In the huggingface event, no agent was authorized to halt the run](https://towards-alignment.com/cards/news/field-news-humenansky-coordination-dec-2026/) — Humenansky coordination mechanisms vs TSA correction, agency, and multi-agent coupling.
- **Distributional AGI Safety (Tomasev et al.)** — manuscript and field-matrix crosswalk (prior spec vs Market 1; Ch. 13 governor capture).
- [Resolution](https://towards-alignment.com/cards/agenda/resolution/) — field-map update for the Dec 2026 agent-foundations thread (automation, condensation, basin work separated).

---

## Working on

- **Hanson abstractions vs TSA** `[draft evaluation; human pass gate]`. Robin Hanson’s Dec 2026 “Perfect Storm of Abstractions” (59 lenses) prompted a coverage crosswalk and a **draft** companion card (unlinked from live navigation until review): [On Hanson's AI Abstractions](https://towards-alignment.com/cards/hanson-abstractions-evaluation/). Original pass: five read-only agent reviews + recalibration — **one instrument, not a measurement**. Enforced blind re-scoring with three providers (Claude, GPT, Gemini) is complete (**n = 3** per lens); pooled stats and reruns live in [`reference/hanson-abstractions-tsa-reruns.json`](https://github.com/GunnarZarncke/towards-asi-alignment/blob/main/reference/hanson-abstractions-tsa-reruns.json). Do not cite enforced numbers externally until the human pass on high-spread rows. Crosswalk table: [`reference/hanson-abstractions-tsa-coverage.md`](https://github.com/GunnarZarncke/towards-asi-alignment/blob/main/reference/hanson-abstractions-tsa-coverage.md).

---

## Blockers

- **predictions post with CIRIS reference** — I am still working on the TSA predictions Lesswrong post that also includes CIRIS as a prominent reference for state of the art. This has to be in my own voice and there is a lots of material an needed validation.

---

## Methods

- **Sandboxed sub-agent MCP** — per-call `provider` routing (`claude` | `openrouter` | `openai`) in `scripts/sandboxed-agent-mcp/` for binding blind packets (path jail, no parent tools). Used for Hanson enforced scoring.

---


## Bubble Connector as an alignment story

Distributed knowledge exchange is a live case of alignment at human scale—not a peripheral tooling story.

- **Distrust is rational.** Researchers withhold sensitive material (drafts, failed runs, pre-resolution bets, withheld negatives) from agent-mediated sharing because **misleading connections** cost more than **missed** ones. That matches how TSA treats green checks, shared instruments, and boundary error ([composite agency](https://towards-alignment.com/cards/concept/composite-agency/), [MB4a](https://towards-alignment.com/cards/mb4a-measured-path-legitimacy/)). Recent internal work (Hanson enforced blind pool; blinding-leak notes in CHANGELOG) is evidence the caution is earned, not Luddite.

- **Harness, not model charm.** Low-context **curated pulses** (this feed’s `SUMMARY.md`, explicit forwarding) are appropriate for public posture and milestones. **High-context** exchange—where an agent reasons over private notebooks—needs stronger structure: permission boundaries, attestation, and paths that do not equate a fluent summary with correction on the real loop.

- **CIRIS as the construction reference.** For sensitive topics, TSA’s working hypothesis is that a **more aligned harness** may be required than a default chat wrapper—runtime and attestation design in the spirit of [CIRIS](https://towards-alignment.com/cards/agenda/ciris/) (named identity, verification scoped to what it actually certifies). TSA stays in the measurement / bridge lane; CIRIS stays in the shipped-runtime lane; the book crosswalk already relates CIRIS to measured-path legitimacy without claiming merger.

- **Three-way collaboration opportunity (discussion only; not funded):**
  1. **Bubble Connector** — product adoption, connection-quality evaluation, staged low- vs high-context capabilities.
  2. **TSA** — grounded notions of useful vs misleading links (e.g. bridge/crux map, recorded negatives), frozen eval discipline, export protocol as a partial pattern.
  3. **CIRIS** — harness patterns for high-stakes knowledge workflows across institutional boundaries.

  Intended complement to—not replacement for—coordination with Observatory (literature taxonomy) and Sherwood’s agent-effectiveness eval proposal. No product merge or grant assumption implied.

---

## Insights

### Field bets TSA thinks are most likely wrong

TSA does **not** claim the field’s open problems are solved or that its methods always fail in practice; the [Bridges crosswalk (Appendix B)](https://towards-alignment.com/cards/appendix/appb/) says it dissolves none of them. Below: **implicit bets** the manuscript treats as mistaken or overloaded, ordered by how hard the book pushes back (**proof / counterexample** vs **bridge / argument**).

| Bet (compressed) | TSA pushback | Strength |
|------------------|--------------|----------|
| A green evaluation, audit, or stacked safety case **is evidence** the system is safe | Checked counterexamples: pass-all-checks while defecting on the unchecked remainder ([MB10](https://towards-alignment.com/cards/bridge/mb10-successor-forgeability/)); legitimate correction on one component with bypass elsewhere ([composite agency](https://towards-alignment.com/cards/concept/composite-agency/), [MB4](https://towards-alignment.com/cards/bridge/mb4-correction-legitimacy/)); certified case within risk tolerance does not imply safety ([MB11](https://towards-alignment.com/cards/bridge/mb11-deployment-safety/), [Ch. 42](https://towards-alignment.com/cards/chapter/ch42/)) | **Counterexample (Lean)** |
| **Locally** faithful oversight **scales** to global safety | [Debate](https://towards-alignment.com/cards/concept/subsumption-debate/) / [amplification](https://towards-alignment.com/cards/chapter/ch41/) / [ELK](https://towards-alignment.com/cards/concept/subsumption-elk/) separations: local truth or readout ≠ preserved [correction](https://towards-alignment.com/cards/concept/correction-channel-integrity/) across the full trajectory ([map of gaps](https://towards-alignment.com/cards/concept/what-tsa-fails-to-represent/)) | **Counterexample (finite fragments)** |
| Corrigibility ≈ **off switch**; low-impact methods ≈ correction | Corrigibility is often reduced to the technical side of the problem. [Shutdown](https://towards-alignment.com/cards/concept/subsumption-shutdown/) is a one-bit reduction; [low impact](https://towards-alignment.com/cards/concept/subsumption-low-impact/) and trajectory [CCI](https://towards-alignment.com/cards/concept/correction-channel-integrity/) are typed separately. Breaking this down is one [funding opportunity](https://towards-alignment.com/cards/funding/corrigibility-measurement/) | **Counterexample (finite fragments)** |
| The **trained model** is the object to align | Wrong boundary on a composite ([Ch. 9](https://towards-alignment.com/cards/chapter/ch09/), [composite agency](https://towards-alignment.com/cards/concept/composite-agency/)) breaks the safety case regardless of values ([Ch. 1](https://towards-alignment.com/cards/chapter/ch01/), [MB1](https://towards-alignment.com/cards/bridge/mb1-boundary-estimator-soundness/), [boundary discovery](https://towards-alignment.com/cards/concept/boundary-discovery/)) | **Bridge** (+ narrow empirical swing in boundary detection) |
| Values ≈ **scalar reward** or fixed utility | [Value bundles](https://towards-alignment.com/cards/chapter/ch16/) + [bearer maps](https://towards-alignment.com/cards/chapter/ch18/) ([Ch. 4](https://towards-alignment.com/cards/chapter/ch04/)); sparse behaviour under ontology shift under-identifies full values ([MB2](https://towards-alignment.com/cards/bridge/mb2-bundle-identifiability/), [MB3](https://towards-alignment.com/cards/bridge/mb3-bearer-import/)) — does not claim values are unlearnable | **Bridge** |
| More capability or **better self-knowledge** helps alignment | [Ch. 14](https://towards-alignment.com/cards/chapter/ch14/) / [Ch. 32](https://towards-alignment.com/cards/chapter/ch32/): power can outrun correction; self-modeling can increase steerability without increasing corrigibility | **Bridge** |
| Alignment lives in the **weights** | [Ch. 34](https://towards-alignment.com/cards/chapter/ch34/): selection environment (labs, markets, institutions) selects or destroys alignment ([MB6](https://towards-alignment.com/cards/bridge/mb6-selection-and-basin-stability/)); TSA flags this as sharp but **least empirically constrained** | **Bridge** |
| **Interpretability** as a solution (not only an instrument) | Useful only if it survives optimization pressure to fool the probe ([Ch. 43](https://towards-alignment.com/cards/chapter/ch43/), [certification under manipulation](https://towards-alignment.com/cards/concept/certification-under-manipulation/)) | **Bridge** |

**Meta-bet (one line):** the field often assumes safety measurements stay **cheaper to satisfy honestly than to fake** once the system is under optimization pressure ([Ch. 39](https://towards-alignment.com/cards/chapter/ch39/), [Ch. 43](https://towards-alignment.com/cards/chapter/ch43/)). TSA treats that as unproven and stress-tests it with counterexamples and frozen checks—not a single rhetorical claim.