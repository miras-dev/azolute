# First Instagram carousel drafts for @azolute.ai (3 December 2026)

Miras asked for three carousel posts for Azolute's free-knowledge account, to
review and post himself. **Nothing was published**; nothing touched n8n,
Meta or Zernio.

## What was made

`docs/content-drafts/2026-12-carousels/`, one folder per post with slides
`01.jpg`… (1080×1350, JPEG quality 90), `caption.txt` and `notes.md`
(sources with links, the date each fact was checked, alt text per slide):

| Post | Slides | Cover hook | Hook shape | Grade |
|---|---|---|---|---|
| `claude-skills-most-installed` | 9 | 1.2M installs for one Claude skill | surprising fact | 8/10 |
| `make-your-own-claude-skill` | 9 | Stop pasting the same prompt | mistake / do this instead | 8/10 |
| `claude-this-week-dec-2026` | 8 | 2 Claude deadlines this month. Ready? | question | 8/10 (first draft 7, rewritten) |

Post 2 is skill-creator, step by step (the #2 installed skill in Anthropic's
repo, and it ends with the reader's own skill). Post 3 covers Claude's
changelog for the week: Claude Design moved into Claude (claude.ai/design
closes 14 Dec), Sonnet 4.6 leaves the model menu on 8 Dec (announced 24 Nov,
just outside the 7-day window, kept for its deadline) and Claude on Apple
Watch.

## Story versions (added the same night)

Each post also has a 5-frame story in `<slug>/story/` (`01.jpg`…`05.jpg`,
1080×1920, text between y=250 and y=1600) with a `notes.md` listing each
frame and the sticker to add in the Instagram app: a quiz (skills), a
question box (skill-creator) and a countdown to 14 Dec (deadlines). Frame 4
leaves empty space for the sticker; frame 5 points back to the carousel
(share the post onto it). Built with `scripts/carousels/build_dec2026_stories.py`.
The story skill wants a face or a hand in frame 1; we kept the geometric look
because the brand rules say no faces.

## Reel versions (added the same night)

Each post also has `<slug>/reel/`: `reel.mp4` (1080×1920, 30 fps, H.264,
silent AAC track, about 30–36 s), `cover.jpg`, `caption.txt` and
`script.md` (three hooks scored with the ig-reel skill's `hookscore.py`,
the voiceover script, its `beats.py` timing, the ig-human score, and every
on-screen card with its time). Faceless motion text with burned-in
captions; Miras adds music from Instagram's library or records the
voiceover. Built with `scripts/carousels/build_dec2026_reels.py` and
`render_reel.mjs` (steps a `render(t)` page frame by frame into ffmpeg).
Reels are still paused in the Content Engine; these are manual drafts
Miras asked for. Winning hooks: "Don't skip this Claude skill: 1.2M
installs." (83.2), "Stop pasting the same prompt into Claude. Make it a
skill." (83.2), "Claude Design's old site closes December 14. Move your
projects before then." (79.4). The highest scorer for reel 1 (94.8) was
dropped because it wasn't true.

## How they're built

`scripts/carousels/build_dec2026.py` writes one HTML file per slide to a
folder **outside the repo** (every `.html` in the repo deploys), and
`scripts/carousels/render.mjs` renders them with Playwright, waits for the
Google Fonts (Space Grotesk 600/700, Inter 400/500) and reports any text that
runs past the slide. To change a slide: edit the copy in the Python file, then

    python3 scripts/carousels/build_dec2026.py /tmp/carousel-html
    python3 scripts/carousels/build_dec2026_stories.py /tmp/carousel-html
    python3 scripts/carousels/build_dec2026_reels.py /tmp/reel-html
    node scripts/carousels/render_reel.mjs /tmp/reel-html docs/content-drafts/2026-12-carousels
    node scripts/carousels/render.mjs /tmp/carousel-html docs/content-drafts/2026-12-carousels

Brand: background `#07070d`, cards `#10101c`, text `#f2f2f8` / `#a7a7bb`,
violet `#8050f0` / `#a78bfa`, "azolute.one" on every slide, no third-party
logos.

## Checked / not checked

- Facts from skills.sh (install counts), Anthropic's skills repo (cloned,
  commit `6e83444`), the Claude help center and docs, and claude.com/changelog,
  all read on 3 Dec 2026.
- GitHub's website and API were blocked from this session, so no star counts
  are used. The help center and docs disagree on whether the Free plan has
  skills, so no plan list is given for skills.
- Not verified: whether claude.ai offers a one-click save after skill-creator
  finishes; post 2 tells people to ask for a ZIP and upload it (documented).

## Posted to Instagram (4 Dec 2026, 00:00–00:23 UTC)

Miras asked for everything to go out at once, after connecting `@azolute.ai`
to Zernio. Posted through Zernio's API (presigned upload, then
`posts_create_post`). Miras then asked for no waiting, so the reels went out
together and the story frames one a minute (so each story keeps its order):

| UTC | What | Zernio post ID |
|---|---|---|
| 00:00 | Carousel: claude-skills-most-installed (9 slides) | 6b1202add6a7b14b0f6166b0 |
| 00:05 | Carousel: make-your-own-claude-skill (9 slides) | 6b12032ad4817304af0608fa |
| 00:08 | Carousel: claude-this-week-dec-2026 (8 slides) | 6b12033caa8853fa95156fcd |
| 00:09 | Reel: claude-skills-most-installed, cover.jpg as cover | 6b120341aa8853fa95156fe6 |
| 00:09 | Reel: make-your-own-claude-skill | 6b120348883f6b00d8d28f59 |
| 00:09 | Reel: claude-this-week-dec-2026 | 6b1203511971c19f6d69877b |
| 00:10–00:14 | Story 1, frames 1–5 | 6b12035c…, 6b12035f…, 6b120364…, 6b120379…, 6b12037d… |
| 00:15–00:19 | Story 2, frames 1–5 | 6b120388…, 6b12038d…, 6b1203bc…, 6b1203c0…, 6b1203c5… |
| 00:20–00:23 | Story 3, frames 1, 2, 3, 5 | 6b1203cd…, 6b1203d1…, 6b1203d6…, 6b1203da… |

What the API can't do, and what that changed:

- **No stickers.** Instagram's API publishes a story image with no quiz,
  question box or countdown. Story 1 frame 4 (quiz) and story 2 frame 4
  (question) went up with their empty sticker space. Story 3 frame 4 says
  "Tap the countdown", which makes no sense without one, so it was **not
  posted**.
- **No music.** The reels went up with their silent audio track. Instagram's
  library music can only be added in the app, before posting.
- Stories disappear after 24 hours (about 00:10–00:23 UTC on 5 Dec).
- The three reels went live at 00:09 without sound. Miras chose to delete
  them and post them again from the Instagram app with library music.
  Instagram's API can't delete posts, so he deletes them in the app; the
  reposts use the same `reel.mp4`, `cover.jpg` and `caption.txt`.
