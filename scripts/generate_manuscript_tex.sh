#!/usr/bin/env bash
# Emit build-time artifacts not checked into git:
#   - .tex fragments that book.tex \input{s}
#   - symbol-census / concept-graph outputs (markdown link check expects these)
# Run via ./build.sh, make generate, or make check (before markdown link check).
# Each step is skipped when its inputs are unchanged and its outputs exist
# (scripts/step_stamp.py). STEP_STAMP_FORCE=1 rebuilds all of them.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
PYTHON="$("$ROOT/scripts/resolve_python.sh")"

run_step() {
  local name="$1"
  shift
  "$PYTHON" "$ROOT/scripts/step_stamp.py" run "$name" --cwd "$ROOT" "$@"
}

run_step related-repos \
  --input metadata/related-repos.yml \
  --input scripts/generate_related_repos.py \
  --output docs/RELATED_REPOS.md \
  --output site/src/data/related-repos.json \
  --output knowledge-export/tsa/_related-repos-table.md \
  --output llms.txt \
  --output REVIEWING_FOR_AGENTS.md \
  -- \
  "$PYTHON" scripts/generate_related_repos.py

run_step claims-base \
  --input metadata/predictions.yml \
  --input scripts/generate_claims_base_tex.py \
  --output metadata/claims-base.tex \
  -- \
  "$PYTHON" scripts/generate_claims_base_tex.py

run_step part-roadmap \
  --input metadata/book.yml \
  --input parts \
  --input scripts/generate_tables.py \
  --output tables/part-roadmap.tex \
  -- \
  "$PYTHON" scripts/generate_tables.py

run_step global-nocite \
  --input book.tex \
  --input chapters \
  --input appendices \
  --input frontmatter \
  --input parts \
  --input tables \
  --input 'metadata/*.tex' \
  --input papers \
  --input references \
  --input scripts/generate_global_nocite.py \
  --output metadata/global-nocite.tex \
  -- \
  "$PYTHON" scripts/generate_global_nocite.py

run_step notation-index \
  --input metadata/notation.md \
  --input chapters \
  --input scripts/generate_notation_appendix.py \
  --output metadata/notation-index.tex \
  -- \
  "$PYTHON" scripts/generate_notation_appendix.py

run_step axiom-budget \
  --input formal/axiom-ledger.json \
  --input formal/scripts/check_axiom_budget.py \
  --output metadata/axiom-budget-index.tex \
  -- \
  "$PYTHON" formal/scripts/check_axiom_budget.py --no-lean

run_step symbol-census \
  --input chapters \
  --input formal/AlignmentProofSpine \
  --input metadata/book.yml \
  --input metadata/concept-graph/chapter-informal-edges.yml \
  --input scripts/extract_symbol_formula_graph.py \
  --input scripts/build_chapter_symbol_dependency.py \
  --output metadata/symbol-census/symbol-formula-coverage.md \
  --output metadata/symbol-census/graphs/symbol-formula-graph.dot \
  --output metadata/symbol-census/graphs/equation-chain-graph.dot \
  --output metadata/symbol-census/graphs/equation-chain-graph-chapters.dot \
  --output metadata/symbol-census/graphs/equation-chain-graph-vertical.dot \
  --output metadata/symbol-census/graphs/equation-chain-graph-chapters-vertical.dot \
  --output metadata/symbol-census/graphs/lean-dependency-graph.dot \
  --output metadata/symbol-census/graphs/manuscript-lean-crosswalk-graph.dot \
  --output metadata/symbol-census/graphs/symbol-formula-graph-ch14.dot \
  --output metadata/concept-graph/chapter-symbol-dependency.dot \
  --output metadata/concept-graph/chapter-informal-dependency.dot \
  --output metadata/concept-graph/chapter-reading-dependency.dot \
  -- \
  "$PYTHON" scripts/extract_symbol_formula_graph.py

run_step section-graph \
  --input chapters \
  --input appendices \
  --input metadata/concepts.yml \
  --input scripts/build_section_reference_graph.py \
  --output metadata/concept-graph/section-reference-graph.dot \
  --output metadata/concept-graph/section-reference-graph-units.dot \
  --output metadata/concept-graph/glossary-section-audit.md \
  --output metadata/concept-graph/terminal-backref-audit.md \
  -- \
  "$PYTHON" scripts/build_section_reference_graph.py

run_step chapter-dependency \
  --input chapters \
  --input metadata/book.yml \
  --input metadata/concept-graph/chapter-informal-edges.yml \
  --input scripts/extract_symbol_formula_graph.py \
  --input scripts/build_chapter_symbol_dependency.py \
  --output metadata/concept-graph/chapter-symbol-dependency.dot \
  --output metadata/concept-graph/chapter-symbol-dependency.md \
  --output metadata/concept-graph/chapter-informal-dependency.dot \
  --output metadata/concept-graph/chapter-informal-dependency.md \
  --output metadata/concept-graph/chapter-reading-dependency.dot \
  --output metadata/concept-graph/chapter-reading-dependency.md \
  -- \
  "$PYTHON" scripts/build_chapter_symbol_dependency.py --all-modes

echo "[generate] done."
