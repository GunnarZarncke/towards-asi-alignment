# 2026-12-15 — Corrigibility concept card

kind: new-work
uptake: status

## Trigger
The main corrigibility card on the site was the MB4 bridge card, which is hard to read. Add an accessible concept card for a general audience and funders: separate the different readings of corrigibility and link the funding project. MB4 should say it covers one formalized core aspect and link to the explainer.

Prompts: (chat thread; no telemetry id in session)

## Done
- content: New concept `corrigibility` (`metadata/concepts.yml` + `metadata/concepts/bodies/corrigibility.md`): primary aspects (shutdown, non-manipulation/MB4, selection/MB6) and secondary (goal modifiability, transparency, hard problem, interruptibility, low impact neighbors, CCI/oversight). LW tag crosswalk with `[LW core]` / `[TSA bridge]` tags; Good obedience quote; funding link. Glossary term with `bookLabels` ch25/ch28.
- content: MB4 retitled "MB4 — Corrigibility Under Manipulation"; scope note to concept card; MB4a/MB7c link text updated.
- housekeeping: Lens and funding related links; `site/.gitignore` for generated card; card footnotes CSS on `article`.
- housekeeping: Session log, HANDOFF, INDEX; commit at EoS.

## Verification
- `make check` → `## Check — pass` (earlier in session; glossary `bookLabels` fix).
- Astro dev: `/cards/concept/corrigibility/` 200; in-body card links 200 (after restructure).

## Open / next
- `lenses/lenses-and-frameworks.md` vs `lenses-data.mjs` drift (Divided authority section).
- `demos/appB-field-spring-map/data/snapshot.json` MB4 title stale.

## Key paths
- `metadata/concepts/bodies/corrigibility.md`
- `metadata/concepts.yml`, `metadata/bridges.yml`

## Commits
- `1b55330308` Add accessible corrigibility concept card and scope MB4 to its formal core.