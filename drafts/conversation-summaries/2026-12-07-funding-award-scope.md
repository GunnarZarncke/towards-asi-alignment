# 2026-12-07 — Funding award scope

kind: correction
uptake: status

## Trigger

Implement the field-mapping umbrella and distinguish the funded corrigibility protocol from the full proposal.

## Done

- content: The field-mapping card records the umbrella award and identifies candidate work from the field plans; the Crux Map keeps its URL as a component, without a separate ask.
- content: The corrigibility card retains the original paragraphs, milestone structure, and budget table, and distinguishes the funded protocol freeze from the original full-plan estimate without changing implementation status.
- content: Corrigibility funding-status blurb now names Milestone 0 and the log-versus-consequence distinction.
- bookkeeping: Updated the funding listings and superseded the old standalone Crux Map grant instructions.

## Verification

- `cd site && npm run build:search-index && ./node_modules/.bin/astro build`: `[build] Complete!`
- Rendered-output check: `Funding pages, listings, award amounts, and search coverage verified.`

## Trigger (late)

- User: keep corrigibility card closer to original grant prose; clarify whether $40k scope is represented accurately.
