# 2026-12-22 — Safety-case component deadline notes

kind: new-work
uptake: local

## Trigger
User asked that each P(safety case) component deadline description mention the relevant market (by editing text, not programmatic templating). End-of-session commit requested.

## Done
- content: `metadata/safety-case-model.yml` — added hand-written `deadlineNote` on spine components, correction OR route members, and scope rows; tightened hidden-coordination scope `note`.
- content: `site/src/components/PredictionsSafetyCaseDemo.astro` — read `deadlineNote` into `paramMeta` for deadline sliders; reverted multi-line expand buttons and long tooltip titles.
- bookkeeping: `site/src/data/safety-case-model.json` synced via `node site/scripts/sync-safety-case-model.mjs`.

## Decisions
- `deadlineNote` in the manifest is the inspector/leaf-drawer copy for deadline probability `p`; factor `note` stays for composition semantics. Expand-button `title` attributes unchanged from pre-session behavior.

## Open / next
- Optional: `deadlineNote` for condition `m9` if the hidden-route antecedent slider should carry the same pattern.
- Untracked `drafts/predictions-post.md` and related prediction drafts not staged (user material).

## Key paths
- `metadata/safety-case-model.yml`
- `site/src/components/PredictionsSafetyCaseDemo.astro`

## Commits
- `f2d6fc589c` Add hand-written deadline notes for safety-case component markets.