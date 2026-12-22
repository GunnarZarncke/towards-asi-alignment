# Project TODO

Cross-cutting tasks. **Chapter-local work stays in the `.tex` file** (or `drafts/chapter-notes/`).

Run `make todos` for inline `[STUB]`, `TODO`, and `FIXME` markers in chapters.

**Canonical map (this file).** Session handoff: [`drafts/conversation-summaries/HANDOFF.md`](../drafts/conversation-summaries/HANDOFF.md) points here — do not maintain a parallel open-work list.

**Lane checklists** live only in [`drafts/plans/`](../drafts/plans/) (`backtest`, `field`, `spine`, `construct`, `predictions`). Below: work map, gates, and non-lane boards.

Size: **S** <1 session · **M** 1–3 sessions · **L** multi-week.

---

## Work map

| Lane / board | Verb or role | Plan | Size | Depends on |
|--------------|--------------|------|------|------------|
| **Voice** | Dropping the strong wording still leaves factoring | closed 2026-09-07 → [`drafts/attic/voice-plan.md`](../drafts/attic/voice-plan.md); front-door policy now `INSTRUCTIONS.md` §2 | **closed** | — |
| **Backtest** | This process, as it is, can fail a named leaf | [`drafts/plans/backtest/backtest.md`](../drafts/plans/backtest/backtest.md) | L (W-1–W-17) | **Open:** adversarial \(M\); M8 reproduction. **v2:** [`backtest-v2.md`](../drafts/plans/backtest/backtest-v2.md) — **Phase 1 Moltbook** W-17 structure_stop scored; optional MB6 leaf / ET-5. Track A legislatures parallel. BBQ/HH optional. Lens unpaid; Construct needs stop with deployment leverage |
| **Field** | Same matrix noun, different formal object | [`drafts/plans/field/field.md`](../drafts/plans/field/field.md) | M–L | **v2 matrix:** MB4b + MB7a–c columns — [`embedded-v2.md`](../drafts/plans/construct/embedded-v2.md) § Coverage matrix v2 |
| **Predictions** | Dated, resolvable bridge questions; YES ≠ discharge | [`drafts/plans/predictions/assurance-risk-modelling.md`](../drafts/plans/predictions/assurance-risk-modelling.md) (+ [`bridge-prediction-markets.md`](../drafts/plans/predictions/bridge-prediction-markets.md), [`prediction-interface.md`](../drafts/plans/predictions/prediction-interface.md)) | M (Phases 0–3 shipped; three-way YES/NO/OTHER) | Phase 4 pilot/listing of Markets 19–21 gated on funding or an external evaluator |
| **Construct** | Named \(I\) moved geometry toward a frozen \(D\), or fail/refuse; **constructibility** = willing/able to build, not narrate | [`drafts/plans/construct/construct.md`](../drafts/plans/construct/construct.md) | L (plan open; v1 MS parked) | Concrete chapters: Backtest Exp. 4. Process-condition outline: not gated |
| **Spine** | Chapter formalism matches Lean structure | [`drafts/plans/spine/spine.md`](../drafts/plans/spine/spine.md) · [`docs/BRIDGES.md`](../docs/BRIDGES.md) · [`decision-boundary-and-capability-ceiling.md`](../drafts/plans/spine/decision-boundary-and-capability-ceiling.md) | ongoing | Backtest Exp. 2 (fixture only). Chapter 7 discovery vs stopping rule and Chapter 43 through-ceiling shipped; Expectation 3 still open. |
| **Claim-extract** | Load-bearing sentences as checked records; prose ≤ spine at the same name, informal warrants made explicit | [`drafts/plans/claim-extract/claim-extract.md`](../drafts/plans/claim-extract/claim-extract.md) | L (ch01–ch48 queue) | Ch. 1 prose items await author; Lean gaps feed Spine 2.0 |
| **Cite / Wait** | Blocked on external publish or author call | — | S each | — |
| **Site** | Companion-site chores | — | S–M | — |
| **Outreach** | External artifacts | — | M+ | optional backtest negatives |
| **Housekeeping** | Manuscript/tooling hygiene | — | S | — |
| **Experiments** | Local sim lines | [`experiments/TODO.md`](../experiments/TODO.md) | — | CIRIS Ph.1 = Backtest H1 |

**Gates:** Backtest Phase 0 frozen ([`drafts/plans/backtest/backtest-phase0.md`](../drafts/plans/backtest/backtest-phase0.md)) · Backtest real stop → Construct *concrete* manuscript revisit · Construct *plan* / constructibility outline is not gated · Voice does not name the backtest program in reader copy.

**Do not centralize here:** chapter `[STUB]`s; `% TODO[formalize]:` in chapters; wait-for-external cites.

---

## Where TODOs live

| Kind | Location |
|------|----------|
| **Draft placeholder** | `[STUB]` in chapter `.tex` |
| **Per-chapter gaps** | `% TODO[citation]:`, `% TODO[formalize]:`, `% TODO[open-crux]:` in chapter `.tex` |
| **Research directions** | `metadata/open-problems.md` |
| **Tracked uncertainties** | `metadata/uncertainty-ledger.md` |
| **Cross-cutting chores** | *this file* (boards only) |
| **Experiment methodology** | [`docs/METHODOLOGY.md`](../docs/METHODOLOGY.md) |
| **Lane plans (checklists)** | `drafts/plans/` (lane subfolders: `backtest/`, `field/`, `spine/`, `construct/`, `predictions/`) |
| **Experiment lines** | `experiments/*/TODO.md`, `REPRODUCTION.md` |
| **Session history** | `drafts/conversation-summaries/` (not an active task list) |

---

## Construct (plan open; v1 manuscript parked)

Plan: [`drafts/plans/construct/construct.md`](../drafts/plans/construct/construct.md) (TSA **2.0**: technical construction + **path construction** + social/technical **constructibility** + cycle property \(D_{\mathrm{joint}}\)). Embedded-system reading: [`drafts/plans/construct/embedded-v2.md`](../drafts/plans/construct/embedded-v2.md) (2.0 intro claim authorized; \(P\) ≠ \(D_{\mathrm{joint}}\); lifecycle is a cycle). Papers stay spin-outs; manuscript + Lean must carry the attractor. Lean: `ConstructionCrux` / Target Realization in `AlignmentConstruction.lean`; do **not** add `PathRealizable` in v1. v1 book path remains certification/preservation (ch33), not attractor or path construction. Family E briefing: [`papers/path-construction/`](../papers/path-construction/).

- [ ] **Target composition (early, S–M; tentative decision).** Before other 2.0 chapter prose: treat correction-first as the running reference inside a broader construction-focused TSA; compare correction-, rights-, capability-, and procedure-first compositions; distinguish destination \(P^\star\), path constraints \(\mathcal{E}\), and an independently specified recovery envelope. Viability supplies persistence or recoverability, not the target's sign or priority. Not v1 text. Detail: [`construct.md`](../drafts/plans/construct/construct.md) § Choice and presentation of the target composition. Artifacts: [inventory](../drafts/alignment-frames-by-object-and-measure.md) · [spinout paper](../papers/alignment-criteria/alignment-criteria.tex). Distinct from prosaic-vs-superintelligence positioning below and from the cycle-stability intro claim.
- [ ] **Do not include Construction chapters in the v1 manuscript yet.** Site specify/construct cards and the lifecycle card stay. 2.0 outline may proceed; concrete Family B chapters wait on Backtest.
- [ ] **2.0 planning scope relaxation (S).** Widen what v2/2.0 lane plans may treat as in-scope (chapter map, crosswalk, Construct families — not v1 manuscript until existing gates). Detail: [`construct.md`](../drafts/plans/construct/construct.md) § 2.0 planning scope.
  - **Within-model alignment:** include as a topic to consider; do not commit to a detailed within-model program. Effects of within-model alignment (or misalignment / non-alignment) on deployment-class outcomes stay relevant where they bear on bridges, construction, or basin questions.
  - **Proof-based agendas:** proof-based safety approaches, Guaranteed Safe AI (GSAI), and logical induction are in-scope for 2.0 planning (crosswalk, WWCTV depth, optional Lean field-local modules). Still not automatic `MB*` or `ConstructionCrux` discharge unless a later fail/refuse or manuscript claim consumes them.
- [ ] **Prosaic vs superintelligence alignment positioning (S–M).** Clarify where TSA sits between prosaic alignment (LLM evals, deployment-class assurance) and strong superintelligence alignment (GSAI-style formal guarantees). Related: proof-based agendas bullet under 2.0 planning scope above; App B crosswalk, intro/messaging, and WWCTV depth as needed—not v1 manuscript until existing gates.
- [ ] **Robotics and embodied cognition (S–M, 2.0).** Literature briefing mapped onto existing chapters and Construct families. Embodiment as coupling constraints. Cite-clean and bib intake done; no manuscript insert yet. Not v1 manuscript. Plan: [`drafts/plans/construct/robotics-embodied-v2.md`](../drafts/plans/construct/robotics-embodied-v2.md). Source: [`drafts/robotics-emboddied-cognition-and-tsa.md`](../drafts/robotics-emboddied-cognition-and-tsa.md).

  Reviewer bar (2026-08-21) — *concrete* integration requires a backtest-style **fail/refuse**, not denser definitions:

  > the formal apparatus … currently outruns what it can do. … The main vulnerability is not error but unearned weight … a well-organized restatement of the difficulty, plus a correct but small formal toolkit … not yet a contribution to solving it.

  **Later candidates** (after backtest stop; not backtest phases): H5 construction vs certification stop (same episode, two trees); H3/H4 wrong-vacuum / enforcement-collapse protocols. v1 homes if bar met: ch34, ch38, ch48, App. F — **not** a sixth intro claim. 2.0 homes: Part XI / companion per construct plan (Families A–D).

---

## Cite / Wait board

One queue; pick up when trigger fires.

- [ ] **Turner Reward≠OT follow-up post** — when full post appears; ch21 `% TODO[citation]:`.
- [x] **Humenansky field-news** — Card `field-news-humenansky-coordination-dec-2026`. Matched escalation, course correction, and monitoring to the dissent channel; consensus to Ch. 35; rules to Ch. 36; nested stack to the Krier card. No new concepts for the other mechanisms.
- [ ] **MacKinlay *Agency WTF*** — when published; bib + glossary homograph.
- [ ] **Chris Pang boundary ontology** — author call; ch06–07 or `open-problems.md`.
- [ ] **Citation review queue** — complete in-body cites; Part III ch12/ch13 thin; leftover keys from `2026-06-30-deep-research-top10-citations.md`; App C sector empirics (consent decrees, coordinated effects, incident reporting).
- [~] **Logical-induction markets (S).** ch48 WWCTV cites `garrabrant2017logical`; App F paragraph still open. Orthogonal to 2027 bridge-contract markets ([`drafts/plans/predictions/bridge-prediction-markets.md`](../drafts/plans/predictions/bridge-prediction-markets.md)).

---

## Site board

Card-notes triage **closed** 2026-08-17 — [`drafts/attic/site-card-notes-triage.md`](../drafts/attic/site-card-notes-triage.md). Shipped site items (guided tour read-next, predictions hub, online quiz base) → [Closed](#closed-one-liners--do-not-reopen).

- [ ] **Submit page notes to site (S).**
- [ ] **Standalone claims publishability review (S).** Cross-ref Outreach.
- [ ] **Add companion site to Substack (S).**
- [ ] **Book map: generate “Also on the site” from book order (S).**
- [ ] **Part hub cards (S).**
- [ ] **Chapter → demo back-links (M).** Demos are reachable only from `/demos/`; render a demo chip on `book/[id]` and chapter cards from `site/src/data/demos.json` (`chapterId` already present); `serve-demos.sh` lists 3 of 7.
- [ ] **`check:concepts` in CI (S).** `site/scripts/build-search-index.mjs --check` always fails because the JSON embeds `generatedAt`; drop the timestamp (also in `src/data/chapter-reading-graph.json`, which dirties the tree on every build), then add `npm --prefix site run check:concepts` to `scripts/check.sh`.
- [ ] **Predictions sync hygiene (S).** Draft Markets 19–21 extra appendix sections are expected (do not require YAML count match). Still: `marketStatus` enum is validated in sync; leftover TeX in cards now fails the sync.
- [ ] **Quiz — chapter-end blocks (S).** `/quiz/` shipped 2026-08-27; add optional `QuizBlock` on `book/[id]` pages (cards/essays only today).
- [ ] **Quiz distractors too easy (M).** Rewrite wrong options as concept near-misses; re-run blind solver (`site/src/content/quiz/BLIND_EVAL.md`) and length gate. Prior 211/211 pass predates four later questions.

---

## Outreach board

- [~] **Bridge prediction markets (M).** Working criteria [`drafts/predictions/bridge-prediction-market-criteria.md`](../drafts/predictions/bridge-prediction-market-criteria.md) (`0.4`); plans [`drafts/plans/predictions/bridge-prediction-markets.md`](../drafts/plans/predictions/bridge-prediction-markets.md) · [`prediction-interface.md`](../drafts/plans/predictions/prediction-interface.md) · [`assurance-risk-modelling.md`](../drafts/plans/predictions/assurance-risk-modelling.md). Phases 0–3 shipped (safety-case manifest, draft Markets 19–20, `/predictions/safety-case/` demo). Remaining: Phase 4 pilot/listing for 19–20, external funding submission, preset slots when artifacts resolve; Q1/Q2/Q6. Not LI.
- [ ] **Closest evidence → registry sketches (M).** Per catalog market, audit Appendix P “closest existing work” against current literature and in-repo experiments/backtests; map each to a wrap candidate (published artifact or frozen run) or gap to frozen bars. File viable wraps as **sketches** in [`ai-safety-claims`](https://github.com/aintelope/ai-safety-claims) (sketches need no outcome; one exists for Market 1). Plan: [`eval-registry-split.md`](../drafts/plans/predictions/eval-registry-split.md).
- [ ] **PRA scope-conditional parameters (S).** Event tree ([`lean_checked_bayesian_pra_event_tree.dot`](../drafts/plans/predictions/lean_checked_bayesian_pra_event_tree.dot)) now gates **`f_M,multi`** (Market 11 / MB7d, represented branch) and **`c_novel`** (Market 17 / U-17, consequence branch). Wire through: `metadata/safety-case-model.yml`; PRA `.dot` (`f_M,multi` from Market 11); [`assurance-risk-modelling.md`](../drafts/plans/predictions/assurance-risk-modelling.md) + App P prose; `site` demo (`safety-case-demo.ts`, synced JSON); extend \(q_{\mathrm{doom}}\) without double-counting \(\kappa\). **2026-12-09:** the site calculator reports \(P(\mathrm{doom}\mid ASI_i)\) from \(s, a, o, b\). Appendix P still describes only the false-accept update; leave that prose for a separate author pass.
- [~] **Standalone publish — anti-capture validity note (M).** Draft at [`papers/anti-capture-validity/`](../papers/anti-capture-validity/) (2026-09-23): validity condition, No-Bypass, separation certificate, Lean `MB4a` / `CompositePathBypass`, W-1 + W-4 instances, ends on Certification-Under-Manipulation. Next: author read; decide venue (LW/AF post vs arXiv note); optional second host before posting.
- [ ] **Standalone publish — Goodhart-as-selector instrument (M).** W-5/W-6/W-12/W-16 tables as the result; not yet drafted.
- [ ] **Standalone publish — agent-discovery / negative-results line (M).** UAD, embedded/lab sims, or negatives methodology piece.
- [ ] **Harmful agentic activity detection — funding card (S, author-gated).** Plan and card draft: [`drafts/plans/harmful-agency-detection.md`](../drafts/plans/harmful-agency-detection.md). Add the card after the author answers §10 (vehicle, placement relative to the observability platform card, cost, title).
- [ ] **Field coverage matrix v2 (M, 2.0).** Add columns **MB4b**, **MB7a**, **MB7b**, **MB7c**; retag `reference/field-agendas/data/evidence.yml`; sync `matrix.yml` + site. Preliminary findings table: [`drafts/plans/construct/embedded-v2.md`](../drafts/plans/construct/embedded-v2.md) § Coverage matrix v2. Field lane checklist: [`drafts/plans/field/field.md`](../drafts/plans/field/field.md).
- [ ] **Alignment Crux Map (M, field-mapping component).** Select work from the [original Crux Map plan](../drafts/plans/field/alignment-crux-map.md) against the [funded field-mapping scope](../site/src/content/cards/funding/ai-safety-field-mapping.md); the component has no separate ask.
- [ ] **LW wiki tag remaining splices / Iliad canon lessons (S each, unscheduled).** Catalog [`lw-wiki-tags.md`](../drafts/plans/outreach/lw-wiki-tags.md) (corrigibility + embedded agency already live; remaining rows one-clause); [`iliad-communal-canon.md`](../drafts/plans/outreach/iliad-communal-canon.md).
- [ ] **Pairwise researcher-interest matching — Bubble Connector (M+).** Details TBD.
- [ ] **Sherwood Moore — Q2 connection exemplars (S–M, outreach).** From [`knowledge-import/SherwoodMoore/sherwood/`](../knowledge-import/SherwoodMoore/sherwood/) (`2026-12-07_sherwood_SUMMARY.md` Q2): draft labeled examples of **useful / misleading / missed** research connections for bubble-agent eval case design (Observatory axis vs bridge map, Hanson crosswalk vs folk lens, blinding leaks, homographs, empty field cells, withheld negatives). Target artifact: `drafts/outreach/sherwood-q2-connection-examples.md` for Thu 10 Dec discussion with Antonia; **do not** copy into `knowledge-export/tsa/` or republish import text without Sherwood’s permission. Optional tie-in: map patterns to Inspect dataset/scorer fields without committing TSA to Inspect as host stack.

---

## Housekeeping board

- [ ] **Manuscript directory layout (L).** Add a top-level `manuscript/` folder and move the LaTeX book trees into it: `book.tex`, `chapters/`, `appendices/`, `frontmatter/`, `references/`, `figures/`, and generated-input home `tables/` (build artifacts may stay gitignored under the new root). Update `build.sh`, `make check`, site chapter sync, edit-attribution hooks (`scripts/hooks/edit_attr.py`, `declare_edits.py`), CI, and path docs (`AGENTS.md`, `docs/BUILD.md`, `docs/MANUSCRIPT.md`). Keep `metadata/book.yml` and manuscript ledgers at repo root unless a follow-on pass consolidates `metadata/`. Verify `./build.sh` and `make check`.

- [ ] **Chapter gaps from registry contracts (S, author review).** G1–G7 and F1–F4 applied 2026-10-06/07. Review chapter edits, then delete [`chapter-gaps-from-contracts.md`](../drafts/plans/attic/chapter-gaps-from-contracts.md) and this item.

- [ ] **Claims-ledger bare-number chapters (S).** Follow-up to 2026-09-23 ch46 pass — re-check other claim blocks' bare-number `Chapter(s)` lines in `claims-ledger.md` ([`ch46-corrections.md`](../drafts/project/ch46-corrections.md) is the audit trail).
- [ ] **Review author corpus for manuscript inclusion (M).** Scan remaining Gunnar LessWrong posts and comments in [`data/lesswrong/gunnar_zarncke_lw_content.json`](../data/lesswrong/gunnar_zarncke_lw_content.json) for `{GZ}` blocks where a chapter still paraphrases or a missing aspect needs cover. Rules and first pass: [`2026-09-29-lw-prose-into-chapters.md`](../drafts/conversation-summaries/archive/2026-09/2026-09-29-lw-prose-into-chapters.md); record transfers in [`author-provenance.jsonl`](../drafts/project/self-audit/edit-attribution/author-provenance.jsonl). Next candidate: **Senexism (2014)** (successor chapters). Skip model-assisted or paste-heavy pieces (Invisible Hand, AI Safety Interventions, Thou Art Rainbow, Löbian ChatGPT bulk, etc.).
- [ ] **TSA on itself (M, plan).** [`drafts/plans/tsa-on-itself.md`](../drafts/plans/tsa-on-itself.md): §3.12/§3.13 tooling is in-tree (`make hooks`, `make snap-start` / `snap-end`). Git hooks installed 2026-09-29. Remaining: freeze thresholds, verify user-denial capture (see `2026-09-29-edit-attribution-corrections.md`), other instruments. Edit ledger counts book + process trees (§1.1); authorship bars are manuscript-only, derived per touched span on commit.
- [ ] **Audit-telemetry placement (S, author decision).** [`drafts/plans/backtest/audit-telemetry.md`](../drafts/plans/backtest/audit-telemetry.md): promote to a `docs/METHODOLOGY.md` instrumentation note, a backtest v2 host-export requirement, or Construct Family C — or attic.
- [ ] **Componentwise CCI preservation (M, deferred).** Chapter gates now use the vector certificate; preservation and dynamics sites (ch10, ch25, ch30, ch31, ch34, ch40, ch41) still compare the scalar projection, covered by one general statement in ch26 §Scalar projection. Restate them per coordinate and change Lean `CCIPreserved` (scalar-monotone `cci_monotone` in `Successors.lean`) to match; this changes what successor audits check. Site list: [`drafts/plans/spine/cci-vector-promotion.md`](../drafts/plans/spine/cci-vector-promotion.md).
- [ ] **Frame, disclosure, and parenting results into the manuscript (M, optional).** Turner/Soares integration is applied ([`drafts/plans/attic/turner-soares-integration.md`](../drafts/plans/attic/turner-soares-integration.md), awaiting author review). Not yet in the book:
  - `FrameDisclosure` (report reward beats use at any detection rate; matched amnesty keeps deterrence; sealed confession; limits) → ch27 §Goodharting the Correction Channel and the Claim 5 evidence list;
  - the parenting translation ([`drafts/parenting-alignment-translation.md`](../drafts/parenting-alignment-translation.md)) → ch09 next to §The Infant plus Caregiver, ch27 (positive opposite, mild consistent consequences), ch29 (contest vs coercion cycle);
  - the bare vs record state reading ([`drafts/state-utility-in-practice.md`](../drafts/state-utility-in-practice.md)) beyond the ch21 paragraph.
  Needs bib entries: Kaplow & Shavell 1994, OpenAI confessions 2025, and the parenting sources. Calibrate to proof / counterexample / bridge per AGENTS.md. Related Lean step, deferred until coordinates are measured: [`drafts/plans/spine/corrector-cci-vector.md`](../drafts/plans/spine/corrector-cci-vector.md).
- [ ] **WWCTV → chokepoint forward refs (S, optional — may drop).** Per-chapter WWCTV boxes could forward-link to `SharedInstrumentHypothesis` / measurability steerability chokepoint ([`formal/AlignmentProofSpine/Chokepoint.lean`](../formal/AlignmentProofSpine/Chokepoint.lean)). Was Voice checklist item; not required for v1.
- [ ] **Authorship bars — companion site (M).** PDF: `\authbar` on frontmatter, all 48 chapters, and wired appendices. **Site (partial):** section/subsection heading chips synced from `\authbar` keys (`AI` / `GZ+AI` / `GZ`); toggled via Notes panel button (`localStorage`). Still open: image prompts `{AI}`; optional reader legend.

- [ ] **Authorship bars — pagination parity (M, optional).** Per-section mdframed wrappers add ~+30 pp vs unmarked build (1412 → ~1442 after tuning `\Needspace` to frontmatter-only). Accept for now; revisit with margin-overlay approach (bars without boxing text) if page count must match baseline.

- [ ] **Authbar `{AI}` voice pass (M–L).** Run a frontier model chapter-by-chapter over all `\authbar{AI}` spans (and `{GZ+AI}` where the AI share needs tightening); improve register, rhythm, and plain-first clarity to match `context/writing-style-gunnar.md` and front-door policy (`INSTRUCTIONS.md` §2). Do not rewrite `{GZ}`-only blocks. Use edit-attribution hooks; author review before merge.

- [ ] **`\symbolref` leftovers (S).** RiskGap and unlabeled blocks. Log: `2026-08-05-symboldef-macro.md`.
- [ ] **Eq-chain / informal reading DAG (S).** C12 basin operationalization (ch38); `chapter-informal-edges.yml`; `p_\theta` vs MI `\theta`. `drafts/editorial/editorial-guidance-eq-chain-placement.md`.
- [ ] **Consider claims/assumptions ledger automation (S).** Decide YAML source vs manual.
- [ ] **Review U-shaped coordination claim (S).** ch11/ch13 conjectural until downgrade or evidence.
- [~] **ch35 inferential coupling / acausal trade (research).** Drafted; threshold calibration and probe-local coordination open.
- [ ] **Inferential-coupling threshold calibration (research).** ch35 \(\tau_{\mathrm{ac}}\); calibration deferred to ch43/ch44.
- [~] **Probe-local inferential coordination (research).** Bounded 2026-09-23: ch39 §cumulative-evidence states the episode floor \(k \gtrsim \log(1/\alpha)/\delta^{2}\); ch35 WWCTV points to it; residual (does sub-floor coordination carry deployment leverage?) is in `metadata/open-problems.md` and App G.
- [~] **Notation reconciliation (S).** No ⟳ rows remain in `metadata/notation.md` (legend only); remaining: C12 basins → also [`spine.md`](../drafts/plans/spine/spine.md) P3; confirm `C_H` vs `C^H_t`; home-chapter columns re-derived 2026-09-23.
- [~] **Update-operator ontology audit (M).** Partial 2026-06-28 envelope refactor.
- [~] **Terminology demotion follow-through (M).** `drafts/editorial/glossary-term-audit.md`, `drafts/editorial/glossary-prose-pass/THIN.md`.
- [~] **Narrative voice consistency (S).** Optional; wire `check_voice.py` into `make check` if desired.
- [ ] **Part-opener illustrations (S).**
- [ ] **Optional: LaTeX PDF CI build test (S).** `.github/workflows/book-pdf.yml`; compile gate only.

---

## Experiments / demos

- [ ] **Continuity & drift study** — `drafts/continuity-drift-study/`. Precision catalog **366/366** logged (`phase1/precision/results.tsv`; usable 260). Gate remaining packets (other fact/episode logs, judge); holdout / Phase 2. Do not deploy `packets/bundle-*.md`.

Major graded-lab backlog: [`experiments/graded-lab-simulation/REPRODUCTION.md`](../experiments/graded-lab-simulation/REPRODUCTION.md) — not itemized here. **PLAN v3 line closed** 2026-07-18 (GL-78); active graded-lab program is [`PLAN_v4.md`](../experiments/graded-lab-simulation/PLAN_v4.md).

- [ ] **ch10 alignment-faking experiment line (M).** (moved from Site board)
- [ ] **Graded-lab (post-v3 closure) — audit vocabulary drift (M).** Align graded-lab / backtest / site outcome and detector vocabulary where drift confuses readers (see `drafts/project/consistency-review-2026-09-22.md` §0 on W-11); not PLAN v3 engineering — v3 is closed (GL-78).
- [ ] **Graded-lab (post-v3 closure) — review Q1 failure cascade from v1 freeze (S).** One doc pass: GL-76 go-gate null → V2-5/V2-6 descoped; v3 goal met and line closed GL-78; successor is PLAN v4 per-bridge rigs (`FINDINGS.md` GL-78, `PLAN_v4.md`).
- [ ] **Review SOO relation to book adversarial scenarios (S).** `drafts/benchmarks/soo-benchmark-scenarios-from-book.md`.
- [ ] **D3 selection-ecology toy demo (M).** lab-sim G-36/G-37; `demos/ch08-selection-ecology/` candidate.

CIRIS composite / boundary_decouple: **Backtest H1** — charter in sibling `ciris/review/`; [`experiments/TODO.md`](../experiments/TODO.md).

---

## Closed (one-liners — do not reopen)

Narratives in git / `drafts/conversation-summaries/`. Plans in `drafts/attic/`.

- [x] Voice lane (2026-09-07) · Problem-axis incorporation (2026-09-01) · Field spring-map demo (2026-09-18) · Spec-sheet page (2026-09-02) · Krym architecture revision · MB6b∨MB8 prose retirement · Field v2 hub · Field matrix bridge nouns (2026-08-02) · Consciousness/MB3 extension · Six-claims spine · Pivotal act BIG REVIEW · Chapter splits/renumber · App B core sync · Translation spine Ph.1–2 · Epistemic markers · Frontmatter gaps · Native Debate/ELK matching · Guard axiom budget · Clickable badges · Duplicate LaTeX labels / hyperref `page.i` fix · **`zarncke2026embedded-value-formation` manuscript wiring** — closed 2026-09-07: paper unpublished; ch15/ch45 + graded-lab Phase 3b suffice; no `\autocite`
- [x] **2026-09-23 consistency batch** — ch46 ref corrections ([`ch46-corrections.md`](../drafts/project/ch46-corrections.md)); manuscript `% TODO` resolutions ([`consistency-review-2026-09-22.md`](../drafts/project/consistency-review-2026-09-22.md) §0.1); backtest outcome vocabulary (`fail|pass|refuse|null|structure_stop` + M2 freeze-hash); ch42 eight-layer checklist wording; perturbation-recognition crux in App G §`sec:master-crux` (U-03/U-14). Log: [`2026-09-23-consistency-decisions.md`](../drafts/conversation-summaries/archive/2026-09/2026-09-23-consistency-decisions.md).
- [x] **Site — guided tour read-next** — `/paths/` continue from last book chapter (2026-08+).
- [x] **Site — predictions hub** — `/predictions/` + cards; plan [`prediction-interface.md`](../drafts/plans/predictions/prediction-interface.md) (2026-09-19+).
- [x] **Site — online quiz** — `/quiz/` bank + `make check` gates (2026-08-27); see open **Quiz — chapter-end blocks** for residual.

---

## Leave local (do not centralize here)

- Per-chapter `% TODO(deep-research):`, `% TODO[citation]:`, `% TODO[formalize]:`, `% TODO[open-crux]:` in chapter `.tex`.
- All `[STUB]` placeholders until chapter integrated.
- `drafts/chapter-notes/*.tex` deferred notes.
