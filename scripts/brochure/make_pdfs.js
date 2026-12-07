// Renders the website brochure pages to A4 PDFs for WhatsApp (5 pages each).
// Run from the repo root: node scripts/brochure/make_pdfs.js
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const path = require('path');
const ROOT = path.resolve(__dirname, '../..');
(async () => {
  const srv = spawn('python3', ['-m', 'http.server', '8765', '--bind', '127.0.0.1'], { cwd: ROOT, stdio: 'ignore' });
  await new Promise((r) => setTimeout(r, 800));
  const b = await chromium.launch();
  for (const [page, out] of [['brochure.html', 'Azolute-Brochure.pdf'], ['de/broschuere.html', 'Azolute-Broschuere.pdf']]) {
    const p = await b.newPage();
    await p.goto('http://127.0.0.1:8765/' + page, { waitUntil: 'networkidle' });
    await p.pdf({ path: path.join(ROOT, 'stash/brochure', out), printBackground: true, preferCSSPageSize: true });
    await p.close();
    console.log('wrote stash/brochure/' + out);
  }
  await b.close();
  srv.kill();
})();
