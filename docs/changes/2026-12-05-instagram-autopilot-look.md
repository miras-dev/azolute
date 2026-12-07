# 5 Dec 2026 (afternoon): Instagram in the Autopilot brand (profile picture, posts, stories, reels)

Branch: `claude/instagram-autopilot-brand`. **Approved by Miras and merged to
`main` on 7 Dec 2026:** profile picture **B (the app icon)**, and the new look for
every post, story and reel from now on. Nothing was posted or sent to Instagram
or WhatsApp.

**The profile picture to use everywhere:**
`docs/brand/profile-picture/azolute-profile-b-app-icon.png` (1080×1080).
Upload it in the Instagram app (Edit profile › Edit picture), in the WhatsApp
Business app (Settings › the profile photo) and on the Facebook Page (or Claude
sets the Page's through Zernio, if Miras says so).

## Profile picture

`scripts/brand/build_profile_pictures.py` makes three 1080×1080 options in
`docs/brand/profile-picture/` from the logo masters (nested, never redrawn), plus
`preview.png` (each option large, at Instagram's ~110 px in light and dark, and
at WhatsApp's 49 px chat-list size):

- **A** colour symbol on Night: symbol 720 px, a quarter of its width clear on every side.
- **B** the app icon full bleed: just the A over the horizon.
- **C** white one-colour symbol on Sky (the guide's logo for Sky; never the colour symbol on Sky).

Every platform crops to a circle, so the same file works for Instagram, the
Facebook Page and WhatsApp Business.

**Can it be set by API?** Instagram: no (Meta's API has no profile-picture
endpoint), so Miras uploads it in the app. Facebook Page: yes, Zernio's
`PATCH /v1/accounts/{accountId}/facebook-page-images` (`pictureUrl`), if the Page
is connected in Zernio. WhatsApp Business: Meta's Cloud API can (business
profile `profile_picture_handle`), but Azolute's number is still on Twilio, so
upload it in the WhatsApp Business app for now.

## Post, story and reel look

- `scripts/carousels/autopilot.py` (new): colours, fonts (Sora 600/700 and Inter
  from Google Fonts), the white symbol inlined from `img/brand/`, the footer row,
  and `FIT_JS`, which shrinks hooks and lists until they fit.
- `scripts/carousels/build_engine_post.py`: post 1080×1350 with Sky above 62 %
  (label, hook in Sora Bold, one-line subhead), Ground below (the numbered rows:
  Sora SemiBold title, Inter description) and the footer (white symbol, @azolute.ai,
  "Save for later"). Story 1080×1920: label, hook above the line, subhead and a
  white pill below, footer; text kept between y 250 and 1600. Highlighted words are
  Night on Sky and Glow on Ground. The `POSTS` entries are now fields (label, hook,
  sub, rows, story_hook, story_sub, story_cta) instead of raw HTML; slugs, file
  names (`<slug>/post/01.html`, `story/01.html`) and the hooks are as before.
- `scripts/carousels/build_engine_reel.py`: same timing, cards, captions,
  `timeline.md` and safe zone as before; cards on Sky, captions on Ground,
  @azolute.ai with the symbol at the top, a white progress bar that moves every frame.
- `scripts/carousels/render.mjs`: waits for the fit step and reads the side margin
  from `<meta name="safe-margin">` (80 px on Autopilot posts; old pages keep 100).
- The December carousel builders (`build_dec2026*.py`) are untouched.

Sample renders of the "Prompt, project or skill" post, story and reel:
`docs/brand/instagram-autopilot-samples/` (render.mjs: no overflow; reel: safe zone ok).
How files reach Send Prepared Post is unchanged.
