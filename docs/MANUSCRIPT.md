# Manuscript reference

Status, structure, bibliography, and source canon for *Towards Superintelligence Alignment*.

**Live draft status:** [`metadata/book.yml`](../metadata/book.yml) (chapter titles, review tags, formal density).

**Read online:** [companion site book index](https://towards-alignment.com/book/) · [PDF](https://towards-alignment.com/towards-superintelligence-alignment.pdf) · [Field hub](https://towards-alignment.com/field/) (agenda × bridge matrix). Policy-adjacent readers: [institutional translation](https://towards-alignment.com/cards/chapters/appc/) (Appendix C) and [institutional histories overview](https://towards-alignment.com/cards/chapters/appm/) (Appendix D hub with eleven case-study cards; [full text on site](https://towards-alignment.com/cards/chapters/appm/full/)).

---

## Manuscript status

| Item | Status |
|------|--------|
| Release | **v1.8.0** (2026-12-02) — see [`RELEASE_NOTES.md`](../RELEASE_NOTES.md) |
| Milestone | **Eighth** — alignment criteria (lens cards, spin-out paper, Lean frame relations); FutureSearch snapshots on all 18 prediction markets; all main chapters have first drafts and at least one review pass |
| Structure | 10 parts, **48 chapters** (`ch01`–`ch48`), **10 appendices in the PDF** (A–J; institutional histories is Appendix D, source file `appM-institutional-histories.tex`; dated bridge predictions are Appendix H, source file `appP-bridge-predictions.tex`; Appendix J is the cross-line experimental-evidence index, source file `appN-experimental-evidence.tex`) |
| Chapters | 48, each with at least one review pass ([`metadata/book.yml`](../metadata/book.yml)); *reviewed* means feedback received and logged, not final; depth varies widely by chapter |
| Bibliography | **~500 entries** across categorized `.bib` files, each with a one-line summary (`make check` verifies) |
| Length | ~290k body words, ~1,440 PDF pages ([`metadata/book-stats.md`](../metadata/book-stats.md)); no word targets are maintained |
| Predictions | Appendix H: 18 catalog markets, three-way YES/NO/OTHER (7 draft, 11 funding-gated), plus draft Markets 19–21 (`metadata/predictions.yml`; site [`/predictions/`](https://towards-alignment.com/predictions/)). Dated FutureSearch snapshots on markets 1–18 in v1.8.0; not listed on a prediction platform. |

**v1.8.0 themes:** alignment criteria typed on site and in `papers/alignment-criteria/`; vector CCI certificate and `scalar_floor_blind_to_process`; Ch. 1 stopping rule and App. M dual-mandate; FutureSearch on `/predictions/` and market cards; claims-registry `snapshot-0`; field news through Nov 2026; *Last Safety Review* prototype; bubble pulse [`knowledge-tsa`](https://github.com/GunnarZarncke/knowledge-tsa).

**v1.7.0 themes:** Appendix H dated bridge predictions and `/predictions/` hub; prices as research-readiness forecasts (`F/R/U`, not a product of doom prices); Chapter 43 adversarial-validation procedure cited from the market fine print; LessWrong `{GZ}` blocks and wiki sentences; pool-conformance drift; backtests as the public name of the W- class.

**v1.6.0 themes:** backtests (W-1–W-17) and shared [`docs/METHODOLOGY.md`](../docs/METHODOLOGY.md); four alignment questions and problem-axis (layer vs mechanism, capability dormancy, App F composition); bridge first-use at Ch. 10; Bergemann–Koh–Morris as field incentive implementation; companion-site product (essays, quiz, spec sheet, funding, Field hub v2 default).

**v1.5.0 themes:** Six-claims spine and three alignment questions in the Introduction and executive overview; Lean architecture revision (MB8 retired from the live path; CEV as `AlignmentTarget`; `{leanbox}` / crux Props); field hub v2 (lifecycle axis, stance-encoded evidence); authorship bars in the PDF and chapter-page chips; spin-out papers remain outside the manuscript.

**v1.4.0 themes:** Field agenda crosswalk (`reference/field-agendas/`); App B synced to MB1–MB11 incl. MB4a; plain-first terminology demotion + Appendix E ↔ inter-agenda glossary; field-claim Lean (finite defeaters, `FieldInterfaces`, `BridgeCruxes`); ET-3 closed, ET-4 hackathon paper + replay demo.

**Open gaps:** [`metadata/TODO.md`](../metadata/TODO.md) (citation review queue, housekeeping boards) and per-chapter `% TODO[...]` comments. *Reviewed* chapters vary widely in depth: ch42 (safety case), ch47, and ch48 (closing synthesis) are the shortest load-bearing chapters at roughly 2–2.5k words each.

For agent session continuity: [`drafts/conversation-summaries/HANDOFF.md`](../drafts/conversation-summaries/HANDOFF.md).

The PDF front matter [*Current Status*](../frontmatter/current-status.tex) summarizes work-in-progress disclaimers only; the full chapter list lives in [`metadata/book.yml`](../metadata/book.yml) and on the [site book index](https://towards-alignment.com/book/).

---

## Parts and chapters

| Part | Chapters | Focus |
|------|----------|-------|
| I. The Alignment Problem Reframed | 1–5 | Wrong object, civilization frame, dynamical guarantee, fixed values, scope |
| II. Agents, Boundaries, and Real Optimizers | 6–10 | Agent definition, boundaries, grow/split/merge, composite agency, opacity |
| III. Capability Growth and Competence | 11–14 | Capability without task ontology, boundary expansion, coordination, misalignment |
| IV. Human Values as Needs Smoothed over Time | 15–20 | Value bundles, low dimensionality, bearers, tradeoffs, measurement |
| V. Interpreting a System's Goals | 21–24 | Bundle inference, compression test, goal transport, transport types |
| VI. Correction Channels | 25–29 | Causal correction, integrity, adversarial pressure, extrapolation, manipulation |
| VII. Successors, Reproduction, and Continuity | 30–33 | Successor test, conserved properties, self-opacity, certification |
| VIII. Attractor Basins and Socio-Technical Selection | 34–38 | Selection environment, coupling, parasites, attractor, conductive artifacts |
| IX. Safety Cases, Adversaries, and Open Questions | 39–44 | Observation limits, goal laundering, multiscale checks, safety case, verifiability, lethality stress test |
| X. The Philosophical and Civilizational Limit | 45–48 | Value change, drift, bearers, closing synthesis |

Full titles and per-chapter status: [`metadata/book.yml`](../metadata/book.yml).

The part-roadmap table in `tables/part-roadmap.tex` is auto-generated for the PDF (`scripts/generate_tables.py`); outsiders should use `book.yml` or the site for the chapter list.

---

## Source canon

Prior work lives in sibling and related repositories and is mirrored under [`context/`](../context/). **Repository index:** [`docs/RELATED_REPOS.md`](RELATED_REPOS.md) (from [`metadata/related-repos.yml`](../metadata/related-repos.yml)). **Paper-level paths and PDF map:** [`metadata/source-canon.md`](../metadata/source-canon.md).

Each PDF under `context/` has a markdown extract in [`context/extracts/`](../context/extracts/) (`python3 scripts/extract_pdf_to_md.py`).

---

## Bibliography

Citations use **BibLaTeX** (`biblatex` + `biber`). Files are split by category under [`references/`](../references/):

| File | Contents |
|------|----------|
| `internal-project-sources.bib` | Author's prior papers and project notes |
| `external-alignment.bib` | Alignment, RL, safety, decision theory |
| `neuroscience-values.bib` | Neuroscience, pain/suffering, moral psychology |
| `dynamical-systems.bib` | Information theory, agency, representation learning |
| `governance-institutions.bib` | Governance and institutions |
| `institutional-histories.bib` | Historical case studies for Appendix D (`appM-institutional-histories.tex`) |
| `philosophy.bib` | Philosophy of mind and ethics |

Refresh from source-map sibling repos: `python3 scripts/import_source_map_refs.py`. Run `make check` to verify cited keys exist.

---

## Field agenda reference

Cross-agenda roster and term translation (not manuscript canon): [`reference/field-agendas/`](../reference/field-agendas/README.md). **Companion site:** [towards-alignment.com/field/](https://towards-alignment.com/field/) (redirects to `/field/v2/`) — intro, preview panels, coverage matrix, evidence catalog, 29 agenda cards (30 YAML records; TSA matrix-only, no card).

| Path | Role |
|------|------|
| [`data/`](../reference/field-agendas/data/) | **Source of truth** — YAML agendas (30 records), matrix (24 rows × MB1–MB11 incl. MB4a), evidence catalog, clustering |
| [`field-agenda-index.md`](../reference/field-agendas/field-agenda-index.md) | **Generated** agent index (`npm run sync:field-agendas`) |
| [`inter-agenda-term-glossary.md`](../reference/field-agendas/inter-agenda-term-glossary.md) | ~152 headwords: Definition / why-not-same / cross-agenda tags |
| [`anthropic-acausal-taxonomy.md`](../reference/field-agendas/anthropic-acausal-taxonomy.md) | Homograph disambiguation for *anthropic* / acausal loads |

Manuscript bridge map: [`appendices/appB-bridge-crosswalk.tex`](../appendices/appB-bridge-crosswalk.tex) (MB1–MB11 incl. MB4a, MB4b; **`MB8` retired** from live Lean path — CEV is an `AlignmentTarget` special case; intervention coverage map at `sec:intervention-coverage-map`).

---

## Ledgers and open problems

| File | Role |
|------|------|
| [`metadata/open-problems.md`](../metadata/open-problems.md) | Research directions |
| [`metadata/uncertainty-ledger.md`](../metadata/uncertainty-ledger.md) | What would change the view |
| [`metadata/TODO.md`](../metadata/TODO.md) | Editorial and cross-chapter chores |
| [`metadata/claims-ledger.md`](../metadata/claims-ledger.md) | Established vs. provisional claims |
| [`metadata/assumptions-ledger.md`](../metadata/assumptions-ledger.md) | Explicit scope assumptions |

Examples of open problems:

1. Are human values sufficiently low-dimensional for tractable learning?
2. Can bearer maps survive radical ontology shift?
3. Can correction-channel integrity be measured under adversarial conditions?
4. Can successor constraints be enforced before recursive capability growth?
5. Can composite agent boundaries be detected in real deployment systems?

---

## Contributing and review

1. Read [`INSTRUCTIONS.md`](../INSTRUCTIONS.md) before large writing or structural changes.
2. Follow [`AGENTS.md`](../AGENTS.md) for agent sessions; match voice in [`context/writing-style-gunnar.md`](../context/writing-style-gunnar.md).
3. Review matching Lean modules per [`formal/README.md`](../formal/README.md).
4. Use [`review/reviewer-guide.md`](../review/reviewer-guide.md) for structured feedback.
5. See [`CONTRIBUTING.md`](../CONTRIBUTING.md) for experiments, Lean, and derivative work.

**Git workflow:** `chapter/chXX-short-name`, `review/technical`, `review/legibility`. Commit prefixes: `init:`, `chapter:`, `refs:`, `formal:`, `review:`, `build:`.
