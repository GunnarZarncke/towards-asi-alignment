# 2026-12-21 — Safety-case derivation uses A_R and A_U

kind: correction
uptake: local

## Trigger

Keep the calculator derivation block, but replace the expanded likelihoods with `P(represented | false accept)`, `S_R`, and `S_U`, and explain those ratios as fractions of cases accepted rather than as odds ratios. Then expand the parameter explanation with the conservative and optimistic ranges discussed earlier. Do not cite unpublished Markets 19–21; say what a market could estimate. After that, invert the live parameters so the update multiplies relative accept rates, and rewrite Appendix H, the companion site, and the calculator throughout.

Prompts: `878a8b75-14ed-4d1c-a361-5060f4843293`, `b9891f93-169d-4a47-9345-068a47294249`, `dc4b204a-8438-4372-8f69-99ad5160cc3d`, `3e291bb8-32b7-44d2-9f08-60b0d0a2a493`, `c3db9875-d2f6-4275-8bba-3bc3cca30e9e`, `8ac5612a-4a56-4382-98e1-98b9bba0dc19`, `5d4156d4-c864-407f-bfd1-df77f34e454e`, `18656223-4915-409e-9f71-905a47c19aa7`, `98a3c3b1-b721-4bf1-bdf2-148080f04375`, `75d5a072-8847-4681-89ac-cfa018d9f9ac`, `1b4b06e3-e9df-4654-a52c-4222b3c8d356`, `617dda25-0bf9-45f0-ad38-6253f4f9ad33`, `ed847b13-d947-4e7f-8da6-f086f12b6ae6`, `14b3b383-4a04-46c1-a0ed-80c8be4ffc22`, `c2506ddb-0634-43f9-b2de-4cf24ff6f8d8`

## Done

- content: `/predictions/safety-case/` derivation now uses prior `P(false accept)`, `P(represented | false accept)`, `A_R`, and `A_U`. `A_R` is represented-failure accepted ÷ clean accepted; `A_U` is the same comparison for unrepresented failures. The mix multiplies those rates.
- content: `metadata/safety-case-model.yml` uses `aR`/`aU`. Defaults are `A_R = 0.333333` and `A_U = 1`, so the default posterior remains 40%.
- bookkeeping: `site/src/data/safety-case-model.json` synced. Browser localStorage migrates old `pEgiven*` and `sR`/`sU` values to the inverse rates.
- content: Appendix H (`appendices/appP-bridge-predictions.tex`) now defines \(A_R\) and \(A_U\) as relative accept rates. The odds update is \(\kappa A_R + (1-\kappa)A_U\). Perfect represented-failure catch is \(A_R \to 0\). Misleading evidence is \(A_U > 1\).
- content: Doom-despite-case panel has a Plausible values list with conservative and optimistic ranges for the prior, `P(represented | false accept)`, `A_R`, and `A_U`, plus the 0.33 floor and the 0.55–0.80 / 0.35–0.50 / 0.10–0.25 posterior bands.
- content: Calculator explanation and inspector notes no longer name Markets 19–21. They say what a market could estimate: a methods-exist price does not set the prior; a missed-family challenge can inform represented share; a frozen clean vs represented-failure tournament can estimate `A_R` as represented-failure accepted ÷ clean accepted; the same design with unlisted families can estimate `A_U`.
- content: `INSTRUCTIONS.md`, `metadata/predictions.yml`, `drafts/predictions/metaculus-all-markets.md`, `drafts/plans/predictions/assurance-risk-modelling.md`, and `drafts/predictions-safety-case-calculator-derivation.tex` match the inverse rates.
- content: Published-figure buttons are labeled `Copy` and write only the open variable. Survive without case receives \(1-a\), and its inspector note says why.
- content: Removed the Doom despite case prose (notation, plausible values, market-estimate paragraph, posterior bands). The calculation stays. “Matching weak current discrimination” has no external source; it was a session gloss below Market 19’s bar.
- content: The \(A_R\) note now cites the nearest anchor, a transferred tournament bar of at most 0.0625 (at least 80 of 100 clean accepted, at most 5 of 100 represented-failure accepted), and drops the unsourced discrimination phrase.
- content: Result-line figure Copy applies full presets (b, pDgivenF, pDgivenNotF; Optimists also sets o=0.4). Inspector figure Copy still writes one open field. Added Optimists · 10%.
- content: Replaced blank “do not set to zero” on \(P(D\mid\neg F,E)\) with scope, unmodeled failure, and post-pass change wording in Appendix H, calculator notes, yml/JSON, and derivation draft.
- content: \(\kappa\) inspector note: default 0.50 with no quantified defense for other values; above 0.50 needs leaf/family audit; below 0.50 needs mass outside scope; market estimation paths without naming unpublished catalog rows.
- content: Draft `drafts/predictions-safety-case-doom-despite-case-formulas.md` — UI formula tree for doom despite case, symbolic only.

## Decisions

- Prior `P(false accept)` stays, because the posterior still needs it.
- The clean-case accepted fraction cancels, so the drawer shows relative accept rates rather than three absolute likelihoods.
- `A_U = 1` remains the no-information default. Conservative `A_U` is 1 or above.
- Default `A_R = 1/3` is the inverse of the old default `S_R = 3`, so the default posterior is unchanged.
- Archive session logs keep the old `S_R`/`S_U` wording as historical record.

## Verification

- `node --test --experimental-strip-types site/src/lib/predictions/safety-case-demo.test.ts` → `tests 9`, `pass 9`, `fail 0`
- Browser: `/predictions/safety-case/` reset defaults show `A_R = 0.3333`, `A_U = 1.0000`, mix `0.667`, `P(false accept | evidence) = 40%`, Doom despite case `19.00%`. Setting `A_R = 0.0625` moved the mix to `0.531`, the posterior to `34.69%`, and Doom despite case to `17.14%`. The live page text contains `represented accepted ÷ clean accepted` and does not contain `S_R`.
- Browser: A_R inspector note describes a frozen tournament estimate as represented-failure accepted ÷ clean accepted, including the `0.0625` table example, and does not name Markets 19–21.
- Browser: `/cards/appendix/appp/#sec-appp-assurance` contains `relative accept rates` and `A_R`, and does not contain `S_R` or `S_U`.
- `./build.sh` → `Output written on book.pdf (1588 pages, 14909657 bytes).` PDF extract: page 1412 contains `relative accept rates AR and AU`; no page contains `S_R` or `S_U`.
- Browser: with no variable open, Yudkowsky `Copy` left Survive without case at `0.30` and Doom if false accept at `0.400`. With Survive without case open, that copy set it to `0.01` and left Doom if false accept at `0.400`. With Doom if false accept open, Christiano `Copy` set it to `0.200`, left Survive without case at `0.01`, and left Doom if no false accept at `0.0500`. The Survive without case note contains `1 − that rate`.
- `make check` → `citations FAIL` with missing keys `apppAggregation`, `apppAssurance`, `apppCatalog`, `assuranceRiskModelling`, `dependenceWarnings`, `safetyCaseModel`, `yudkowsky2026pdoom`. Those keys come from untracked `drafts/predictions-safety-case-calculator-derivation.tex`. Site lib tests: `tests 60`, `pass 60`, `fail 0`. Safety-case tests inside that run: `pass 9`.

## Open / next

- Conservative/optimistic presets were discussed and not added.
- Derivation draft `\cite` keys are local only; do not add to manuscript bib unless asked.

## Commits

- `10434871b9` Rewrite safety-case calculator around relative accept rates A_R/A_U.

## Key paths

- `appendices/appP-bridge-predictions.tex`
- `site/src/components/PredictionsSafetyCaseDemo.astro`
- `metadata/safety-case-model.yml`
- `drafts/predictions-safety-case-calculator-derivation.tex`
