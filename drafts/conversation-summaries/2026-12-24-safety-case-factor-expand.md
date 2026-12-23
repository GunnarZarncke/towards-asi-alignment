# 2026-12-24 — Safety-case AND factors in product

kind: correction
uptake: local

## Trigger
User asked to expand Correction integrity and Goodhart Selection in the Case passes product: correction as the product of Markets 4 and 5; Goodhart with scope applies on each member factor. End of session and commit.
Prompts: paraphrase-only

## Done
- content: `PredictionsSafetyCaseDemo.astro` — Case passes product lists m4 and m5 as separate factors; m7 and m16 as scope-gated factors (shared σ per Goodhart route); leaf drawer honors `data-route-scope`.
- content: `metadata/safety-case-model.yml` + `site/src/data/safety-case-model.json` — Goodhart note: gate each member then multiply.
- content: `safety-case-calculator-derivation.tex` — full product uses ℓ₄ℓ₅; Goodhart equation is per-member scope gates.
- content: `safety-case-demo.test.ts` — scoped AND product test.

## Decisions
- Goodhart φ changes from `(1−σ)+σℓ₇ℓ₁₆` to `((1−σ)+σℓ₇)((1−σ)+σℓ₁₆)` so scope lives inside each factor (matches hidden-coordination expand pattern). Identical at σ∈{0,1}.

## Open / next
- Unstaged: `site/src/content/cards/lenses/lenses-and-frameworks.md` (commit pin URLs only; not in this commit).

## Key paths
- `site/src/components/PredictionsSafetyCaseDemo.astro`
- `metadata/safety-case-model.yml`
- `drafts/predictions/v2/safety-case-calculator-derivation.tex`

## Commits
- `9a9df5b0a6` Expand correction and Goodhart factors in the safety-case product.

## Verification
- `cd site && npm run sync:safety-case-model` → Lean identifier check passed
- `node --test --experimental-strip-types site/src/lib/predictions/safety-case-demo.test.ts` → `tests 12`, `pass 12`, `fail 0`
- `cd site && npx astro build` → exit 0, `1284 page(s) built`