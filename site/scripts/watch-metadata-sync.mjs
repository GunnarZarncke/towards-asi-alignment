// Debounced incremental `npm run sync` when repo metadata / manuscript inputs change.
// Started by ./serve-site.sh (dev). Disable with --no-watch-sync.
import { spawn } from "node:child_process";
import { watch } from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const siteRoot = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const repoRoot = path.resolve(siteRoot, "..");

const DEBOUNCE_MS = 450;

/**
 * Paths under repoRoot. `recursive: true` only where subtrees are small (metadata);
 * large flat dirs use non-recursive watch on the directory inode.
 */
const WATCH_PATHS = [
  { rel: "metadata", recursive: true },
  { rel: "chapters" },
  { rel: "appendices" },
  { rel: "frontmatter" },
  { rel: "parts" },
  { rel: "tables" },
  { rel: "references" },
  { rel: "figures/illustrations/web" },
  { rel: "context/lean_proof_graphs" },
  { rel: "formal/AlignmentProofSpine" },
  { rel: "reference/field-agendas" },
  { rel: "drafts/illustrations/concept-logos" },
  { rel: "scripts/meme_workflow/output" },
  { rel: "scripts/meme_workflow/templates" },
  { rel: "demos" }
];

const WATCH_FILES = [
  "context/lean_graph_node_aliases.json",
  "formal/AlignmentProofSpine.lean",
  "formal/axiom-ledger.json",
  "reference/hanson-abstractions-tsa-reruns.json",
  "scripts/meme_workflow/memes.json",
  "scripts/meme_workflow/meme_workflow.py",
  "llms.txt",
  "REVIEWING_FOR_AGENTS.md"
];

let debounceTimer = null;
let syncChild = null;
let pending = false;

function log(msg) {
  console.log(`[watch-sync] ${msg}`);
}

function runSync() {
  if (syncChild) {
    pending = true;
    return;
  }
  log("running npm run sync …");
  syncChild = spawn("npm", ["run", "sync"], {
    cwd: siteRoot,
    stdio: "inherit",
    env: { ...process.env, ASTRO_TELEMETRY_DISABLED: "1" }
  });
  syncChild.on("exit", (code) => {
    syncChild = null;
    if (code !== 0) {
      log(`sync exited with code ${code ?? "?"}`);
    } else {
      log("sync done");
    }
    if (pending) {
      pending = false;
      runSync();
    }
  });
}

function scheduleSync() {
  if (debounceTimer) clearTimeout(debounceTimer);
  debounceTimer = setTimeout(() => {
    debounceTimer = null;
    runSync();
  }, DEBOUNCE_MS);
}

function attachWatch(rel, recursive = false) {
  const abs = path.join(repoRoot, rel);
  try {
    const watcher = watch(
      abs,
      recursive ? { recursive: true } : undefined,
      (_event, filename) => {
        if (filename && /\.(aux|log|fls|fdb_latexmk|synctex\.gz)$/.test(filename)) {
          return;
        }
        scheduleSync();
      }
    );
    watcher.on("error", (err) => {
      log(`watch error on ${rel}: ${err instanceof Error ? err.message : err}`);
    });
    log(`watching ${rel}${recursive ? " (recursive)" : ""}`);
  } catch (err) {
    if (err && typeof err === "object" && "code" in err && err.code === "ENOENT") {
      return;
    }
    log(`skip ${rel}: ${err instanceof Error ? err.message : err}`);
  }
}

log(`metadata watch active (debounce ${DEBOUNCE_MS}ms)`);
for (const entry of WATCH_PATHS) {
  attachWatch(entry.rel, Boolean(entry.recursive));
}
for (const rel of WATCH_FILES) {
  attachWatch(rel, false);
}

process.on("SIGINT", () => process.exit(0));
process.on("SIGTERM", () => process.exit(0));