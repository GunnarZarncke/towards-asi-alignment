import test from "node:test";
import assert from "node:assert/strict";
import { mkdtemp, mkdir, readFile, rm, stat, writeFile } from "node:fs/promises";
import os from "node:os";
import path from "node:path";
import { publishDemoAnalytics, rewriteDemoAnalytics } from "./publish-demo-analytics.mjs";

test("static demos include shared analytics and use portable script paths", async () => {
  const root = await mkdtemp(path.join(os.tmpdir(), "demo-analytics-"));
  try {
    await publishDemoAnalytics(root, {});
    for (const file of ["posthog.js", "posthog-config.js", "demo-boot.mjs", "vendor/posthog/module.js"]) {
      assert.ok((await stat(path.join(root, file))).size > 0, file);
    }
    const demo = path.join(root, "appB-field-spring-map");
    await mkdir(demo);
    const index = path.join(demo, "index.html");
    await writeFile(index, `<head></head><body>
      <script src="/posthog-config.js"></script>
      <script type="module" src="/demo-boot.mjs"></script>
    </body>`);
    await rewriteDemoAnalytics(index);
    const html = await readFile(index, "utf8");
    assert.ok(!html.includes('src="/'));
    for (const [, src] of html.matchAll(/src="([^"]+)"/g)) {
      assert.ok((await stat(path.resolve(demo, src))).isFile());
    }
    const posthogJs = await readFile(path.join(root, "posthog.js"), "utf8");
    assert.match(posthogJs, /export function trackDemo/);
    assert.match(posthogJs, /import\("\.\/vendor\/posthog\/module\.js"\)/);
    assert.doesNotMatch(posthogJs, /import\("\/vendor\/posthog\/module\.js"\)/);
    await rewriteDemoAnalytics(index);
    assert.equal(await readFile(index, "utf8"), html, "rewrite is idempotent");
  } finally {
    await rm(root, { recursive: true, force: true });
  }
});

test("pages without analytics get relative bootstrap scripts", async () => {
  const root = await mkdtemp(path.join(os.tmpdir(), "demo-bootstrap-"));
  try {
    const index = path.join(root, "index.html");
    await writeFile(index, "<html><head></head><body></body></html>");
    await rewriteDemoAnalytics(index);
    const html = await readFile(index, "utf8");
    assert.match(html, /src="\.\.\/posthog-config.js"/);
    assert.match(html, /src="\.\.\/demo-boot.mjs"/);
  } finally {
    await rm(root, { recursive: true, force: true });
  }
});
