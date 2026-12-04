// Render <html-dir>/<slug>/reel.html to <out-dir>/<slug>/reel/reel.mp4 (1080x1920, 30 fps, H.264 + silent AAC)
// plus cover.jpg (the hook frame). Steps the page's render(t) frame by frame, so timing is exact.
// Frames are captured as PNG at 2x (2160x3840) and scaled down with Lanczos, so text edges stay crisp,
// then encoded at ~8 Mbps BT.709: a low-bitrate source turns blurry once Instagram re-encodes it.
// Usage: node scripts/carousels/render_reel.mjs <html-dir> <out-dir> [slug]
import { createRequire } from 'node:module';
import { spawn } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';

const require = createRequire(import.meta.url);
const { chromium } = require('playwright');
const [htmlDir, outDir, only] = process.argv.slice(2);
const FPS = 30;

const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 2 });
for (const slug of fs.readdirSync(htmlDir).sort()) {
  const src = path.join(htmlDir, slug, 'reel.html');
  if (!fs.existsSync(src) || (only && only !== slug)) continue;
  const dst = path.join(outDir, slug, 'reel');
  fs.mkdirSync(dst, { recursive: true });
  await page.goto('file://' + path.resolve(src), { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  const total = await page.evaluate(() => TOTAL);
  const frames = Math.ceil(total * FPS);
  // Safe-zone check on every card and caption: y 230-1440, right edge <= 850.
  const bad = await page.evaluate(() => {
    const out = [];
    document.querySelectorAll('.card, .cap span, .label, .brand, .src').forEach((el) => {
      const o = el.style.opacity; el.style.opacity = 1;
      const r = el.getBoundingClientRect();
      const kids = el.matches('.card') ? [...el.querySelectorAll('*')].map((k) => k.getBoundingClientRect()) : [];
      const right = Math.max(r.right, ...kids.map((k) => k.right)), bottom = Math.max(r.bottom, ...kids.map((k) => k.bottom));
      if (r.top < 230 || bottom > 1440 || right > 850) out.push(`${el.id || el.className}: top ${Math.round(r.top)} bottom ${Math.round(bottom)} right ${Math.round(right)}`);
      el.style.opacity = o;
    });
    return out;
  });
  const out = path.join(dst, 'reel.mp4');
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-c:v', 'png', '-framerate', String(FPS), '-i', '-',
    '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo', '-shortest',
    '-vf', 'scale=1080:1920:flags=lanczos:out_color_matrix=bt709,format=yuv420p',
    '-c:v', 'libx264', '-profile:v', 'high', '-preset', 'slow', '-tune', 'animation',
    '-b:v', '8M', '-maxrate', '10M', '-bufsize', '16M', '-g', String(FPS * 2), '-r', String(FPS),
    '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv',
    '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', out], { stdio: ['pipe', 'inherit', 'inherit'] });
  for (let i = 0; i < frames; i++) {
    await page.evaluate((t) => render(t), i / FPS);
    const buf = await page.screenshot({ type: 'png' });
    if (!ff.stdin.write(buf)) await new Promise((r) => ff.stdin.once('drain', r));
    if (i === 15) fs.writeFileSync(path.join(dst, 'cover.jpg'), await page.screenshot({ type: 'jpeg', quality: 95, scale: 'css' }));
  }
  ff.stdin.end();
  await new Promise((r) => ff.on('close', r));
  console.log(slug, `${total.toFixed(1)}s`, `${frames} frames`, bad.length ? 'SAFE-ZONE: ' + bad.join('; ') : 'safe zone ok');
}
await browser.close();
