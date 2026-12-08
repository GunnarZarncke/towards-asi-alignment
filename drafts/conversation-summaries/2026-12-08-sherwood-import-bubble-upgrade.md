# 2026-12-08 — Sherwood import, bubble connector upgrade, export draft

kind: housekeeping
uptake: status

## Trigger

Sherwood Moore knowledge import; refresh imports; synthesis on Woody Q2; TODO for connection exemplars; check bubble-connector-template `main` and upgrade; end-of-session commit.
Prompts: (session paraphrase)

## Done

- housekeeping: `bin/kx import SherwoodMoore sherwood --url git@github.com:SherwoodMoore/knowledge.git`; `SYNTHESIS.md` + handoff (`de76dd2761`, `da18f62e46`).
- content: `knowledge-export/tsa/2026-12-08_tsa_*` draft pulse; `index.md` draft pair note (`e1d3e81acf`); SUMMARY `index.md#usage` link (`67c896f507`).
- housekeeping: `metadata/TODO.md` Sherwood Q2 exemplars outreach item (`8ecb40124a`).
- housekeeping: Vendored docs/tests to [bubble-connector-template](https://github.com/GunnarZarncke/bubble-connector-template) `b9189be` (`KNOWLEDGE_EXCHANGE.md`, `tests/kx_test.sh`; `bin/kx` unchanged); `AGENTS.md` sensitivity + SUMMARY/index policy; `SYNTHESIS.md` fork rows (Draft epistemic integration, refresh at conversation start, commit export / ask publish); `docs/MAINTAINER.md`.
- verification: `bash tests/kx_test.sh` → `all tests passed`.
- notes: `kx refresh --all` — no upstream movement on Observatory or Sherwood.

## Decisions

- No `AGENT_INSTRUCTIONS.md` in host; rules stay `AGENTS.md` + `SYNTHESIS.md`.
- Epistemic integration **Draft**; import refresh at non-trivial session start; may commit `knowledge-export/` while drafting, `kx publish` explicit only.
- Observatory + Sherwood SYNTHESIS subsections marked **Owner-written** (import/digest requested).
- Sherwood Q2 exemplars deferred to `drafts/outreach/sherwood-q2-connection-examples.md` (Outreach board).

## Open / next

- Push `main` (ahead of origin) when asked.
- `bin/kx publish tsa` when ready (draft `2026-12-08` pair).
- Sherwood Q2 exemplars before Thu 10 Dec discussion (optional).
- `bin/kx publish tsa` after this commit stamps connector `version` on next publish.

## Key paths

- `knowledge-import/SherwoodMoore/sherwood/`
- `bin/kx`, `KNOWLEDGE_EXCHANGE.md`, `tests/kx_test.sh`, `SYNTHESIS.md`, `AGENTS.md`
- `knowledge-export/tsa/2026-12-08_tsa_*`

## Commits

- Prior in session: `de76dd2761` … `67c896f507` (see INDEX).
- `0c9a212605` Upgrade bubble connector to template main b9189be