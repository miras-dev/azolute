// Builds docs/sales/azolute-preisliste-de.pdf from preisliste-de.html (one A4 page).
// Run from the repo root: node docs/sales/build-preisliste.cjs
// Fails if the card spills onto a second page.
const path = require('path');
const { chromium } = require('playwright');

(async () => {
    const src = path.join(__dirname, 'preisliste-de.html');
    const out = path.join(__dirname, 'azolute-preisliste-de.pdf');
    const browser = await chromium.launch();
    const page = await browser.newPage();
    await page.goto('file://' + src, { waitUntil: 'networkidle' });
    await page.evaluate(() => document.fonts.ready);
    const overflow = await page.evaluate(() => document.body.scrollHeight - document.body.clientHeight);
    await page.pdf({ path: out, format: 'A4', printBackground: true, preferCSSPageSize: true });
    await browser.close();
    if (overflow > 0) {
        console.error(`Too long for one page by ${overflow}px: shorten the text.`);
        process.exit(1);
    }
    console.log('wrote ' + out);
})();
