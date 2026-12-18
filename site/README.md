# Companion site

Static Astro site for *Towards Superintelligence Alignment*. The PDF remains the canonical long-form artifact; this site is an orientation layer (Start Here, [Field hub](https://towards-alignment.com/field/), cards, paths, field news, FAQ, book map).

**Working directory:** all npm commands below assume `cd site` first. This repo has no root `package.json`; a `node_modules/` folder at repo root is stray and safe to delete. See [`docs/BUILD.md`](../docs/BUILD.md) for the full build map.

## Why not open `dist/index.html` directly?

Built HTML expects a web server. Opening a file in the browser (`file://`) has no server at that path, so CSS and internal links break.

Use a local dev server instead.

## Local development (recommended)

From anywhere (script resolves the repo root):

```bash
/path/to/towards-asi-alignment/serve-site.sh
```

Or from the repo root:

```bash
./serve-site.sh
```

The script stops any previous local Astro server, syncs content, starts a **metadata watcher** (re-runs incremental `npm run sync` when you edit field news, predictions, chapters, memes, etc.), starts the dev server, and prints the URL (default: **http://localhost:4321/**). Use `./serve-site.sh --no-watch-sync` to turn the watcher off. Example chapter: **http://localhost:4321/book/ch06/**.

Local dev and production both use site root `/` (custom domain **https://towards-alignment.com/**).

Manual equivalent:

```bash
cd site
npm install
npm run sync   # generate + chapter/card sync; skips steps whose inputs are unchanged
npm run dev
```

After a fresh clone, `npm run sync` regenerates gitignored manuscript `.tex` fragments (`metadata/*-index.tex`, `tables/part-roadmap.tex`, etc.) before resolving cross-references. Same step runs in CI (`prebuild`).

`npm run dev` syncs chapter metadata from `metadata/book.yml`, then starts Astro with hot reload. Edit cards under `src/content/cards/` or pages under `src/pages/` and refresh.

Most root-level cards (concept, glossary, bridge, projection, release) are **generated** from `metadata/concepts.yml`, `metadata/bridges.yml`, `metadata/projections.yml`, and `RELEASE_NOTES.md` — edit the YAML roster or body file under `metadata/concepts/bodies/`, not the generated `.md` card, then re-run `npm run sync`. `npm run check:concepts` diffs the roster against the generated output (and the search index) without writing, for CI.

## Preview the production build

To test exactly what GitHub Pages will serve:

```bash
./serve-site.sh --preview
```

Manual equivalent:

```bash
cd site
npm run build
npm run preview
```

## Build only

```bash
cd site
npm run build
```

Output: `site/dist/`

## Content layout

| Path | Purpose |
|------|---------|
| `src/pages/` | Routes (Start Here, **`/essay/`**, FAQ, book map, **`/field/`**, **`/predictions/`**, card/path indexes, `/glossary/`, `/notation/`, `/updates/`, `/news/`) |
| `src/content/cards/` | Short concept, bridge, artifact, glossary, **essay**, **lens**, and **release** cards — most are generated; essays are hand-authored (`type: essay`); lenses from `scripts/lib/lenses-data.mjs` |
| `src/pages/updates/` | Releases & updates — newest version card first (`CardSection` initial count 1) |
| `src/content/reading-paths/` | Fixed audience reading paths (loaded at build/dev time) |
| `metadata/concepts.yml` | Roster for concept/glossary/gem/institutional/objection/standalone-claim cards; bodies in `metadata/concepts/bodies/*.md`; optional `claimId` link to `metadata/claims-ledger.md` |
| `metadata/bridges.yml` | Roster for the `mb1`–`mb10` + `bridge-assumptions` cards; cross-checked against `appendices/appB-bridge-crosswalk.tex` |
| `metadata/projections.yml` | Roster for field-projection cards (external agenda ↔ book invariants; display title `Field projection — ...`) |
| `reference/field-agendas/data/` | Source YAML for field hub, agenda cards, and regenerated `field-agenda-index.md` |
| `scripts/sync-concepts.mjs` | Generates cards from `concepts.yml` plus `src/data/{glossary,part-gems,standalone-claims}.json`; `--check` diffs without writing |
| `scripts/sync-bridges.mjs` | Generates bridge cards from `bridges.yml` (+ appB parse); `--check` diffs without writing |
| `scripts/sync-projections.mjs` | Generates projection cards from `projections.yml` plus `src/data/field-projection{,-gems}.json`; `--check` diffs without writing |
| `scripts/sync-field-agendas.mjs` | Generates agenda cards from `reference/field-agendas/data/` plus `src/data/field-agendas.json`; regenerates `field-agenda-index.md` (outputs carry a `GENERATED FILE` banner — edit YAML only); `--check` diffs without writing |
| `scripts/sync-field-news.mjs` | Generates related-news cards from `field-news.yml` plus `src/data/field-news.json`; `--check` diffs without writing |
| `scripts/sync-notation.mjs` | Generates `src/data/notation.json` for `/notation/` from `metadata/notation.md` (no per-symbol cards) |
| `scripts/sync-releases.mjs` | Generates release cards + the `/updates/` hub card from `RELEASE_NOTES.md` |
| `scripts/build-search-index.mjs` | Generates `public/search-index.json` from site cards and notation (excludes bibliography reference cards and `status: draft`) |
| `scripts/sync-chapter-cards.mjs` | Generates chapter/appendix cards; `overviewOnly` appendices (e.g. `appM`) render as case-study hubs at `/cards/appendix/{id}/` with full synced text at `/cards/appendix/{id}/full/` |
| `scripts/sync-chapters.mjs` | Syncs chapter/appendix LaTeX to `src/content/book/` via `scripts/lib/tex-convert.mjs`; `\authbar{…}` keys become optional section/subsection heading chips (Notes panel toggle) |
| `scripts/sync-book-yml.mjs` | Generates `src/data/book.json` from `metadata/book.yml` |
| `scripts/sync-experiments.mjs` | Generates `src/data/experiments.json` and experiment cards from `metadata/experiments.yml` plus `metadata/experiments-backtests.yml` (one card per backtest). Writes three class overview cards plus one card per line, with GitHub source and results URLs. |
| `scripts/sync-predictions.mjs` | Generates `src/data/predictions.json` and prediction cards from `metadata/predictions.yml` (`title` = TSA label; `metaculusShortTitle` / `longTitle` = listing text) plus scope/YES bars from `appendices/appP-bridge-predictions.tex`. |
| `astro.config.mjs` | Site URL (`https://towards-alignment.com`), `@astrojs/sitemap`, build options |
| `public/robots.txt` | Crawler rules, sitemap index URL, pointer to `llms.txt` |
| `public/llms.txt` | Bot / LLM orientation (synced from repo-root `llms.txt` via `sync-bot-orientation.mjs`) |
| `public/llms-full.txt` | Expanded orientation bundle (`llms.txt` + `reviewing-for-agents.md`) |
| `public/reviewing-for-agents.md` | Read-only review guide for agents (from `REVIEWING_FOR_AGENTS.md`) |
| `public/search-index.json` | Flat JSON index for programmatic lookup (built by `build-search-index.mjs`); documented at `/search-index/` |
| `public/og-image.png` | Default Open Graph / Twitter preview image (1200×630) |
| `scripts/lib/preview-image.mjs` | Resolves card `previewImage` (explicit → body image → chapter JPEG → news meme) |
| `src/lib/seo.ts` | Site name, canonical URL helpers, default description |

## Card graphics

When you add or edit a card, decide its preview image and any in-page figure before syncing:

1. **Edit the source**, not generated cards: YAML roster + body file for concepts/bridges/projections/news; hand `.md` for artifacts.
2. **Pick a graphics path:** none (site default og-image) · concept logo (in-page only) · chapter illustration JPEG · field-news meme · custom `previewImage` path · first `<img>` / markdown image in the body.
3. **Run the matching sync:** e.g. `sync:field-news-memes` + `sync:field-news`, or `sync:chapter-illustrations` + `sync:chapter-cards`.
4. **`previewImage` sets `og:image` and RSS enclosures** for news cards; chapter cards pick up opening JPEGs automatically when present under `public/figures/illustrations/web/`.

See also the **Card graphics** table in root [`AGENTS.md`](../AGENTS.md) (Companion site section).

## Sortable tables

Opt-in client sort (~3.7 KB `public/sortable-tables.js`, no npm dep). On a table: `data-sortable-table`. On sortable `<th>`: `data-sortable`, `data-sort-type="text"|"number"`, `data-col-index`. Optional `data-sort-value` on cells; table-level `data-sort-default-col` / `data-sort-default-dir`. Include `<SortableTables />` once per page (or per component). Wide matrices (field coverage grid, spec sheet) intentionally excluded.

## Deploy

Pushes to `main` run `.github/workflows/site.yml`, which builds `site/` and pushes `site/dist/` to the `gh-pages` branch via **branch-based** publishing (`peaceiris/actions-gh-pages`) on `ubuntu-24.04`.

This is **not** a custom GitHub Actions Pages deployment (the Deployment API). With custom Actions deployments, the domain is configured only in repository settings and a deployed `CNAME` file is ignored. Here, branch publishing applies: the workflow’s `cname: towards-alignment.com` writes `CNAME` on `gh-pages`, which GitHub Pages reads for the custom domain.

**One-time GitHub setup** (after the first successful workflow run creates `gh-pages`):

1. **Settings → Pages**
2. **Source:** Deploy from a branch
3. **Branch:** `gh-pages` / `/ (root)`
4. **Custom domain:** `towards-alignment.com` (DNS must point at GitHub Pages; align with the workflow `cname` value)
5. **Enforce HTTPS** once the certificate is ready

## Production analytics (optional)

Cloudflare Web Analytics uses `PUBLIC_CF_WEB_ANALYTICS_TOKEN` (see `site/.env.example`; CI: GitHub secret of the same name). PostHog page metrics load only on **production builds** when `PUBLIC_POSTHOG_PROJECT_TOKEN` is set at build time (`PUBLIC_POSTHOG_HOST`, default EU). Dev (`npm run dev`) sends neither product-analytics bundle.

Live URL: **https://towards-alignment.com/**

**Redirect chain** (desired end state):

```text
https://gunnarzarncke.github.io/towards-asi-alignment/<path>
    └── GitHub-managed 301 redirect
          └── https://towards-alignment.com/<path>
```

The Astro build serves at site root (`base` omitted); only the deployment prefix is removed from URLs. After the custom domain is active, verify:

```bash
curl -I https://gunnarzarncke.github.io/towards-asi-alignment/
curl -I https://gunnarzarncke.github.io/towards-asi-alignment/cards/concept/subsumption-corrigibility/
curl -I https://gunnarzarncke.github.io/towards-asi-alignment/towards-superintelligence-alignment.pdf
```

The book PDF is copied into `site/public/` during build (`npm run copy:pdf`) from `dist/pdf/towards-superintelligence-alignment.pdf` (run `./build.sh` locally) or, when that file is missing, fetched from the latest GitHub Release asset (automatic in CI). Nav **PDF**, Start Here, and the book map link to `/towards-superintelligence-alignment.pdf` on this domain — no GitHub login required.

We use branch push (`peaceiris/actions-gh-pages`) instead of the GitHub Pages Deployment API because overlapping `actions/deploy-pages` runs stalled in `deployment_queued` for the full 10-minute timeout (July 2026; see `drafts/conversation-summaries/archive/2026-07/2026-07-02-pages-deploy-gem-publications.md`, commit `db18093`). Branch publishing uses a different pipeline and deploys in ~1 minute.

**CI notices:** With branch-based publishing, GitHub also runs its built-in **pages build and deployment** workflow on each `gh-pages` push. That workflow may show Node 20 / `upload-artifact@v4` and `ubuntu-latest` migration notices — GitHub-controlled, not fixable from this repo without switching back to the Deployment API and risking the queue stall again.
