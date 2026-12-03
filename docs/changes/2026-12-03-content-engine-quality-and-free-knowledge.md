# Content Engine: quality plan and free-knowledge posts (3 December 2026)

Miras was not happy with the first posts: generic, AI-written topics and
pictures, no words on the picture, nothing that makes anyone understand or
want what Azolute does.

## Decided (Miras, 3 Dec)

- **Azolute's own account gives knowledge away for free** to grow followers
  and reach: trending AI and software things ordinary people can use, first
  Claude skills (the most popular, why people use them, how to get the best
  out of them), then tech news explained simply, earlier than other
  creators. No selling. Azolute's palette on everything.
- **Every post, story and reel opens with a hook** that makes people read or
  watch the whole thing.
- **Message Miras whenever something big appears**, not only at 10:00.
- **Canva for layouts, Gemini for pictures, Claude for words.** Canva Teams
  until 29 Dec, then Pro; the Canva connection is tested before then.
- A **research skill** builds a style guide per client from accounts that do
  well in the client's field (formulas, not copies), because clients from
  every kind of business are coming.

Plan (draft, waiting for Miras's approval):
`docs/superpowers/specs/2026-12-03-content-engine-quality-design.md`.

## Changed live on n8n (3 Dec, ~23:15 Berlin)

- `content_settings` row `azolute` (via the Admin helper): new `audience`
  (anyone curious about AI tools), `brand_voice` (a friendly engineer who
  tries new AI tools first; free knowledge, no selling, accuracy rules, no
  hype or AI filler), `themes` (12 free-knowledge themes, Claude skills
  first), `call_to_action` ("save and follow", no DM, no selling),
  `base_hashtags` (`#Azolute #AITools #ClaudeAI #AITips`).
- **Plan Post** (`dJQEkHIlElhTMr14`), Write Post's system message: hook rules
  first (under 80 characters, specific, one of six shapes, paid off, line
  two keeps people reading), the body teaches one useful thing (70–150
  words, steps, one tip, jargon explained), accuracy (only real tools and
  features, no counts, prices, dates or "new this week" unless given),
  safety tip when a post recommends installing something, banned phrases,
  1,200 characters; `story_text` is a hook of its own. Published.
- **Owner Replies** (`7b7LKdOUEbPPUctx`): Revise Draft and Write Caption For
  Photo keep the same hook rules, 1,200 characters; photo captions end with
  the client's `call_to_action`. Published.
- Not tested by a run yet: the first post with these rules is the 10:00 run
  on 4 Dec (or Make One Now). Pictures are unchanged (still no words on
  them) until the Canva step is built.
- **Exports:** `docs/n8n/content-engine-plan-post.json` and
  `content-engine-owner-replies.json` carry these three prompt changes
  (refreshed when this work was merged to `main`; Plan Post compared with the
  live workflow).
- **Canva test** (plan approved the same night): the checker script
  `scripts/content-engine/check_canva_post.py` (5 tests pass) and the
  unpublished workflow `Content Engine · Canva Test (manual only)`
  (`z9liZnjG2gjN2Y1W`) are built; they wait for Miras's Canva setup
  (`docs/your-steps.md` 0b).

## Checked

- Instagram can't be read from here: profile pages return 429 and reading
  Instagram's internal API was refused by this session. Competitor and
  reference accounts are read from Miras's screenshots or his own
  logged-in browser.
- Skills: `instagram-agent:ig-viral` (research method) and
  `ig-carousel` (slide posts) are installed and fit; the public catalog's
  Instagram scraper skills use paid scraping services and are not used.
- Canva (developer docs, 3 Dec): autofill and brand templates work on Pro
  and Teams since 21 Sep 2026; private integrations need Enterprise and
  service apps need Teams, so on Pro n8n uses a signed-in integration; not
  stated whether an unreviewed integration works for its own account.
