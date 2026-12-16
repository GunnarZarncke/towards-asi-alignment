# 2026-12-09 — P(doom | ASI_i) calculator

kind: new-work
uptake: local

## Trigger

User: implement the calculator changes from the P(doom | ASI_i) plan.

Prompts: paraphrase-only

## Done

- content: `site/src/lib/predictions/safety-case-demo.ts` — `doomGivenAsi`, `componentProbability`, `caseProbability`, `mixtureDoom`, `sharedOr`, `formatSmall`. Removed the one-attempt formula.
- content: `site/src/components/PredictionsSafetyCaseDemo.astro` and `site/src/pages/predictions/safety-case/index.astro` — redesigned around a sticky summary bar and a top-to-bottom expandable calculation tree (AST): root shows `(s * a) + (1−s) * o * (1−b) -> P(doom | ASI_i)` with Yudkowsky and Christiano copy buttons; clicking `▸ s` expands the component product, shared-measurement ORs (4, 5, 16; 7, 16), Market 9 condition badge, scope gates (11, 17), and leaf formula `u·τ·(p+(1−p)r)`; clicking `▸ a` expands the false-accept odds/consequence AST; clicking any `✎` terminal node opens an inline slider + explanation + market copy drawer in the active panel. Full table and explicit overrides remain in a collapsed `<details>` at the bottom (CSS grid bugs on `<sub>` labels and `.check` fixed).
- content: `metadata/safety-case-model.yml` (synced JSON) and `metadata/predictions.yml` blurb. Hub button renamed. Appendix P prose not edited.
- bookkeeping: `metadata/TODO.md` notes the Appendix P gap on the PRA item.

## Decisions

- Prefill is a rounded middle: component and route probabilities 0.3, adversarial 0.4, certificate coherence 0.5, adoption and transfer 0.5, r 0.2, scope σ 0.2, o 0.6, b 0.3, κ 0.5, S_R 3, P(D|F) 0.4, P(D|¬F) 0.05. With adoption and transfer applied, s opens near 4e-9 and P(doom | ASI_i) is about o(1−b).
- Correction integrity and the basin are dependence mixes. Dependence 1 uses the max. Dependence 0 uses 1 − ∏(1−p). Default dependence is 0.8. Market 16 is one slider in both ORs.
- Market 10 multiplies s. Market 9 does not. Market 15 multiplies s. Markets 13 and 18 stay out of the product because their YES shares are not S_R and not P(D|F).
- Yudkowsky's July 2023 "99 per cent" and Christiano's April 2023 "20%" (most humans die within 10 years) are copied onto both branches. Neither published an a/b split.
- Scenario B mixes a second (o, b). It uses the same s and the same a.

## Open / next

- Write `drafts/plans/predictions/pdoom-asi-i.md`.
- Appendix P still describes only the false-accept update.

## Key paths

- `site/src/lib/predictions/safety-case-demo.ts`
- `site/src/components/PredictionsSafetyCaseDemo.astro`
- `metadata/safety-case-model.yml`

## Verification

- `node --test --experimental-strip-types site/src/lib/predictions/safety-case-demo.test.ts` → `ℹ pass 10` / `ℹ fail 0` (includes `sharedOr`).
- Earlier `make check` site lib tests reported `pass 60` / `fail 0` on the previous 9 safety-case tests. The run itself is `## Check — FAIL` on `markdown links`: `2 blocking broken link(s)` in `papers/README.md` (untracked limited-information-gain files). Not this change. This pass did not re-run `make check`.
- `npx astro build` → `[build] Complete!` and `/predictions/safety-case/index.html`.
- Preview (AST redesign): initial view shows sticky summary bar + collapsed root AST (`P(doom | ASI_i) = 42.00%`, `Δ = +0.230`, `s = 4.04e-9`, `a = 19.00%`, `o = 0.60`, `b = 0.30`). Clicking `✎ o` opened the inline editor and copying Market 14 YES 40% updated `o` to `0.40`, `P(doom | ASI_i)` to `28.00%`, and `Δ` to `+0.090`. Clicking `▸ s`, `▸ Correction integrity (OR)`, and `▸ Control locus` expanded the product, OR, and leaf subtrees cleanly. `npx astro build` exited 0.

## Commits

- `ab1ac835df` Improve the P(doom | ASI_i) safety-case calculator for legibility and structure. (Later pass: `2026-12-16-safety-case-factor-expand.md`.)
