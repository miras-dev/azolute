# Content Engine: build notes and go-live checklist

The Content Engine (Lite) now runs on our n8n
(`https://n8n-jrkw.srv2144760.hstgr.cloud`), first for Azolute's own
Instagram. Claude drafts a post, Gemini draws the picture, the owner gets
it on WhatsApp with **Approve / Edit / Skip**, and approved posts publish
to Instagram. Nothing publishes without the owner's tap.

The offer it delivers is in `docs/azolute-ecosystem-offer.md`
("Add-on: CONTENT ENGINE"). Exports of the four workflows are in
`docs/n8n/content-engine-*.json`; the live workflows on n8n are the
source of truth.

## What is built

| Workflow (n8n id) | What it does | State |
|---|---|---|
| Content Engine · Plan Post (`dJQEkHIlElhTMr14`) | Every day 10:00 Berlin during the test run (was Mon, Wed, Fri) (or **Make One Now**): for each active client, Claude writes topic, caption, image brief, alt text and a one-line `story_text` (60 characters at most), avoiding recent topics. Saves the draft, then calls Render & Preview. Skips a client that already has 3+ drafts waiting. | **Paused 4 Dec**: still makes the old flat pictures. Azolute's posts go through Send Prepared Post (next row) until the Canva step is in |
| Content Engine · Send Prepared Post (`4QemLCurpCpgPhik`), manual only, never publish | Claude runs it with a post it designed (picture with the headline on it, caption, story line, optional story picture). Saves the draft with `source = claude_design` and calls Render & Preview, so the owner gets the normal preview. See `docs/changes/2026-12-04-claude-designed-posts-and-plan-post-paused.md`. | Built 4 Dec |
| Content Engine · Render & Preview (`7MMg2MhNJJQfXw3A`) | Sub-workflow. Draws the image with Gemini if needed, converts it to a 1080×1080 JPEG and stores it; calls Story Picture every time (a failure there sets `story_status` = `picture_failed` and the preview still goes). Then, if the owner wrote to the number in the last 23 hours (newest inbound row in `wa_messages`), sends the preview as a free **interactive message** (picture, topic, full caption, "Story: …" line, Approve / Edit / Skip buttons); otherwise, or if that send errors, the `content_review` template (caption flattened, story line appended). | **Live** (3 Dec) |
| Content Engine · Owner Replies (`7b7LKdOUEbPPUctx`) | Called by the **WhatsApp Hub** (`IorCSvwB305dpU5g`) for each message from a client's owner; the Hub owns the Meta webhook and logs every message. Approve publishes to Instagram, then (stories on, story picture ready) the story; a story failure leaves the post live, sets `story_status` = `failed`, and Approve on that published post retries only the story. Edit asks what to change and Claude revises from the owner's next message; Skip discards; a photo sent with a note becomes a post (cropped to 4:5, caption and story line written from the photo). Revisions keep or rewrite the story line. Ignores anyone but the owner. | **Live** (story step since 3 Dec) |
| Content Engine · Media Server (`OB4FHohps9OJxdh5`) | Public `GET /webhook/content-media?f=<key>` that serves stored images, so Instagram and WhatsApp can fetch them. | **Live** |
| Content Engine · Story Picture (`s7xDECpwJp1SUwaH`) | Sub-workflow (1 Dec 2026). Turns a post's picture into a 1080×1920 story picture: the picture on the client's `story_bg_color`, the post's `story_text` under it (cut at a word with "…" past 60 characters) and `story_footer` at the bottom. Stores it in `content_media` as `<post_id>-story-<millis>.jpg`, deletes the post's earlier story picture, saves `story_media_url` on the post. Skips clients with `stories_enabled` off and posts without a picture. Tested with square and 4:5 pictures, quotes, an empty line and a long line. Called by Render & Preview since 3 Dec. | **Live** (sub-workflow) |
| Content Engine · Admin, manual only (`dzGhNoPcVXjO4KAI`) | Claude's helper for changing or deleting rows in the three Content Engine tables (the n8n tools can't edit a row). Run from the n8n tools only; **never publish** it. | Draft, never publish |
| Content Engine · Story Picture Test, manual only (`NV65LvOB8U11Ys7z`) | Draws a test picture, stores a test post and runs Story Picture; check the result with `scripts/content-engine/check_story_picture.py`. No export (test tool). **Never publish**; delete the `storytest-*` rows afterwards. | Draft, never publish |

Data tables (n8n → Data tables):

- `content_settings`: one row per client (brand voice, audience, themes,
  hashtags, image style, owner WhatsApp number, WhatsApp phone number id,
  template name, Instagram user id, Graph API version, media URL base,
  `call_to_action`, and the story settings `stories_enabled`,
  `story_bg_color`, `story_text_color`, `story_footer`).
  Azolute's row is filled in except the two ids marked `SET_ME`.
  **Azolute's posts (Miras, 1 Dec 2026):** drawn from the website's skills
  and real builds (websites, apps, AI chatbots, n8n automation, the WhatsApp
  booking desk, Instagram content, support, projects on the work page), never
  selling: no prices, packages or "book a call". Every post ends with an
  invitation to DM for more info and to follow the page
  (`call_to_action`, read by Plan Post; a client without one gets the old
  "one soft call to action").
- `content_posts`: every draft and its status; since 1 Dec also
  `story_text`, `story_media_url`, `story_media_file`, `story_status`,
  `story_ig_id`.
- `content_media`: the images, as base64. Rows are deleted when a post
  is published or skipped.

Why images live in a table: n8n on the VPS may only touch files under
`/home/node/.n8n-files`, which does not exist in the container, and
Instagram needs a public URL to fetch from. The table plus the Media
Server needs no server access and survives container updates.

Post statuses: `drafting` → `awaiting_approval` → `publishing` →
`published`, with `awaiting_edit`, `skipped`, `failed` (Instagram
refused; tapping Approve again retries) and `preview_failed` (image or
WhatsApp step failed; the error is in the row).

Story statuses (`story_status`): empty (no story: stories off, or no
picture) → `picture_ready` → `publishing` → `published` (`story_ig_id`
saved), or `picture_failed` (Story Picture errored; the post goes out
without a story) and `failed` (Instagram refused the story; the error is
in `error` as "Story: …"; tap Approve on the preview again to retry the
story only). A story stuck at `publishing` (run died mid-way) is not
retried by a tap; fix it with the Admin helper.

## What was tested

- Media Server: live URL returns the stored JPEG; unknown keys and
  `../` paths return 404.
- Image pipeline on the server: PNG → 1080×1080 JPEG → table → served
  back as a valid image; an 800 KB cell saves fine.
- Plan Post, live: Claude (`claude-sonnet-5-5`) wrote an on-brand draft
  and saved it; Render & Preview then stopped cleanly at the missing
  Gemini credential and marked the post `preview_failed`.
- Owner Replies, with WhatsApp and Instagram calls simulated: Approve on
  a post that is not waiting is refused; a stranger's tap is ignored;
  Edit sets `awaiting_edit`; the owner's typed note makes Claude revise
  the draft and ask for a new picture when requested.

- 3 Dec, live: first post published after a tap on Approve
  (https://www.instagram.com/p/Dgf8pSyG9cU/); the template preview was
  refused with 131049 until Miras wrote "Hi" (see
  `docs/changes/2026-12-03-content-engine-first-post.md`).
- 3 Dec, live (Plan Post run by hand): Claude wrote `story_text`, Story
  Picture made a 1080×1920 story picture (check script PASS, looked at),
  and the preview went out as an **interactive message**, logged
  `delivered` in `wa_messages` (draft `azolute-20261203-34nkqw`).

Not yet tested: the story publish on Instagram and the "Published" reply
with the story picture (they run on Miras's next Approve tap), the
story retry, the template fallback with the story line, and the
photo-to-post path (download and crop).

## Go-live checklist

> **3 Dec 2026:** items 2–5 are done for the test number, with Header Auth
> credentials instead of the node-specific ones (the nodes are now HTTP
> Requests). Item 1 waits on Gemini billing; item 6 is done except Plan Post.
> See `docs/changes/2026-12-03-content-engine-wired.md`.

1. **Gemini.** Create an API key in Google AI Studio. In n8n add a
   *Google Gemini (PaLM) API* credential, then select it on **Generate
   Image** in Render & Preview. Model: `gemini-3.1-flash-lite-image`
   (switched 24 Nov 2026: `gemini-2.5-flash-image` shuts down on 15 March
   2027, and Google names this model as its replacement; about $0.034 per
   image). Check the first picture it draws against the brand style.
2. **WhatsApp Business Cloud API.** In Meta Business Manager, register the
   business number on the Cloud API (it cannot be the owner's own number:
   previews go *to* `owner_whatsapp`, currently `919207404868`). Create a
   System User token with `whatsapp_business_messaging` and
   `whatsapp_business_management`.
   - n8n credential *WhatsApp API* (token + business account id): select
     it on every WhatsApp node in Render & Preview and Owner Replies, and
     on **Download Photo**.
   - n8n credential *WhatsApp OAuth API* (app id + app secret): select it
     on the WhatsApp Hub's **WhatsApp In** trigger (Owner Replies no longer
     has its own trigger: the Meta app has one webhook, and it's the Hub's).

   The full order of steps for moving the business number off Twilio is in
   `docs/whatsapp-cutover-runbook.md`; follow that instead of this item.
3. **Template.** Create a message template, name `content_review`,
   language English (`en`):
   - Header: Image
   - Body: `New post ready for review: {{1}}` then a blank line, `{{2}}`,
     a blank line, `Approve to publish on Instagram, Edit to change it,
     or Skip.`
   - Buttons: three Quick Replies, in this order: `Approve`, `Edit`, `Skip`.

   Meta must approve it before previews can send. The template is only the
   fallback since 3 Dec: when the owner wrote to the number in the last
   23 hours, Render & Preview sends a free interactive message instead
   (no template, no marketing limit). Outside that window WhatsApp blocks
   free messages, so the template goes; if Meta files it as Marketing,
   Indian numbers can hit 131049 and get nothing. The caption in the preview is
   flattened to one paragraph (templates reject line breaks); Instagram
   gets the full caption with its line breaks.
4. **Instagram.** The Instagram account must be a professional account
   linked to a Facebook Page. Give the Meta app `instagram_basic`,
   `instagram_content_publish`, `pages_show_list` and
   `pages_read_engagement`, and make a long-lived System User token.
   Find the Instagram user id with
   `GET /me/accounts?fields=instagram_business_account`. In n8n add a
   *Facebook Graph API* credential with the token and select it on the
   three Instagram nodes in Owner Replies.
5. **Settings row.** In `content_settings`, replace `SET_ME` in
   `wa_phone_number_id` and `ig_user_id`, and confirm `owner_whatsapp`.
6. **Publish** in this order: Render & Preview, Owner Replies, the WhatsApp
   Hub, then Plan Post. Check the instance timezone first (Plan Post fires at 10:00 in
   it; set a timezone in the workflow's settings if needed).
7. **First run.** Open Plan Post and click **Make One Now**. The preview
   arrives on WhatsApp; tap Edit, type a change, check the new preview,
   then Approve and check Instagram. Then send the business number a
   photo with a short note and check that preview too.

## Adding a client later

Add a row to `content_settings` with its own `client_key`, voice,
style, owner number, WhatsApp phone number id and Instagram user id.
All four workflows look the client up from that row (Owner Replies by
the WhatsApp phone number id the message arrived on), so no workflow is
copied. Each client's Meta tokens need their own credentials; until
credentials are chosen per row, one Meta app/token serving several
clients' assets is the simple path.

## Not built yet (Lite scope still open)

- YouTube uploads of owner clips (title, description, tags, thumbnail).
- The monthly content calendar approved in the same flow.
- The performance line in the owner's report.
- Pro tier: AI video Reels/Shorts and the monthly themed campaign (reels
  paused by Miras on 1 Dec; notes in `docs/december-2026.md` item 6).
- An n8n error workflow that alerts on failed runs.

Housekeeping: the test draft `azolute-20261123-62thgq` in
`content_posts` (status `preview_failed`) and the tiny test image
`ce-selftest.jpg` in `content_media` can be deleted.
