# 2026-12-21 — Robotics and embodied cognition 2.0 plan

kind: new-work
uptake: status

## Trigger

Create a plan to integrate `drafts/robotics-emboddied-cognition-and-tsa.md` into TSA v2. Then add an author note on robotics as a short-term aintelope funding target. Then clean the draft, verify references, and add bibliography entries, with no manuscript inserts.

Prompts: `ed898daf-466e-4447-915f-4b663568f0f0`, `f41d6070-ae4e-4bc8-9f37-c3ccd86f06be`, `23f35c44-98b5-411f-82d7-255f0015da19`

## Done

- content: Wrote [`drafts/plans/construct/robotics-embodied-v2.md`](../plans/construct/robotics-embodied-v2.md). Coupling-constraint reading; P1–P14 mapped onto existing chapters (not Lean `P01`–`P45`); four “missing dimensions” mapped onto ch09/ch18/ch36/ch45 and \(D_{\mathrm{joint}}\); cite-clean first; no v1 manuscript; no new `MB*`.
- content: Added the author note on robotics as a short-term aintelope funding target (non-linguistic maintenance constraints; remote LLM control still bound by the plant; dual use unchanged) and a comment with hedges. No site funding card.
- bookkeeping: Pointers in `construct.md`, `drafts/plans/README.md`, `metadata/TODO.md`, HANDOFF, INDEX.
- bookkeeping: `bin/kx refresh --all` updated imports and committed locally (`73f9ec751c`). Observatory moved to the 21 Dec 2026 edition. Private repo not pushed.
- content: Cite-cleaned [`drafts/robotics-emboddied-cognition-and-tsa.md`](../robotics-emboddied-cognition-and-tsa.md) in place. Tokens stripped. In-text cites and a verification table added. Debate numbers corrected to Irving Table 2. Unnamed claims left unnamed.
- content: Added missing bib keys (`ames2019cbf`, `armstrong2018occam`, `asada2009cdr`, `barsalou2020grounding`, `cao2021irlidentifiability`, `everitt2016selfmodpolicy`, `hintze2026publicgoods`, `hoel2013causalemergence`, `keramati2014homeostatic`, `kim2021rewardid`, `pazem2026actions`, `rosas2020causalblankets`, `skalse2022rewardhacking`, `west2015transitions`) and matching `\bibsummary` lines. Corrected `jaques2019` DOI/URL to the ICML record. Updated `nist2023airmf` author/DOI.
- bookkeeping: `.venv/bin/python scripts/check_bibliography_summaries.py` → `Bibliography summary check passed (621 summaries for 621 bib keys).` Later `bin/kx refresh --all` reported `No changes`. No chapter, App B, or site insert.

## Decisions

- Integration home is Construct / TSA 2.0, beside `embedded-v2.md` and `growth-integration-v2.md`. The briefing is a literature index, not a robotics chapter and not a new problem taxonomy.
- Draft P1–P14 stays an external label. Lean `P14` is bundle factorization; the book’s parts are a different cut.
- Two draft conjectures stay unsupported: dependence \(\Rightarrow\) post-independence corrigibility; accurate value representation \(\Rightarrow\) motivational adoption. ch09 already hedges Worley dependence.
- Experimental ecology stays unscheduled. It is not a backtest and does not open Exp. 4.
- The funding note stays plan-only until the author asks for a card. Constraint satisfaction on a robot is a near-term opening, not an alignment guarantee.
- Cite-clean stayed in the source draft. Bib intake happened because the author asked to add references before inserts.
- The draft’s Everitt 2016 paper is `everitt2016selfmodpolicy`, not the book’s `everitt2016selfmodification`.

## Open / next

- Author decisions still open: optional v1 cites, experimental line, spin-out, optional aintelope funding card, 2.0 prose homes.
- No manuscript, App B, or site insert until asked.

## Key paths

- `drafts/plans/construct/robotics-embodied-v2.md`
- `drafts/robotics-emboddied-cognition-and-tsa.md`
- `drafts/plans/construct/construct.md`

## Commits

- `7e38b854e3` Add bibliography intake for embodied-robotics briefing cite-clean
- `fad78eaeab` Housekeeping: move closed lane plans to `drafts/plans/attic` (includes robotics plan, briefing draft, construct/TODO/HANDOFF pointers)
- `73f9ec751c` Update imported knowledge (kx refresh; not this plan)
