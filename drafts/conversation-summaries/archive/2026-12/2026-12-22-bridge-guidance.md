# 2026-12-22 — Bridge guidance

kind: new-work
uptake: rule

## Trigger
User asked where the older bridge rules lived, then asked to synthesize current guidance, then simplified `docs/BRIDGES.md` and asked to remove redundancy and deprecate the source files.
Prompts: `2c8fdf29-1910-447c-a212-d73f8b36c229`, `cf76ac79-a27b-4782-8921-21e92baad2f0`

## Done
- bookkeeping: [`docs/BRIDGES.md`](../../docs/BRIDGES.md) is the live create/refactor/sync page (author-simplified).
- bookkeeping: Duplicate checklists compacted to pointers: `docs/MAINTAINER.md`, `AGENTS.md`, `CONTRIBUTING.md`, `README.md`, `INSTRUCTIONS.md`, `formal/README.md`, `drafts/plans/field/field.md`, `prediction-interface.md`, spine lane, `metadata/TODO.md` spine row, field-agenda maintainer + sync outputs.
- bookkeeping: Deprecated as instructions: `drafts/attic/field-claim-formalization-and-bridge-review-plan.md` (disposition record kept); `drafts/plans/attic/bridge-first-use.md` compacted to the home-chapter table. `bridge-restructure.md` marked proposal-only for B1–B8.
- bookkeeping: `cd site && npm run sync:field-agendas` → `sync-field-agendas: 31 agenda cards, field-agendas.json, index markdown (generated).`
- bookkeeping: Pre-commit on commit → `Markdown link check passed. 0 draft-to-draft link(s) not blocking; 0 baselined.`
- bookkeeping: Left unstaged (not bridge-rules scope): correction-integrity grain / bridge-restructure checklist lines in `spine.md` and `metadata/TODO.md` (would link untracked plans); `HANDOFF.md`, `INDEX.md`, this log; Lean/manuscript/grain/restructure proposals.

## Decisions
- Live rules live only in `docs/BRIDGES.md`. Other files point; they do not restate the tests.
- Attic sources stay for provenance. First-use rewrite tables were spent implementation and were cut.
- B1–B8 in the restructure plan stay a proposal, not current practice.

## Open / next
- Re-add grain / bridge-restructure open items to `spine.md` and `metadata/TODO.md` when those plans are tracked (or link via `spine.md` only).
- Bridge restructure D1–D5 still open.

## Key paths
- `docs/BRIDGES.md`
- `drafts/attic/field-claim-formalization-and-bridge-review-plan.md`
- `drafts/plans/attic/bridge-first-use.md`

## Commits
- `ba0291c8bb` — Centralize numbered-bridge create/refactor guidance in `docs/BRIDGES.md`.
