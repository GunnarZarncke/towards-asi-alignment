# tsa

Shareable pulse for **Towards Superintelligence Alignment (TSA)**: what is in motion, what is blocked, funding posture, ideas, recorded errors, insights, and recent updates.

**Canonical detail** lives in the public host repository [towards-asi-alignment](https://github.com/GunnarZarncke/towards-asi-alignment): agent instructions (`AGENTS.md`, `INSTRUCTIONS.md`, and related), lane plans under `drafts/plans/`, this export tree, plus HANDOFF, `metadata/TODO.md`, experiments, and the book. This feed is a **curated extract**, not a second task list ([`drafts/plans/tsa-on-itself.md`](https://github.com/GunnarZarncke/towards-asi-alignment/blob/main/drafts/plans/tsa-on-itself.md) §1.1).

**Outside the host tree:** sibling and related repos — live summary tables in [`_related-repos-table.md`](_related-repos-table.md) (regenerated from host [`metadata/related-repos.yml`](https://github.com/GunnarZarncke/towards-asi-alignment/blob/main/metadata/related-repos.yml)); canonical catalog [`docs/RELATED_REPOS.md`](https://github.com/GunnarZarncke/towards-asi-alignment/blob/main/docs/RELATED_REPOS.md) on the host.

**Publication repo:** When published, readers clone `knowledge-tsa`; the root of that repository is this directory (plus `BUBBLE.md`). Each publication commit includes a `Source-Commit:` trailer with the full SHA of the matching commit on the host repo, so readers can correlate a pulse with the tree state that produced it.

## Usage

Read [`SUMMARY.md`](SUMMARY.md) first. [`CHANGELOG.md`](CHANGELOG.md) lists what the owner wants readers to notice; git history shows every change. Audience: collaborators, funders, and field contacts who want a short project pulse without browsing the full repo. Links point at the host repository and companion site. For deeper access, use normal collaboration channels (the host repo is public).

## Forwarding

**None.** Authored material from this knowledge export may be freely shared. Private or personal information such as phone numbers, private addresses etc. should not be present in this export. If so, please alert me.

## Files: SUMMARY + CHANGELOG

[`SUMMARY.md`](SUMMARY.md) is the **current state**: rewrite in place when something changes; keep **`Last updated:`** near the top. Link to Usage and Forwarding here; do not copy those sections into SUMMARY.

[`CHANGELOG.md`](CHANGELOG.md) is **append-only**: before `bin/kx publish tsa`, add an entry at the bottom (`---` between entries) for what readers should notice. A publication with no new entry means nothing selected.

To publish: commit the export tree, then `bin/kx publish tsa --message "…"`.

### Earlier editions (dated pair layout)

Before 2026-12-15 the feed used matched `YYYY-MM-DD_tsa_LOG.md` + `YYYY-MM-DD_tsa_SUMMARY.md` pairs per publication. Those files remain as **frozen snapshots**; do not edit them.

| Pair | Published |
|------|-----------|
| `2026-11-26_tsa_*` | 2026-11-27 (`Source-Commit` `79ae37fe15`) |
| `2026-12-03_tsa_*` | 2026-12-03 (`Source-Commit` `92a9993c23`) |
| `2026-12-05_tsa_*` | 2026-12-05 (`Source-Commit` `8f53dfcfb9`) |

**Latest publication (SUMMARY+CHANGELOG layout):** 2026-12-17 — `knowledge-tsa` `05baf4b2a5`; host `Source-Commit` `c5c50e01b4`.

**Next publication:** refresh `SUMMARY.md` and optionally append `CHANGELOG.md`, commit, then `bin/kx publish tsa`.