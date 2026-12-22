# 2026-12-16 — Safety-case factor expand

kind: correction
uptake: local

## Trigger
Hidden coordination used two weights for one condition, and Market 9 appeared inside every factor expand.
Prompts: paraphrase-only

## Done
- content: P(doom | ASI_i) calculator rewrite: speaking names, dual market copy, localStorage + reset, case passes always the component product, four-step joint false-accept derivation, percent summary, removed safety margin and scenario mix line.
- content: Hidden coordination is one scope weight. The separate multiple-ASI input is gone from the model, the parameter table, and the expand drawer.
- content: Market 9 stays on adversarial robustness only as Hidden-route bound. Scope gates live inside each factor formula.
- content: Route OR drawers name each member inside max and inside (1 − ∏(1 − member)).
- bookkeeping: `metadata/safety-case-model.yml` + `site/src/data/safety-case-model.json`; `MarketCopyRow.astro`; predictions blurb and nav labels.
- housekeeping: Session log, INDEX, HANDOFF.

## Decisions
- The remaining weight keeps the scope-applies default 0.2. It is no longer multiplied by the old 0.5 multiple-ASI weight, so the default gate is 0.2.

## Open / next
- Saved calculator state may still contain the old multiple-ASI value. It is ignored.

## Key paths
- `site/src/components/PredictionsSafetyCaseDemo.astro`
- `metadata/safety-case-model.yml`

## Commits
- `ab1ac835df` Improve the P(doom | ASI_i) safety-case calculator for legibility and structure.

## Verification
- `cd site && npx astro build` → exit 0, `1255 page(s) built`
- `node --test site/src/lib/predictions/safety-case-demo.test.ts` → `tests 10`, `pass 10`, `fail 0`
