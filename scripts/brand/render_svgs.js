// Render SVG files to PNG at exact pixel sizes (SVG inlined so nothing is fetched). Usage: node render_svgs.js jobs.json
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const jobs = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const b = await chromium.launch();
  const p = await b.newPage({ deviceScaleFactor: 1 });
  for (const j of jobs) {
    await p.setViewportSize({ width: j.w, height: j.h });
    const bg = j.bg || 'transparent';
    const svg = fs.readFileSync(j.svg, 'utf8').replace('<svg ', '<svg style="display:block;width:100%;height:100%" ');
    await p.setContent(`<html><body style="margin:0;background:${bg}"><div style="width:${j.w}px;height:${j.h}px">${svg}</div></body></html>`);
    await p.screenshot({ path: j.png, omitBackground: bg === 'transparent', clip: { x: 0, y: 0, width: j.w, height: j.h } });
  }
  await b.close();
})();
