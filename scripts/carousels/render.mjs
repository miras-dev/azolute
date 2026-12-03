// Render every <html-dir>/<slug>/NN.html to <out-dir>/<slug>/NN.jpg at 1080x1350, JPEG quality 90.
// Usage: node scripts/carousels/render.mjs <html-dir> <out-dir>
import { createRequire } from 'node:module';
import fs from 'node:fs';
import path from 'node:path';

const require = createRequire(import.meta.url);
const { chromium } = require('playwright');
const [htmlDir, outDir] = process.argv.slice(2);

const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
for (const slug of fs.readdirSync(htmlDir).sort()) {
  const src = path.join(htmlDir, slug);
  if (!fs.statSync(src).isDirectory()) continue;
  const dst = path.join(outDir, slug);
  fs.mkdirSync(dst, { recursive: true });
  for (const f of fs.readdirSync(src).filter((n) => n.endsWith('.html')).sort()) {
    await page.goto('file://' + path.resolve(src, f), { waitUntil: 'networkidle' });
    await page.evaluate(() => document.fonts.ready);
    const fonts = await page.evaluate(() => [...document.fonts].filter((x) => x.status === 'loaded').map((x) => x.family + ' ' + x.weight));
    // Report any element that runs past the slide's text area or its own box.
    const overflow = await page.evaluate(() => {
      const bad = [];
      for (const el of document.querySelectorAll('.main *')) {
        const r = el.getBoundingClientRect();
        if (r.right > 1080 - 100 || r.bottom > 1350 - 120 || el.scrollWidth > el.clientWidth + 2) bad.push(`${el.className || el.tagName} r=${Math.round(r.right)} b=${Math.round(r.bottom)}`);
      }
      return bad;
    });
    const out = path.join(dst, f.replace('.html', '.jpg'));
    await page.screenshot({ path: out, type: 'jpeg', quality: 90 });
    console.log(out, `fonts=${new Set(fonts).size}`, overflow.length ? 'OVERFLOW: ' + overflow.slice(0, 4).join('; ') : 'ok');
  }
}
await browser.close();
