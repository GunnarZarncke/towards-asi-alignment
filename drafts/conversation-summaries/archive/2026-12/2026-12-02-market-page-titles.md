# 2026-12-02 — Market page titles

kind: correction
uptake: local

## Trigger
Apply revised catalog titles to the individual market pages. Leave the claims registry for a decision.
Prompts: paraphrase only

## Done
- content: `metadata/predictions.yml` `title` for markets 3–6 and 9–18. Markets 1, 2, 7, and 8 unchanged.
- bookkeeping: `cd site && npm run sync:predictions` — `sync-predictions: wrote 20 cards and predictions.json`. Card H1 for market 3 is `Market 3. Which entities an AI safety rule covers after an AI system changes`. `metaculusShortTitle` and `longTitle` unchanged.
- bookkeeping: Claims TODO `ai-safety-claims/docs/plans/catalog-titles.md`, linked from that repo's plans index and listing template. Frozen contract files not edited.
- content: Appendix P catalog + `\subsection` for markets 5, 8, and 18 (`Auditor is independent`; `Detecting missing control routes`; `Safety case bounds prohibited harm`).

## Decisions
- Two typos in the requested strings were corrected: market 11 “betweenb” → “between”; market 14 “seployment” → “deployment”.
- Appendix P subsection names stay the book headings. They are not required to match the site `title`.
- Claims contracts keep their frozen `title`. `ai-safety-claims/docs/plans/catalog-titles.md` says to copy the site label onto the next version, not to edit the frozen file.

## Open / next
- Optional Appendix P market 3 heading (`Who or what a rule applies to`). Markets 5, 8, and 18 applied in `appP-bridge-predictions.tex`.

## Key paths
- `metadata/predictions.yml`
- `appendices/appP-bridge-predictions.tex`
- `ai-safety-claims/market-contracts/`

## Commits
- `8c27ffe7cd` Use self-contained catalog titles on prediction market pages.
- `a4693e0302` Shorten Appendix P headings for markets 5, 8, and 18.
- `2741390155` Log market page title refresh and claims-registry follow-up.
