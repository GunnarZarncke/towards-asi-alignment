// Generate 1200×630 hub landing og:image files under site/public/og/.
// Run after sync:field-news and sync:bridge-graph (news + field assets).
//
// Usage: node scripts/build-og-images.mjs [--check]
// If `astro dev` was already running, restart it after generating — Vite only
// indexes `public/` at dev-server startup (new paths like `public/og/` 404 until then).
import { existsSync } from "node:fs";
import { readFile, mkdir, writeFile, access } from "node:fs/promises";
import { spawnSync } from "node:child_process";
import path from "node:path";
import { fileURLToPath } from "node:url";
import yaml from "js-yaml";
import sharp from "sharp";

function latestFieldNewsItem(items) {
  if (!items?.length) return undefined;
  return [...items].sort(
    (a, b) => b.date.localeCompare(a.date) || b.slug.localeCompare(a.slug)
  )[0];
}

const scriptDir = path.dirname(fileURLToPath(import.meta.url));
const siteRoot = path.resolve(scriptDir, "..");
const repoRoot = path.resolve(siteRoot, "..");
const outDir = path.join(siteRoot, "public", "og");
const W = 1200;
const H = 630;
const NAVY = "#161E2B";
const PANEL = "#e8eef4";
const TEXT = "#161E2B";
const MUTED = "#475569";
const YES = "#059669";
const NO = "#d97706";
const OTHER = "#94a3b8";

function esc(s) {
  return String(s)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

function truncate(s, max) {
  const t = s.replace(/\s+/g, " ").trim();
  if (t.length <= max) return t;
  return `${t.slice(0, max - 1).trimEnd()}…`;
}

function wrapLines(text, maxChars, maxLines) {
  const words = text.split(/\s+/);
  const lines = [];
  let line = "";
  for (const w of words) {
    const trial = line ? `${line} ${w}` : w;
    if (trial.length > maxChars && line) {
      lines.push(line);
      line = w;
      if (lines.length >= maxLines) break;
    } else {
      line = trial;
    }
  }
  if (line && lines.length < maxLines) lines.push(line);
  if (lines.length > maxLines) return lines.slice(0, maxLines);
  if (words.join(" ").length > lines.join(" ").length && lines.length === maxLines) {
    lines[maxLines - 1] = truncate(lines[maxLines - 1], maxChars);
  }
  return lines;
}

async function svgToPng(svg, dest) {
  await sharp(Buffer.from(svg)).resize(W, H).png().toFile(dest);
}

async function overlaySvgOnPng(backgroundPath, overlaySvg, dest) {
  const base = await sharp(backgroundPath)
    .resize(W, H, { fit: "cover", position: "centre" })
    .modulate({ brightness: 0.85 })
    .toBuffer();
  const overlay = await sharp(Buffer.from(overlaySvg)).resize(W, H).png().toBuffer();
  await sharp(base).composite([{ input: overlay, blend: "over" }]).png().toFile(dest);
}

function outcomeMap(market) {
  const rows = market.improvisedForecast?.outcomes ?? [];
  const by = Object.fromEntries(rows.map((r) => [r.label.toUpperCase(), Number(r.pct) || 0]));
  const allowed =
    market.outcomes?.length === 2 && market.outcomes.every((l) => ["YES", "NO"].includes(l))
      ? ["YES", "NO"]
      : ["YES", "NO", "OTHER"];
  return allowed.map((label) => ({ label, pct: by[label] ?? 0 }));
}

function isFutureSearchMarket(market) {
  return market.improvisedForecast?.provider === "FutureSearch";
}

/** Spread YES / NO / OTHER labels and percents across the cell width (no bar graphics). */
function outcomesTextSvg(x, y, w, outcomes) {
  const slotW = w / outcomes.length;
  return outcomes
    .map((o, i) => {
      const color = o.label === "YES" ? YES : o.label === "NO" ? NO : OTHER;
      const cx = x + slotW * i + slotW / 2;
      const pct = Math.round(o.pct);
      return `<text x="${cx.toFixed(1)}" y="${y}" text-anchor="middle" font-family="system-ui,sans-serif" font-size="21" font-weight="700" fill="${color}">${esc(o.label)}<tspan dx="5" fill="${TEXT}" font-size="23" font-weight="800">${pct}%</tspan></text>`;
    })
    .join("");
}

async function buildPredictions() {
  const text = await readFile(path.join(repoRoot, "metadata/predictions.yml"), "utf8");
  const doc = yaml.load(text);
  const markets = (doc.markets ?? []).filter((m) => m.number >= 1 && m.number <= 18);
  markets.sort((a, b) => a.number - b.number);

  const cols = 3;
  const rows = 6;
  const pad = 10;
  const headerH = 112;
  const footerH = 30;
  const cellW = (W - pad * 2) / cols;
  const cellH = (H - headerH - footerH - pad) / rows;
  const innerX = 6;
  const innerW = cellW - innerX * 2;

  const hubTitle = "prediction markets on AI alignment subproblems by 2027";
  const titleLines = wrapLines(hubTitle, 34, 2);

  let cells = "";
  for (let i = 0; i < markets.length; i++) {
    const m = markets[i];
    const col = i % cols;
    const row = Math.floor(i / cols);
    const x = pad + col * cellW;
    const y = headerH + row * cellH;
    const marketLabel = `Market ${String(m.number).padStart(2, "0")}${isFutureSearchMarket(m) ? "*" : ""}`;
    const titleLinesM = wrapLines(m.title ?? "", 36, 2);
    const titleLineHeight = 15;
    const titleStartY = y + 34;
    const titleSvg = titleLinesM
      .map(
        (ln, li) =>
          `<text x="${x + innerX}" y="${titleStartY + li * titleLineHeight}" font-family="Georgia,serif" font-size="13" fill="${TEXT}">${esc(ln)}</text>`
      )
      .join("");
    const outcomes = outcomeMap(m);
    const lastTitleY = titleStartY + (titleLinesM.length - 1) * titleLineHeight;
    const gapBelowTitle = titleLineHeight / 2;
    const outcomeY = Math.max(y + cellH - 12, lastTitleY + gapBelowTitle + 22);
    const outcomeRow = outcomesTextSvg(x + innerX, outcomeY, innerW, outcomes);
    cells += `
    <rect x="${x + 1}" y="${y + 1}" width="${cellW - 2}" height="${cellH - 2}" fill="white" fill-opacity="0.45" rx="3"/>
    <text x="${x + innerX}" y="${y + 18}" font-family="system-ui,sans-serif" font-size="12" font-weight="700" fill="${MUTED}">${esc(marketLabel)}</text>
    ${titleSvg}
    ${outcomeRow}`;
  }

  const headerTitleSvg = titleLines
    .map(
      (ln, li) =>
        `<text x="${W / 2}" y="${50 + li * 56}" text-anchor="middle" font-family="Georgia,serif" font-size="52" fill="white">${esc(ln)}</text>`
    )
    .join("");

  const svg = `<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}">
  <rect width="${W}" height="${H}" fill="${PANEL}"/>
  <rect width="${W}" height="${headerH}" fill="${NAVY}"/>
  ${headerTitleSvg}
  ${cells}
  <text x="${W / 2}" y="${H - 12}" text-anchor="middle" font-family="system-ui,sans-serif" font-size="11" fill="${MUTED}">* FutureSearch research snapshot — third party, not a live market price.</text>
</svg>`;

  const dest = path.join(outDir, "predictions.png");
  await svgToPng(svg, dest);
  return dest;
}

async function buildNews() {
  const index = JSON.parse(await readFile(path.join(siteRoot, "src/data/field-news.json"), "utf8"));
  const latest = latestFieldNewsItem(index);
  if (!latest?.previewImage) {
    throw new Error("build-og-images: latest field news has no previewImage");
  }
  const src = path.join(siteRoot, "public", latest.previewImage.replace(/^\/+/, ""));
  const overlay = `<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}">
  <rect width="${W}" height="88" fill="${NAVY}" fill-opacity="0.88"/>
  <text x="32" y="52" font-family="Georgia,serif" font-size="32" fill="white">News</text>
  <text x="32" y="76" font-family="system-ui,sans-serif" font-size="14" fill="#cbd5e1">${esc(truncate(latest.title, 72))}</text>
</svg>`;
  const dest = path.join(outDir, "news.png");
  await overlaySvgOnPng(src, overlay, dest);
  return dest;
}

async function buildBook() {
  const bg = path.join(
    siteRoot,
    "public/figures/illustrations/web/ch01_connection-of-science-and-network.jpg"
  );
  const overlay = `<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}">
  <defs>
    <linearGradient id="g" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="${NAVY}" stop-opacity="0.15"/>
      <stop offset="55%" stop-color="${NAVY}" stop-opacity="0.82"/>
    </linearGradient>
  </defs>
  <rect width="${W}" height="${H}" fill="url(#g)"/>
  <text x="${W / 2}" y="480" text-anchor="middle" font-family="Georgia,serif" font-size="36" fill="white">Towards Superintelligence Alignment</text>
  <text x="${W / 2}" y="520" text-anchor="middle" font-family="Georgia,serif" font-size="22" font-style="italic" fill="#e2e8f0">Boundaries, Values, and Correction</text>
</svg>`;
  const dest = path.join(outDir, "book.png");
  await overlaySvgOnPng(bg, overlay, dest);
  return dest;
}

async function buildField() {
  const svgPath = path.join(siteRoot, "public/field-graphs/bridge-dependencies-v2.svg");
  const overlay = `<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}">
  <rect width="${W}" height="110" fill="${NAVY}" fill-opacity="0.9"/>
  <text x="${W / 2}" y="58" text-anchor="middle" font-family="Georgia,serif" font-size="34" fill="white">AI safety and alignment</text>
  <text x="${W / 2}" y="88" text-anchor="middle" font-family="system-ui,sans-serif" font-size="15" fill="#cbd5e1">Bridge dependency map</text>
</svg>`;
  const dest = path.join(outDir, "field.png");
  const bgBuf = await sharp(svgPath).resize(W, H, { fit: "contain", background: PANEL }).png().toBuffer();
  const overlayBuf = await sharp(Buffer.from(overlay)).png().toBuffer();
  await sharp(bgBuf).composite([{ input: overlayBuf, blend: "over" }]).png().toFile(dest);
  return dest;
}

/** Lean hub OG: fixed screenshot (`src/assets/og/lean-hub-preview.jpg`), scaled to 1200×630. */
async function buildLean() {
  const src = path.join(siteRoot, "src/assets/og/lean-hub-preview.jpg");
  const dest = path.join(outDir, "lean.png");
  await sharp(src)
    .resize(W, H, { fit: "contain", background: { r: 248, g: 250, b: 252 } })
    .png()
    .toFile(dest);
  return dest;
}

function resolveRepoPython() {
  const venvPy = path.join(repoRoot, ".venv", "bin", "python");
  return existsSync(venvPy) ? venvPy : "python3";
}

/** Quiz OG: meme workflow (`quiz-hub-og`) when Pillow is available; else committed JPEG (Site CI). */
async function buildQuiz() {
  const src = path.join(repoRoot, "scripts/meme_workflow/output/quiz-hub-og.jpg");
  const memeScript = path.join(repoRoot, "scripts/meme_workflow/meme_workflow.py");
  const py = resolveRepoPython();
  const run = spawnSync(py, [memeScript, "--job", "quiz-hub-og"], {
    cwd: repoRoot,
    encoding: "utf8",
    stdio: ["ignore", "pipe", "pipe"]
  });
  if (run.status !== 0) {
    if (existsSync(src)) {
      const detail = (run.stderr || run.stdout || "meme workflow failed").trim().split("\n")[0];
      console.warn(`build-og-images: quiz meme skipped (${detail}); using ${src}`);
    } else {
      throw new Error(
        `build-og-images: quiz meme failed and no fallback at ${src}:\n${run.stderr || run.stdout || "(no output)"}`
      );
    }
  }
  const dest = path.join(outDir, "quiz.png");
  await sharp(src)
    .resize(W, H, { fit: "cover", position: "centre" })
    .png()
    .toFile(dest);
  return dest;
}

async function buildAbout() {
  const assetPhoto = path.join(siteRoot, "src/assets/about/gunnar-zarncke.jpg");
  const publicPhoto = path.join(siteRoot, "public/about/gunnar-zarncke.jpg");
  const photo = existsSync(assetPhoto) ? assetPhoto : publicPhoto;
  const logo = path.join(siteRoot, "public/logo-circle.svg");
  let portrait;
  try {
    await access(photo);
    portrait = await sharp(photo).resize(280, 280, { fit: "cover" }).png().toBuffer();
  } catch {
    portrait = await sharp(logo).resize(240, 240).png().toBuffer();
  }
  const panel = `<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}">
  <rect width="${W}" height="${H}" fill="${PANEL}"/>
  <rect width="${W}" height="56" fill="${NAVY}"/>
  <text x="380" y="180" font-family="Georgia,serif" font-size="38" fill="${TEXT}">Gunnar Zarncke</text>
  <text x="380" y="230" font-family="Georgia,serif" font-size="22" fill="${MUTED}">Towards Superintelligence Alignment</text>
  <text x="380" y="270" font-family="system-ui,sans-serif" font-size="16" fill="${MUTED}">Boundaries, Values, and Correction</text>
</svg>`;
  const base = await sharp(Buffer.from(panel)).png().toBuffer();
  await sharp(base)
    .composite([{ input: portrait, left: 48, top: 120 }])
    .png()
    .toFile(path.join(outDir, "about.png"));
  return path.join(outDir, "about.png");
}

async function main() {
  const check = process.argv.includes("--check");
  await mkdir(outDir, { recursive: true });

  const builders = {
    predictions: buildPredictions,
    news: buildNews,
    book: buildBook,
    field: buildField,
    lean: buildLean,
    quiz: buildQuiz,
    about: buildAbout
  };

  if (check) {
    for (const name of Object.keys(builders)) {
      const dest = path.join(outDir, `${name}.png`);
      try {
        await access(dest);
      } catch {
        console.error(`build-og-images --check: missing ${dest}`);
        process.exit(1);
      }
    }
    console.log("build-og-images: all hub og images present");
    return;
  }

  for (const [name, fn] of Object.entries(builders)) {
    const dest = await fn();
    console.log(`build-og-images: wrote ${path.relative(siteRoot, dest)}`);
  }
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});