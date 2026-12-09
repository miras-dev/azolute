# 9 Dec 2026: content automation for the first paying client, week 1 drafted

## What happened

Miras chose to start content automation with a paying client (not a
pre-built system, in line with the 7 Dec rule: nothing is built before a
client pays). The client is a distributor in Qatar of a VR platform for
waiting, leisure and treatment time. It sent a brief listing the benefits for
seven industries (hotels, play centres, restaurants and cafés, hospitals,
physiotherapy and rehab, car dealerships, airports) and asked for social
media posts that generate leads. The client's name, brand files and post
texts are **not in this repo** (it is public); they are in the private
artifact below.

Miras's choices for how posts are made: **the Python builders, plus Canva
templates** once his Canva setup (`docs/your-steps.md` 0b) is done.

## What was built

- `scripts/carousels/client_look.py`: a per-client look for the Python
  builders. Colours, fonts (Google Fonts only), logo and byline come from a
  brand JSON kept outside the repo; a "lens" motif (a VR visor window with a
  beach, space, forest, ocean or city scene); `*word*` highlights, with an
  optional two-colour gradient.
- `scripts/carousels/build_client_post.py`: carousels (cover, point, list and
  call-to-action slides, 1080x1350) and a story (1080x1920) per post, from a
  posts JSON kept outside the repo. Text shrinks to fit; `render.mjs` renders
  and reports overflow. Usage is in the file's docstring.
- Week 1 for the client: three 6-slide carousels (an intro, restaurants and
  cafés, hospitals), a story for each, captions, a four-week calendar
  (Sun/Tue/Thu, every industry in the first three weeks), a style guide
  (the client's logo colours, Plus Jakarta Sans and Inter, healthcare wording
  rules, the facts we may use) and the questions the client must answer.
  All on a private review page for Miras to share:
  https://claude.ai/artifact/3sRsX62YNdHkkivAas6EwM (`src/` there holds the
  brand JSON, the posts JSON and the logo, to rebuild the slides).

## Not done yet (waiting for the client or Miras)

- Which Instagram account posts, connected through Zernio (a new profile for
  the client); who approves on WhatsApp; where leads go. (A first check said
  the client's contact and product pages returned 404; that came from
  requests without `www`. The site loads on `www.`, so the line was taken off
  the page before it was shared.)
- Real photos and video of the headsets in use (needed for reels).
- Permission to show client names and logos; confirmation of the "first in
  the Middle East" claim before it's used.
- A `content_settings` row for the client in n8n once the account and
  approver are known; Plan Post stays paused, so posts go out through Send
  Prepared Post or Zernio after the approver's tap.
- Canva templates for the client after the Canva test.

## Hosted for the client (later on 9 Dec)

At Miras's request the review page is also on the website, to share with the
client: **https://azolute.one/clients/corvanta-instagram-plan.html**
(`clients/corvanta-instagram-plan.html`, images in `clients/corvanta/img/`,
loaded with `?v=20261209`: bump it if an image changes, assets are cached for
a year). It is `noindex` and not in the sitemap or the menus, but this repo is
public, so the page and the client's name are now public too (Miras's call).
Fonts on that page: DM Serif Display headlines and Manrope text (the posts
themselves keep Plus Jakarta Sans and Inter).

## Corvanta as the main brand (later on 9 Dec)

Miras: the posts must carry **Corvanta Group's logo** as the main brand;
ImmerseMe (the French maker of the hardware) appears only as a word. Done:

- Every slide and story has Corvanta's logo at the foot, on a white badge (its
  logo is made for light grounds: black lettering, two dark blues that vanish
  on navy). `client_look.py` gained `logo_chip` for this. Source:
  `https://www.corvanta-grp.com/assets/img/Logo.png` (the site's files load
  only on `www.`).
- Colours moved from ImmerseMe's logo to Corvanta's website palette (navy
  `#142467`, blue `#1D49A6`, sky `#489CD3`, plus cyan `#5CC8EE` for
  highlights); fonts stay Plus Jakarta Sans and Inter (Corvanta's own).
- ImmerseMe is named in each slide's label ("ImmerseMe · Hospitals &
  clinics") and in the text; each caption now says Corvanta Group brings
  ImmerseMe to these venues, with `#CorvantaGroup` first.
- The hosted page and the private artifact show the new slides, Corvanta's
  logo at the top and the updated style guide; images now load with
  `?v=20261209b`.

## The logo on dark posts (later on 9 Dec)

The white badge looked stuck on. Three options were rendered (all-white logo,
white lettering with a blue mark, a white footer band with the original logo);
**Miras chose the second**: "CORVANTA GROUP" in white, the C mark in blue, with
its two darkest blues lightened to `#1D49A6` and `#3A6FD8` (both from
Corvanta's website) so they show on navy. That changes their logo slightly, so
the page asks Corvanta to approve it or send an official dark-background
version. The page header uses the same logo; images load with `?v=20261209c`.
`build_client_post.py` also gained `foot_band` (a solid footer band), the
third option, unused for now.
