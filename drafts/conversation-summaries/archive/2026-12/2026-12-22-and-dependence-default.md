# 2026-12-22 — AND routes: product only

kind: correction  
uptake: local  
Prompts: (author thread on route dependence / product default)

## Trigger

Author concluded that without a principled correlation argument, shared instruments should not justify raising AND factors above the product. Then: remove the route-dependence parameter entirely and simplify.

## Done

- correction: Dropped `dependenceDefault` and ρ sliders from the safety-case manifest, Astro demo, and localStorage migration (strip any `rho-*` keys).
- content: AND routes use `conjunctProbability` (plain product); OR fallback uses `disjunctProbability`. Derivation and route notes no longer mention optional ρ.
- content: Appendix P and `metadata/predictions.yml` market notes aligned (conjunct product; shared instruments ≠ correlated YES).
- bookkeeping: `npm run sync:safety-case-model` in `site/`; `node --test --experimental-strip-types site/src/lib/predictions/safety-case-demo.test.ts` — `ℹ pass 11`; `make check` — `## Check — pass`.

## Open / next

- Author review of correction-integrity grain manuscript calibration (`correction-integrity-grain.md`).

## Key paths

- `metadata/safety-case-model.yml`, `site/src/components/PredictionsSafetyCaseDemo.astro`, `site/src/lib/predictions/safety-case-demo.ts`

## Commits

- `7d44c481dc` Drop route-dependence ρ from the safety-case AND routes.