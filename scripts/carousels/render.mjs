// Render every NN.html under <html-dir> (any depth) to the same relative path under <out-dir> as NN.jpg,
// JPEG quality 90. Size comes from <meta name="slide-size" content="WxH">, default 1080x1350.
// Usage: node scripts/carousels/render.mjs <html-dir> <out-dir>
import { createRequire } from 'node:module';
import fs from 'node:fs';
import path from 'node:path';

const require = createRequire(import.meta.url);
const { chromium } = require('playwright');
const [htmlDir, outDir] = process.argv.slice(2);

function* walk(dir) {
  for (const n of fs.readdirSync(dir).sort()) {
    const p = path.join(dir, n);
    if (fs.statSync(p).isDirectory()) yield* walk(p);
    else if (n.endsWith('.html')) yield p;
  }
}

const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
for (const file of walk(htmlDir)) {
  const html = fs.readFileSync(file, 'utf8');
  const m = html.match(/name="slide-size" content="(\d+)x(\d+)"/);
  const [w, h] = m ? [+m[1], +m[2]] : [1080, 1350];
  // Stories keep text between y=250 and y=1600; feed slides inside the 100px margin and above the footer.
  const [minTop, maxBottom] = h === 1920 ? [250, 1600] : [0, h - 120];
  await page.setViewportSize({ width: w, height: h });
  await page.goto('file://' + path.resolve(file), { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  // Autopilot pages shrink their hooks to fit after the fonts load (autopilot.py FIT_JS)
  await page.waitForFunction(() => !document.querySelector('.fit') || document.body.dataset.fit === 'done', null, { timeout: 10000 });
  // side margin: <meta name="safe-margin" content="80"> (Autopilot), default 100
  const sm = html.match(/name="safe-margin" content="(\d+)"/);
  const margin = sm ? +sm[1] : 100;
  const fonts = await page.evaluate(() => new Set([...document.fonts].filter((x) => x.status === 'loaded').map((x) => x.family + x.weight)).size);
  const overflow = await page.evaluate(([w, minTop, maxBottom, margin]) => {
    const bad = [];
    for (const el of document.querySelectorAll(maxBottom === 1600 ? '.main *, .top, .foot' : '.main *')) {
      const r = el.getBoundingClientRect();
      if (r.width === 0 || el.classList.contains('sticker-space')) continue;
      if (r.right > w - margin || r.top < minTop || r.bottom > maxBottom || el.scrollWidth > el.clientWidth + 2)
        bad.push(`${el.className || el.tagName} t=${Math.round(r.top)} r=${Math.round(r.right)} b=${Math.round(r.bottom)}`);
    }
    return bad;
  }, [w, minTop, maxBottom, margin]);
  const out = path.join(outDir, path.relative(htmlDir, file).replace(/\.html$/, '.jpg'));
  fs.mkdirSync(path.dirname(out), { recursive: true });
  await page.screenshot({ path: out, type: 'jpeg', quality: 90 });
  console.log(path.relative(outDir, out), `${w}x${h}`, `fonts=${fonts}`, overflow.length ? 'OVERFLOW: ' + overflow.slice(0, 4).join('; ') : 'ok');
}
await browser.close();
