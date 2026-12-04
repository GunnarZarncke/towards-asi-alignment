# 2026-11-30 — Practical LLM blinding protocol

kind: new-work
uptake: local

## Trigger
User asked to copy `regional-sim/drafts/porter-blinding-lessons.md` into drafts and rewrite it as a general blinding protocol: applications (TSA sims, Porter), lessons, and derived rules, using matching issues from this repo's simulation runs and conversation logs.
Prompts: paraphrase-only

## Done
- content: `drafts/practical-llm-blinding-protocol.md` — assumptions, goals, procedure, TSA and Porter applications, lessons, derived rules.
- content: Revision after review: dropped the round-by-round frame. Goal is that a simulation hypothesis does not run the work. A report that something looks simulated is a hint log. Exact twins and population snapshots are wrapped as statistical twins.
- bookkeeping: Pointers in `docs/METHODOLOGY.md` (document map + blind-generation lead), `drafts/README.md`, HANDOFF, INDEX.

## Decisions
- Binding prompts and checkers stay in each line's `BLIND_GENERATION.md`, `scripts/sandboxed-agent-mcp/BLINDING.md`, and `site/src/content/quiz/BLIND_EVAL.md`. This draft is the cross-application procedure, including Porter, which those files do not cover.
- Concealment of artificiality is not a goal. Rubric withholding stays a separate requirement so the artifact is not fitted to the score.
- Run histories stay in the line documents and in `regional-sim/drafts/porter-blinding-lessons.md`.

## Open / next
- Porter packet checklist in the source note (sanitized diary copy, export wording, reviewer addendum) is still open work in `regional-sim`. This doc does not do that pass.
- Optional: short goal block in `experiments/goal-agent-simulation/BLIND_GENERATION.md` (discussed; not added this session).

## Key paths
- `drafts/practical-llm-blinding-protocol.md`
- `docs/METHODOLOGY.md` § Blind generation
- `regional-sim/drafts/porter-blinding-lessons.md`

## Commits
- `3a56bc458e` Add practical LLM blinding protocol draft for TSA sims and Porter.
