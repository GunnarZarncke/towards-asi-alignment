import { cp, mkdir, readFile, writeFile } from "node:fs/promises";
import path from "node:path";
import { createRequire } from "node:module";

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
  await writeFile(path.join(outputDir, "posthog.js"), `
const config = window.__POSTHOG_CONFIG__ ?? {};
let demoSlug = "";
let clientPromise;
const disabled = { capture() {}, register() {} };
function ensureClient() {
  if (!config.token || !config.host) return Promise.resolve(disabled);
  return clientPromise ??= import("./vendor/posthog/module.js").then(({ default: client }) => {
    client.init(config.token, {
      api_host: config.host,
      person_profiles: "identified_only",
      capture_pageview: false,
      autocapture: false,
      disable_session_recording: true,
    });
    return client;
  }).catch(error => {
    console.warn("[posthog] Demo analytics unavailable:", error);
    return disabled;
  });
}
export async function initDemo(slug) {
  demoSlug = slug;
  const client = await ensureClient();
  client.register({ app: "chapter_demo", demo_slug: slug });
  client.capture("demo_loaded");
}
export function trackDemo(event, properties = {}) {
  void ensureClient().then(client => client.capture(event, { demo_slug: demoSlug, ...properties }));
}
export default disabled;
`);
  await writeFile(path.join(outputDir, "demo-boot.mjs"), `
import { initDemo } from "./posthog.js";
const slug = location.pathname.split("/").filter(Boolean)
  .find(part => /^(ch\\d+|app[A-Za-z])/.test(part)) ?? "demos_index";
await initDemo(slug);
`);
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
