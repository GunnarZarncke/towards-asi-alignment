import { cp, mkdir, readFile, writeFile } from "node:fs/promises";
import path from "node:path";
import { createRequire } from "node:module";
import { fileURLToPath } from "node:url";

const scriptDir = path.dirname(fileURLToPath(import.meta.url));
const repoRoot = path.resolve(scriptDir, "../../..");
const demosRoot = path.join(repoRoot, "demos");

// Static chapter demos cannot use Replit's runtime config and vendor routes.
// Publish their shared analytics dependencies alongside the demos instead.
export async function publishDemoAnalytics(outputDir, env = process.env) {
  const require = createRequire(import.meta.url);
  const sdkDir = path.dirname(require.resolve("posthog-js/package.json"));
  const vendorDir = path.join(outputDir, "vendor/posthog");
  await mkdir(vendorDir, { recursive: true });
  await cp(path.join(sdkDir, "dist/module.js"), path.join(vendorDir, "module.js"));
  const config = {
    token: env.PUBLIC_POSTHOG_PROJECT_TOKEN?.trim() || "",
    host: env.PUBLIC_POSTHOG_HOST?.trim() || "https://eu.i.posthog.com",
    isDevelopment: false,
  };
  await writeFile(
    path.join(outputDir, "posthog-config.js"),
    `window.__POSTHOG_CONFIG__=${JSON.stringify(config)};\n`,
  );
  let posthogJs = await readFile(path.join(demosRoot, "posthog.js"), "utf8");
  posthogJs = posthogJs.replace(
    'import("/vendor/posthog/module.js")',
    'import("./vendor/posthog/module.js")',
  );
  await writeFile(path.join(outputDir, "posthog.js"), posthogJs);
  await cp(path.join(demosRoot, "demo-boot.mjs"), path.join(outputDir, "demo-boot.mjs"));
}

export async function rewriteDemoAnalytics(htmlPath) {
  let html = await readFile(htmlPath, "utf8");
  html = html
    .replace(/(["'])\/posthog-config\.js\1/g, '"../posthog-config.js"')
    .replace(/(["'])\/demo-boot\.mjs\1/g, '"../demo-boot.mjs"');
  if (!html.includes('src="../posthog-config.js"')) {
    html = html.replace("</head>", '<script src="../posthog-config.js"></script>\n</head>');
  }
  if (!html.includes('src="../demo-boot.mjs"')) {
    html = html.replace("</body>", '<script type="module" src="../demo-boot.mjs"></script>\n</body>');
  }
  await writeFile(htmlPath, html);
}
