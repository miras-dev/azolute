# Content Engine test run: log

The test: `docs/superpowers/specs/2026-11-24-content-engine-instagram-test-design.md`.
Every day at 10:00 Berlin time the Content Engine drafts a post for Azolute's
Instagram and sends Miras the preview on Meta's test WhatsApp number; Approve
publishes. Claude adds one line per day. After 3–4 days Miras decides on reels
and on rolling it out to clients.

## Ready before the keys arrive (1 Dec 2026)

- Plan Post runs **every day at 10:00, Europe/Berlin** (was Mon/Wed/Fri);
  not published yet.
- WhatsApp Hub routing checked: a message from Miras's number to the test
  number reaches Owner Replies once `content_settings.wa_phone_number_id`
  holds the test number's id. The café fields in `hub_settings` can stay
  `SET_ME` for the test: only café taps use them.
- Instagram path checked: Owner Replies creates the container from the Media
  Server's public image link, waits 8 seconds, publishes, then fetches the
  post link and tells Miras.

## 3 Dec 2026: wired, waiting on Gemini billing

Credentials in, nodes rewired to them, settings filled, `content_review`
approved on the test account, Render & Preview, Owner Replies and the Hub
published. First draft written at 18:56 UTC, stopped at the picture: the
Gemini key's project is on the free tier (quota 0 for the image model).
Detail: `docs/changes/2026-12-03-content-engine-wired.md`. Plan Post is
switched on after the first post reaches Instagram.

## Still waiting for Miras (`docs/your-steps.md`, section 0) (as of 1 Dec; see above)

The four n8n credentials (`Gemini (Content Engine)`, `WhatsApp API (Hub)`,
`WhatsApp App (Hub)`, `Instagram (Content Engine)`), the three ids, and the
`content_review` template's approval.

## What Claude does when they arrive

1. Credentials on the nodes:
   - Render & Preview: **Generate Image** → `Gemini (Content Engine)`;
     **Send Preview To Owner** → `WhatsApp API (Hub)`.
   - Owner Replies: every WhatsApp node and **Download Photo** →
     `WhatsApp API (Hub)`; **Create Instagram Container**, **Publish On
     Instagram**, **Get Post Link** → `Instagram (Content Engine)`.
   - WhatsApp Hub: **WhatsApp In** → `WhatsApp App (Hub)`; **Reply To The
     Café Owner** and **Tell The Owner It Didn't Work** → `WhatsApp API (Hub)`.
2. Settings: `content_settings` row `azolute`: `wa_phone_number_id` = test
   number id, `ig_user_id` = Instagram user id. `hub_settings` row `azolute`:
   `azolute_phone_number_id` = test number id.
3. Publish: Render & Preview, Owner Replies, WhatsApp Hub, Plan Post.
4. With Miras: Make One Now → preview → Edit → new preview → Approve →
   check Instagram.

## Daily log

| Day | Date | Drafted at 10:00? | Preview arrived? | Miras's tap | Published? | Notes (failures, edits, image quality) |
|---|---|---|---|---|---|---|
| 1 | 3 Dec (manual, 21:04 Berlin) | yes | 1st: no, Meta refused it (131049); 2nd: yes, after Miras wrote "Hi" | Approve | yes: https://www.instagram.com/p/Dgf8pSyG9cU/ | Gemini refused pictures (free tier) until the key's project showed Tier 1. Preview template refused by Meta's marketing limit outside the 24-hour window. Picture quality on brand. Plan Post published at 21:06 for the daily 10:00 run. |
| 1b | 3 Dec (manual, 22:07 Berlin) | yes, with story line | yes, as an interactive message (delivered) | waiting | not yet | First run with stories: story picture 1080×1920 made and checked; Approve should publish the post and then the story (`azolute-20261203-34nkqw`). |
| 1b | 3 Dec (manual, 22:07 Berlin) | yes, with story line | yes, as an interactive message (window open) | Approve | yes: https://www.instagram.com/p/DggEHrrGyBo/ and the story | First story. "Published" reply arrived with the story picture; footer visible. |
| 2 | | | | | | |
| 3 | | | | | | |
| 4 | | | | | | |

## What to decide after day 3–4

- Did every step run without anyone opening n8n?
- How often did Miras need Edit, and why (caption, picture, topic)?
- Is the picture quality right for the brand (the new image model's first
  real use)?
- Then: reels next, or first clients, or fixes first.
