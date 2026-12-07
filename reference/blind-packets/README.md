# Blind scoring packets

Build-only trees for [`scripts/hanson_abstractions_blind_score.py`](../../scripts/hanson_abstractions_blind_score.py). Not manuscript canon.

Each run directory holds a **copy** of manuscript evidence (chapters, appendices, Lean spine, bibliography, experiment finding notes) plus a frozen `TASK.md`. No prior score tables, Hanson ranks, or git metadata.

Large packet copies are gitignored; provenance lives in [`reference/hanson-abstractions-tsa-reruns.json`](../hanson-abstractions-tsa-reruns.json).

Enforced rerun defaults (override with `--model`): `claude-sonnet-5-5`, `gpt-6.2-sol`, `google/gemini-2.5-flash-lite` (OpenRouter text id for Gemini 2.5 Flash). Scores: `packet/out/scores-{claude,gpt,gemini}.jsonl`.

```bash
# from repo root; loads .env for OPENAI_API_KEY / OPENROUTER_API_KEY
.venv/bin/python scripts/hanson_abstractions_blind_score.py auth --provider claude
.venv/bin/python scripts/hanson_abstractions_blind_score.py dryrun --provider claude
.venv/bin/python scripts/hanson_abstractions_blind_score.py build

# per-category (resume-friendly); add --max-categories 8 for a pilot
for spec in \
  'claude|claude|claude' \
  'openai|gpt|gpt' \
  'openrouter|gemini|gemini'; do
  IFS='|' read -r prov key label <<< "$spec"
  .venv/bin/python scripts/hanson_abstractions_blind_score.py run \
    --per-category --provider "$prov" --provider-key "$key" --max-turns 80 --merge
done
cd site && npm run sync:hanson-abstractions
```