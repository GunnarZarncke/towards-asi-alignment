# 2026-12-17 — Safety-case calculator scope

kind: correction
uptake: status

## Trigger

User: Market 7 and the correction-supporting basin conjunct are population-level, not single `ASI_i`; comment out and hide in the calculator. End of session and commit.

Earlier in thread (Q&A only): why markets >18 are not in the product (catalog / Phase 3 assurance role).

Prompts: paraphrase-only

## Done

- correction: `metadata/safety-case-model.yml` — commented out `basin` OR route and `m7` route member; scope note at top; removed scenario A/B (`wA`, `wB`, `oB`, `bB`); tightened false-accept parameter notes.
- correction: `PredictionsSafetyCaseDemo.astro` — no basin/M7 UI; single `(o,b)` via `doomGivenAsi`; dropped `mixtureDoom` / dead `linkS`; localStorage migrates stale keys.
- bookkeeping: `site/src/data/safety-case-model.json` synced; `mixtureDoom` removed from `safety-case-demo.ts` and tests.

## Decisions

- `m16` stays on correction-integrity OR only (Market 16 still per-route in the single-system model).
- Book `nodes` / `relations` for m7 unchanged; re-enable basin route when multi-ASI aggregation exists.

## Open / next

- Untracked `drafts/predictions-safety-case-calculator-derivation.tex` still lists basin OR; add calculator-omits footnote if PDF should match site.
- Untracked prediction post drafts not in this commit.

## Key paths

- `metadata/safety-case-model.yml`
- `site/src/components/PredictionsSafetyCaseDemo.astro`
- `site/src/lib/predictions/safety-case-demo.ts`

## Verification

- `node --test site/src/lib/predictions/safety-case-demo.test.ts` → `tests 9`, `pass 9`, `fail 0`

## Commits

- (this session)