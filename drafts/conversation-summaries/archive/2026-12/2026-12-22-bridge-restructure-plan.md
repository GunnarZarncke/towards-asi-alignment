# 2026-12-22 — Bridge restructure plan

kind: notes
uptake: status

## Trigger
After the grain change, the author questioned `MB4a`'s status and the missing row for coverage/no-bypass, then asked for a direction for the spine, small steps before 2.0, bridge admission rules, and a detailed plan. No implementation.
Prompts: `d4a9bbcf-26b3-40ce-9349-7198537b2b71`, `49186d6a-17ff-46f2-a9d8-2f1371a717bd`, `49dd631d-8e9d-4900-a84d-255cd69b00f7`, `3c1f3980-af00-44a8-a347-856417cd4bd0`, `17dae3d8-cb51-4a3f-b282-483a0511f56a`, `dd26a85c-3d3e-41a8-90b2-02907be0fb19`

## Done
- content: Wrote `drafts/plans/spine/bridge-restructure.md` (findings F1–F6, arrow roles, admission rules B1–B8, steps R0–R7, 2.0 items V1–V5, decisions D1–D5). Pointer added in `spine.md`.
- content: Probe theorems compiled in a scratch file outside the repo, since removed: the top certification conclusion follows with no `MB*` in `#print axioms`; without `hinv` the layers use `MB7a`, `MB7b`, `MB7c`, `MB9`. No Lean file changed.

## Decisions
- Author: `MB4` and `MB4a` stay as stable references. The `MB4a` theorem gets a content name with a redirect.
- Everything else in the plan is a proposal.

## Open / next
- Author decisions D1–D5. Recommended first step: R0, together with R2.
- R4 waits for the author's review of the grain manuscript calibration.

## Key paths
- `drafts/plans/spine/bridge-restructure.md`
- `formal/AlignmentProofSpine/Certification.lean`
- `formal/AlignmentProofSpine/Evidence.lean`
- `formal/AlignmentProofSpine/SpineModel.lean`

## Commits
- none
