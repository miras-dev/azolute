# 3 Dec 2026 (evening): Content Engine wired to the test number; waiting on Gemini billing

Miras added the n8n credentials and sent the test number's ids. Claude
checked them, wired the workflows, created the `content_review` template on
the **test** WhatsApp account and made the first draft. The draft stopped at
the picture: the Gemini key's Google project is on the **free tier**, which
has a quota of 0 for the image model. Turning on billing for that project is
the only thing left before the first preview.

Nothing on the live Azolute number (+91) changed. Its webhooks still go only
to Twilio.

## Credentials in n8n (as Miras made them)

| n8n name | Type | Used by |
|---|---|---|
| `WhatsApp API (Hub)` | Header Auth (Bearer token) | every WhatsApp call in Render & Preview, Owner Replies and the Hub |
| `Instagram (Content Engine)` | Header Auth (Bearer token) | the three Instagram calls in Owner Replies |
| `WhatsApp OAuth account` | WhatsApp OAuth (app id + secret) | the Hub's **WhatsApp In** trigger |
| `Google Gemini(PaLM) Api account` | Gemini | **Generate Image** in Render & Preview |
| `Meta System User Token` | Header Auth | spare (was "Header Auth account"); Claude's read-only checks |

The workflows used n8n's WhatsApp and Facebook Graph nodes, which only take
their own credential types. Miras chose (3 Dec) to keep the Header Auth
credentials and have the nodes rewired instead:

- **Render & Preview:** `Send Preview To Owner` is now an HTTP Request that
  posts the same `content_review` template (image header, topic, caption,
  Approve/Edit/Skip payloads). Same name, same error branch.
- **Owner Replies:** the six text replies, `Get Photo Link`,
  `Create Instagram Container`, `Publish On Instagram` and `Get Post Link`
  are HTTP Requests with the same names, settings (execute once, error
  branches, 3 retries on publish) and connections. `Download Photo` uses the
  Header Auth credential. The "How it works" reply now says "Drafts arrive on
  a set schedule" instead of "Mon, Wed and Fri".
- **WhatsApp Hub:** the two reply nodes use the Header Auth credential;
  **WhatsApp In** uses `WhatsApp OAuth account`.
- The Graph version fallback is now `v27.0` everywhere (Meta retired v23.0
  and answers it as v27.0 anyway).
- **Not changed yet:** the Inbox API (`BuatfauT1gooTQ9q`) still expects a
  "WhatsApp API" credential. Rewire it the same way before the cutover.

Exports in `docs/n8n/` were updated with exactly these changes.

## Settings

- `content_settings` row `azolute`: `wa_phone_number_id` = the test number's
  id, `ig_user_id` = Azolute's Instagram id, `graph_version` = `v27.0`.
- `hub_settings` row `azolute`: `azolute_phone_number_id` = the test number's
  id, `graph_version` = `v27.0`. The café fields stay `SET_ME` (only café taps
  use them).
- The Admin helper (`dzGhNoPcVXjO4KAI`) can now also update `hub_settings`
  (`table: "hub"`, update only). It stays unpublished.

## Meta (test account only)

- **`content_review` created on the test account** through the API, with a
  sample picture from azolute.one (`img/blog/1.jpg`). Meta approved it within
  minutes, as **Marketing** (submitted as Utility). Language `en`, body and
  buttons as in `docs/content-engine-setup.md`.
- The Azolute WA app was **subscribed to the test account's webhooks**
  (before: only Meta's own test app). Without this, Approve taps would not
  reach n8n.
- A Marketing template sent to an Indian number can be held back by Meta's
  per-person marketing limits (error 131049). If a preview doesn't arrive,
  that is the first thing to check in the Render & Preview run.

## Published (active) now

- Content Engine · Render & Preview (`7MMg2MhNJJQfXw3A`)
- Content Engine · Owner Replies (`7b7LKdOUEbPPUctx`)
- WhatsApp Hub (`IorCSvwB305dpU5g`): publishing registered the Hub's address
  as the Azolute WA app's webhook. Only the test account sends to that app.

**Plan Post (`dJQEkHIlElhTMr14`) is still off.** It is switched on (daily at
10:00 Berlin) after the first post has gone all the way to Instagram.

## The first run (18:56 UTC)

Plan Post ran once by hand. Claude wrote the draft
`azolute-20261203-h0jmi9` ("A chatbot that only says what you've
approved"); Render & Preview then marked it `preview_failed`: Gemini answered
429. Read in full, Google's answer is
"Quota exceeded … generate_content_free_tier_requests, **limit: 0**, model:
gemini-3.1-flash-lite-image". The model exists and the key is valid; the
project has no paid tier.

## Next

1. **Miras:** in Google AI Studio, open the API key's project and switch on
   billing (Upgrade / Set up billing). It can take a few minutes to apply.
2. **Claude:** run Plan Post once more (or re-render the waiting draft), check
   the preview arrives on Miras's WhatsApp from the test number, then Edit →
   new preview → Approve → check Instagram. Then publish Plan Post and start
   the day-by-day log in `docs/content-engine-test-log.md`.
3. Delete the two `preview_failed` drafts (23 Nov and 3 Dec) once the first
   real post is out.
