/* Browser check for the built site. Presses every "Hear it" button and fails if one is silent,
 * if a page logs an error, or if an image or same-page link is broken.
 *
 *   python scripts/build_quizzes.py && mkdocs build -f site/mkdocs.gen.yml
 *   node scripts/test_demos.js            # needs Playwright with Chromium
 */
const http = require("http");
const fs = require("fs");
const path = require("path");
const { chromium } = require("playwright");

const ROOT = path.join(__dirname, "..", "site", "public");
const TYPES = {
  ".html": "text/html", ".js": "text/javascript", ".css": "text/css",
  ".svg": "image/svg+xml", ".png": "image/png", ".json": "application/json",
};

const server = http.createServer((req, res) => {
  let file = path.join(ROOT, decodeURIComponent(new URL(req.url, "http://x").pathname));
  if (file.endsWith(path.sep)) file = path.join(file, "index.html");
  if (!file.startsWith(ROOT) || !fs.existsSync(file)) {
    res.writeHead(404);
    res.end();
    return;
  }
  res.writeHead(200, { "Content-Type": TYPES[path.extname(file)] || "application/octet-stream" });
  fs.createReadStream(file).pipe(res);
});

function pages(dir) {
  return fs.readdirSync(dir, { withFileTypes: true }).flatMap((entry) => {
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) return entry.name === "assets" ? [] : pages(full);
    if (entry.name !== "index.html") return [];
    const parts = path.relative(ROOT, dir).split(path.sep).filter(Boolean);
    return ["/" + parts.map((x) => x + "/").join("")];
  });
}

/* Runs in the page: broken images and same-page links. */
function pageProblems() {
  const images = [...document.images]
    .filter((i) => i.complete && !i.naturalWidth && i.src.startsWith(location.origin))
    .map((i) => "broken image " + i.src);
  const links = [...document.querySelectorAll('.md-content a[href^="#"]')]
    .filter((a) => a.hash && !document.getElementById(decodeURIComponent(a.hash.slice(1))))
    .map((a) => "broken link " + a.hash);
  return images.concat(links);
}

/* Runs in the page: the loudest level seen within about a second. */
async function loudest() {
  let max = 0;
  for (let i = 0; i < 30 && max < 0.01; i++) {
    await new Promise((r) => setTimeout(r, 40));
    max = Math.max(max, window.courseDemos.level());
  }
  return max;
}

const CHOICES = ".demo-row button:not(.demo-play)";

async function main() {
  await new Promise((r) => server.listen(0, "127.0.0.1", r));
  const base = "http://127.0.0.1:" + server.address().port;
  const browser = await chromium.launch({ args: ["--autoplay-policy=no-user-gesture-required"] });
  const problems = [];
  let pressed = 0;
  const queue = pages(ROOT);

  async function worker() {
    const page = await browser.newPage();
    await page.route((u) => u.hostname !== "127.0.0.1", (r) => r.abort());
    let where = "";
    page.on("pageerror", (e) => problems.push(where + ": " + e.message));

    async function expectSound(name) {
      pressed++;
      if ((await page.evaluate(loudest)) < 0.01) problems.push(`${where}: ${name} is silent`);
    }

    for (let url = queue.shift(); url; url = queue.shift()) {
      where = url;
      await page.goto(base + url, { waitUntil: "load" });
      for (const p of await page.evaluate(pageProblems)) problems.push(url + ": " + p);

      for (const demo of await page.$$(".demo")) {
        const key = await demo.getAttribute("data-demo");
        const play = await demo.$(".demo-play");
        if (play) {
          // Press Play, then every choice while the sound is running.
          await play.click();
          await expectSound(key);
          const count = key === "song-parts" ? 0 : await demo.$$eval(CHOICES, (b) => b.length);
          for (let i = 0; i < count; i++) {
            const button = (await demo.$$(CHOICES))[i];
            const label = await button.textContent();
            await button.evaluate((b) => b.click());
            await page.waitForTimeout(150);
            await expectSound(key + " / " + label);
          }
          await page.evaluate(() => window.courseDemos.stop());
          if ((await play.textContent()).includes("Stop")) problems.push(`${url}: ${key} does not reset after stopping`);
        }
        const examples = await demo.$$("button:not(.demo-play)");
        let found = Boolean(play);
        for (const button of examples) {
          const label = await button.textContent();
          if (!label.startsWith("▶")) continue;
          found = true;
          await button.evaluate((b) => b.click());
          await expectSound(key + " / " + label);
          await page.evaluate(() => window.courseDemos.stop());
          await page.waitForTimeout(200);
        }
        if (!found) problems.push(`${url}: demo ${key} is empty`);
      }
    }
  }

  await Promise.all([1, 2, 3, 4].map(worker)); // four pages at a time
  await browser.close();
  server.close();
  console.log(`${pressed} sound check(s), ${problems.length} problem(s)`);
  problems.forEach((p) => console.log("  - " + p));
  process.exitCode = problems.length ? 1 : 0;
}

main();
