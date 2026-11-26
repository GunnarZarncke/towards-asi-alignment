# Bubble Connector — SYNTHESIS (TSA)

Relates the `tsa` export feed to imported bubble feeds and to the rest of this repository. **Private to this repo** unless copied into `knowledge-export/tsa/`. Command reference: [`KNOWLEDGE_EXCHANGE.md`](KNOWLEDGE_EXCHANGE.md).

---

## Fork decisions

| Topic | Decision |
|-------|----------|
| Owner | Gunnar Zarncke |
| Host repo | Public (`towards-asi-alignment`). No separate private journal; canonical status stays in HANDOFF, TODO, and the manuscript. |
| Feed name | `tsa` → publication repo `knowledge-tsa` (distinct from feeds in other repos). |
| `Source-Commit` | Intentional correlation: each publication commit records the full SHA of the matching commit here; readers may open that object on GitHub. |
| First publish (when asked) | No `gh` on this machine: run `bin/kx create tsa --visibility public` for printed steps, or manual empty `knowledge-tsa` + `git remote add kx-export-tsa …` + `bin/kx publish tsa`. Public repo needs no invite to read. |
| `add-reader` | Only on explicit request; exposes full publication history; personal-account repos invite with write permission. Prefer public visibility over named readers. |
| Republishing imports | Do not copy `knowledge-import/` into an export unless explicitly allowed for that audience. |
| Withhold | Phone numbers, secrets, personal data (session-log bar), unverified agent-drafted feed text, full grant-application bodies. |
| `import` / `refresh` | Commit locally; do not push this repo unless asked. |
| Checks | `make check` and `./build.sh` must not require submodules to be initialized. |

---

## Own feeds

### tsa — `knowledge-export/tsa/`

**Audience:** Collaborators, funders, and field contacts who want a short project pulse without browsing the full repo.

**Discloses:** Working threads, blockers, funding posture (public-only), new ideas at sketch level, recorded errors/negatives, insights, and milestone updates — distilled from canonical internal files.

**Withholds:** Manuscript drafts as the primary artifact (link to site instead), session logs in bulk, `SYNTHESIS.md`, imports, and anything in the withhold row above.

**Status:** Published 2026-11-27 to [GunnarZarncke/knowledge-tsa](https://github.com/GunnarZarncke/knowledge-tsa) (initial publication `dedc31a6`; host `Source-Commit` `79ae37fe15`).

---

## Imported knowledge

*(No feeds imported yet.)*

---

## Connections

*(No cross-feed connections written yet.)*

---

## External sharing

- The export tree is the disclosure. `SYNTHESIS.md` and the full repo remain the working copy.
- Publication history lives only in `knowledge-tsa` after `bin/kx publish tsa`.
- Imported feeds inform private notes when asked; they do not auto-enter the export.