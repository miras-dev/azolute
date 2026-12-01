# 1 Dec 2026: posts that show skills, reels paused, the story picture step

Chat on branch `claude/gifted-noether-3cb2zq`, after the German page merge
and the chat-wording change (`2026-12-01-german-page-merge-and-chat-wording.md`).

## Decisions with Miras

| Decision | Choice |
|---|---|
| Reels | **Paused.** Posts and stories run first; reels wait until they do and a client wants the €390 tier. Design notes so far in `docs/december-2026.md` item 6 (real photos plus one AI shot; Veo is gone from the Gemini API, Gemini Omni Flash instead; FFmpeg on AWS Lambda, not n8n). |
| Stories | A story version of every approved post: the post picture on a tall branded frame with one short line; the same Approve tap publishes both (option a of 3). Design `docs/superpowers/specs/2026-12-01-content-engine-stories-design.md`, plan `docs/superpowers/plans/2026-12-01-content-engine-stories.md`. |
| What Azolute posts | Content from the website: one skill or one real build per post, no selling (no prices, packages or "book a call"); every post ends with "DM us for more info" and "follow the page". |

## n8n

| Item | Id | Change | State |
|---|---|---|---|
| `content_settings` | `FgcxxifTQHm8YADN` | New columns `call_to_action`, `stories_enabled`, `story_bg_color`, `story_text_color`, `story_footer`. Azolute's row: new audience, themes from the website's services and work page, a "not an ad" rule in the voice, the DM + follow ending, stories on, colours `#07070d` / `#f2f2f8`, footer `azolute.one`. | done |
| `content_posts` | `RGzZbSzf1Ho4U9Ml` | New columns `story_text`, `story_media_url`, `story_media_file`, `story_status`, `story_ig_id`. | done |
| Content Engine · Plan Post | `dJQEkHIlElhTMr14` | Build Briefs passes `call_to_action`; the caption rule "How to end" uses it (old soft call to action when a client has none). Test run: Claude wrote a chatbot post that sells nothing and ends "Send us a DM if you'd like more info. Follow the page for more posts like this." (draft deleted afterwards; the picture step stopped at the missing Gemini key, as expected). | unpublished |
| Content Engine · Story Picture | `s7xDECpwJp1SUwaH` | New sub-workflow (stories phase 1). Tested: square and 4:5 pictures, quotes and apostrophes, empty line, 90-character line, second run for the same post (old story picture deleted, link updated), stories off (skipped, nothing stored). All test rows deleted. | unpublished sub-workflow, not called yet |
| Content Engine · Admin (manual only) | `dzGhNoPcVXjO4KAI` | New helper: changes or deletes rows in the Content Engine tables from the n8n tools. Never publish. | unpublished |
| Content Engine · Story Picture Test (manual only) | `NV65LvOB8U11Ys7z` | New test tool for Story Picture. Never publish. | unpublished |

Exports: `docs/n8n/content-engine-story-picture.json`,
`docs/n8n/content-engine-admin.json` (new), `docs/n8n/content-engine-plan-post.json`
(the two changed lines). Check script: `scripts/content-engine/check_story_picture.py`.

## Calls made during the build (for Miras to check)

- Test pictures are drawn inside n8n by the test workflow instead of being
  uploaded from here: sending pictures as base64 through the n8n tools isn't
  practical. They go through the same storage and drawing path.
- A story line over 60 characters is cut at the last whole word with "…",
  not at exactly 60 characters: the hard cut split a word ("charact").
- The admin helper workflow wasn't in the plan; the n8n tools can add columns
  but not edit a row.
- Story footer is `azolute.one` because Azolute's Instagram handle isn't in
  the repo; change `story_footer` to the handle once the account is set up.
- Phase 2 note: Render & Preview's **Clear Old Media** deletes every picture
  of a post when it draws a new one, the story picture included, so Story
  Picture must run after **Save Media URL** (already the plan's Task 5).

## Independent review (one fresh reviewer, whole branch)

No critical findings. Fixed:

- **Important, admin helper:** a loose request (`isNotEmpty`, a `%`
  pattern, a missing value) could delete a whole table. A **Check Request**
  step now allows only a known table and action, needs a column and value,
  allows only `eq`, and `like` only for deleting by a prefix of 6 or more
  characters; updates need fields. Tested: an `isNotEmpty` delete and a
  delete without a value both stop with an error and change nothing; a normal
  update and the `storytest-%` clean-up still work. (The failing case was not
  run before the fix, because it would have deleted real rows.)
- **Minor, story line:** a backslash could break the drawing step; it is now
  stripped. Tested with `\` and `%` in the line: drawn correctly.

Deferred, noted for phase 2 in the plan:

- A story line made of very long words can wrap to 4 lines on a 4:5 photo
  and touch the footer.
- Story Picture deletes the old story picture before storing the new one; if
  the store fails, the post's story link points at nothing.
- If the post, settings or picture row is missing, Story Picture ends
  without a result; and when skipped it leaves an older story link on the
  post. Phase 2 must decide on `stories_enabled` and a fresh
  `story_status`, not on whether a link exists.
- The check script tests a few pixels only; it can't tell the two layouts
  apart or see missing text (the test pictures were also looked at).
- A `{` or `}` in settings text (voice, call to action) could upset the
  prompt template; none today.

## "Follow the page so they get an automated message"

Instagram doesn't let a business message its followers first, and following
doesn't change that. Automatic messages are possible only as a reply to
someone who wrote first: a DM (within 24 hours) or a comment (one private
reply). So the posts invite a DM, and a later piece of work could answer
those DMs automatically with information and a link (Instagram messaging
permission, Meta app review). Not built; not on the December list.

## Next

- Miras: the test setup (`docs/your-steps.md`, section 0), as before.
- Claude: once the first test post has published, stories phase 2
  (Tasks 4–7 of the plan).
