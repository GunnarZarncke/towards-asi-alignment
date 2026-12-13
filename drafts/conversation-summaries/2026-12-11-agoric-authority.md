# 2026-12-11 — Agoric authority
kind: new-work
uptake: local

## Trigger
Formalize the divided-authority construction and its relation to invariance. Paraphrase only.

## Done
- content: Added AgoricAuthority to the Lean spine with a finite-path invariance equivalence and two release protocols.
- content: Added the Family B agoric construction candidate and generated the Divided authority card and lens overview entry.
- content: Cited the resource framing in Chapters 9 and 30 on divided authority and human guidance in automated research.

## Decisions
- Coalition membership is fixed along a path. Authority can change. Paths express possible outcomes.

## Open
- Verified on the pinned Lean 4.28.0 from formal/: `lean -o .lake/build/lib/lean/AlignmentProofSpine/AgoricAuthority.olean AlignmentProofSpine/AgoricAuthority.lean && echo "AgoricAuthority compiled"` returned `AgoricAuthority compiled`. Scope: standalone module.
