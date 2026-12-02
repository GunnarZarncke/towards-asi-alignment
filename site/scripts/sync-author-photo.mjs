// Copy author portrait from src/assets (canonical) into public/ for dev + OG tooling.
import { cp, mkdir, access } from "node:fs/promises";
import path from "node:path";
import { fileURLToPath } from "node:url";

const siteRoot = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const src = path.join(siteRoot, "src/assets/about/gunnar-zarncke.jpg");
const destDir = path.join(siteRoot, "public/about");
const dest = path.join(destDir, "gunnar-zarncke.jpg");

try {
  await access(src);
} catch {
  console.warn("[sync-author-photo] missing src/assets/about/gunnar-zarncke.jpg — skip");
  process.exit(0);
}

await mkdir(destDir, { recursive: true });
await cp(src, dest);
console.log("[sync-author-photo] copied -> public/about/gunnar-zarncke.jpg");