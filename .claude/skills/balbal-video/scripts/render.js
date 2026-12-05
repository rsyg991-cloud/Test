const { chromium } = require("playwright");
const { spawn } = require("child_process");
const [html, mode, out] = process.argv.slice(2);
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto("file://" + html); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
  if (mode === "stills") {
    const T = await p.evaluate(() => window.T); const ts = await p.evaluate(() => [...document.querySelectorAll('.scene')].map((s) => Math.min(+s.dataset.out, window.T) - 0.3)); for (const t of ts) { await p.evaluate((t) => seek(t), t); await p.screenshot({ path: `${out}/still-${t.toFixed(1)}.png`, scale: "css" }); }
  } else {
    const fps = 30, T = await p.evaluate(() => window.T);
    const ff = spawn("ffmpeg", ["-v", "error", "-y", "-f", "image2pipe", "-framerate", String(fps), "-c:v", "mjpeg", "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-preset", "medium", out], { stdio: ["pipe", "inherit", "inherit"] });
    for (let i = 0; i < fps * T; i++) {
      await p.evaluate((t) => seek(t), i / fps);
      const buf = await p.screenshot({ type: "jpeg", quality: 95 });
      if (!ff.stdin.write(buf)) await new Promise((r) => ff.stdin.once("drain", r));
      if (i % 300 === 0) console.log("frame", i);
    }
    ff.stdin.end(); await new Promise((r) => ff.on("close", r));
  }
  await b.close();
})();
