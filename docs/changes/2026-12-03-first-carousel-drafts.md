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

## How they're built

`scripts/carousels/build_dec2026.py` writes one HTML file per slide to a
folder **outside the repo** (every `.html` in the repo deploys), and
`scripts/carousels/render.mjs` renders them with Playwright, waits for the
Google Fonts (Space Grotesk 600/700, Inter 400/500) and reports any text that
runs past the slide. To change a slide: edit the copy in the Python file, then

    python3 scripts/carousels/build_dec2026.py /tmp/carousel-html
    python3 scripts/carousels/build_dec2026_stories.py /tmp/carousel-html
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
