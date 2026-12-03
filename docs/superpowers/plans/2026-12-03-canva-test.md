# Canva Test Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Prove, before Canva Teams ends on 29 Dec 2026, that n8n can fill a Canva brand template with a headline and a Gemini picture and get back a JPEG that Instagram accepts, on our own unreviewed integration, and whether that still works on Canva Pro.

**Architecture:** One manual-only n8n workflow, `Content Engine · Canva Test (manual only)`, signs in to Canva through an n8n OAuth2 credential (signed-in route, PKCE). It draws a picture with Gemini, stores it in `content_media` so the Media Server serves it, has Canva upload it from that URL, autofills a test brand template, exports a 1080-wide JPEG, and stores the result in `content_media` for a checker script to verify. Miras does the Canva and credential steps in his browser; Claude builds and runs the workflow.

**Tech Stack:** n8n (HTTP Request, Code, Data table, Gemini nodes), Canva Connect REST API v1, Python 3 + Pillow for the checker.

**Spec:** `docs/superpowers/specs/2026-12-03-content-engine-quality-design.md` (Part 4, and the Canva constraints).

## Global Constraints

- Canva API base `https://api.canva.com/rest/v1`; authorize `https://www.canva.com/api/oauth/authorize`; token `https://api.canva.com/rest/v1/oauth/token`; PKCE with `S256`; client auth by Basic header.
- Scopes, exactly: `asset:read asset:write brandtemplate:meta:read brandtemplate:content:read design:meta:read design:content:read design:content:write`.
- Access tokens last 4 hours; each refresh token works once (n8n must store the new one).
- Autofill image fields take a Canva `asset_id`, never a URL; asset URLs must be public; unknown field names are silently skipped.
- Export as **JPEG** (Instagram's image publishing takes JPEG only): `{"type": "jpg", "quality": 90, "width": 1080}`. Export URLs expire after 24 hours, so download at once.
- Test template: 1080×1350, data fields `headline` (text), `subline` (text), `picture` (image).
- n8n credential name `Canva (Content Engine)`. The test workflow is **never published**; its `content_media` rows use the prefix `canvatest-` and are deleted after each test.
- No client id, secret or token in the repo or in workflow parameters.
- Deadline: Tasks 1–5 done by **28 Dec 2026**.

## Review Focus

1. **Token refresh after 4 hours** with single-use refresh tokens: a second run more than 4 hours after sign-in must work without signing in again (Task 5, step 1).
2. **A headline longer than the box**: a 90-character headline must stay inside the template, wrap or shrink, and never be cut off unseen (Task 4, step 6).
3. **A field name mismatch**: Canva skips unknown fields silently, so the workflow must compare the template's dataset with the fields it sends and fail loudly on a difference (Task 4, step 3).
4. **A failed or slow job**: asset upload, autofill and export are jobs; polling must stop at a limit and report the job's error code instead of hanging (Task 4, step 3).
5. **A square picture in a 4:5 slot**: Gemini draws 1:1; the export must show the picture filling its frame without stretching (Task 4, step 5, by looking).

---

### Task 1: Canva integration and n8n credential (Miras, with Claude)

**Files:** none (Canva and n8n settings).

**Interfaces:**
- Produces: n8n credential `Canva (Content Engine)` (type *OAuth2 API*), signed in as Miras.

- [ ] **Step 1 (Miras): turn on two-step login (MFA)** in Canva: Settings → Login & security. Autofill requires it.
- [ ] **Step 2 (Miras): create the integration** at <https://www.canva.com/developers/integrations/connect-api>: type **Public** (private needs Enterprise), name `Azolute Content Engine`. Under Scopes tick exactly the seven in Global Constraints. Copy the client id and generate the client secret (keep the secret out of chat).
- [ ] **Step 3 (Miras): create the n8n credential**: n8n → Credentials → New → *OAuth2 API*: name `Canva (Content Engine)`; Grant Type **PKCE**; Authorization URL and Access Token URL as in Global Constraints; client id and secret; Scope the seven scopes separated by spaces; Authentication **Header**. Copy the **OAuth Redirect URL** n8n shows (`https://n8n-jrkw.srv2144760.hstgr.cloud/rest/oauth2-credential/callback`).
- [ ] **Step 4 (Miras): add that URL** under the integration's Authentication → Redirect URLs in Canva, save, then click **Connect my account** in n8n and allow access.
- [ ] **Step 5: verify.** Expected: n8n shows the credential as connected. If Canva refuses the sign-in because the integration is unreviewed, stop and record the exact message: that is the main finding of the test (go to Task 5, step 3).

### Task 2: the test brand template (Miras, Claude helps)

**Files:** none (Canva).

**Interfaces:**
- Produces: brand template id `CANVA_TEST_TEMPLATE_ID` (from the template's URL), fields `headline`, `subline`, `picture`.

- [ ] **Step 1 (Miras): design a 1080×1350 post** in Azolute's look: background `#07070d`, accent `#7c3aed`, a large headline area (top third), a smaller subline, a picture frame filling the lower part, `azolute.one` small at the bottom.
- [ ] **Step 2 (Miras): label the data fields**: Apps → **Bulk Create** → **Labels**: the headline text as `headline`, the subline as `subline`, the picture frame as `picture`.
- [ ] **Step 3 (Miras): publish it as a brand template** (Share → Brand template) and send Claude its link.
- [ ] **Step 4 (Claude): verify** with a one-off HTTP Request in the test workflow: `GET /v1/brand-templates/{id}/dataset`. Expected: `{"dataset": {"headline": {"type": "text"}, "subline": {"type": "text"}, "picture": {"type": "image"}}}`. If publishing as a brand template is refused on this plan, record it (it decides Pro too).

### Task 3: the checker script

**Files:**
- Create: `scripts/content-engine/check_canva_post.py`
- Test: `scripts/content-engine/test_check_canva_post.py`

**Interfaces:**
- Produces: `python3 scripts/content-engine/check_canva_post.py URL [--size 1080x1350]`: exit 0 and `PASS` when the URL returns a JPEG of exactly that size whose pixels are not all one colour (standard deviation of the greyscale image above 10); otherwise the first failing check as `FAIL: …` and exit 1. Same style as `check_story_picture.py`. Core function `check_image(body: bytes, size: tuple[int, int]) -> str | None` (None = pass, else the failure text).

- [ ] **Step 1: write the failing tests** (`unittest`, images made with Pillow in memory):
  - `test_passes_a_varied_jpeg_of_the_right_size`: a 1080×1350 JPEG with two coloured halves → `None`.
  - `test_fails_a_png`: same picture as PNG → contains `expected JPEG`.
  - `test_fails_the_wrong_size`: 1080×1080 JPEG → contains `expected 1080x1350`.
  - `test_fails_a_blank_image`: a single-colour 1080×1350 JPEG → contains `blank`.
  - `test_fails_bytes_that_are_not_an_image`: `b'<html>'` → contains `not an image`.
- [ ] **Step 2: run, expect failure.** `python3 -m unittest scripts/content-engine/test_check_canva_post.py -v` → errors: module or `check_image` missing.
- [ ] **Step 3: implement** `check_image` and the command-line wrapper (fetch with `urllib`, HTTP errors as `FAIL: HTTP <code>`).
- [ ] **Step 4: run, expect pass.** Same command → 5 tests OK.
- [ ] **Step 5: commit** `Add the Canva post check script (Canva test)`.

### Task 4: the test workflow

**Files:**
- n8n: new workflow `Content Engine · Canva Test (manual only)` (never published).
- Create: `docs/n8n/content-engine-canva-test.json` (export after it passes).

**Interfaces:**
- Consumes: credential `Canva (Content Engine)`; `CANVA_TEST_TEMPLATE_ID`; credential `Gemini (Content Engine)`; the Media Server URL base `https://n8n-jrkw.srv2144760.hstgr.cloud/webhook/content-media?f=`; table `content_media` (`NrQdF12IGWYP5nca`, columns `media_key`, `post_id`, `mime_type`, `b64`).
- Produces: a `content_media` row `canvatest-<millis>.jpg` holding the exported post, and as output `{ post_url, design_edit_url, timings }`.

- [ ] **Step 1: set inputs** in a Set node `Test Inputs`: `template_id`, `headline` ("5 Claude skills worth installing this week"), `subline` ("What they do, who they're for, one tip each"), `image_prompt` (a simple scene in the brand style, copied from Render & Preview's prompt pattern).
- [ ] **Step 2: draw and serve the picture**: Gemini `gemini-3.1-flash-lite-image` as in Render & Preview → JPEG → insert `content_media` row `canvatest-pic-<millis>.jpg` → its public URL.
- [ ] **Step 3: Canva jobs**, each an HTTP Request with the Canva credential, then a poll loop (Wait 2 s, GET, up to 30 tries; on `failed` or the limit, stop with the job's `error.code` and message):
  - `GET /v1/brand-templates/{template_id}/dataset`, then a Code node that fails with the missing or extra names unless the dataset keys are exactly `headline`, `subline`, `picture`.
  - `POST /v1/url-asset-uploads` `{ name: "canvatest-<millis>", url: <picture URL> }` → poll `GET /v1/url-asset-uploads/{id}` → `job.asset.id`.
  - `POST /v1/autofills` `{ brand_template_id, title: "canvatest-<millis>", data: { headline: {type:"text", text}, subline: {type:"text", text}, picture: {type:"image", asset_id} } }` → poll `GET /v1/autofills/{id}` → `job.result.design.id`.
  - `POST /v1/exports` `{ design_id, format: { type: "jpg", quality: 90, width: 1080 } }` → poll `GET /v1/exports/{id}` → `job.urls[0]`.
- [ ] **Step 4: store the result**: download `job.urls[0]` at once, insert `content_media` row `canvatest-<millis>.jpg` (`mime_type` `image/jpeg`), output its Media Server URL and how long each job took.
- [ ] **Step 5: run and check.** Execute manually; then `python3 scripts/content-engine/check_canva_post.py "<post_url>"` → `PASS`. Download the picture and look at it: headline and subline readable, picture fills its frame without stretching, nothing cut off.
- [ ] **Step 6: long headline.** Run again with headline "Most people use AI chat for everything, but these three Claude skills do the boring parts better" → `PASS`, and by looking: the text wraps or shrinks inside its box.
- [ ] **Step 7: clean up and export.** Delete the `canvatest-` rows with the Admin helper (`like` delete by prefix `canvatest-`); export the workflow to `docs/n8n/content-engine-canva-test.json` (no secrets in it); commit `Content Engine: Canva test workflow`.

### Task 5: what it proves (refresh, review, Pro)

**Files:**
- Modify: `docs/content-engine-test-log.md` (a "Canva test" section).

- [ ] **Step 1: refresh.** More than 4 hours after Task 1's sign-in, run the workflow again with no one touching the credential → `PASS`. Then once more the next day → `PASS` (proves the rotated refresh token is stored).
- [ ] **Step 2: record on Teams** in the test log: date, plan (Teams), whether sign-in and every call worked with the integration unreviewed, job timings, any error codes.
- [ ] **Step 3: Pro check, before 29 Dec.** If Canva offers a Pro trial on a second account (a new email of Miras's), sign that account in to a second n8n credential `Canva (Pro check)`, make a copy of the test template there (Task 2), run Task 4 against it → `PASS` or the exact refusal. If no trial: write "not checked on Pro", and plan the same run for 30 Dec on the main account after it drops to Pro.
- [ ] **Step 4: the decision**, written in the test log and told to Miras:
  - Works unreviewed on Pro → Pro is enough; Teams can lapse.
  - Refused unreviewed → submit the integration for Canva's review now; until it passes, either keep Teams (service app; get the API credit price first) or use the fallback renderer. Miras chooses.
- [ ] **Step 5: commit** `Canva test: results and decision`.

### Task 6: docs

**Files:**
- Modify: `docs/content-engine-setup.md` (the test workflow row, the Canva credential, the decision)
- Create: `docs/changes/2026-12-XX-canva-test.md` (the day it finishes)
- Modify: `docs/START-HERE.md` (workflow table row, next step)

- [ ] **Step 1: update the three files** with what was built, what passed, the decision, and what Miras must do (if anything) before 29 Dec.
- [ ] **Step 2: commit and push** `Docs: Canva test results`.
