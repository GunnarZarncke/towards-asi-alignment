# FutureSearch manual paste sheets

Content from [ai-safety-claims.com](https://ai-safety-claims.com/) (Appendix P for Market 14). The FutureSearch app has **one text field** for the market body.

## Per market

1. Open `market-NN-paste.md`.
2. Set forecast type, outcomes, and resolve date per the file header (categorical YES/NO/OTHER except Market 14 binary).
3. Copy everything between **`---BEGIN PASTE---`** and **`---END PASTE---`** into that field (omit the marker lines).
4. Run (HIGH effort for categorical) → **Publish** → save the public URL.

The paste block is: **Question → Outcomes → contract sections → Background → Evidence so far → References** → short **Forecasting instructions** footer.

| Path | Use |
|------|-----|
| `market-NN-paste.md` | One market, one paste block |
| `phase-*-batch.md` | Convenience copy of several markets (still one run per market) |
| `context-default.txt` | Source for the footer; already embedded in each paste block |

**Phases:** A 5,16 · B 8,12,13 · C 9,10 · D 3,17 · E 2,6,7 · F 11 · G 15,18 · H 14.

Regenerate from live claims: `.venv/bin/python3.14 scripts/generate_futuresearch_paste.py`

After publish: `../futuresearch-market-NN-YYYY-MM-DD.md` + `improvisedForecast` in `metadata/predictions.yml`.