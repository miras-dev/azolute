# 5 Dec 2026 (afternoon): Sora replaces Panchang on the website and in the logo

Branch: `claude/instagram-autopilot-brand` (from `claude/inspiring-archimedes-6e837m`).
**Merged to `main` and live on 5 Dec 2026** at Miras's go-ahead (fast-forward).

## Why

This chat started on Instagram in the Autopilot brand. Midway Miras said:
"Make website changes with the new brand guidelines and change the logo to the
new one as well and i dont like the font. we have to change the font."

The live site already had the Autopilot logo and palette, so the change is the
font. Claude showed Panchang next to four free Google Fonts (Sora, Plus
Jakarta Sans, Manrope, Outfit). **Miras picked Sora** and chose to **redraw
the wordmark** in it, keeping the A symbol.

## What changed

- **Logo:** `scripts/brand/build_logo_files.py` now outlines the "AZOLUTE"
  wordmark from Sora Bold (`AZ_SORA=/path/to/Sora-Bold.ttf`). The wordmark,
  horizontal and stacked SVGs and their PNGs in `img/brand/` were rebuilt;
  `manifest.json` updated (horizontal lockup 435.9 × 100, was 634.7). The
  symbol, app icons and favicons came out byte-identical, so they weren't touched.
- **Website** (all 8 live pages): Fontshare links and preconnects removed;
  Google Fonts now loads `Inter 400/500/600` and `Sora 500/600/700`.
  `css/azolute.css`: `--font-display` is Sora, headings get −0.01em tracking
  (h1 −0.02em), h3 subheads are weight 600. The header and footer logo is
  131 × 30 (was 190 × 30).
- **Cache:** the logo SVG keeps its filename, so the header and footer load it as
  `?v=20261205-sora`; both stylesheets are now `?v=20261205-sora` too. The link preview image
  `img/brand/azolute-og-1200x630.jpg` was rebuilt with Sora and the new
  lockup (`scripts/brand/build_og_image.py`, now `AZ_SORA`). `og:image` links
  to it with `?v=20261205-sora` so WhatsApp and Facebook fetch it again.
- **Docs:** a note at the top of `docs/brand/guide-mocks/README.md` (the
  mock-ups still show Panchang), and `docs/START-HERE.md`.

Checked with Playwright on a local server at 1440 and 390 px: Sora loads on
every page, no heading is wider than its box, and no page scrolls sideways.

## The brand guidelines deck (updated, version 15)

https://claude.ai/artifact/M8KPe8qS23h9TdbFW6RL14 now uses Sora for every
heading (the deck's shared styles and its font list), names Sora on the
Colour and Type chapter, Typefaces, Type Scale, Website and closing slides,
and shows the new wordmark everywhere: every horizontal and stacked logo
picture was replaced with the new PNGs, resized to the new proportions, and the
Clear Space drawing was redrawn with the Sora wordmark. The Social Media
mock-ups, the business card back and the window sticker were re-rendered in
Sora; the Website slide now shows the rebuilt link preview. The four social
mock-ups in `docs/brand/guide-mocks/` and their HTML in its README were
switched to Sora as well.

## Licence

Sora is under the SIL Open Font License 1.1, so the old Panchang rules (never
commit, never convert) no longer apply to the heading font. The site loads it
from Google Fonts like Inter; self-hosting later is allowed.

## Still to do

- **Instagram:** the profile picture (the symbol only, so not affected) and the
  post, story and reel builders should use Sora. This continues in this chat.
- German pages (`de/`, not live) are still on Space Grotesk.
- Optional: the guide's horizon hero for the home page (not started; the
  flying-images landing was kept on purpose on 5 Dec).
