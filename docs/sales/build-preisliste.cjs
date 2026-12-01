// Builds docs/sales/azolute-preisliste-de.pdf from preisliste-de.tpl (one A4 page).
// Run from the repo root: node docs/sales/build-preisliste.cjs
// Fails if the card spills onto a second page.
//
// The source is NOT named .html on purpose: the deploy uploads every .html file
// in the repo to azolute.one (tests/no-html-in-docs.test.mjs guards this).
const fs = require('fs');
const path = require('path');
const { pathToFileURL } = require('url');
const { chromium } = require('playwright');

(async () => {
    const src = path.join(__dirname, 'preisliste-de.tpl');
    const out = path.join(__dirname, 'azolute-preisliste-de.pdf');
    const browser = await chromium.launch();
    const page = await browser.newPage();
    // Load a blank file page in this folder first, so relative font URLs resolve.
    await page.goto(pathToFileURL(src).href.replace(/preisliste-de\.tpl$/, ''), { waitUntil: 'commit' }).catch(() => {});
    const html = fs.readFileSync(src, 'utf8').replace('<head>', `<head><base href="${pathToFileURL(__dirname).href}/">`);
    await page.setContent(html, { waitUntil: 'networkidle' });
    await page.evaluate(() => document.fonts.ready);
    const fontsOk = await page.evaluate(() => document.fonts.check('600 12px "Space Grotesk"') && document.fonts.check('400 12px "Inter"'));
    const overflow = await page.evaluate(() => document.body.scrollHeight - document.body.clientHeight);
    await page.pdf({ path: out, format: 'A4', printBackground: true, preferCSSPageSize: true });
    await browser.close();
    if (!fontsOk) { console.error('The brand fonts did not load.'); process.exit(1); }
    if (overflow > 0) { console.error(`Too long for one page by ${overflow}px: shorten the text.`); process.exit(1); }
    console.log('wrote ' + out);
})();
