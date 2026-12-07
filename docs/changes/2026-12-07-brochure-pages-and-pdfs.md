# 7 Dec 2026: the brochure on the website and as PDFs

Miras asked for the English and German brochures as two website pages, plus
PDFs to send on WhatsApp.

## Pages

- **`brochure.html`** (English): goes live at https://azolute.one/brochure.html
  once this branch is merged to `main`. In `sitemap.xml`, indexed, not linked
  from the site's navigation.
- **`de/broschuere.html`** (German): built, but **kept off the live site** like
  the other German pages (`deploy.yml` skips `de/*`; `noindex, nofollow`),
  because a German page needs an Impressum, which waits for the Gewerbe
  registration. It goes live with the German launch
  (`docs/de-launch-checklist.md`). Added to `tests/de-pages.test.mjs`
  (German, noindex, nothing loaded from other hosts, no sideways scroll); all
  19 tests pass.
- Both load **no fonts from Google**: Inter (already in `fonts/`) and now Sora
  (`fonts/sora-latin.woff2`, variable weight, Latin subset with umlauts and €;
  SIL OFL, added to `fonts/OFL.txt`) are served from the site. Embedding Google
  Fonts from Google's servers is a known GDPR problem in Germany.
- Built from the artifact sources in `stash/brochure/` by
  `scripts/brochure/build_site_pages.py` (adds the site's meta tags, favicons,
  self-hosted fonts and print styles). Change the stash source, then rerun.

## PDFs

- `stash/brochure/Azolute-Brochure.pdf` and `stash/brochure/Azolute-Broschuere.pdf`:
  A4, five pages each (cover; who we are and the café example; where we can
  help; how we work, who it's for and our rules; referral message and contact),
  ~250 KB, clickable email, website and Instagram links. Not on the website.
- Made from the pages' print styles by `node scripts/brochure/make_pdfs.js`.
