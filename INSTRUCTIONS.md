# Instructions for Writing and Maintaining the Book

*Towards Superintelligence Alignment: Boundaries, Values, and Correction*

**Role of this file:** Mission, audience, source canon, and editorial rules **for the book**. The project is a knowledge base and roadmap of which the book is the long-form argument; see `README.md`.

| Need | Canonical home |
|------|----------------|
| Chapter list and status | `metadata/book.yml` |
| Build, layout, agent handoff | `AGENTS.md` |
| Project identity and quick start | `README.md` |
| Symbol index (generated) and §C reconciliation | `metadata/notation.md` → Notation Index appendix |
| Assumptions ledger | `metadata/assumptions-ledger.md` |
| Operational terms | `metadata/concepts.yml` (`kind: glossary` + attached `glossaryTerms`) → Glossary appendix and site `/glossary/` |
| Bridges ↔ field cruxes crosswalk | `appendices/appB-bridge-crosswalk.tex` |
| Source PDFs, TeX paths, extracts | `metadata/source-canon.md` |
| Dated bridge predictions and safety-case model | `metadata/predictions.yml`, `metadata/safety-case-model.yml` → Appendix H (`appP-bridge-predictions.tex`) and site `/predictions/` |
| Formal-object reuse (home chapter vs reminder) | §4 below |
| Lean predicates and bridges | `formal/README.md`, Lean dependency spine appendix |
| Creating or refactoring a numbered bridge | `docs/BRIDGES.md` |

---

## 0. Mission

Write a full book-length manuscript titled **Towards Superintelligence Alignment: Boundaries, Values, and Correction**.

This file governs that book. Do not treat the book as the whole project: Lean spine, experiments, field map, papers, demos, and companion site are first-class artifacts of the same knowledge base (see `README.md`).

The book must be self-contained. It must not assume the reader already knows the author's previous project names, papers, conversations, or internal terminology. Concepts originating in prior work may be cited in chapter references, but the body text must introduce them from first principles. Other authors' related work must be explained sufficiently for the intended audience to follow, including key formulas where needed (derivations optional).

**Central thesis:**

> Superintelligence alignment is the problem of preserving human-correctable value-bearing processes across capability growth, ontology shift, successor creation, and strategic multi-agent selection pressure, under the assumption that civilization still has enough correction capacity to participate in the process.

**Organizing frame:**

If any of the following factors fails, the safety case fails. The list is conjunctive, not a construction recipe:

- value-bundle transport
- bearer persistence
- correction-channel integrity
- successor stability
- socio-technical attractor control

**Guiding principle — works as the system grows:** Treat evidence for an alignment mechanism as insufficient unless its claimed function remains meaningful under the relevant forms of growth: capability growth, ontology shift, successor creation, distribution shift, strategic adaptation, and changing human correction capacity. State which dimensions are tested, which are only argued, and where the mechanism may fail to transfer.

Do not let external doom arguments (Yudkowsky-style lethalities, Turchin-style failure maps, or general AGI catastrophe taxonomies) become a second organizing ontology. Use them only as adversarial checklists or coverage audits late in the manuscript (especially Chapter 44).

The book must explain the thesis at three levels:

1. **Plain-language overview** for capable generalists, funders, engineers, and policy-adjacent readers.
2. **Conceptual theory** of agents, values, boundaries, correction channels, successors, and attractor basins.
3. **Formal treatment** using information theory, dynamical systems, causal channels, value-bundle geometry, and safety-case logic.

Use the voice and calibration in `context/writing-style-gunnar.md`. See `AGENTS.md` for agent behavior, Lean spine review, and session logging.

---

## 1. Intended Audience

Write for four overlapping audiences:

1. **AI alignment researchers** who need a precise technical framework.
2. **AI safety engineers and eval builders** who need operational artifacts.
3. **Funders and policy-adjacent decisionmakers** who need to know what decisions change.
4. **Capable generalists** who need a self-contained conceptual map.

The book must not depend on the reader accepting unusual ontology. Every central term must either be operationally defined or translated into simpler language.

When introducing a technical term, ask:

* What decision does this term enable?
* What measurement does it make possible?
* What failure mode does it clarify?
* What would be lost if we used ordinary language instead?

If the term does not earn its keep, simplify it.

---

## 2. Writing Style

See `context/writing-style-gunnar.md`.

Prefer short declarative sentences for core claims. Use longer, qualified sentences when handling uncertainty, counterexamples, or formal dependencies.

Use examples and counterexamples as stress tests, not decoration.

Avoid hype and culture-war framing.

**Legibility-first constraints** (`context/legible-alignment-messageing.md`): in introductions, summaries, chapter openings, and policy-facing sections, make clear what could go wrong, why it matters before deployment, what observable artifacts would reduce risk, what decision changes if the claim is true, and where the argument is weak.

**Front-door vocabulary** (README, frontmatter, site entry paths, and other skimmable packaging): a new reader should be able to restate what the project claims without decoding project shorthand. Catalog keys, acronyms, and coined formal names belong where the reader already knows why they need them (Lean playground, field matrix, glossary, home-chapter definitions). Do not stack several undefined labels on the first screen. When touching a front door, grep for internal shorthand and replace it with the English the Introduction already uses. Refer to the glossary and notation index.

### Narrative voice

The manuscript uses **two registers** (see `context/writing-style-gunnar.md`):

| Zone | Voice | Examples |
|------|-------|----------|
| **Chapter body** | Inclusive **we** for procedure and joint inquiry | `we need to ask`, `we must define`, `we can test` |
| **`chapterthesis`** | Impersonal claim | `Alignment is…`, `The certificate is defined here…` --- not `we argue`, not `This chapter argues`. At most one closing remainder clause when the box states a completed result while a major leaf is unpaid (named `MB*` bridge, unvalidated checklist, toy-only evidence). WWCTV stays the disconfirmer list. |
| **WWCTV** | One impersonal framing line, then the disconfirmer list | `This chapter argues that …; that view would change if any of the following held:` or `This chapter's … account would weaken if any of the following held:`. Never `we argue`; never open directly with the list. `check_voice.py` rejects `we argue` here |
| **Frontmatter / appendices** | **The book** / **this manuscript** for scope and navigation | `the book does not claim…` |
| **Paratext** | **I** only | Dedication, acknowledgements, preface authorship note |

Do **not** use authorial **I** in chapter technical prose. Avoid `we argue` / `we claim` in body text; prefer direct claims or questions. Run `python3 scripts/check_voice.py` before large drafting passes.

---

## 3. Source Canon

Do not assume the reader knows internal sources. Introduce every concept independently in the manuscript.

**Durable reference data:**

* **`metadata/source-canon.md`** — book-local PDFs, `context/extracts/` markdown, sibling-repo TeX/PDF paths.
* **`context/lw-references.md`** — chapter-indexed LessWrong and external alignment posts (manual promotion to `.bib`; see §7).

PDF extracts live under `context/extracts/` (regenerate with `python3 scripts/extract_pdf_to_md.py`). Prefer extracts for agent reading; verify formulas against TeX or PDF when stakes are high.

**Thematic clusters** (detail and file paths in `source-canon.md`):

* agent-boundary discovery and access (UAD tradition),
* predictive-compression intentionality,
* value bundles, bearer maps, loop-hub / free-energy value models,
* capability as boundary information (BIQ tradition),
* attractor basins, cooperation, parasites, selection,
* metacognition, self-opacity, construction without understanding,
* Alignment Attractor / artifact conductivity framing.

The body must not use project acronyms as explanatory shortcuts (e.g. "As UAD says…"). Cite traditions in chapter references; define objects in prose.

Do not include the BITS or affective-module approach in the main line unless explicitly requested.

---

## 4. Structural Consolidation (editorial)

These rules are fixed; do not re-open them when drafting:

* No separate chapters for AI–AI war, blackmail-only chapters, paternalism-only chapters, or general bug/virus taxonomies as book structure.
* Turchin-style failure maps: **coverage audit in Chapter 5 only**, not a second ontology.
* Yudkowsky lethalities: **stress-test checklist in Chapter 44 only**.
* Cooperation, privacy, opacity, and percolation: **subsections of Chapter 35**, not standalone chapters.
* Former standalone topics deferred to `drafts/chapter-notes/*-deferred.tex` (reference only).

When a formal object is re-used in a later chapter: one **home** chapter carries the full definition and `\label`; every other chapter uses a **reminder** (one sentence plus `\ref`), a **simple reference**, or **elides** the object—never a second derivation.

---

## 5. Terminology, Notation, and Formal Spine

**Do not duplicate definitions in this file.** Maintain a single canonical surface per layer:

| Layer | Maintain in | Reader sees |
|-------|-------------|-------------|
| Operational terms | `metadata/concepts.yml` | Glossary appendix; site `/glossary/` |
| Symbols and canonical eq homes | `metadata/notation.md` | Notation Index appendix (generated; points to chapters) |
| Manuscript assumption keys (`A-*`) | `metadata/assumptions-ledger.md` | Named `assumption` boxes in home chapters; keys hyperlink to those boxes |
| Formal predicates and bridges | `formal/AlignmentProofSpine/*.lean` | Lean dependency spine appendix |

Edit `metadata/assumptions-ledger.md` for the maintained assumptions record. Edit `metadata/notation.md` only for the Notation Index appendix.

**Capability** is \(K\); **value bundle** is \(B\). **Correction capacity** is \(C_{\mathrm{raw}}\); **correction-channel integrity** is \(\mathrm{CCI}\)—never interchange them. **Fitness** is handle-based deployment leverage in Chapter 34, not revenue or benchmark score as primitive terms.

Public name: **Lean dependency spine** (conditional skeleton). Calibrate manuscript claims to Lean status: **proof**, **counterexample**, or **bridge** (`AGENTS.md`). Do not write that Lean proves ASI alignment.

**Progress** is a refused or unsupported leaf that can change a decision, or a recorded negative that kills a layer. Named audits, dashboards, and safety-case figures are instruments; without a stop condition they are documentation.

---

## 6. Chapter Requirements

Every chapter must include:

1. `\chapter{...}` + `\label{ch:...}`.
2. A `chapterthesis` environment (one paragraph core claim; at most one remainder clause if a major leaf is unpaid).
3. Decision relevance early—why the chapter matters for alignment work.
4. At least one **failure mode / counterexample**.
5. **`\section{What Would Change This View}`** — skimmable disconfirmers for *this chapter's* central claim (exact title for consistency).
6. A summary (roughly 5–8 bullets or equivalent).
7. BibLaTeX citations; per-chapter `refsection` + `\printbibliography[heading=subbibliography,title={Chapter References}]`.

For modular reading, the opening section (or the previous chapter's closing) must naturally re-introduce each load-bearing prerequisite identified by the combined reading DAG ([`metadata/concept-graph/chapter-reading-dependency.md`](metadata/concept-graph/chapter-reading-dependency.md)). Do not repeat concepts that the surrounding prose already orients, and do not add optional prerequisites or companion-site URLs in LaTeX.

**Shape A (new stub):** optional scaffold sections (Why This Matters, Plain-Language Model, Formal Model, Worked Example, …).

**Shape B (integrated draft):** keep native narrative structure; do not force Shape A splits. Still satisfy all required elements above.

Before finishing chapter integration, review the matching Lean module per `AGENTS.md` and record prose–spine gaps in the session log or `metadata/TODO.md`.

---

## 7. References and Citations

Use BibLaTeX with `biber`. Category files under `references/` are loaded from `book.tex`. `references/manuscript-citations.bib` holds cited keys not yet merged into categories. The global bibliography is built via `metadata/global-nocite.tex` (generated at build time by `scripts/generate_global_nocite.py`; not checked into git — run `make generate` or `./build.sh`).

Refresh category bibs from sibling repos when available:

```bash
python3 scripts/import_source_map_refs.py
```

Promote LessWrong and forum posts from `context/lw-references.md` manually into the appropriate `references/*.bib` file.

**One-line bibliography summaries:** for every new or changed BibTeX entry, add a matching `\bibsummary{key}{One sentence on what this source contributes to the book.}` in `references/bibliography-summaries.tex` (alphabetically by key). Summaries render after each entry in the global bibliography and in chapter *Chapter References* blocks via `metadata/preamble.tex`. Do not store them in `.bib` files. See `references/README.md`; `make check` runs `scripts/check_bibliography_summaries.py`.

**Citation policy:** body text explains concepts in plain language; chapter references may cite internal project sources. Never use internal project names as unexplained primitives in the body.

Each chapter should draw from at least three reference categories where relevant: alignment/agent foundations, information theory or dynamical systems, and values/neuroscience/philosophy/governance.

---

## 8. Ledgers

Track major claims, assumptions, and open problems in:

* `metadata/claims-ledger.md`
* `metadata/assumptions-ledger.md`
* `metadata/uncertainty-ledger.md`
* `metadata/open-problems.md` (research directions; overlaps the Research Program appendix, print G)

Update ledgers when a chapter adds or changes a load-bearing claim. Mark extractable memos `framework`, `open`, or `limit`; use `established` only for replicated field facts.

---

## 9. Conceptual Spine

The manuscript should maintain this progression (details live in the drafted chapters):

1. We may be aligning the wrong object.
2. The real object may be a composite optimizer.
3. Operational agent-boundary discovery is required.
4. Capability is information flow through boundaries.
5. Capability growth changes boundaries.
6. Human values are compressed value bundles, not fixed utilities.
7. Alignment requires transporting bundle geometry, bearer maps, and correction processes.
8. Goal inference must become bundle and bearer inference.
9. Correction is a causal channel, not obedience.
10. Strong correction resembles an extrapolative civilizational update process.
11. Successor creation is the central alignment test.
12. Better self-modeling can worsen self-transparency.
13. Local alignment can be destroyed by socio-technical selection pressure.
14. Adversarial measurement is needed at frontier capability.
15. Technical systems can preserve conditions for legitimate value change but cannot fully decide what legitimate change is.
16. Society must govern value-bundle change and bearer persistence through transformation, or change will occur unconsciously through markets and technology.

---

## 10. Things to Avoid

Do not write as if:

* "alignment" means only obedience,
* "human values" means a utility function,
* "agent" means a person-like mind,
* "AI system" means only model weights,
* "transparency" is always good or "privacy" always bad,
* "capability" is just benchmark performance,
* "successor" means only explicit self-replication,
* CEV is a final utility target rather than a correction process,
* technical alignment solves all civilizational questions,
* external doom maps define the book's chapter structure.

---

## 11. Chapter Writing Process

For each new or revised chapter:

1. Read `metadata/book.yml` entry and dependent prior chapters.
2. Outline concepts that must be introduced before use.
3. Draft plain language, then formalism where needed. Do **not** introduce covering \(n\)-tuples or preview inventories as if they were derived objects; later chapters own the real formulas (see [`review/chapter-formulation-groundedness.md`](review/chapter-formulation-groundedness.md)). Part I (ch01–ch05) must not `\eqref` equations defined after ch05.
4. Review Lean spine module (`formal/README.md`); calibrate claim strength.
5. Add worked example and counterexample.
6. Add `\section{What Would Change This View}`.
7. Add references; update ledgers if load-bearing.
8. Run `./build.sh` and `make check` from repo root. If the change affects site-rendered chapter text or cards, also run `./serve-site.sh --preview` or `cd site && npm run build` (see [`docs/BUILD.md`](docs/BUILD.md) — npm commands belong in `site/`, not repo root).

See `AGENTS.md` for session logs, git rules, and surgical-edit constraints.

---

## 12. Acceptance Criteria

**Chapter:** readable by a smart non-specialist; introduces concepts before use; includes formal object, example, failure mode, weakest link, references; compiles; no unexplained internal project jargon.

**Whole book:** all chapters compile; executive overview and introduction revisit front-matter claims with status; glossary and notation appendices populated; ledgers and bibliography support technical review; safety-case and closing synthesis chapters complete; extractable memos marked `framework` / `open` / `limit` (`established` only for replicated field facts); `./build.sh` succeeds from a clean checkout.

Status and remaining gaps: `metadata/book.yml`, `metadata/TODO.md`, `README.md`.

---

## 13. Review Passes (when requested)

1. **Technical** — equations, definitions, assumptions, references, Lean spine alignment.
2. **Legibility** — non-specialist can see what could go wrong, why it matters, what to measure, what to do next.
3. **Adversarial** — strongest objections, duplicate derivations, glossary/notation drift, claim strength vs evidence.

Use `review/reviewer-guide.md` and the templates in `review/` for structured review.

---

## 14. Chapter and appendix numbering

**Canonical rule:** filename prefix, `metadata/book.yml` key, generated roadmap table column, and printed `\chapter{…}` number all match **manuscript order** (1–48 for chapters; A–J for built appendices).

| Layer | Convention | Example |
|-------|------------|---------|
| **Chapter files** | `chapters/chNN-<slug>.tex` with `NN` = print order (`ch01`–`ch09`, then `ch10`–`ch48`) | `ch20-measuring-stress-testing-bundle-geometry.tex` is Chapter 20 |
| **`book.yml` keys** | Same `chNN` as filename (no `b` suffixes) | `ch20:` entry for the bundle-measurement split chapter |
| **Generated tables** | `scripts/generate_tables.py` uses `entry.order` (1–48), not the YAML key parse | `tables/part-roadmap.tex` shows manuscript-order ranges |
| **Semantic labels** | `\label{ch:<slug>}` stays slug-based; do not renumber when `chNN` changes | `\label{ch:correction-channel-integrity}` |
| **Section labels** | Prefer `-chNN` suffix matching the hosting file's print number | `\label{sec:certificate-under-pressure-ch27}` in ch27 |
| **Appendix source files** | `appendices/app<Token>-<slug>.tex`; token is **not always** the printed letter | `appM-institutional-histories.tex` prints as Appendix D |

**Printed appendix letters vs source files** (ten appendices in the PDF; `\label{…}` names are historical and load-bearing):

| Print | Source file | Main `\label` |
|-------|-------------|---------------|
| A | `appA-notation.tex` | `appa-notation` |
| B | `appB-bridge-crosswalk.tex` | `appbridge-crosswalk` |
| C | `appC-institutional-translation.tex` | `appj-institutional-translation` |
| D | `appM-institutional-histories.tex` | `appm-institutional-histories` |
| E | `appD-worked-example.tex` | `appk-worked-example` |
| F | `appE-glossary.tex` | `appf-glossary` |
| G | `appF-research-program.tex` | `apph-research-program` |
| H | `appP-bridge-predictions.tex` | `appp-bridge-predictions` |
| I | `appG-lean-proof-spine.tex` | `appi-lean-proof-spine` |
| J | `appN-experimental-evidence.tex` | `appn-experimental-evidence` |

**Include order (appendices in `book.tex`):** A Notation → B Bridge crosswalk → C Institutional translation → M Institutional histories → D Worked example → E Glossary → F Research program → P Dated bridge predictions → G Lean proof spine → N Experimental evidence.

**Appendix H (dated bridge predictions) — scope.** Prediction-first, in this order: how to read the boxes (property, resolve-by, three-way rule); how a market can resolve (registry maintainer adjudicates; a Metaculus admin reads a named outcome file at a snapshot tag; Market 14 is the exception); the catalog of markets (`market-01`–`market-18`; IDs and site routes are never renumbered; source of truth `metadata/predictions.yml` with listing status `draft` / `funding-gated` / `ready-to-list` / `listed` / `resolved-yes` / `resolved-no` / `resolved-other`); then the cross-cutting Markets 19–20, which stay marked *draft* in the appendix and outside the YAML catalog until the Phase 4 pilot and funding gate passes; then two explanatory sections, *How these forecasts inform the safety case* and *False accept, coverage, and consequences*, which carry the false-accept model (\(F/R/U\), \(\kappa\), \(A_R/A_U\), the separate consequence step) with its typed manifest `metadata/safety-case-model.yml`. Per-market numeric bars, qualification, freeze, and reporting live in the claims registry (`https://ai-safety-claims.com/`); this appendix keeps the property paragraph, the box question, a registry pointer, and closest existing work. Market 14 keeps its YES conditions in the box and is not in the registry. Invariants: a price forecasts whether a qualifying public artifact exists by the resolve-by date; a YES never discharges an `MB*`, never sets a deployment-risk parameter, and prices are never multiplied into a catastrophe probability; the interactive parameter model lives on the site (`/predictions/safety-case/`), not in the boxes. Lane plan: `drafts/plans/predictions/eval-registry-split.md`; every appendix or YAML change reruns `cd site && npm run sync:predictions` (a 20-vs-18 section count is expected while 19–20 are draft).

When adding a chapter, extend `metadata/book.yml`, the relevant `parts/part*.tex`, and regenerate tables (`python3 scripts/generate_tables.py` or `./build.sh`). Do not reintroduce `b`-suffix file ids.
