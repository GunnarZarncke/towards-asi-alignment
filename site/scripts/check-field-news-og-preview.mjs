// Latest field-news card must resolve previewImage on disk (build:og-images news hub).
//
// Usage: node scripts/check-field-news-og-preview.mjs
import { access } from "node:fs/promises";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { loadYaml, loadBody } from "./lib/concepts-yaml.mjs";
import { resolveCardPreviewImage } from "./lib/preview-image.mjs";

const scriptDir = path.dirname(fileURLToPath(import.meta.url));
const siteRoot = path.resolve(scriptDir, "..");
const repoRoot = path.resolve(siteRoot, "..");
const metadataDir = path.join(repoRoot, "metadata");
const bodiesDir = path.join(metadataDir, "field-news", "bodies");

function yamlDateString(value) {
  if (value instanceof Date) {
    return value.toISOString().slice(0, 10);
  }
  return String(value);
}

function latestFieldNewsRow(rows) {
  if (!rows?.length) return undefined;
  return [...rows].sort(
    (a, b) =>
      yamlDateString(b.date).localeCompare(yamlDateString(a.date)) ||
      String(b.slug).localeCompare(String(a.slug))
  )[0];
}

async function main() {
  const { fieldNews } = await loadYaml(path.join(metadataDir, "field-news.yml"));
  const latest = latestFieldNewsRow(fieldNews ?? []);
  if (!latest) {
    console.error("check-field-news-og-preview: no field news rows in metadata/field-news.yml");
    process.exit(1);
  }

  const { body } = await loadBody(bodiesDir, latest.body);
  const hookLine = latest.hook ? `${latest.hook}\n\n` : "";
  const previewImage = await resolveCardPreviewImage({
    siteRoot,
    explicit: latest.previewImage,
    bodyPath: latest.body,
    bodyText: hookLine + body
  });

  if (!previewImage) {
    console.error(
      `check-field-news-og-preview: latest field news (${latest.slug}, date ${yamlDateString(latest.date)}) ` +
        "has no previewImage — add explicit previewImage in field-news.yml, embed a public image in the body, " +
        "or add a meme (scripts/meme_workflow → sync:field-news-memes). See docs/MAINTAINER.md § Field news."
    );
    process.exit(1);
  }

  const publicPath = path.join(siteRoot, "public", previewImage.replace(/^\/+/, ""));
  try {
    await access(publicPath);
  } catch {
    console.error(
      `check-field-news-og-preview: latest field news (${latest.slug}) preview ${previewImage} ` +
        `missing on disk at ${path.relative(repoRoot, publicPath)}`
    );
    process.exit(1);
  }

  console.log(
    `check-field-news-og-preview: ok — ${latest.slug} → ${previewImage}`
  );
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});