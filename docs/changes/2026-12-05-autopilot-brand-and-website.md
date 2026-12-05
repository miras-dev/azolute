# 5 Dec 2026: the Autopilot brand, its guidelines, and the website in the new brand

Branch: `claude/inspiring-archimedes-6e837m`, **merged to `main` on 5 Dec 2026**
at Miras's go-ahead (a fast-forward: `main` had not moved). The push to `main`
deploys it to azolute.one.

## The idea

Miras asked for a new logo with a good app icon that says what Azolute does for
clients and why they would choose it, plus a full brand identity guide (modelled
on a reference brand guidelines PDF). Paid fonts were allowed; the heading font
had to work on the website, with Inter for paragraphs.

The approved idea is **Autopilot**: the A is the aircraft on a cockpit
attitude indicator, flying level over the horizon. The business runs on
autopilot; the owner stays the captain and approves with one tap; Azolute is
the engineer and co-pilot. Above the horizon means climbing.

Miras's changes after the first version: fade the scale ticks above the A; no
scale on the app icon (just the A); the scale only appears in the guide and on
the website; and a new one-colour version ("open sky": ring, solid ground, legs
cut out).

## Logo files (committed earlier on this branch)

- `img/brand/`: 19 SVGs (symbol, instrument, app icon in three shapes,
  wordmark, horizontal and stacked lockups, one-colour versions) and
  `img/brand/png/` with 22 PNGs; `manifest.json` lists them.
- `favicon.ico` (16/32/48), `favicon.svg`, `apple-touch-icon.png`.
- Generator: `scripts/brand/build_logo_files.py`, `render_svgs.js`,
  `build_pngs.py`. The wordmark is outlined from Panchang Bold, so the logo
  files need no font.

## The brand guidelines

A 35-slide deck, "Azolute Brand Identity Guidelines", in Miras's Claude
artifacts (private to Miras's account):
https://claude.ai/artifact/M8KPe8qS23h9TdbFW6RL14

Chapters: 01 The idea (Your business on autopilot, the symbol, construction),
02 The logo (primary, lockups, versions, app icon, one-colour, clear space,
minimum size, backgrounds, misuse), 03 Colour and type (palette, balance and
contrast, typefaces, type scale), 04 Look and voice (the horizon, the scale,
motion, tone of voice, writing examples), 05 In use (website, social media,
app and messages, print).

The essentials:

- **Colours:** Sky `#8050F0` (accent, buttons, links), Ground `#24194F`
  (panels, depth), Night `#0B0B12` (home background), Glow `#A78BFA`
  (highlights and labels on dark), Cloud `#FFFFFF`.
- **Type:** Panchang (Indian Type Foundry, Fontshare) Bold for headings and
  the logo, Medium for subheads; Inter for paragraphs, labels, buttons and
  navigation. Scale: headline 64/36 px (desktop/phone), section title 40/28,
  subhead 24/20 (Medium), paragraph 18/16, label 13 px capitals with 8%
  tracking.
- **Logo rules:** colour logo with a white wordmark on Night; one colour,
  white, on Sky and Ground; no colour symbol on Sky; no gradients or shadows;
  minimum sizes 128 px (horizontal), 96 px (stacked), 16 px (symbol).

Assumptions in the deck that Miras may want to change: the colour proportions
(50/20/15/10/5), the minimum sizes, the motion timings, "Name Surname" and
`name@azolute.one` on the business card mock-up, and the 10+/5+/3+ figures
(taken from the website).

## The website in the new brand

All eight live pages (index, ecosystem, services, work, about, contact, story,
404) and the shared header and footer:

- **Logo:** the horizontal lockup (`img/brand/azolute-logo-horizontal-on-dark.svg`,
  30 px high) replaces the typed "Azolute." in `components/header.html` and
  `components/footer.html`.
- **Type** (`css/azolute.css`, `css/demo.css`): `--font-display` is Panchang.
  Headings, prices, big numbers, quotes and the 404 stay in it; eyebrows,
  labels, buttons, navigation, tags, pills, filters, FAQ questions, form labels
  and the chat title moved to Inter, as the guide says. Headings follow the
  guide's scale with no negative tracking; body text is 16–18 px at line
  height 1.6; labels use 8% tracking. Space Grotesk is no longer loaded.
- **Colour:** `--bg` is Night `#0b0b12` (was `#07070d`; `--bg-soft` moved to
  `#0f0f1a` to keep the section steps), the header tints and `theme-color`
  match, and the home page's 3D fog (`js/landing.js`) fades to Night too.
  Highlighted words (`.grad-text`) are solid Glow instead of the old gradient,
  which had a blue that isn't in the palette; `--gradient` is now Glow to Sky.
- **Icons and previews:** every page links `favicon.ico`, `favicon.svg` and
  `apple-touch-icon.png`. The pages pointed `og:image` and `twitter:image` at
  `img/og-image.jpg`, which isn't in the repo; they now use a new branded preview
  `img/brand/azolute-og-1200x630.jpg` (49 KB, under WhatsApp's ~300 KB limit;
  built by `scripts/brand/build_og_image.py`). The structured-data logo is
  `img/brand/png/azolute-symbol-512.png`.
- **Cache:** assets are cached for a year, so every changed file has a new
  query: `css/azolute.css`, `css/demo.css`, `js/landing.js`, the favicons and
  the touch icon all load as `?v=20261205-brand`. Seven pages loaded
  `css/azolute.css` with no `?v=` at all before.

Checked with Playwright at 1440 and 390 px (screenshots), and for headings wider
than their box at 360, 390, 768, 1024 and 1280 px: nothing overflows after the
404 numeral was made smaller (Panchang is much wider than Space Grotesk).
`main` had not moved since this branch started, and no other branch has newer
versions of these files.

## The font licence: why Panchang loads from Fontshare

Panchang is under the **ITF Free Font License 2.0** (17 Aug 2026; the text is
`License/FFL.txt` in Fontshare's download). It allows commercial use in any
medium, logos that can be registered as trademarks, and self-hosting on your
own website. It does **not** allow format conversion or subsetting, or making
the font files available on "publicly accessible servers" or through a
"repository". **This repo is public, so the Panchang files must never be
committed here.** The pages load it from Fontshare's own CSS
(`https://api.fontshare.com/v2/css?f[]=panchang@500,700`), which the licence
allows. To self-host later, without converting anything, use the official
WOFF2 files from the package's `Fonts/WEB/fonts/` folder: either download them
in `deploy.yml` at deploy time (not committed), or make the repo private
first.

## Not done yet (suggestions, not started)

- **Horizon hero on the website:** the guide shows the home hero with Sky above
  the line, Ground below and the instrument on the horizon. The current
  flying-images landing was kept.
- **German pages** (`de/`, not live): still Space Grotesk, self-hosted in
  `css/de.css`. Switch them to the new brand before the late-January launch.
- **Instagram and the carousel look** (`scripts/carousels/build_engine_post.py`):
  the profile picture and the post design should move to the new logo, fonts
  and palette.
- Old `img/logo-dark.png` and `img/logo-light.png` are kept, because emails or
  n8n workflows may still link them. The footer still says "© 2025".
