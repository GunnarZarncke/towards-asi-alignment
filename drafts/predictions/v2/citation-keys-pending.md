# Pending citation keys (predictions / safety-case v2)

Canonical stash: [`pending-citation-keys.bib`](pending-citation-keys.bib). `scripts/check_citations.py` loads it; **not** wired into `book.tex` / biber. `scripts/generate_global_nocite.py` scans manuscript `.tex` only, so this draft’s `\cite{}` does not touch `global-nocite.tex`.

Promote to v2 manuscript bib: copy entries into `references/*.bib`, add `\bibsummary{key}{...}` in `references/bibliography-summaries.tex`, cite from `appendices/` or chapters, then remove the promoted keys from `pending-citation-keys.bib`.

| BibTeX key | Intended target |
|------------|-----------------|
| `safetyCaseModel` | `metadata/safety-case-model.yml` |
| `assuranceRiskModelling` | `drafts/plans/predictions/assurance-risk-modelling.md` |
| `apppAggregation` | Appendix H `sec:appp-aggregation` |
| `apppAssurance` | Appendix H `sec:appp-assurance` |
| `apppCatalog` | Appendix H `tab:appp-catalog` |
| `dependenceWarnings` | `metadata/safety-case-model.yml` → `dependenceWarnings` |
| `yudkowsky2026pdoom` | `safety-case-model.yml` sources; Yudkowsky (2026) \(P(\mathrm{doom})\) vs \(P(\mathrm{ruin}\mid\mathrm{ASI})\) |

`safety-case-calculator-derivation.tex` also lists `apppBridgePredictions`, `apppM19`–`apppM21` in its local `thebibliography` only (not in the pending `.bib`).