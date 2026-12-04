# 4 Dec 2026 (morning): Plan Post paused, Claude-designed posts through the engine

## What went wrong

The 10:00 Berlin Plan Post run on 4 Dec made `azolute-20261204-us6jzs` the
old way: a flat Gemini illustration with no text on it, the "image_style" in
`content_settings`. On 3 Dec Miras had decided Azolute's Instagram should look
different (headline on the picture, Canva layouts, carousels, reels:
`docs/superpowers/specs/2026-12-03-content-engine-quality-design.md`). But the
Canva step isn't built yet: there's no Canva credential in n8n, and the Canva
test waits for Miras's setup in `docs/your-steps.md` section 0b. So the daily run
kept following the old protocol, and nothing in the repo said to stop it.
Miras tapped **Skip** on that preview (06:37 UTC).

## What changed

1. **Plan Post (`dJQEkHIlElhTMr14`) is unpublished** (about 06:40 UTC, Miras
   chose "pause it"). No daily run until the Canva step (or another renderer
   with text on the picture) is in. **Don't run it by hand for Azolute either**:
   it still makes the old flat illustrations.
2. **New workflow `Content Engine · Send Prepared Post (manual only)`**
   (`4QemLCurpCpgPhik`, **never publish**, export
   `docs/n8n/content-engine-send-prepared-post.json`). Claude runs it with the
   n8n MCP tool (`execute_workflow`, manual mode, trigger "Prepared Post") and a
   body of `client_key, topic, caption, alt_text, story_text` (60 characters at most),
   `image_url` (public https JPEG) and optional `story_image_url`. It stores
   the picture in `content_media`, saves a `content_posts` row with
   `source = claude_design`, and calls Render & Preview. Render & Preview skips
   Gemini because `media_url` is set and sends the usual WhatsApp preview, so
   Approve, Edit and Skip work as before. With `story_image_url`, that picture
   replaces the one Story Picture made, and the auto-made one is deleted.
   Edit with a "new picture" request still falls back to Gemini; for a new
   design, ask Claude in a chat instead.
3. **Interim design path:** `scripts/carousels/build_engine_post.py` writes a
   1080×1350 post and a 1080×1920 story in the carousel look (HTML outside
   the repo, because every `.html` in the repo deploys). `scripts/carousels/render.mjs`
   renders them to JPEG. Upload both to a public URL (Zernio's
   presigned upload was used), then run Send Prepared Post.
   `scripts/carousels/build_engine_reel.py` makes a matching reel with the
   4 Dec reel builder. Reels go to Miras as files, and Miras posts them from the app with music.

## Sent today

- Post `azolute-20261204-60y3ee`, "Prompt, project or skill" (AI basics):
  picture, story and caption in
  `docs/content-drafts/2026-12-engine-posts/prompt-project-skill/`. Caption is
  humanizer PASS (76.5), and the WhatsApp body comes to 1,020 of 1,024 characters.
  Execution 202 (sub-execution 203) sent the **interactive preview** at 06:49
  UTC, inside Miras's 24-hour window. The row is `awaiting_approval`, and its story
  is Claude's picture.
- Reel on the same topic, with a different hook ("Don't make a Claude project for
  this. Make it a skill.", hookscore 83.2; script 86.6 PASS; 36.5 s), sent to
  Miras as files to post with music: `…/prompt-project-skill/reel/`.

## Left over

- One unused auto-made story picture of `azolute-20261204-60y3ee` is still in
  `content_media` (made before the cleanup step was added). It's harmless. It can be
  deleted in the n8n UI.
- `content_settings.image_style` for Azolute still describes the flat
  illustrations. Rewrite it when the Canva step lands, and before Plan Post is
  published again.
- Plan Post's daily run comes back only with Miras's yes, once posts get text
  on the picture automatically.
