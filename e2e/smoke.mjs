// Browser smoke test for the book companion. Needs the demo learner from `npm run setup`.
//   QR link signed out → login → the recording · a word plays only its own clip ·
//   a new account → a wrong code is refused · a book without its code is locked.
// Usage: BASE_URL=http://localhost:3000 node e2e/smoke.mjs [screenshotDir]
import { createRequire } from "node:module";
const require = createRequire(import.meta.url);
const { chromium } = require("playwright");

const BASE = process.env.BASE_URL ?? "http://localhost:3000";
const shots = process.argv[2];
const browser = await chromium.launch();
const errors = [];
const step = (m) => console.log("✓", m);
const fail = (m) => {
  console.error("✗", m);
  process.exitCode = 1;
};

const ctx = await browser.newContext({ viewport: { width: 390, height: 844 } });
// Record every play() so the test can check where a clip starts.
await ctx.addInitScript(() => {
  window.__plays = [];
  const play = HTMLMediaElement.prototype.play;
  HTMLMediaElement.prototype.play = function () {
    window.__plays.push({ src: this.currentSrc || this.src, t: this.currentTime });
    return play.call(this);
  };
});
const page = await ctx.newPage();
page.on("pageerror", (e) => errors.push(e.message));
const snap = async (name) => shots && page.screenshot({ path: `${shots}/${name}.png`, fullPage: true });

await page.goto(BASE);
await page.locator("h1").waitFor();
await snap("01-landing");
step("landing page");

// A QR code in Book 3 while signed out
await page.goto(`${BASE}/books/b3#3.2`);
if (!page.url().includes("/login")) fail(`QR link did not go to login: ${page.url()}`);
await page.fill("#identifier", "0500000000");
await page.fill("#password", "demo12345");
await Promise.all([page.waitForURL(/\/books\/b3\/3\?tab=listen/, { timeout: 20000 }), page.click('button[type="submit"], form button.btn-primary')]);
await page.locator("#track-3\\.2").waitFor();
await snap("02-qr-track");
step("QR link → login → Book 3, Unit 3, recording 3.2");

// Tap a word: it plays from that word's start, not from the start of the track
await page.goto(`${BASE}/books/b1/1?tab=words`);
await page.locator("ol li").first().locator('button[lang="en"]').first().click();
await page.waitForTimeout(1000);
const plays = await page.evaluate(() => window.__plays);
const last = plays.at(-1);
if (!last || !last.src.endsWith("/books/b1/1.1.mp3") || !(last.t > 0)) fail(`word clip did not play: ${JSON.stringify(plays)}`);
else step(`word clip plays from ${last.t}s`);
await snap("03-words");

// Practice and flashcards render
await page.goto(`${BASE}/books/b1/1?tab=practice`);
await page.locator("input.input").first().waitFor();
step("practice tab");
await page.goto(`${BASE}/review`);
await page.locator("h1").waitFor();
step("flashcards page");

// A new learner: a wrong code is refused, a book without its code is locked
const ctx2 = await browser.newContext({ viewport: { width: 1280, height: 860 } });
const p2 = await ctx2.newPage();
p2.on("pageerror", (e) => errors.push(e.message));
await p2.goto(`${BASE}/register?next=%2Factivate`);
await p2.fill("#name", "Smoke");
await p2.fill("#phone", "05" + String(Date.now()).slice(-8));
await p2.fill("#password", "smoketest123");
await Promise.all([p2.waitForURL((u) => u.pathname === "/activate", { timeout: 20000 }), p2.click("form button.btn-primary")]);
await p2.fill("#code", "ZZ-2222-3333");
await p2.click("form button.btn-primary");
await p2.locator('[role="alert"]').waitFor();
step("wrong code refused");
await p2.goto(`${BASE}/books/b2`);
await p2.locator('a[href="/activate"]').first().waitFor();
step("book without its code is locked");

if (errors.length) fail(`page errors: ${errors.join(" | ")}`);
await browser.close();
