# Content Engine Stories Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Every approved Content Engine post also goes up as an Instagram story, made from the same picture, with no extra tap.

**Architecture:** A new n8n sub-workflow, **Content Engine · Story Picture**, turns a post's picture into a 1080×1920 story picture and stores it in `content_media` (served by the Media Server). Phase 1 builds and tests it on its own, because it needs no Meta account. Phase 2, after the test run's first post has gone through, makes Claude write the story line, calls Story Picture from Render & Preview, and publishes the story from Owner Replies.

**Tech Stack:** n8n (Edit Image node, data tables, Execute Workflow trigger), edited through the n8n MCP tools; Python 3 with Pillow for the local check script.

**Spec:** `docs/superpowers/specs/2026-12-01-content-engine-stories-design.md`

## Global Constraints

- Story picture: 1080×1920 JPEG, quality 88.
- Story line: `story_text`, at most 60 characters, no hashtags.
- Nothing is published without the owner's tap; no second tap; the `content_review` template is not changed.
- Phase 2 waits until the test run's first post has published (`docs/content-engine-test-log.md`, day 1), so this work and the test-run chat don't edit Render & Preview and Owner Replies at the same time. Phase 1 touches neither.
- Everything per client comes from `content_settings`; nothing Azolute-specific in the workflow.
- Keys and tokens live only in n8n credentials. Story Picture needs none.
- After any workflow change, refresh its export in `docs/n8n/`.

## Review Focus

1. `stories_enabled` is false: Story Picture stores nothing and returns `{ skipped: true }`.
2. The owner's photo post (1080×1350) instead of an AI picture (1080×1080): the whole picture and the text still fit in the frame.
3. Empty `story_text`: the frame with the picture and footer only, with no blank text box or error.
4. Story Picture run again for the same post (after an Edit): the old story picture row is deleted, and `story_media_url` points to the new one.
5. A `story_text` longer than 60 characters, or with a quote mark or apostrophe: cut to 60, drawn correctly, nothing breaks the image tool's command.

---

## Phase 1: the story picture step (now)

### Task 1: Story fields in the data tables

**Files:** none in git (n8n data tables). The documentation is in Task 3.

**Interfaces:**
- Produces: `content_settings` columns `stories_enabled` (boolean), `story_bg_color` (string), `story_text_color` (string), `story_footer` (string); `content_posts` columns `story_text`, `story_media_url`, `story_media_file`, `story_status`, `story_ig_id` (all string).

- [ ] **Step 1:** Add the four `content_settings` columns and the five `content_posts` columns with `add_data_table_column` (project `twW8D7PZC2a8nqGu`; `content_settings` = `FgcxxifTQHm8YADN`, `content_posts` = `RGzZbSzf1Ho4U9Ml`).
- [ ] **Step 2:** Fill the `azolute` row: `stories_enabled` = true, `story_bg_color` = `#07070d`, `story_text_color` = `#f2f2f8`, `story_footer` = `azolute.one` (the site's `--bg` and `--text`; Azolute's Instagram handle isn't in the repo, so Miras can change the footer to it).
- [ ] **Step 3:** Check: `get_data_table_rows` on `content_settings` shows the four values; `search_data_tables` lists the five new `content_posts` columns.

### Task 2: Content Engine · Story Picture sub-workflow

**Files:**
- Create: `scripts/content-engine/check_story_picture.py`
- n8n: new workflow **Content Engine · Story Picture**

**Interfaces:**
- Consumes: Task 1 columns; `content_media` (`NrQdF12IGWYP5nca`: `media_key`, `post_id`, `mime_type`, `b64`); `content_posts.media_file`, which holds the post picture's `media_key`.
- Produces: an Execute Workflow trigger with input `post_id` (string). It returns `{ story_media_url, story_media_file }`, or `{ skipped: true, reason }` when `stories_enabled` is false or the post has no picture. On the post row it sets `story_media_file` = `<post_id>-story-<millis>.jpg` and `story_media_url` = `media_base_url + story_media_file`. Before storing a new story picture it deletes the earlier story picture rows for that post (the `media_key` starts with `<post_id>-story-`).
- Check script: `python3 scripts/content-engine/check_story_picture.py <url> --pic-height 1080|1350 --bg '#07070d'` exits 0 only if the URL returns a JPEG of exactly 1080×1920, the pixel at (540, picture centre) is not the background colour, and the pixels at (20, 20) and (20, 1900) are within 12 of the background colour on each channel. Otherwise it prints which check failed and exits 1.

- [ ] **Step 1: Write the check script** with the behaviour above (Pillow, `urllib.request`, no other dependencies).
- [ ] **Step 2: Make the test fixtures.** Draw two pictures locally with Pillow: 1080×1080 and 1080×1350, each a solid `#e0a030` with a white cross. Store them in `content_media` as `storytest-sq-src.jpg` and `storytest-45-src.jpg` (post ids `storytest-sq` and `storytest-45`). Add two `content_posts` rows: `client_key` = `azolute`, `status` = `test`, `media_file` = the key, `story_text` = `Missed calls quietly cost bookings. Here's the fix.` for the square one, and `Owner's photo: "today's special" — fits?` for the 4:5 one.
- [ ] **Step 3: Run the check before the workflow exists:** `python3 scripts/content-engine/check_story_picture.py 'https://n8n-jrkw.srv2144760.hstgr.cloud/webhook/content-media?f=storytest-sq-story-0.jpg' --pic-height 1080 --bg '#07070d'`. Expected: exit 1, "404".
- [ ] **Step 4: Build the workflow.** Nodes in order:
  - Execute Workflow trigger (`post_id`).
  - Get Post, Get Settings (by the post's `client_key`).
  - If `stories_enabled` is not true, or `media_file` is empty: return skipped.
  - Get Picture Row (`content_media` by `media_file`), then base64 to binary in property `picture`.
  - Edit Image `information` on `picture`, to read its height.
  - Edit Image `multiStep` writing to `data`:
    1. `create` 1080×1920 in `story_bg_color`.
    2. `composite` of `picture` at x 0, y = `picH > 1080 ? 120 : 200`.
    3. `text` = `story_text` (cut to 60 characters), size 56, colour `story_text_color`, centred, north, y = picY + picH + 110, `lineLength` 28. Skip this step when the text is empty.
    4. `text` = `story_footer`, size 36, y 1820.
    - Output options: format jpeg, quality 88.
  - Binary to base64.
  - Delete old story rows, insert the new row, update the post.
  - Return the URL.

  First run one `text` step with the default font. If no text renders, or the server lists no fonts (`getFonts`), use a font from that list. If there is none, drop the `text` steps (the spec allows the frame without the line) and note it in Task 3.
- [ ] **Step 5: Run it** with `execute_workflow` for `storytest-sq`, then for `storytest-45`. Run the check script on each returned URL with `--pic-height 1080` and `1350`. Expected: exit 0 both times. Download both and look at them: the text is readable, the apostrophe and quote marks are drawn, and nothing is cut off.
- [ ] **Step 6: Edge cases (Review Focus 1, 3, 4).**
  - Run `storytest-sq` again: exactly one `storytest-sq-story-*` row remains, and the post's URL is the new key.
  - Set `story_text` empty and run: the check script passes.
  - Set `story_text` to 90 characters and run: the picture shows the first 60 characters, on at most three lines, above the footer.
  - Set `stories_enabled` false on `azolute`, run, expect `{ skipped: true }` and no new media row, then set it back to true. The workflows that use the row are all unpublished, so nothing reads it in the meantime.
- [ ] **Step 7: Clean up.** Delete the fixture rows (`storytest-*` in `content_media` and `content_posts`). Leave the workflow unpublished: it's a sub-workflow and runs when called.
- [ ] **Step 8: Commit** the check script.

### Task 3: Export, docs, merge

**Files:**
- Create: `docs/n8n/content-engine-story-picture.json`
- Modify: `docs/content-engine-setup.md` (the "What is built" table and the data table lists), `docs/december-2026.md` (stories status), `docs/START-HERE.md` (workflow table, Build list), `docs/changes/2026-12-01-content-engine-stories.md` (new)

- [ ] **Step 1:** Export the workflow with `get_workflow_details` into the JSON file, and check that it holds no secrets.
- [ ] **Step 2:** Update the docs: what Story Picture does, the new columns, the font finding, and that phase 2 waits for the test run's first post.
- [ ] **Step 3:** Commit. Before merging, check the other `claude/...` branches for newer versions of these docs, then merge to `main` and push. Only docs and `scripts/` change, so nothing on the website changes.

---

## Phase 2: wiring stories in (after the test run's first post)

### Task 4: Claude writes the story line

**n8n:** Plan Post (`Post Shape` parser and `Write Post` prompt; `Save Draft`), Owner Replies (`Photo Post Shape`, `Write Caption For Photo`, `Save Photo Draft`; `Revision Shape`, `Revise Draft`, `Save Revision`).

- [ ] Add `story_text` to the three output schemas and prompts: "one line for the Instagram story, at most 60 characters, no hashtags, in the brand voice". In the revision prompt: "change it if the owner's note asks". Save it to `content_posts.story_text`.
- [ ] Check: Make One Now saves a draft whose `story_text` is 1–60 characters. A revision with the note "make the story line shorter" changes it.

### Task 5: Render & Preview makes the story picture

- [ ] After **Save Media URL**, call Story Picture (`post_id`). If it fails, carry on: the post preview still sends, and `story_status` = `picture_failed`.
- [ ] In **Send Preview To Owner**, add ` / Story: <story_text>` to the end of the caption parameter, inside the 850-character cut, only when `stories_enabled` is true and `story_text` is set.
- [ ] Check: a Make One Now preview shows the "Story:" line, and `story_media_url` opens a 1080×1920 picture (check script).

### Task 6: Owner Replies publishes the story

Review notes from phase 1 (1 Dec), to handle here:

- Decide whether to publish a story from `stories_enabled` and a
  `story_status` of `picture_ready` set by this post's own render. A
  `story_media_url` left on the post doesn't count: Story Picture leaves an
  older link when it skips.
- Story Picture deletes the old story picture before it stores the new one.
  Change it to store first, then delete `<post_id>-story-%` rows whose key
  isn't the new one, so a failed store keeps a working link.
- Make Story Picture return `{ skipped: true, reason }` when the post,
  settings or picture row is missing, and clear `story_media_url` and
  `story_status` when it skips.
- Tall 4:5 photos with very long words: use font size 52 for 4:5 pictures,
  or cap the line at 3 wrapped lines.

- [ ] After **Publish On Instagram** and **Get Post Link**: if `stories_enabled` and `story_media_url` are set, create a container with `media_type=STORIES` and `image_url` = `story_media_url`, wait 8 seconds, publish it, and save `story_ig_id` with `story_status` = `published`.
- [ ] When the story fails: `story_status` = `failed`, and the reply is "The post is live; the story didn't go up. Tap Approve again to retry the story." Approve on a post that is `published` with `story_status` = `failed` retries only the story. Every other Approve on a published post keeps today's "already handled" reply.
- [ ] Change **Tell Owner: Published** to send the story picture as an image message, with the caption "Published on Instagram ✅" plus the post link and "Story is up too." (The owner's tap opened the 24-hour window, so no template is needed.)
- [ ] Delete the story picture row along with the post picture after publishing (when both went up) and on Skip.
- [ ] Check with Miras: Approve, then the post and the story are both on Instagram, and the reply shows the story picture. Then a forced story failure (a wrong `story_media_url` on a test post), followed by Approve, retries only the story.

### Task 7: Exports and docs

- [ ] Refresh the exports of Plan Post, Render & Preview and Owner Replies. Update `docs/content-engine-setup.md`, the December list, START-HERE and a change log, then merge.
