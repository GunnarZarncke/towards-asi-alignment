// Incremental `npm run sync`. Each step runs only when its input bytes changed
// or an output is missing. STEP_STAMP_FORCE=1 rebuilds every step.
import { spawnSync } from "node:child_process";
import path from "node:path";
import { fileURLToPath } from "node:url";

const siteRoot = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const repoRoot = path.resolve(siteRoot, "..");
const stamp = path.join(repoRoot, "scripts", "step_stamp.py");

const py = "python3";

function run(command, args, cwd) {
  const result = spawnSync(command, args, { cwd, stdio: "inherit" });
  if (result.error) {
    console.error(result.error.message);
    process.exit(1);
  }
  if (result.status !== 0) process.exit(result.status ?? 1);
}

function step(name, cmd, inputs, outputs = [], outputDirs = [], extra = []) {
  run(
    py,
    [
      stamp,
      "run",
      name,
      ...inputs.flatMap((item) => ["--input", item]),
      ...outputs.flatMap((item) => ["--output", item]),
      ...outputDirs.flatMap((item) => ["--output-dir", item]),
      ...extra,
      "--cwd",
      siteRoot,
      "--",
      ...cmd
    ],
    repoRoot
  );
}

run("bash", ["scripts/generate_manuscript_tex.sh"], repoRoot);

const cards = "site/src/content/cards";
const libs = "site/scripts/lib";

step(
  "sync:book",
  ["node", "scripts/sync-book-yml.mjs"],
  ["metadata/book.yml", "site/scripts/sync-book-yml.mjs"],
  ["site/src/data/book.json"]
);

step(
  "sync:hanson-abstractions",
  ["node", "scripts/sync-hanson-abstractions.mjs"],
  ["reference/hanson-abstractions-tsa-reruns.json", "site/scripts/sync-hanson-abstractions.mjs"],
  ["site/src/data/hanson-abstractions-scores.json"]
);

step(
  "sync:concepts",
  ["node", "scripts/sync-concepts.mjs"],
  ["metadata/concepts.yml", "metadata/concepts/bodies", "site/scripts/sync-concepts.mjs", `${libs}/concepts-yaml.mjs`],
  ["site/src/data/glossary.json", "site/src/data/part-gems.json", "site/src/data/standalone-claims.json"]
);

step(
  "sync:bridges",
  ["node", "scripts/sync-bridges.mjs"],
  [
    "metadata/bridges.yml",
    "metadata/concepts/bodies",
    "appendices/appB-bridge-crosswalk.tex",
    "site/scripts/sync-bridges.mjs",
    `${libs}/concepts-yaml.mjs`
  ],
  ["site/src/content/cards/bridge-assumptions.md", "site/src/content/cards/mb1-boundary-estimator-soundness.md"]
);

step(
  "sync:projections",
  ["node", "scripts/sync-projections.mjs"],
  ["metadata/projections.yml", "metadata/concepts/bodies", "site/scripts/sync-projections.mjs", `${libs}/concepts-yaml.mjs`],
  ["site/src/data/field-projections.json", "site/src/content/cards/subsumption-cirl.md"]
);

step(
  "sync:lean-checks",
  ["node", "scripts/sync-lean-checks.mjs"],
  ["metadata/lean-checks", "site/scripts/sync-lean-checks.mjs", `${libs}/concepts-yaml.mjs`],
  ["site/src/data/lean-checks.json"]
);

step(
  "sync:stance-icons",
  ["node", "scripts/sync-stance-icons.mjs"],
  ["reference/field-agendas/scripts/stance-icons.mjs", "site/scripts/sync-stance-icons.mjs"],
  [],
  ["site/public/icons/stance"]
);

step(
  "sync:field-agendas",
  ["node", "scripts/sync-field-agendas.mjs"],
  [
    "reference/field-agendas/data",
    "reference/field-agendas/scripts",
    "metadata/field-news.yml",
    "site/scripts/sync-field-agendas.mjs",
    `${libs}/card-urls.mjs`
  ],
  ["site/src/data/field-agendas.json", "reference/field-agendas/field-agenda-index.md"],
  ["site/src/content/cards/field-agendas"]
);

step(
  "sync:product-comparison",
  ["node", "scripts/sync-product-comparison.mjs"],
  ["reference/field-agendas/data/product-comparison.yml", "reference/field-agendas/data/roster.yml", "site/scripts/sync-product-comparison.mjs"],
  ["site/src/data/product-comparison.json"]
);

step(
  "sync:field-v2",
  ["node", "scripts/sync-field-v2.mjs"],
  [
    "reference/field-agendas/data/meta.yml",
    "reference/field-agendas/data/bridges.yml",
    "reference/field-agendas/data/bridges-v2.yml",
    "reference/field-agendas/data/open-spine-interfaces.yml",
    "reference/field-agendas/data/lifecycle.yml",
    "reference/field-agendas/data/adjacent-work-v2.yml",
    "reference/field-agendas/data/specify-construct-instances.yml",
    "site/scripts/sync-field-v2.mjs"
  ],
  ["site/src/data/field-v2.json"]
);

step(
  "sync:field-news-memes",
  ["node", "scripts/sync-field-news-memes.mjs"],
  ["scripts/meme_workflow/output", "site/scripts/sync-field-news-memes.mjs"],
  [],
  ["site/public/field-news/memes"]
);

step(
  "sync:field-news",
  ["node", "scripts/sync-field-news.mjs"],
  [
    "metadata/field-news.yml",
    "metadata/field-news/bodies",
    "site/src/data/book.json",
    "site/public/field-news/memes",
    "site/public/figures/illustrations/web",
    "site/scripts/sync-field-news.mjs",
    `${libs}/concepts-yaml.mjs`,
    `${libs}/chapter-links.mjs`,
    `${libs}/preview-image.mjs`
  ],
  ["site/src/data/field-news.json"]
);

step(
  "sync:notation",
  ["node", "scripts/sync-notation.mjs"],
  ["metadata/notation.md", "site/scripts/sync-notation.mjs"],
  ["site/src/data/notation.json"]
);

step(
  "sync:releases",
  ["node", "scripts/sync-releases.mjs"],
  ["RELEASE_NOTES.md", "site/scripts/sync-releases.mjs", `${libs}/concepts-yaml.mjs`],
  ["site/src/content/cards/releases-updates.md"]
);

step(
  "sync:chapter-cards",
  ["node", "scripts/sync-chapter-cards.mjs"],
  [
    "site/src/data/book.json",
    "chapters",
    "appendices",
    "frontmatter",
    cards,
    "site/public/figures/illustrations/web",
    "site/scripts/sync-chapter-cards.mjs",
    `${libs}/tex-convert.mjs`,
    `${libs}/preview-image.mjs`
  ],
  [],
  ["site/src/content/cards/chapters"]
);

step(
  "sync:chapter-illustrations",
  ["node", "scripts/sync-chapter-illustrations.mjs"],
  ["figures/illustrations/web", "site/scripts/sync-chapter-illustrations.mjs"],
  [],
  ["site/public/figures/illustrations/web"]
);

step(
  "sync:chapters",
  ["node", "scripts/sync-chapters.mjs"],
  [
    "chapters",
    "appendices",
    "frontmatter",
    "parts",
    "tables",
    "metadata/preamble.tex",
    "metadata/notation-index.tex",
    "metadata/axiom-budget-index.tex",
    "metadata/global-nocite.tex",
    "metadata/claims-base.tex",
    "metadata/authorship-bars.tex",
    "references",
    cards,
    "site/src/content/illustrations",
    "site/scripts/sync-chapters.mjs",
    `${libs}/tex-convert.mjs`,
    `${libs}/bib-index.mjs`,
    `${libs}/card-index.mjs`
  ],
  [],
  ["site/src/content/book"]
);

step(
  "sync:reference-cards",
  ["node", "scripts/sync-reference-cards.mjs"],
  [
    "chapters",
    "appendices",
    "tables",
    "references",
    "site/src/data/book.json",
    "site/scripts/sync-reference-cards.mjs",
    `${libs}/bib-index.mjs`,
    `${libs}/tex-convert.mjs`
  ],
  ["site/src/data/references-bibliography.json", "site/src/content/cards/reference-index.md"],
  ["site/src/content/cards/references"]
);

step(
  "sync:concept-logos",
  ["node", "scripts/sync-concept-logos.mjs"],
  ["drafts/illustrations/concept-logos", "site/scripts/sync-concept-logos.mjs"],
  ["site/src/data/concept-logos.json"],
  ["site/public/concept-logos"]
);

step(
  "sync:lean-spine",
  ["node", "scripts/sync-lean-spine.mjs"],
  [
    "context/lean_proof_graphs",
    "context/lean_graph_node_aliases.json",
    "formal/playgrounds",
    "formal/axiom-ledger.json",
    "formal/AlignmentProofSpine",
    "formal/AlignmentProofSpine.lean",
    cards,
    "site/scripts/sync-lean-spine.mjs",
    `${libs}/dot-parse.mjs`,
    `${libs}/graph-node-hrefs.mjs`,
    `${libs}/spine-source-index.mjs`,
    `${libs}/bridge-card-slug.mjs`,
    `${libs}/render-graphviz.mjs`,
    `${libs}/lean4web-url.mjs`,
    `${libs}/repo-pin.mjs`
  ],
  ["site/src/data/lean-spine.json"],
  ["site/public/lean-graphs"],
  ["--git-head"]
);

step(
  "sync:bridge-graph",
  ["node", "scripts/sync-bridge-graph.mjs"],
  [
    "reference/field-agendas/graphs/mb-bridge-dependencies-v1.dot",
    "reference/field-agendas/graphs/mb-bridge-dependencies-v2.dot",
    "site/scripts/sync-bridge-graph.mjs",
    `${libs}/bridge-card-slug.mjs`,
    `${libs}/card-urls.mjs`,
    `${libs}/dot-parse.mjs`,
    `${libs}/render-graphviz.mjs`
  ],
  [
    "site/public/field-graphs/bridge-dependencies-v1.svg",
    "site/public/field-graphs/bridge-dependencies-v2.svg",
    "site/src/data/bridge-graph-v1.json",
    "site/src/data/bridge-graph-v2.json",
    "site/src/data/bridge-graph.json"
  ]
);

step(
  "sync:lens-graph",
  ["node", "scripts/sync-lens-graph.mjs"],
  [
    "drafts/alignment-frames-relations.dot",
    "formal/AlignmentProofSpine",
    "site/scripts/sync-lens-graph.mjs",
    `${libs}/lenses-data.mjs`,
    `${libs}/lens-models.mjs`,
    `${libs}/repo-pin.mjs`,
    `${libs}/dot-parse.mjs`,
    `${libs}/render-graphviz.mjs`
  ],
  ["site/public/field-graphs/alignment-frames-relations.svg"],
  [],
  ["--git-head"]
);

step(
  "sync:lenses",
  ["node", "scripts/sync-lenses.mjs"],
  [
    "formal/AlignmentProofSpine",
    "site/scripts/sync-lenses.mjs",
    `${libs}/lenses-data.mjs`,
    `${libs}/lens-models.mjs`,
    `${libs}/repo-pin.mjs`
  ],
  [],
  ["site/src/content/cards/lenses"],
  ["--git-head"]
);

step(
  "sync:chapter-reading-graph",
  ["node", "scripts/sync-chapter-reading-graph.mjs"],
  [
    "metadata/concept-graph/chapter-reading-dependency.dot",
    "metadata/concept-graph/chapter-reading-dependency.md",
    "site/scripts/sync-chapter-reading-graph.mjs",
    `${libs}/render-graphviz.mjs`
  ],
  ["site/src/data/chapter-reading-graph.json", "site/public/path-graphs/chapter-reading-dependency.svg"]
);

step(
  "sync:term-links",
  ["node", "scripts/sync-term-links.mjs"],
  ["reference/field-agendas/data/term-links.yml", "site/scripts/sync-term-links.mjs"],
  ["site/src/data/term-links-reverse.json"]
);

step(
  "sync:demos",
  ["node", "scripts/sync-demos.mjs"],
  [
    "demos",
    "site/src/data/book.json",
    cards,
    "site/scripts/sync-demos.mjs",
    `${libs}/publish-chapter-demos.mjs`,
    `${libs}/publish-demo-analytics.mjs`,
    `${libs}/chapter-links.mjs`
  ],
  ["site/src/data/demos.json"],
  ["site/public/chapter-demos"]
);

step(
  "sync:experiment-figures",
  ["node", "scripts/sync-experiment-figures.mjs"],
  [
    "experiments/lab-simulation/results/et3_foster_trajectories_median.png",
    "experiments/lab-simulation/results/et3_foster_trajectories_sar_kde.png",
    "site/scripts/sync-experiment-figures.mjs"
  ],
  [
    "site/public/experiments/lab-simulation/et3_foster_trajectories_median.png",
    "site/public/experiments/lab-simulation/et3_foster_trajectories_sar_kde.png"
  ]
);

step(
  "sync:experiments",
  ["node", "scripts/sync-experiments.mjs"],
  [
    "metadata/experiments.yml",
    "metadata/experiments-backtests.yml",
    "docs/EXPERIMENTS.md",
    "experiments/toy-simulation/results/FINDINGS.md",
    "experiments/embedded-simulation/results/NEGATIVE_RESULTS.md",
    "experiments/goal-agent-simulation/results/FINDINGS.md",
    "experiments/lab-simulation/results/FINDINGS.md",
    "experiments/graded-lab-simulation/results/FINDINGS.md",
    "experiments/backtest/results/FINDINGS.md",
    "site/scripts/sync-experiments.mjs",
    `${libs}/card-urls.mjs`
  ],
  ["site/src/data/experiments.json"],
  ["site/src/content/cards/experiments"]
);

step(
  "sync:predictions",
  ["node", "scripts/sync-predictions.mjs"],
  [
    "metadata/predictions.yml",
    "metadata/predictions/ri-lab-testimony",
    "metadata/predictions/metr-anthropic-embedded",
    "appendices",
    "tables",
    "references",
    cards,
    "site/scripts/sync-predictions.mjs",
    `${libs}/tex-convert.mjs`,
    `${libs}/bib-index.mjs`,
    `${libs}/card-index.mjs`,
    `${libs}/card-urls.mjs`,
    `${libs}/prediction-panel.mjs`
  ],
  ["site/src/data/predictions.json"],
  ["site/src/content/cards/predictions"]
);

step(
  "sync:safety-case-model",
  ["node", "scripts/sync-safety-case-model.mjs"],
  ["metadata/safety-case-model.yml", "formal/AlignmentProofSpine/Evidence.lean", "site/scripts/sync-safety-case-model.mjs"],
  ["site/src/data/safety-case-model.json"]
);

step(
  "sync:author-photo",
  ["node", "scripts/sync-author-photo.mjs"],
  ["site/src/assets/about/gunnar-zarncke.jpg", "site/scripts/sync-author-photo.mjs"],
  ["site/public/about/gunnar-zarncke.jpg"]
);

step(
  "build:og-images",
  ["node", "scripts/build-og-images.mjs"],
  [
    "metadata/predictions.yml",
    "site/src/data/field-news.json",
    "site/public/field-news",
    "site/public/field-graphs/bridge-dependencies-v2.svg",
    "site/src/assets/og/lean-hub-preview.jpg",
    "site/src/assets/about/gunnar-zarncke.jpg",
    "site/public/about/gunnar-zarncke.jpg",
    "site/public/logo-circle.svg",
    "scripts/meme_workflow/output/quiz-hub-og.jpg",
    "scripts/meme_workflow/meme_workflow.py",
    "site/scripts/build-og-images.mjs"
  ],
  [],
  ["site/public/og"]
);

step(
  "build:search-index",
  ["node", "scripts/build-search-index.mjs"],
  [cards, "site/src/data/notation.json", "site/src/data/lean-checks.json", "site/scripts/build-search-index.mjs", `${libs}/card-urls.mjs`],
  ["site/public/search-index.json"]
);

step(
  "build:feed",
  ["node", "scripts/build-feed.mjs"],
  [cards, "site/src/data/field-news.json", "site/scripts/build-feed.mjs", `${libs}/card-urls.mjs`],
  ["site/public/feed.xml"]
);

step(
  "generate:card-redirects",
  ["node", "scripts/generate-card-redirects.mjs"],
  [cards, "site/scripts/generate-card-redirects.mjs", `${libs}/card-urls.mjs`],
  ["site/src/data/card-redirects.json", "site/src/data/draft-card-urls.json"]
);

step(
  "sync:bot-orientation",
  ["node", "scripts/sync-bot-orientation.mjs"],
  ["llms.txt", "REVIEWING_FOR_AGENTS.md", "site/scripts/sync-bot-orientation.mjs"],
  ["site/public/llms.txt", "site/public/reviewing-for-agents.md", "site/public/llms-full.txt"]
);
