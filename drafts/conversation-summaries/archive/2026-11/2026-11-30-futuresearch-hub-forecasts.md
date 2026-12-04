# 2026-11-30 — FutureSearch hub forecasts

kind: new-work
uptake: status

## Trigger
Integrate published FutureSearch reports for 2027 bridge markets (manual UI runs); add paste/API tooling; sync hub `improvisedForecast` entries.

Prompts: (session paraphrase — user supplied report URLs and verbatim rationales for markets 2–3, 5–9)

## Done
- bookkeeping: `improvisedForecast` on markets 2, 3, 5, 6, 7, 8, 9 in `metadata/predictions.yml`.
- bookkeeping: Snapshot archives `drafts/predictions/futuresearch-market-*-2026-11-30.md` (plus existing 05/16 API drafts); index in `drafts/predictions/README.md`.
- bookkeeping: `scripts/generate_futuresearch_paste.py`, `scripts/futuresearch_run_phase.py`; `drafts/predictions/futuresearch-paste/`, `futuresearch-prompts/`, `futuresearch-runs/phase-a/`.
- housekeeping: `FUTURE_SEARCH_API_KEY` in `.env.example`.
- status: `cd site && npm run sync:predictions` → `wrote 20 cards and predictions.json` (gitignored site outputs).

## Decisions
- Markets 1 and 4 remain on 2026-11-02 snapshots; market 5 hub uses 2026-11-30 publish URL (supersedes unpublished 2026-11-19 API draft file retained for audit).
- Market 16 API output archived only; hub entry waits on human publish URL.

## Open / next
- Manual FutureSearch runs: markets 10–18 and 16 (publish); integrate same pattern when URLs exist.
- Phase batches documented in `drafts/predictions/futuresearch-paste/README.md`.

## Key paths
- `metadata/predictions.yml`
- `drafts/predictions/futuresearch-paste/`
- `drafts/predictions/README.md`

## Commits
- `445ef49510` Add FutureSearch hub forecasts, paste tooling, and quiet-sabotage field news.