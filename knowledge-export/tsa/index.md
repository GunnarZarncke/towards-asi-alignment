# tsa

Shareable pulse for **Towards Superintelligence Alignment (TSA)**: what is in motion, what is blocked, funding posture, ideas, recorded errors, insights, and recent updates. 

**Canonical detail** lives in the public host repository [towards-asi-alignment](https://github.com/GunnarZarncke/towards-asi-alignment): agent instructions (`AGENTS.md`, `INSTRUCTIONS.md`, and related), lane plans under `drafts/plans/`, prior pulses in `knowledge-export/tsa/`, plus HANDOFF, `metadata/TODO.md`, experiments, and the book. This feed is a **curated extract**, not a second task list ([`drafts/plans/tsa-on-itself.md`](https://github.com/GunnarZarncke/towards-asi-alignment/blob/main/drafts/plans/tsa-on-itself.md) §1.1).

**Outside the host tree:** sibling and related repos — live summary tables in [`_related-repos-table.md`](_related-repos-table.md) (regenerated from host [`metadata/related-repos.yml`](https://github.com/GunnarZarncke/towards-asi-alignment/blob/main/metadata/related-repos.yml)); canonical catalog [`docs/RELATED_REPOS.md`](https://github.com/GunnarZarncke/towards-asi-alignment/blob/main/docs/RELATED_REPOS.md) on the host.

**Publication repo:** When published, readers clone `knowledge-tsa`; the root of that repository is this directory (plus `BUBBLE.md`). Each publication commit includes a `Source-Commit:` trailer with the full SHA of the matching commit on the host repo, so readers can correlate a pulse with the tree state that produced it.

## Usage

Read the **latest publication SUMMARY** before its LOG. Older pairs stay in the tree as frozen snapshots. Audience: collaborators, funders, and field contacts who want a short project pulse without browsing the full repo. Links point at the host repository and companion site. For deeper access, use normal collaboration channels (the host repo is public).

## Forwarding

**None.** Authored material from this knowledge export may be freely shared. Private or personal information such as phone numbers, private addresses etc. should not be present in this export. If so, please alert me.

## Publication pairs (LOG + SUMMARY)

Convention follows [EpistemicMemory](https://github.com/FlorianDietz/EpistemicMemory) paired files, adapted for bubble export:

| Phase | What you do |
|-------|-------------|
| **Drafting** | Work in one dated pair: `YYYY-MM-DD_tsa_LOG.md` + `YYYY-MM-DD_tsa_SUMMARY.md`. Append LOG entries at the bottom (`---` between entries). Rewrite the SUMMARY as the current rollup for **this** publication; keep **`Last updated:`** near the top. |
| **Publish** | Commit the export tree, then `bin/kx publish tsa --message "…"`. |
| **After publish** | **Do not edit** that pair. Open a **new** date prefix for the next publication and draft there. |

**Filename date:** calendar day when the **publication pair was opened** (not necessarily the `kx publish` day). Sorting `*_tsa_SUMMARY.md` lists editions in order.

**Frozen pairs in this feed:**

| Pair | Published |
|------|-----------|
| `2026-11-26_tsa_*` | 2026-11-27 (`Source-Commit` `79ae37fe15`) |
| `2026-12-03_tsa_*` | 2026-12-03 (`Source-Commit` `92a9993c23`) |
| `2026-12-05_tsa_*` | 2026-12-05 (`Source-Commit` `8f53dfcfb9`; publication `31ecd0216d`) |

**Draft pair (not published):** `2026-12-08_tsa_LOG.md` + `2026-12-08_tsa_SUMMARY.md` — append LOG / refresh SUMMARY until `bin/kx publish tsa`, then freeze and add a row above.

**Next publication:** publish or supersede the `2026-12-08` draft; do not edit frozen rows above.

**Legacy note:** Before 2026-12-05, some disclosures used extra LOG-only files and one rolling SUMMARY. Those are folded into the `2026-12-03` pair retroactively for a single readable history on the host; `knowledge-tsa` commit history still shows the older filenames until the next publish.