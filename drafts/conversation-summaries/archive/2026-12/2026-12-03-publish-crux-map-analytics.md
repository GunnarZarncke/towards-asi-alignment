# 2026-12-03 — Published chapter demo PostHog

kind: correction  
uptake: gate

## Trigger

Reviewed and merged `fix/publish-crux-map-analytics`; fix nits and commit.

Prompts: (paraphrase-only — no prompt id in transcript)

## Done

- **gate** — Merged `052e101843` (shared PostHog assets on `publishChapterDemos`, relative script paths in demo HTML).
- **gate** — `48658dcd90`: publish copies `demos/posthog.js` (relative SDK import) and `demo-boot.mjs`; `make check` runs `publish-demo-analytics.test.mjs`.

## Decisions

- Keep dev (`serve.py` absolute routes) and publish (relative `chapter-demos/` bundle) as one canonical `demos/posthog.js` with a publish-time path rewrite.

## Open / next

- Push `main` (ahead of `origin/main` by 2 commits); confirm site deploy and `/chapter-demos/appB-field-spring-map/` loads.

## Key paths

- `site/scripts/lib/publish-demo-analytics.mjs`, `site/scripts/lib/publish-chapter-demos.mjs`, `scripts/check.sh`

## Verification

- `node --test site/scripts/lib/publish-demo-analytics.test.mjs` → 2 pass, 0 fail (2026-12-03).

## Commits

- `052e101843` Fix missing shared analytics assets in published chapter demos
- `48658dcd90` Reuse demos PostHog sources on publish and gate the check.