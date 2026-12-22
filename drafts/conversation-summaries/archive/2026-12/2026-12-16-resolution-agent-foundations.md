# 2026-12-16 — Resolution agent-foundations evidence

kind: new-work
uptake: status

## Trigger
Cite the Resolution agent-foundations threads note on the agenda card, and update the field-overview evidence and matrix row with the actual studies.
Prompts: paraphrase-only (no telemetry id in this session)

## Done
- content: Resolution agenda card now describes the automation program and the 16 Dec 2026 threads note, and links both plus condensation, the basin critique, factored space models, and Cartesian frames.
- content: Evidence 189, Eisenstat 2025 condensation, support weight 2 on MB2 (Resolution). Evidence 190, Gillen 2025, challenge weight 1 on MB4 and MB6 (Resolution).
- content: Evidence 191, Garrabrant et al. 2024 factored space models, support weight 2 on MB1 (MIRI). Evidence 192, Cartesian frames 2021, support weight 1 on MB1 (MIRI).
- bookkeeping: `cd site && npm run sync:field-agendas`. Stance check: 177 entries, all tagged, OK.

## Decisions
- The threads note is the map, not a catalog row. Cells change only where a paper or argued critique exists.
- Factored space models and Cartesian frames stay on the MIRI row. The papers are MIRI-affiliated; the note treats them as prior progress. Logical induction was already evidence 124.
- Trust theorems and the social-norm construction have no papers. Acausal coordination is listed as a Resolution crux and the matrix cell stays empty. The term-link script also rewrote nine other agenda files; those writes were reverted.

## Open / next
- None for this pass. A later Resolution paper on trust or open-source social norms would be the thing that fills MB7d.

## Key paths
- `reference/field-agendas/data/agendas/resolution.yml`
- `reference/field-agendas/data/evidence.yml` (189–192)
- `reference/field-agendas/data/matrix.yml`

## Commits
- none
