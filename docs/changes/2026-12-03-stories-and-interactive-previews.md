# 3 Dec 2026 (night): stories and interactive previews

Miras, after the first post went live: "build both tonight". Both are built,
published in n8n and tested up to the point where Miras taps Approve.

## 1. Previews that Meta's marketing limit can't block

`Content Engine · Render & Preview` now looks up the owner's newest message to
the number in `wa_messages` (direction `in`, the owner's number, this
client's phone number id).

- **Written in the last 23 hours** (WhatsApp's window is 24): the preview goes
  as a free **interactive message**: the post picture as header, the topic, the
  full caption with its line breaks, a "Story: …" line, and Approve / Edit /
  Skip buttons. The buttons carry the same `approve:/edit:/skip:<post_id>` ids
  the template used, and Owner Replies already reads both kinds of tap.
- **Otherwise, or if that send errors:** the `content_review` template as
  before (caption flattened, " / Story: …" added inside the 850-character cut).
  Outside the window an Indian number can still get 131049 for a Marketing
  template, so the owner should write to the number now and then (or a
  Utility-worded template is needed: see "Open" below).

Test (Plan Post run by hand, 22:07 Berlin): the preview for
`azolute-20261203-34nkqw` went out as an interactive message and `wa_messages`
logged it `delivered`.

## 2. Stories, phase 2 of `docs/superpowers/plans/2026-12-01-content-engine-stories.md`

- **Plan Post:** Claude also writes `story_text` (one line, 60 characters at
  most, no hashtags); Save Draft strips hashtags and cuts at 60.
- **Owner Replies:** edits keep or rewrite the story line; a post made from
  the owner's photo gets one too.
- **Render & Preview** calls **Story Picture** on every preview (so the story
  line stays current after a caption-only edit). If Story Picture errors,
  `story_status` = `picture_failed` and the preview still goes.
- **Owner Replies, on Approve:** after the post is published, if the client has
  `stories_enabled` and the story picture is ready, it marks the story
  `publishing`, creates a `STORIES` container from `story_media_url`, waits
  8 seconds, publishes (3 tries), saves `story_ig_id` and `published`, then
  sends Miras the **story picture with the post link** ("Published on
  Instagram ✅ … Story is up too."). 20 seconds later (so WhatsApp has fetched
  the picture) both pictures are deleted.
- **A story failure never undoes the post.** `story_status` = `failed`, the
  reason goes in `error` as "Story: …", only the post picture is deleted, and
  Miras gets "The post is live … The story didn't go up … Tap Approve on the
  preview again to retry the story". Approve on a published post whose story
  failed retries only the story; any other tap on a published post still gets
  "already published".
- Story Picture got its phase-1 review fixes earlier the same evening: a
  missing post, settings row or picture now skips cleanly and clears the
  story fields; the new story picture is stored before the old one is deleted.

Test: the run above saved the story line ("Same checkout, different route
behind it. How we built it."), Story Picture made a 1080×1920 JPEG
(`check_story_picture.py` PASS; looked at: picture, line and footer all in
place), and the post row shows `story_status` = `picture_ready`.

**Tested with Miras's tap (22:10 Berlin):** the interactive preview's Approve
button reached n8n; post `azolute-20261203-34nkqw` published
(https://www.instagram.com/p/DggEHrrGyBo/), the story published (Instagram id
`18113684630221753`), the "Published" reply arrived with the story picture, and
both pictures were deleted afterwards. **Still untested:** the failure message
and the story-only retry, and the template fallback outside the window.

Footer position (y = 1820 of 1920): checked on the first real story, Miras
says it is visible. No change needed.

## Exports

`docs/n8n/content-engine-plan-post.json`, `content-engine-render-preview.json`,
`content-engine-story-picture.json`, `content-engine-owner-replies.json`
refreshed from the published versions (no keys in them; credentials are
referenced by n8n id only).

## Reels (Miras asked tonight)

Not built, and still paused by Miras's 1 Dec decision (posts and stories
first). The design notes stand (`docs/december-2026.md` item 6): the owner's
own clips or photos plus at most one AI shot (Gemini Omni Flash, about $0.07 a
second), joined on AWS Lambda with the files in S3 Frankfurt because n8n
can't run FFmpeg, then published as a `REELS` container. About 3–5 working
days to build, and it needs an AWS account. For a client who needs a reel
about every two weeks, the first month is best done semi-manually: Claude
writes the script and caption, the client sends 5–10 short upright clips,
the reel is cut in an editor (about 45–60 minutes each), sent to the client
for a yes on WhatsApp, and posted from the Instagram app by hand until the
reel step is built.

## Open

- Check `content_review`'s category in WhatsApp Manager; if Marketing, add a
  Utility-worded template for previews outside the 24-hour window.
- Day 2: the 10:00 Berlin run on 4 Dec, with no one starting it.
