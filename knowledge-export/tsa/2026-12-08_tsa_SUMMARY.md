# TSA pulse: SUMMARY

**Last updated:** 2026-12-08 (draft pair; not yet published — run `bin/kx publish tsa` when ready).

**Usage and forwarding:** see [index.md](index.md#usage).

Read `2026-12-05_tsa_SUMMARY.md` for the prior disclosed pulse. This file rolls up changes since that publication (`Source-Commit` `8f53dfcfb9`).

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

## Working on

- **Hanson abstractions vs TSA** `[draft evaluation; human pass gate]`. Robin Hanson’s Dec 2026 “Perfect Storm of Abstractions” (59 lenses) prompted a coverage crosswalk and a **draft** companion card (unlinked from live navigation until review): [On Hanson's AI Abstractions](https://towards-alignment.com/cards/hanson-abstractions-evaluation/). Original pass: five read-only agent reviews + recalibration — **one instrument, not a measurement**. Enforced blind re-scoring with three providers (Claude, GPT, Gemini) is complete (**n = 3** per lens); pooled stats and reruns live in [`reference/hanson-abstractions-tsa-reruns.json`](https://github.com/GunnarZarncke/towards-asi-alignment/blob/main/reference/hanson-abstractions-tsa-reruns.json). Do not cite enforced numbers externally until the human pass on high-spread rows. Crosswalk table: [`reference/hanson-abstractions-tsa-coverage.md`](https://github.com/GunnarZarncke/towards-asi-alignment/blob/main/reference/hanson-abstractions-tsa-coverage.md).

---

## Methods

- **Sandboxed sub-agent MCP** — per-call `provider` routing (`claude` | `openrouter` | `openai`) in `scripts/sandboxed-agent-mcp/` for binding blind packets (path jail, no parent tools). Used for Hanson enforced scoring.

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