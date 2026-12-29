# Agent handoff (conversation summaries)

**Read this first** when resuming work, then skim recent session logs in [INDEX.md](INDEX.md). Also `metadata/book.yml` and **`metadata/TODO.md`** (canonical work map). [RECOVERY.md](RECOVERY.md) lists only logs **pruned** because a later session superseded them.

Last updated: 2026-12-29 (METR December cites in Chapters 30, 39, and 42).

---

## Open work

**Field coverage matrix v2 (planned):** Add columns MB4b, MB7a–c and retag `evidence.yml`; findings table in [`embedded-v2.md`](../plans/construct/embedded-v2.md). Tracked in `metadata/TODO.md`.

**Correction integrity grain (author review):** Lean, calculator, and manuscript calibration drafted. `CorrectionIntegrity` is a per-system `def`; `MB4a` is a theorem; population integrity and basin recovery are in `Population.lean`. Calculator Case passes product: Markets 4 and 5 and Markets 7 and 16 as separate factors; Goodhart members each scope-gated with shared σ then multiplied. No route-dependence control. Next: author review of the manuscript. [`correction-integrity-grain.md`](../plans/spine/correction-integrity-grain.md). Log: `2026-12-22-correction-integrity-grain.md`; calculator expand: `2026-12-24-safety-case-factor-expand.md`.

**Bridge restructure (reviewed):** Author reviewed the edits. Implemented. Certification uses `MB7a`–`MB7c` and `MB9`; `MB4b` (path coverage) is a hypothesis; every `Evidence.lean` warrant names an owning bridge; `MB7d` serves the population claim. The hidden-route bound is the audit result (`HiddenBIQBoundedSys` unfolds to it), not a certificate. Global `MB*` axioms stay. Rules: [`docs/BRIDGES.md`](../../docs/BRIDGES.md). [`bridge-restructure.md`](../plans/spine/bridge-restructure.md). Log: `2026-12-22-bridge-restructure.md`.

**Decision boundary / capability ceiling (follow-up only):** Parts A and B shipped (`2026-12-15-decision-boundary-ceiling.md`). **Expectation 3** and host \(\kappa^*\) still open — [`decision-boundary-and-capability-ceiling.md`](../plans/spine/decision-boundary-and-capability-ceiling.md). Plan-only log: `2026-12-15-decision-boundary-plan.md` (closed).

**Knowledge export:** Next pulse: rewrite `knowledge-export/tsa/SUMMARY.md` in place; append `CHANGELOG.md` when readers should notice a change. Connector vendored `940b934df3` (SUMMARY+CHANGELOG layout).

**Sherwood Moore Q2 exemplars (outreach):** Labeled useful/misleading/missed connection cases for bubble eval — `metadata/TODO.md`; target `drafts/outreach/sherwood-q2-connection-examples.md` before Thu 10 Dec discussion (optional).

**Hanson abstractions evaluation card:** Enforced blind pool complete (`21cc7c1211`); draft card prose updated for n=3 and v2 construction link (`2026-12-08-hanson-draft-card-three-runs.md`). **Next:** human pass on high-spread rows; lift `status: draft` when ready.

**Growth / integration regimes (v2 variant, author decisions):** Classify construction parts by regime before Families B/E; optional organic family and integration backtests. [`growth-integration-v2.md`](../plans/construct/growth-integration-v2.md). Log: `2026-12-07-growth-integration-v2.md`.

**Robotics / embodied cognition (2.0 plan, author decisions):** Literature briefing mapped onto existing chapters and Construct families. Embodiment as coupling constraints. Cite-clean and bib intake done; no manuscript insert yet. Not v1. Author note: short-term aintelope funding via robot maintenance constraints, not benchmaxing; dual use unchanged. Plan now cites Anthropic Legate-Yang & Massenkoff (2026-09-30) robot exposure index (E0–E3 environment tiers; plan-only, not bibbed). [`robotics-embodied-v2.md`](../plans/construct/robotics-embodied-v2.md). Log: `2026-12-29-anthropic-robot-exposure-plan-ref.md`; cite-clean: [`archive/2026-12/2026-12-21-robotics-embodied-v2-plan.md`](archive/2026-12/2026-12-21-robotics-embodied-v2-plan.md).

**Harmful agentic activity detection (plan, author decisions open):** Production detection of agent units and harm indicators from operator logs, for regulators who do not take the provider's roster. EU AI Safety Tools tender as the adjacent purchase that is not yet this shape. Funding card drafted in the plan, not added. Next: author answers plan §10. [`harmful-agency-detection.md`](../plans/harmful-agency-detection.md). Log: `2026-12-05-harmful-agency-detection-plan.md`.

**Steering-structure detection (sketch, not scheduled):** Who steers an agent in an incident — observational fingerprints, interventions, sim/backtest, deferred. [`steering-structure.md`](../plans/steering-structure.md). First step named there: frozen GH Archive fingerprint backtest. Log: `2026-12-04-steering-structure-plan.md`.

**V2 bridge dynamics (open question only):** How much harder a neighbor becomes when one bridge is partly worse — example, MB1 less precise by a stated amount, MB7 harder by how much. Not an experiment yet. [`embedded-v2.md`](../plans/construct/embedded-v2.md) § Open question. Log: `2026-12-03-bridge-dynamics-question.md`.

**§3.16 stop (Nov packet):** Human pass on `chapters/ch15-values-compressed-control.tex` (author scored 3/4 priority labels; E1 miss). Log: `2026-11-02-self-audit-instruments.md`.

**CIRIS field catalog (Eric PR):** Inbound [#3](https://github.com/GunnarZarncke/towards-asi-alignment/pull/3) (`emooreatx:ciris-rc8-update`) not merged as-is. TSA editorial on `origin/ciris-rc8-review` (`525d5e572`); reverse PR to Eric’s branch sent 2026-10-14. Blocked on Eric merge/reply; then merge to `main` and `cd site && npm run sync:field-agendas`. Log: `2026-10-14-ciris-rc8-pr-editorial.md`.

**Canonical list:** [`metadata/TODO.md`](../../metadata/TODO.md) — lanes, boards, sizes, gates. Do not duplicate here.

**Active lanes:** [`backtest.md`](../plans/backtest/backtest.md) · [`field.md`](../plans/field/field.md) · [`spine.md`](../plans/spine/spine.md) · [`construct.md`](../plans/construct/construct.md) · [`claim-extract.md`](../plans/claim-extract/claim-extract.md) — checklists in each file. Claim-extract: **Ch. 1** stopping rule and **Ch. 7** discovery score shipped in prose; **Ch. 7** `jsonl` still optional. Ch. 5 when author asks. Logs: `2026-10-16-ch01-claim-extract.md`, `2026-10-20-ch01-claim-extract-author-decisions.md`, `2026-12-15-decision-boundary-ceiling.md`. 2.0 coupled-system reading: [`embedded-v2.md`](../plans/construct/embedded-v2.md). Bridge rules: [`docs/BRIDGES.md`](../../docs/BRIDGES.md). Front-door vocabulary policy in `INSTRUCTIONS.md` §2 (Voice lane closed; plan in `drafts/attic/voice-plan.md`). Bridge 2027 markets: [`bridge-prediction-markets.md`](../plans/predictions/bridge-prediction-markets.md) (`0.4`) · [`prediction-interface.md`](../plans/predictions/prediction-interface.md) · [`assurance-risk-modelling.md`](../plans/predictions/assurance-risk-modelling.md) (Phase 3 shipped; three-way YES/NO/OTHER; **next:** [`eval-registry-split.md`](../plans/predictions/eval-registry-split.md) — catalog 1–13 & 15–18 point to versioned registry pages; `snapshotTag: snapshot-0` pinned (claims repo `3563a88`); Market 14 full box; Markets 19–21 full appendix boxes until Phase 4; **next:** Metaculus listing, independent host transfer, Zenodo; workbench `aintelope/ai-safety-claims-workbench`); then Phase 4.

Closed 2026-08-17–18 work: **Compressed history (Aug 2026)** and `drafts/attic/`.

**Field spec sheet:** marks in `product-comparison.yml` are a first pass — Gunnar may edit scores/`because` lines; regenerate with `cd site && npm run sync:product-comparison`.

---

## Recently shipped

**2026-12-29:** **METR December cites in Chapters 30, 39, and 42** — Manuscript cites the December control and alignment assessments as late-2026 field evidence. Not MB11, MB7b, or SuccessorSafe discharge. PDF rebuild deferred. Log: `2026-12-29-metr-manuscript-cites-ch30-39-42.md`.

**2026-12-29:** **Market Field evidence source folds** — Market cards keep the Field evidence heading, intro, and Sources line visible; Rhode Island and METR quote blocks fold closed by default. Log: `2026-12-29-market-field-evidence-folds.md`.

**2026-12-29:** **Del Monte semantic erosion in Chapter 3** — Coding-assistant identifier drift cited as current-tool silent-gap evidence for grounding viability; not MB9 discharge. Log: `2026-12-29-delmonte-semantic-erosion-ch03.md`.

**2026-12-29:** **METR findings on market field evidence** — Markets 1, 4, 5, 6, 8, 9, 10, 12, 13, 14, and 18 now carry quoted METR Anthropic assessment excerpts under Field evidence. Not qualifying attempts. Log: `2026-12-29-metr-market-field-evidence.md`.

**2026-12-29:** **Anthropic robot exposure on robotics plan** — `drafts/plans/construct/robotics-embodied-v2.md` § External reference (E0–E3 tiers, labor/cost headline numbers, HuggingFace data link); not bibbed. Log: `2026-12-29-anthropic-robot-exposure-plan-ref.md`.

**2026-12-29:** **LW P(doom) subproblems post in context** — Extract `context/extracts/instead-of-p-doom-predict-ai-safety-subproblems.md`; indexed in `lw-references.md` and `source-canon.md`. Shipped `9f55cdd323`. Log: `2026-12-29-lw-pdoom-subproblems-context.md`.

**2026-12-24:** **Safety-case Market 14 complement** — Deploy without case market copy writes 1 − YES (binding criteria vs deploy without passing case); `complement` flag on `MarketCopyRow`. Log: `2026-12-24-safety-case-market-14-complement.md`.

**2026-12-24:** **Safety-case factor expand** — Case passes product lists Markets 4/5 and 7/16 as separate factors; Goodhart scope gates each member. Log: `2026-12-24-safety-case-factor-expand.md`.

**2026-12-23:** **METR Anthropic control assessment** — Shipped `5490abc0f4`: field-news card `field-news-metr-anthropic-control-assessment-dec-2026`. Author revised title, hook, and body. Parallel alignment assessment linked only. Log: `2026-12-23-metr-anthropic-control-assessment.md`.

**2026-12-22:** **Bridge guidance** — Shipped `ba0291c8bb`: live practice [`docs/BRIDGES.md`](../../docs/BRIDGES.md); attic sources deprecated as instructions. Log: `2026-12-22-bridge-guidance.md` (uncommitted).

**2026-12-22:** **Correction integrity grain** — `CorrectionIntegrity` defined from the measured-path certificate; `MB4a` a theorem; certification takes integrity as direct evidence; `Population.lean` adds invariance, recovery, bad-basin witness, and deployment link. Calculator AND for Markets 4 and 5; scoped Goodhart Selection from Markets 7 and 16. Manuscript calibration drafted for author review. Log: `2026-12-22-correction-integrity-grain.md`.

**2026-12-22:** **MB4a on Spine III diagram** — Dashed `MB4a` bridge node beside `MB4` in `03-correction-successors.dot`; edges to P24 (ValidRef/CCI validity) and FSHUT (CI ⇒ channel ⇒ shutdown); PNG regenerated. Log: `2026-12-22-lean-spine-mb4a-diagram.md`.

**2026-12-22:** **Safety-case deadline inspector copy** — Hand-written `deadlineNote` per component/OR member/scope row in `metadata/safety-case-model.yml`; site calculator reads it for deadline `p` sliders (not expand-button tooltips). Log: `2026-12-22-safety-case-deadline-notes.md`.

**2026-12-22:** **Predictions v2 pending citations** — Seven internal keys in `drafts/predictions/v2/pending-citation-keys.bib`; derivation under `drafts/predictions/v2/`; citation check loads pending bib; `global-nocite` scans manuscript `.tex` only. Log: `2026-12-22-predictions-v2-pending-citations.md`.

**2026-12-22:** **Safety-case calculator and Appendix H assurance layer** — Relative accept rates `A_R`/`A_U`; doom-despite-case UI derivation only; result-line figure presets (Yudkowsky, Christiano, Optimists); substantive notes for `P(D|¬F,E)` and `κ`; no unpublished market names in calculator copy. Log: `2026-12-21-safety-case-sr-su-derivation.md`.

**2026-12-21:** **Robotics / embodied cognition cite-clean** — Tokens stripped; selected references verified; bib keys and `\bibsummary` lines added; no manuscript insert. Log: [`archive/2026-12/2026-12-21-robotics-embodied-v2-plan.md`](archive/2026-12/2026-12-21-robotics-embodied-v2-plan.md).

**2026-12-21:** **Robotics / embodied cognition 2.0 plan** — Coupling-constraint briefing mapped onto existing chapters; cite-clean first; not v1. Log: [`archive/2026-12/2026-12-21-robotics-embodied-v2-plan.md`](archive/2026-12/2026-12-21-robotics-embodied-v2-plan.md).

**2026-12-21:** **Latent agency in Ch. 7** — Witkowski et al. quasi-agent hypothesis cited under Wrong Scale as a smaller-than-chatbot candidate. Log: `2026-12-21-latent-agency-ch07.md`.

**2026-12-18:** **serve-site watch-sync** — Dev `./serve-site.sh` re-runs incremental `npm run sync` on metadata edits (`--no-watch-sync` to disable). Log: `2026-12-18-serve-site-watch-sync.md`.

**2026-12-21:** **RI declarations field news polish** — Linked market headings, HTML anchors, narrow meme, Markets 14/18 sections; regen meme with quoted duct-tape line. Log: [`archive/2026-12/2026-12-21-ri-declarations-news-polish.md`](archive/2026-12/2026-12-21-ri-declarations-news-polish.md).

**2026-12-18:** **Rhode Island declarations field news** — `field-news-ri-declarations-dec-2026` with per-market testimony, TSA quotes, expectation/reality meme; extract `context/extracts/ri-openai-declarations-by-subproblem.md`. Logs: `2026-12-18-ri-declarations-by-subproblem.md`, `2026-12-18-ri-declarations-news-cards.md`.

**2026-12-18:** **RI testimony on prediction market cards** — `metadata/predictions/ri-lab-testimony/` merged into Appendix P market cards via `sync-predictions.mjs`. Log: `2026-12-18-ri-prediction-market-testimony.md`.

**2026-12-17:** **P(doom | ASI_i) calculator scope** — Dropped scenario A/B mix and population-level Market 7 + correction-supporting-basin OR from the single-system UI; manifest comments document re-enable for multi-ASI aggregation. Log: `2026-12-17-safety-case-calculator-scope.md`.

**2026-12-16:** **Resolution agent-foundations evidence** — Agenda card cites the 16 Dec threads note. Catalog: condensation (189, MB2), corrigibility-basin critique (190, MB4/MB6). Factored spaces (191) and Cartesian frames (192) on the MIRI row. Trust theorems and social norms have no paper; MB7d stays empty. Log: `2026-12-16-resolution-agent-foundations.md`.

**2026-12-16:** **Humenansky coordination news** — Quote card `field-news-humenansky-coordination-dec-2026`. Dissent channel, Ch. 35, Ch. 36, Krier card. Distracted-boyfriend meme not used. Log: `2026-12-16-humenansky-field-news.md`.

**2026-12-16:** **Dissent channel** — Canonical home `sec:dissent-channel` (Ch. 25), glossary, site card. Contest / whistleblowing / training flag are instances of one recorded route. Lean theorem names unchanged. Hirschman is an analogy only. Log: `2026-12-16-dissent-channel.md`.

**2026-12-16:** **Distributional AGI Safety (Tomasev et al.)** — Patchwork recognition criteria as prior spec vs Appendix P Market 1; governor capture in Ch. 13; field evidence #188 on Google DeepMind MB1. Log: `2026-12-16-distributional-agi-tomasev.md`.

**2026-12-16:** **rogue-discovery hackathon closed (sibling repo)** — Phases 1–4, prereg, frozen `steering-gap-v1.0.0` run; deliverable [ground-truth report](https://github.com/GunnarZarncke/rogue-discovery/blob/main/docs/Finding%20real-world%20ground%20truth%20for%20harmful%20AI%20agent%20activity.md). **No Apart submission.** Host log: `2026-12-13-rogue-discovery-weekend-plan.md`.

**2026-12-16:** **P(doom | ASI_i) calculator** — Legible factor product, joint false-accept derivation, market copy, localStorage; scope and route formulas explicit; Hidden-route bound on adversarial only. Log: `2026-12-16-safety-case-factor-expand.md`.

**2026-12-16:** **Incremental site sync** — `./serve-site.sh` / `npm run sync` skip generate and sync steps whose inputs are unchanged, including the Lean-spine parse. `STEP_STAMP_FORCE=1` rebuilds. Log: `2026-12-16-serve-site-step-stamps.md`.

**2026-12-15:** **TSA knowledge pulse published** — [knowledge-tsa](https://github.com/GunnarZarncke/knowledge-tsa) `1d65c45304`; host `31ff582b5e`. `SUMMARY.md` + `CHANGELOG.md` layout; connector template `940b934df3`. Log: `2026-12-15-bubble-export-publish.md`.

**2026-12-15:** **Corrigibility concept card** — `/cards/concept/corrigibility/` is the plain-language entry (primary/secondary aspects, LW tag tags, funding link). MB4 retitled with scope note to the concept card. Log: `2026-12-15-corrigibility-concept-card.md`.

**2026-12-15:** **Decision boundary and capability ceiling** — `BoundaryDecision.lean` separates observational agreement from control and discovery score from the failure-changing enlargement. `AdversariallyVerifiableThrough` is the ceiling; pointwise is not downward closed; growth is not required. Expectation 3 still open. Log: `2026-12-15-decision-boundary-ceiling.md`.

**2026-12-15:** **W-6 in Chapter 34** — Arena Elo × MASK honesty (n=24; honesty −0.105, accuracy +0.811) sits beside the GL-85 selectable-Goodhart null. Cross-section only. Log: `2026-12-15-ch34-w6.md`.

**2026-12-15:** **Field-news quote fixes** — Anthropic risk report: intro boundary claim links to frontmatter; Ch. 42 thesis closing matches manuscript. Ban ASI card: Ch. 42 deployment list matches `ch42-safety-case.tex`. Log: `2026-12-15-field-news-quote-fixes.md`.

**2026-12-15:** **MB10 audit calibration** — A green checklist and arbitrary cost functions no longer imply a true-harm bound. Transition-specific bounds required; shared records and unseen faults modeled in `SignatureAudit.lean`. Real calibration and MB10 remain open. Log: `2026-12-15-successor-audit-calibration.md`.

**2026-12-14:** **Divided authority on the criteria graph** — Guarantees node. Specializes robust invariance (unit control), composes with the non-compensatory ban as the forbidden set, rigid conflict with correction when the correcting step is a coalition move. No edge to control or selection. Layout stub and the invisible Guarantees–Warrants edges are removed; on graph a, Warrants sits above Guarantees. Graph b keeps an undrawn rank edge from state to the fixed-rate sum. Log: `2026-12-14-divided-authority-graph.md`.

**2026-12-14:** **Krier field-news meme + OG preview gate** — Distracted boyfriend (`AI labs` / `RSI` / `deploy control`); `make check` runs `check-field-news-og-preview.mjs` so newest news must resolve a public preview before `build:og-images`. Log: `2026-12-14-krier-meme-og-check.md`.

**2026-12-13:** **Limited-information-gain paper** — Spin-out *The Information-Limited Gain of Adaptive AI Control* in `papers/limited-information-gain/` (biblatex, `build.sh`, frozen PDF). Log: `2026-12-13-limited-information-gain-paper.md`.

**2026-12-13:** **TSA-on-itself edit attribution** — §3.12 hooks and ledger track process trees (agent instructions, `drafts/plans/`, `knowledge-export/`, `drafts/conversation-summaries/`); auth bars manuscript-only. Log: `2026-12-09-tsa-on-itself-process-sources.md`.

**2026-12-13:** **Florian bubble-dev — not imported** — Tried `kx import`, reverted; unpushed `236d037bf6` dropped. [FlorianDietz/knowledge-bubble-dev](https://github.com/FlorianDietz/knowledge-bubble-dev) noted in `SYNTHESIS.md` only; connector work stays on the template. Log: `2026-12-13-florian-bubble-dev-session.md`.

**2026-12-10:** **CIRIS markets-view pointers** — Explorer linked from the CIRIS card, claims-registry card, predictions draft, and Market 4 authbar. Stakes stay unscored and off the forecasts. Log: `2026-12-10-ciris-markets-view-pointers.md`.

**2026-12-09:** **Predictions post transcript edit** — `drafts/predictions-post.md` uses interview extracts and short joins. Unspoken derivation and remaining evidence gaps are tagged; current TSA graph, catalog and calculator are linked. Log: `2026-12-09-predictions-post-transcript-edit.md`.

**2026-12-09:** **P(doom | ASI_i) calculator** — `/predictions/safety-case/` opens at a small s (adoption and transfer applied). Correction and the basin are dependence mixes. Market 10 and Market 15 multiply s; Markets 9, 13, and 18 do not. YES shares and the Yudkowsky and Christiano figures copy in as illustration. Appendix P prose unchanged. Log: `2026-12-09-pdoom-asi-i.md`.

**2026-12-09:** **P(doom | ASI_i) derivation** — \(s, a, o, b\) decomposition and Bayes-factor update drafted before the transcript edit; no standalone note. Log: `2026-12-09-pdoom-asi-i-post.md`.

**2026-12-08:** **Related repos in feed only** — Generator no longer patches frozen `2026-11-26` SUMMARY; sibling tables live in `knowledge-export/tsa/_related-repos-table.md` (`index.md` links). Log: `2026-12-08-related-repos-feed-only.md`.

**2026-12-08:** **Bubble connector `b9189be`** — Publication-pair docs, agent sensitivity rules, Draft epistemic fork in `SYNTHESIS.md`; `kx_test` passed. Log: `2026-12-08-sherwood-import-bubble-upgrade.md`.

**2026-12-08:** **Knowledge export draft pulse** — `2026-12-08_tsa_*` pair; site-linked field-bets table (`e1d3e81acf`). Log: `2026-12-08-knowledge-export-draft-pulse.md`.

**2026-12-08:** **Sherwood Moore bubble import** — `knowledge-import/SherwoodMoore/sherwood` from [SherwoodMoore/knowledge](https://github.com/SherwoodMoore/knowledge); `SYNTHESIS.md` map. Log: `2026-12-08-sherwood-knowledge-import.md`.

**2026-12-08:** **Hanson draft card (three runs)** — Card copy and reruns JSON `complete_runs` catalog; growth-integration v2 link for construction lenses. Log: `2026-12-08-hanson-draft-card-three-runs.md`.

**2026-12-07:** **Hanson enforced blind reruns** — claude / gpt / gemini 59×59 merged; site pool n=3 (`21cc7c1211`). Log: `2026-12-07-hanson-enforced-blind.md` (updated same session).

**2026-12-07:** **Site sortable tables** — Opt-in `sortable-tables.js` on bridge crosswalk, projections, experiment ledgers, and related easy tables (commit `a5443bc4da`).

**2026-12-07:** **Sandboxed MCP caching** — Prompt-cache metadata, Claude/OpenRouter resume, OpenAI Responses tool loop for `gpt-6.*`; Hanson blind runner + `reference/blind-packets/`; coverage reference and partial enforced reruns; draft **Hanson abstractions evaluation** card with synced score table. Logs: `2026-12-06-hanson-abstractions-coverage.md`, `2026-12-07-draft-card-status.md`, `2026-12-07-hanson-enforced-blind.md`.

**2026-12-07:** **Funding award scope** — Field mapping is the umbrella and the Crux Map is one component; the corrigibility award covers the protocol freeze only. Log: `2026-12-07-funding-award-scope.md`.

**2026-12-07:** **Prediction funding** — Independent claims-registry host grant; evaluation program depends on it (markets 1, 4, 15); spine-ordered public tournament series ($60k–$480k). Site search indexes all funding cards. Logs: `2026-12-07-prediction-eval-host-grant.md`, `2026-12-07-prediction-tournament-series.md`.

**2026-12-07:** **Sandboxed MCP multi-provider** — `run_sandboxed_agent` `provider` (`claude` | `openrouter` | `openai`); isolated worker subprocess env; OpenRouter smoke OK. Log: `2026-12-07-sandbox-mcp-multi-provider.md`.

**2026-12-05:** **Knowledge export — one pair per publication** — Pairs `2026-11-26`, `2026-12-03`, `2026-12-05` frozen; published to [knowledge-tsa](https://github.com/GunnarZarncke/knowledge-tsa) (`c9c45c691a`; host `9bee551d08`). Same convention pushed to [bubble-connector-template](https://github.com/GunnarZarncke/bubble-connector-template). Log: `2026-12-05-export-pair-convention.md`.

**2026-12-04:** **Experiment timelines** — `experimentTimeline` on each simulation, external test, and backtest. Cards open with `Experiment timeline: …`. Sibling lines use that repo's conversations, then commit dates. Log: `2026-12-04-experiment-session-spans.md`.

**2026-12-04:** **Bubble connector upgrade** — Vendored `bubble-connector-template` `main` (`feed.yaml`, `BUBBLE.md`, `kx restore`, publish reconcile). `tests/kx_test.sh` passes. Log: `2026-12-04-bubble-connector-upgrade.md`. **Next:** `bin/kx publish tsa` after commit.

Per-session detail lives in [INDEX.md](INDEX.md) (15 newest in root) and [archive/](archive/README.md). Below: load-bearing themes only.

**2026-12-03:** **Lens Model sections** — Each lens card states its inputs, rule, and what it leaves open, with symbols glossed and neighboring cards linked. Log: `2026-12-03-lens-model-sections.md`.

**2026-12-03:** **Chapter demo publish PostHog** — Merged fix for missing `/chapter-demos/` analytics bundle (crux map and other static demos); publish reuses `demos/posthog.js`; gated in `make check`. Log: `2026-12-03-publish-crux-map-analytics.md`.

**2026-12-03:** **Last Safety Review card** — `/cards/game/last-safety-review/`; spoiler-free summary; search index and `llms.txt`. Play link stays `https://towards-asi-alignment.replit.app/game/`. Log: `2026-12-03-last-safety-review-card.md`.

**2026-12-03:** **TSA pulse v1.8.0** — Published to knowledge-tsa (`3c1fed1c87`; host `92a9993c23`). Tag link only. Log: `2026-12-03-tsa-v180-note.md`.

**2026-12-02:** **Dwarkesh internal–external gap** — Minimal field-news card: the pacing wait starts when that same model is public. Monkey puppet: “safe for RSI development / but not for users.” Ch. 30 successor-channel quote. Log: `2026-12-02-dwarkesh-internal-external-gap.md`.

**2026-12-02:** **Related repos catalog** — `metadata/related-repos.yml`, `scripts/generate_related_repos.py`, `docs/RELATED_REPOS.md`; TSA SUMMARY sibling/registry asks; thin entry-point pointers. Log: `2026-12-02-related-repos-catalog.md`.

**2026-12-02:** **Hub landing OG images** — `public/og/*.png` from `build-og-images` (predictions grid, news meme overlay, book ch01, field graph, lean screenshot, quiz game-show meme, about portrait); hubs wired in `seo.ts`. Log: `2026-12-02-hub-og-images.md`.

**2026-12-02:** **Market page titles** — catalog `title` for markets 3–6 and 9–18. Appendix P stays shorter. Claims: `docs/plans/catalog-titles.md` (copy onto the next version; frozen titles unchanged). Log: `2026-12-02-market-page-titles.md`.

**2026-12-02:** **Field-news memes** — Dwarkesh RSI: distracted boyfriend (labs / capability RSI / alignment RSI). Knecht: monkey puppet, prompt only (“Do not touch the shutdown”). Log: `2026-12-02-dwarkesh-rsi-meme.md`.

**2026-12-01:** **Market card forecast box** — each catalog market page shows the same FutureSearch snapshot as its hub panel. Log: `2026-12-01-market-card-forecast-box.md`.

**2026-12-02:** **Release v1.8.0** — tagged `v1.8.0` on `d0240e3130`; `RELEASE_NOTES.md`, README, `docs/MANUSCRIPT.md`. Log: `2026-12-02-release-notes-v180.md`.

**2026-12-01:** **FutureSearch hub complete (1–18)** — `improvisedForecast` for markets 10–18; catalog blurbs + improvised-forecast panel copy on site. Log: `2026-12-01-futuresearch-markets-10-18.md`.

**2026-11-30:** **FutureSearch hub forecasts** — `improvisedForecast` for markets 2, 3, 5–9 (2026-11-30 reports); paste sheets + API runner scripts. Log: `2026-11-30-futuresearch-hub-forecasts.md`.

**2026-11-30:** **Claude quiet sabotage** — Field-news card on mahi-pas’s 30 Nov compilation (Astropulse, Kozloski, Sauers), set against UK AISI’s April zero and Shenoy et al.’s auditor study. Quiz takeaway. Log: `2026-11-30-claude-quiet-sabotage.md`.

**2026-11-30:** **Practical LLM blinding protocol** — `drafts/practical-llm-blinding-protocol.md`: objective stays in charge; a simulation report is a hint log; exact twins and snapshots wrap as statistical twins. Binding line docs unchanged. Log: `2026-11-30-practical-llm-blinding-protocol.md`.

**2026-11-30:** **LW anthropomorphism comment** — AGIO shortform reply + TSA crosswalk in `drafts/outreach/`; no manuscript edits. Log: `2026-11-30-lw-anthropomorphism-tsa.md`.

**2026-11-30:** **Observatory bubble import** — `knowledge-import/AntoniaFi/observatory`; site + App B pointers; `2026-11-30_tsa_LOG.md`; `kx publish tsa` pending. Log: `2026-11-30-observatory-knowledge-integration.md`.

**2026-11-27:** **Bubble pulse live** — [knowledge-tsa](https://github.com/GunnarZarncke/knowledge-tsa) (`bin/kx publish`, no `gh`). Log: `2026-11-26-bubble-connector-embed.md`.

**2026-11-26:** **Bubble connector embed** — `bin/kx`, `knowledge-export/tsa/`, `SYNTHESIS.md`. Log: `2026-11-26-bubble-connector-embed.md`.

**2026-11-26:** **Session logs exclude personal data** — biographies, rosters, contact details, and rates are not written into tracked logs. Log: `2026-11-26-session-log-personal-data.md`.

**2026-11-26:** **Nayebi agreement on the score lens** — `nayebi2025agreement` (arXiv:2502.05934) on the state-utility card. Lean TODO: ⟨M,N,ε,δ⟩-agreement bounds in `FrameDecision.lean` (spine P3). Log: `2026-11-26-nayebi-agreement-score-lens.md`.

**2026-11-26:** **ACX 2027 questions** — `drafts/predictions/acx-2027-question-suggestions.md`: five proxy markets (behavior framework count, eval invalidation, monitor bypass report, jailbreak bounty, coding-agent monitor bounty); **1–4 submitted** to ACX contest form. Log: `2026-11-26-acx-2027-questions.md`.

**2026-11-19:** **Dual-mandate genesis** — App M three founding forms (EIC flagship + Plan R untested remedy); Ch. 26 ValidRef founding-failure paragraph; Ch. 34 specialized section removed. Bib: Stern, Dalrymple, Roko Plan R. Log: `2026-11-19-dual-mandate-appm-ch26.md`.

**2026-11-19:** **LessWrong scan (Sep–Nov)** — 443 karma≥30 posts; Composer prescreen + Grok additive pass; report `drafts/lw-scan-report-2026-09-19-to-2026-11-19.md`. **Score-5 cites** — seven LW empirical hooks in bib + Ch. 20/24/27/30/40 (`bostock2026midtraining` also in Ch. 45 from earlier commit). Log: `2026-11-19-lw-scan-score5-cites.md`.

**2026-11-19:** **Ch.45 failure modes** — `sec:failure-modes-ch45`: lightweight documented anchors + backward pointers (not full re-lit review). Log: `2026-11-19-ch45-failure-modes-cites.md`.

**2026-11-19:** **Christiano plane meme** — Static “build plane as you fly” illustration on field-news card (no caption overlay). Log: `2026-11-19-christiano-plane-meme.md`.

**2026-11-18:** **Christiano “plane as you fly it”** — Follow-on field news after Dwarkesh RSI card: Christiano on patch→hide, no alignment loop, two saving throws; quiz takeaway; `/predictions/` link. Log: `2026-11-18-christiano-plane-as-you-fly.md`.

**2026-11-16:** **Kaufman on Good + home news** — Ch. 14 epigraph footnote + `kaufman2026goodreading`; homepage latest field news before Continue reading (`More news` → `/news/#field-news`). Log: `2026-11-16-good-docile-proviso.md`.

**2026-11-15:** **Formal README** — Orientation rewritten around checked results: bridge and coined names expanded, ELK finite proofs and alignment-criteria modules listed. Log: `2026-11-15-formal-readme.md`.

**2026-11-15:** **Dietz DCA/SPT lens examples** — One-sentence examples on control protocol and additive route value; bib `dietz2025dca`, `dietz2026spt`. Log: `2026-11-15-dietz-dca-spt-lens-examples.md`.

**2026-11-15:** **Lens map hover summaries** — Criteria map on Lenses and frameworks: title + summary tooltip per node (`nodeTooltips`, sync embeds `data-node-id` + SVG title). Log: `2026-11-15-lens-map-hover-tooltips.md`.

**2026-11-15:** **Dwarkesh RSI alignment gap** — Field-news card: capability RSI has verifiable proxies; alignment has no comparable path (Patel + Brown quotes). Log: `2026-11-15-dwarkesh-rsi-alignment-gap.md`.

**2026-11-11:** **Hugging Face card** — AI Village and Yudkowsky sections on the postmortem card (quoted LW reading, wrong object within one model). Log: `2026-11-11-hf-talker-doer.md`.

**2026-11-10:** **V2 target composition** — tentative: construction-focused TSA, correction-first as running reference rather than forced architecture; incremental construction separates destination \(P^\star\), path constraints \(\mathcal{E}\), and independently specified recovery envelope \(K_{\mathrm{path}}\). Log: `2026-11-10-v2-target-composition.md`.

**2026-11-10:** **Compendium chapter cites** — Ch. 27 measurement-tampering benchmarks; Ch. 28 law-following AI as obedience; Ch. 9 cites hierarchical, group, and scale-free agency for agents made of agents. Log: `2026-11-10-compendium-chapter-cites.md`.

**2026-11-09:** **ELK projection card** — plain-language lead, vault picture of the two-bit model, correction sketch labeled as an assumption, numeric witness stated. Log: `2026-11-09-elk-projection-card.md`.

**2026-11-09:** **Offline cache analytics** — cache fills request `?cache=1`; a shown cached page still records a pageview without refetching the HTML. Log: `2026-11-09-offline-cache-analytics.md`.

**2026-11-05:** **Knecht shutdown sabotage** — Ch. 35 one-sentence cite (capability hedge; App P Market 7); field-news card. Log: `2026-11-05-knecht-shutdown-sabotage.md`.

**2026-11-05:** **Site layout focus mode** — Bottom-left width control cycles standard / wide / focus; focus hides card side panel and tightens gutters. Log: `2026-11-05-site-layout-focus-mode.md`.

**2026-11-05/06:** **Alignment-criteria paper** (*Combining Alignment Criteria: Four Kinds of Conflict and the Design Order They Force*), `papers/alignment-criteria/` (renamed from `alignment-frames/`): TSA demoted, four incompatibility classes, forced/chosen design orderings, relations map, generated Lean appendix (`scripts/lean_extracts.py`); committed, not pushed. Follow-up plan (convergence limits; cut conditions O1–O5 for an embedded corrector): `drafts/plans/construct/correction-under-embedding.md`; later 2.0 phase P-LI (logical induction, reified bets, settlement integrity): `drafts/plans/construct/logical-induction-phase.md`. Log: `2026-11-05-alignment-frames-paper-review.md`.

**2026-11-05:** **LW wiki tag catalog** — App P → existing tags in [`outreach/lw-wiki-tags.md`](../plans/outreach/lw-wiki-tags.md); lightness bar from live corrigibility / embedded-agency edits (one clause, not new sections). Log: `2026-11-05-lw-wiki-tag-catalog.md`.

**2026-11-04:** **Site book links** — `tex-convert` emits root-relative `/cards/…` URLs; appG→`/lean/`; non–overview `/full/` 301 to hub; sitemap trims duplicate book/full URLs. Log: `2026-11-04-book-link-root-relative.md`. (Same day: markdown-link gate; graded-lab v3 docs; llms/TODO housekeeping — see INDEX.)

**2026-11-04 (earlier):** Markdown-link gate; graded-lab PLAN v3 closure; HANDOFF/TODO compaction. Log: `2026-11-04-llms-sync-todo-compaction.md`. Control phrases sit in Appendix C's correction section, in the usual direction (book term, then institutional name). Log: `2026-11-04-institutional-control-translation.md`.

**2026-11-03:** Ch. 25 failure-mode sources (committed); Scott autograntor LW comment extract.

**2026-11-02:** FutureSearch Markets 1 & 4 snapshots; self-audit instruments (§3.1, §3.8, §3.16 stop on ch15); section-vintage packet; Ch. 1 stopping rule; blind status re-derivation; sandboxed sub-agent MCP + `BLINDING.md`; self-audit 2026-10; parenting ↔ alignment translation + `FrameDisclosure.lean`.

**2026-10-22 – 2026-10-26:** Alignment-frame inventory and spinout paper; lens cards and clickable frame map; frame relations in Lean; Turner/Soares integration (chapter patches + [`turner-soares-integration.md`](../plans/attic/turner-soares-integration.md)); bare vs record-carrying state; frame edge classes and `check_frame_graph.py`.

**2026-10-13 – 2026-10-21:** Last Safety Review implementation lane (engine, 3D UI, campaigns plan); PostHog on site/game/demos; Replit unified demos; predictions hub and registry split scaffolding; eval-registry / Appendix P contract work (see Oct archive index).

**2026-09-18 – 2026-10-12:** Field spring-map demo; drafts folder restructure; voice/site-notes passes; edit-attribution hooks; predictions Phases 0–3; v1.7.0 release — see [`archive/2026-10-INDEX.md`](archive/2026-10-INDEX.md) and [`archive/2026-09-INDEX.md`](archive/2026-09-INDEX.md).

---

## Compressed history (Jun–Jul 2026)

Theme rollup only — per-session detail stays in `archive/` and recent logs in this folder.

- **Manuscript arc:** scaffold (Jun 17) → integrated ch01–ch48 drafts → chapter splits/renumber → epistemic-status pass → bridge crosswalk (App. B) + institutional histories (App. M/C) → field-news surgical cites (Jul 2026).
- **Lean spine:** proof skeleton → Mathlib adoption → field-agenda finite rederivations (ELK, debate, off-switch, Bellman) → hostile-critique fixes (MB4a, MB11, S10) → MB10 forgeability counterexample → Chokepoint.lean (shared steerability) → credibility plan P1–P4 (tiling contrast).
- **Experiments:** toy → embedded → goal-agent → lab-sim → graded-lab v4; external-transfer lines ET-1 (stopped), ET-2 (null), ET-3 (closed), ET-4 (hackathon); negatives honored in `NEGATIVE_RESULTS.md` / FINDINGS; sibling and related repos catalogued in `docs/RELATED_REPOS.md` (`metadata/related-repos.yml`); narratives in `docs/EXPERIMENTS.md`.
- **Companion site:** Astro thin slice → concept cards + Lean playground → experiments/findings UX → field-news `/news/` layer + RSS + offline PWA.
- **Notation / voice:** canonical symbol pass (Jun 23) → update-operator envelope refactor → CCI vectorization → v1.1 terminology demotion (plain-first) → two-register narrative voice policy.

## Compressed history (Aug 2026)

Theme rollup — per-session detail in `archive/2026-08/`.

- **Architecture:** Krym Phases 1–6 (MB2 checkable, MB4 uptake/legitimacy, construction + MB8 gravestone, crux Props); `{leanbox}`; MB6b∨MB8 two-route prose retired; CEV as `AlignmentTarget`.
- **Consciousness / bearers:** ch18 Phases 0–5 closed (conservative exclusion inside MB3; no Rainbow).
- **Reader contract:** six-claims spine Phases 0–6; site `six-thesis-claims` card; `check_claim_spine.py`.
- **Field hub:** `/field/` → `/field/v2/` + `/field/coverage/`; stance SVG icons; specify/construct instances; MB7a–c cards; agenda merges + Kosoy/Iliad.
- **Site:** card-notes triage closed; offline PWA v9–v10; translation spine `/lean/`; field news (Black Hat, jailbreak, Anthropic risk report).
- **Papers / ch34:** feedback-horizon gap + verifier-construction spin-outs; selection ecology integration; constructing-alignment-attractors companion (explicit SB). **v1 Construction not in manuscript** — [`drafts/plans/construct/construct.md`](../plans/construct/construct.md) is the 2.0 plan (construction + constructibility); concrete chapters still gated on Backtest real stop.
- **Backtest / methodology:** W-1–W-16 scored (CIRIS, MM, SCDB, host traces); `docs/METHODOLOGY.md` (M1–M8). W-17 Moltbook **structure_stop** scored 2026-09-01.
- **Problem axis:** layer vs mechanism, four intro questions, `AlignmentRegime` — closed 2026-09-01.

---

## Where durable state lives (do not re-derive from old logs)

| Topic | Canonical location |
|-------|-------------------|
| Cross-cutting tasks | `metadata/TODO.md` (boards + gates) |
| Lane checklists | `drafts/plans/` |
| Open uncertainties | `metadata/uncertainty-ledger.md` |
| Chapter status | `metadata/book.yml` |
| Experiment outcomes | `experiments/*/results/FINDINGS.md`, `NEGATIVE_RESULTS.md`; siblings + related sources in `docs/EXPERIMENTS.md` |
| Field agenda crosswalk | `reference/field-agendas/field-agenda-index.md` |
| Bridge ↔ field map (manuscript) | `appendices/appB-bridge-crosswalk.tex` |
| Lean status | `formal/README.md`, Appendix G |
| Field news | `metadata/field-news.yml` |
| CIRIS cross-review | `~/repos/ciris/review/findings/` |

## Pruned sessions (superseded by later logs)

Only delete a session log when a **later conversation** explicitly supersedes it. See [RECOVERY.md](RECOVERY.md).

## Maintenance

- Add a one-line theme here only when a session changes **load-bearing** state; put detail in a dated log + INDEX row.
- Roll older logs: `python3 scripts/archive_conversation_summaries.py`.
- Log template: [README.md](README.md).
