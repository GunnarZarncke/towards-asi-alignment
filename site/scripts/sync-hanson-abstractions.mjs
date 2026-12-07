// Generates site/src/data/hanson-abstractions-scores.json (pooled card table only).
// Full per-run rows: reference/hanson-abstractions-tsa-reruns.json and reference/hanson-abstractions-tsa-coverage.md
//
// Usage: node scripts/sync-hanson-abstractions.mjs [--check]
import { readFile, writeFile, mkdir } from "node:fs/promises";
import path from "node:path";
import { fileURLToPath } from "node:url";

const scriptDir = path.dirname(fileURLToPath(import.meta.url));
const siteRoot = path.resolve(scriptDir, "..");
const repoRoot = path.resolve(siteRoot, "..");
const srcPath = path.join(repoRoot, "reference", "hanson-abstractions-tsa-reruns.json");
const outPath = path.join(siteRoot, "src", "data", "hanson-abstractions-scores.json");
const SYNC_CMD = "cd site && npm run sync:hanson-abstractions";

const RERUN_KEYS = ["claude", "gpt", "gemini"];

function product(a, b) {
  return Math.round((a * b) / 100);
}

function round1(x) {
  return Math.round(x * 10) / 10;
}

/** Mean and sample stdev across n reruns (n >= 1). */
function poolN(values) {
  const n = values.length;
  const mean = values.reduce((a, b) => a + b, 0) / n;
  if (n < 2) {
    return { mean: round1(mean), stdev: 0 };
  }
  const variance = values.reduce((s, x) => s + (x - mean) ** 2, 0) / (n - 1);
  return { mean: round1(mean), stdev: round1(Math.sqrt(variance)) };
}

function activeKeys(lenses) {
  const lensList = Object.values(lenses);
  if (lensList.length === 0) return [];
  return RERUN_KEYS.filter((key) =>
    lensList.every((data) => data[key]?.a != null && data[key]?.b != null),
  );
}

function buildRows(reruns) {
  const keys = activeKeys(reruns.lenses);
  const fallback = keys.length ? keys : ["claude", "gpt"].filter((k) =>
    Object.values(reruns.lenses).some((d) => d[k]?.a != null),
  );

  const rows = Object.entries(reruns.lenses).map(([name, data]) => {
    const { hanson, high_doom: doom } = data;
    const abs = fallback.map((k) => product(data[k].a, data[k].b));
    return {
      name,
      doom,
      hanson,
      a: poolN(fallback.map((k) => data[k].a)),
      b: poolN(fallback.map((k) => data[k].b)),
      ab: poolN(abs),
    };
  });
  rows.sort((a, b) => b.hanson[2] - a.hanson[2] || a.name.localeCompare(b.name));
  return { rows, n: fallback.length, keys: fallback };
}

async function main() {
  const check = process.argv.includes("--check");
  const reruns = JSON.parse(await readFile(srcPath, "utf8"));
  const { rows, n, keys } = buildRows(reruns);
  const payload = {
    generatedFrom: "reference/hanson-abstractions-tsa-reruns.json",
    pool: `mean of ${keys.join(", ")} blind reruns; ± is sample stdev (n = ${n})`,
    rows,
  };
  const next = `${JSON.stringify(payload, null, 2)}\n`;
  if (check) {
    let prev;
    try {
      prev = await readFile(outPath, "utf8");
    } catch {
      throw new Error(`${outPath} missing; run ${SYNC_CMD}`);
    }
    if (prev !== next) {
      throw new Error(`${outPath} stale; run ${SYNC_CMD}`);
    }
    console.log(`sync-hanson-abstractions: check ok (${payload.rows.length} rows).`);
    return;
  }
  await mkdir(path.dirname(outPath), { recursive: true });
  await writeFile(outPath, next);
  console.log(`sync-hanson-abstractions: wrote ${payload.rows.length} rows to ${path.relative(siteRoot, outPath)}.`);
}

main().catch((err) => {
  console.error(err.message ?? err);
  process.exit(1);
});