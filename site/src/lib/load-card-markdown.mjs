import { readFile } from "node:fs/promises";
import path from "node:path";

/** Markdown body (no frontmatter) for a card source file under src/content/cards/. */
export async function loadCardMarkdownBody(siteRoot, cardId) {
  const mdPath = path.join(siteRoot, "src/content/cards", `${cardId}.md`);
  const raw = await readFile(mdPath, "utf8");
  return raw.replace(/^---[\s\S]*?---\s*/, "");
}