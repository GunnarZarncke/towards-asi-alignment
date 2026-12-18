# Building the manuscript

**Maintainer checklists** (field news → quiz, symbols → graphs, releases, etc.): [`docs/MAINTAINER.md`](MAINTAINER.md).

**Requirements:** TeX distribution with `latexmk`, `pdflatex`, `biber`, and the `memoir` class; **Python 3** with **PyYAML** for generation and checks (see below).

## Python virtualenv (`.venv/`)

Several generators and gates read YAML metadata (`metadata/book.yml`, quiz banks, field-agenda stance files, etc.). System `python3` on macOS typically **does not** include PyYAML.

One-time setup at repo root:

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
```

After that, either `source .venv/bin/activate` or call `.venv/bin/python` directly. Wrapper scripts (`./scripts/check.sh`, `./scripts/generate_manuscript_tex.sh`, `./build.sh`, `./serve-site.sh`) resolve `.venv/bin/python` automatically via `./scripts/resolve_python.sh`. If PyYAML is missing, that helper prints the setup commands above.

Per-experiment Python envs (e.g. `experiments/graded-lab-simulation/.venv/`) are separate; see each experiment's `README.md` / `REPRODUCTION.md`.

## Build map (read this first)

This repo has **separate build roots**. There is **no** root `package.json`; npm commands belong in subdirectories only.

| What | Working directory | Command | Output |
|------|-------------------|---------|--------|
| **PDF (manuscript)** | repo root | `./build.sh` or `make pdf` | `dist/pdf/towards-superintelligence-alignment.pdf` |
| **Manuscript checks** | repo root | `make check` / `./scripts/check.sh` | (stdout; CI job Summary) |
| **Companion site** | repo root *or* `site/` | `./serve-site.sh` (dev) · `./serve-site.sh --preview` (prod-like) | `site/dist/` |
| **Site build only** | `site/` | `npm ci && npm run build` | `site/dist/` |
| **Chapter demos** | repo root *or* `demos/` | `./serve-demos.sh` | static server on `:8765` |
| **Demo TS rebuild** | `demos/` | `npm ci && npm run build` | `demos/chNN-*/` compiled `.js` |
| **Lean spine** | repo root *or* `formal/` | `make lean` / `./formal/check.sh` | `.lake/` build cache |

**`node_modules` locations (gitignored, never committed):**

- `site/node_modules/` — Astro companion site (**expected** after `cd site && npm ci`)
- `demos/node_modules/` — esbuild/vitest for demo bundles (**optional** unless editing TypeScript)
- **Repo-root `node_modules/`** — **not expected**. Usually created by mistake (`npm install`, `npm exec`, or `npx` run from the repo root). Safe to delete; nothing in this project uses it.

**Common mistakes**

- Running `npm install` or `npm exec astro …` from the repo root → creates stray root `node_modules/`
- Running `npm run build` without `cd site` first
- Opening `site/dist/index.html` directly — use `./serve-site.sh` or `npm run preview` in `site/`

From repo root, prefer wrapper scripts: `./build.sh` (PDF), `./serve-site.sh` (site), `./serve-demos.sh` (demos).

---

```bash
make generate       # emit build-time .tex fragments (not in git)
./build.sh          # or: make pdf  (generate + full latexmk build)
make biber          # regenerate fragments + pdflatex → biber → pdflatex ×2
./clean.sh          # or: make clean
make check          # generate + structure/citation/quiz/field gates (CI: .github/workflows/check.yml)
make wordcount      # approximate chapter word counts
make bookstats      # markdown report → metadata/book-stats.md
make todos          # list [STUB] / TODO markers
make hooks          # core.hooksPath=.githooks (edit-attribution trailers)
make snap-start     # manual agent-start snapshot (non-Claude/Cursor tools)
make snap-end       # manual agent-end snapshot

```

Output: [`dist/pdf/towards-superintelligence-alignment.pdf`](../dist/pdf/towards-superintelligence-alignment.pdf)

## Generated `.tex` fragments (not in git)

`book.tex` `\input`s several files that are **generated at build time** and listed in `.gitignore`:

| Output | Generator |
|--------|-----------|
| `tables/part-roadmap.tex` | `scripts/generate_tables.py` |
| `metadata/global-nocite.tex` | `scripts/generate_global_nocite.py` |
| `metadata/notation-index.tex` | `scripts/generate_notation_appendix.py` |
| `metadata/axiom-budget-index.tex` | `formal/scripts/check_axiom_budget.py --no-lean` |

Run `make generate` (or any build/check target) before compiling if these files are missing.

All of the above are wrapped by `scripts/generate_manuscript_tex.sh`, which also runs `scripts/generate_related_repos.py` (`docs/RELATED_REPOS.md`, `llms.txt` blocks, site `related-repos.json`) and regenerates **symbol-census / concept-graph** outputs (`metadata/symbol-census/`, `metadata/concept-graph/` — gitignored `.dot` / coverage markdown). `make check` runs this before the markdown link gate; `generate_related_repos.py --check` also runs in `scripts/check.sh`.

## Biber troubleshooting

If `biber` fails silently or stops after `Found BibTeX data source ...`, suspect stale/corrupt generated files or a missing/corrupt PAR cache before blaming bibliography syntax:

```bash
./clean.sh
make biber
```

`make biber` regenerates the manuscript `.tex` fragments, creates `.biber-par-cache/`, clears stale `references/*.bib.blg` logs, sets `PAR_GLOBAL_TMPDIR`, and runs `pdflatex → biber → pdflatex ×2`. For a full PDF after that, run `./build.sh`.

For diagnosis only: `PAR_GLOBAL_TMPDIR="$PWD/.biber-par-cache" biber book` (after at least one `pdflatex book.tex`).

## Lean dependency spine

Same command locally and on GitHub Actions (`.github/workflows/lean.yml`):

```bash
make lean                 # or: ./formal/check.sh
```

That is `lake exe cache get && lake build`, then `formal/scripts/check_axiom_budget.py` and `check_spine_model.py`. CI runs `leanprover/lean-action` for the toolchain and `lake build`, then `./formal/check.sh --no-build` so the Python guards are not duplicated. The script prints a short report (and writes the Actions job Summary). `make check` still uses `check_axiom_budget.py --no-lean` only to regenerate the Appendix G table from the checked-in ledger. On `main`, GitHub requires the **Lean** and **Check** jobs (not the Site/Pages build).

See [`formal/README.md`](../formal/README.md) and [`formal/LeanProofSpineImplementationBrief.md`](../formal/LeanProofSpineImplementationBrief.md).

## Companion site

From repo root (recommended — installs `site/node_modules` if missing):

```bash
./serve-site.sh              # dev server (incremental sync on metadata edits)
./serve-site.sh --no-watch-sync   # dev without the metadata watcher
./serve-site.sh --preview    # production-like preview
```

Manual equivalent (`site/` only — do **not** run npm from repo root):

```bash
cd site && npm ci && npm run build
```

`npm run sync` (and `prebuild`) runs `../scripts/generate_manuscript_tex.sh` first so gitignored build-time `.tex` fragments exist before chapter sync resolves `\label`/`\ref` targets (e.g. `tab:appi-axiom-budget` in Appendix G).

Sync and generate skip a step when its input files are byte-for-byte unchanged and the step's outputs are already on disk. That includes the Lean-spine parse inside the symbol census, the chapter conversion, graph renders, and (for `./serve-site.sh`) the local sitemap build. Stamps live in gitignored `.cache/`. `STEP_STAMP_FORCE=1` rebuilds every step. A fresh CI checkout has no stamps, so it still runs the full chain. Individual `npm run sync:*` scripts still run immediately; only `npm run sync` is incremental.

See [`site/README.md`](../site/README.md). Chapter sync maps `\authbar{…}` keys to optional heading chips (Notes panel toggle; see Preface authorship note).

## Repository map

```text
book.tex                    # root LaTeX file
INSTRUCTIONS.md             # editorial mission, style, source canon
AGENTS.md                   # agent behavior and handoff rules
metadata/book.yml           # chapter status (source of truth)
chapters/                   # ch01–ch48
formal/                     # Lean 4 dependency spine
experiments/                # five simulation lines + backtest/ (W- findings)
site/                       # Astro companion site
```
