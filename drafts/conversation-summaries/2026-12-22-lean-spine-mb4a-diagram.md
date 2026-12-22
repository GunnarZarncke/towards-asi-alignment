# 2026-12-22 — MB4a on Spine III Lean diagram

kind: correction
uptake: local

## Trigger
User asked where MB4a appears on spine diagrams, how it connects logically to drawn nodes, and to implement the Spine III-only graph update (MB4a beside MB4, dashed like MB10, edges to P24 and FSHUT). End-of-session commit requested.

## Done
- content: Added `MB4a` node and bridge edges in `context/lean_proof_graphs/03-correction-successors.dot`.
- bookkeeping: Ran `./scripts/render_lean_graphs.sh` (PNG under `figures/lean_proof/`); `cd site && npm run sync:lean-spine` for dev `public/lean-graphs/` (gitignored).

## Decisions
- Spine III only: no changes to master `lean_proof_dependency_graph.dot`, overview dot, Appendix G, or Spines I/II/IV.
- MB4 keeps P25/FCORR; MB4a targets P24 (ValidRef/CCI validity) and FSHUT (shutdown corollary via channel), not corrigibility nodes.

## Open / next
- Optional: mirror MB4a in `context/lean_proof_dependency_graph.dot` and `00-overview.dot` Spine III label; one sentence in `appendices/appG-lean-proof-spine.tex` caption (deferred by user scope).

## Key paths
- `context/lean_proof_graphs/03-correction-successors.dot`
- `figures/lean_proof/03-correction-successors.png`
- `formal/AlignmentProofSpine/Correction.lean` (`MB4a_measured_path_legitimacy`)

## Commits
- `edb174e23d` Add MB4a to Spine III Lean proof diagram.