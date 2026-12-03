# Content Engine quality: style guides from real accounts, Canva templates, Gemini pictures

Date: 3 December 2026. Status: approved by Miras on 3 Dec 2026. Azolute's direction changed the same day (see "Azolute's own account: free knowledge").

## Why

The Content Engine works end to end since 3 December: Claude drafts, Gemini
draws, Miras approves on WhatsApp, the post and its story publish. The
content is the problem. In Miras's words: the topics and pictures feel generic
and AI-written, there is no writing on the picture, and someone seeing an
Azolute post would neither understand it nor become interested in what we
sell.

What causes that today (from the drafts in `content_posts` and Plan Post's
prompt):

- **One template for every post.** The prompt asks for a hook, one mechanism
  "step by step", 60–140 words and the same two closing lines, so every
  caption has the same shape.
- **Topics without a reader.** The themes are the website's skill list, so
  posts swing from café bookings to payment routing across Razorpay and Paddle.
- **Nothing real to write from.** Claude gets one line per theme and invents
  the rest ("a subscription product").
- **Pictures that say nothing.** The prompt asks Gemini for an abstract
  metaphor (a toy railway, envelopes on a track) and forbids any words in
  the picture.
- **One pass.** No examples of good posts, no check before the owner sees it.

Azolute is about to take clients from every kind of business, so the fix has
to be a method that works for any client, not a better prompt for Azolute.

## Goals

1. Every client has a **style guide** built from accounts that do well in
   that client's field: post types, headline formulas, layouts, caption
   rules, a topic bank and example posts.
2. Every post carries a **headline on the picture** that says what the post
   is about in a second. Formats: a single picture with a headline, and
   carousels.
3. **Topics come from the reader's day** and connect to what the client
   sells.
4. Captions **don't read as AI**: several post types with different shapes,
   written from examples, checked before the owner sees them.
5. It still **runs on its own every day** in n8n, and the WhatsApp approval
   flow (Approve / Edit / Skip, photo-to-post, stories) keeps working.

## Non-goals

- Reels (paused by Miras on 1 Dec).
- Automated collection of other accounts' posts (scraping).
- Publishing without the owner's tap.
- Measuring our own posts' results and feeding them back (later, with
  `instagram-agent:ig-audit`).
- YouTube, the monthly calendar, the client portal.

## Anti-goals (a failure even if it runs)

- Copying another account's design, wording or branding. We learn formulas
  (hook shapes, structures, layouts), never the content.
- Posts that look like stock Canva templates, or the same layout every day.
- Headlines that are clickbait or promise results, revenue, rankings or
  followers.
- Breaking the approval flow that works today.

## Constraints

- **Reading other accounts:** Instagram blocks logged-out and automated
  reading (checked 3 Dec: profile pages return 429; this session refused
  Instagram's internal API). The skill reads from **screenshots** or from
  **Miras's own logged-in browser at reading speed**, never with a scraping
  service.
- **Canva plan:** Teams until 29 Dec 2026, then **Pro** (Miras, 3 Dec).
  Autofill and brand templates work on Pro and Teams since 21 Sep 2026
  ([changelog](https://canva.dev/docs/connect/changelog/),
  [autofill guide](https://www.canva.dev/docs/connect/autofill-guide/)).
  On Pro, n8n must use a **signed-in (OAuth) integration**: private
  integrations need Enterprise, service apps need Teams or Business
  ([creating integrations](https://www.canva.dev/docs/connect/creating-integrations/)).
  Not stated anywhere: whether our own **unreviewed** public integration works
  for our own account. The Canva test (below) settles it.
- **Canva details:** the account needs MFA; autofill image fields take
  uploaded Canva asset ids, not URLs, so a picture is uploaded first; Canva
  says usage limits "will be introduced in the future". Pro is one seat;
  check how many brand kits it allows.
- **Gemini:** `gemini-3.1-flash-lite-image`, about $0.034 a picture, Tier 1
  key (free tier refused pictures on 3 Dec).
- **Instagram:** carousels publish through the Graph API as child containers
  (`is_carousel_item`) plus a `CAROUSEL` container; up to 10 slides; 4:5
  (1080×1350) and square both allowed. The Media Server must serve every
  slide.
- **WhatsApp preview:** the interactive message and the `content_review`
  template take one image header. Free messages only inside the 24-hour
  window; outside it the template (Marketing category: Meta may refuse it,
  131049 seen on 3 Dec).
- **Repo:** public edition. Client style guides are content rules, not deal
  terms, but reference screenshots of other accounts are never committed.

## Approaches considered

1. **Canva templates + Gemini pictures + Claude words (chosen, Miras, 3 Dec).**
   Claude writes; Gemini draws only the picture, without text; Canva holds
   each client's brand templates (fonts, colours, logo, where the headline
   sits) and n8n fills them through Canva's autofill API every day. Best
   look, templates editable in Canva by Miras or a client, quick to make a
   distinct look per client. Costs a Canva plan and depends on the Canva test.
2. **Our own templates drawn in n8n + Gemini.** The Story Picture step
   already draws text over a picture. No subscription, fully ours, but every
   client's look is code, so distinct, polished designs per client are slow.
   **Kept as the fallback**: if Canva fails on a run, and if the Canva test
   fails until a review passes.
3. **Gemini draws the whole post, text included.** Rejected: spelling and
   fonts are unreliable and the look changes from post to post.

## The design

### Part 1: the research skill (`content-research`)

A Claude Code skill in this repo (`.claude/skills/content-research/`), run by
Miras with Claude when a client joins and again every 6–8 weeks. It builds
on `instagram-agent:ig-viral`'s method.

**Input:** a short client brief (what they sell, to whom, city, language of
the posts, what makes them different, what they can photograph), and 8–12
reference accounts that Claude proposes and Miras approves:

- 3–4 **direct**: same kind of business, ideally same city or country.
- 3–4 **adjacent**: a different business speaking to the same reader.
- 2–3 **big**: much larger accounts, used for format ideas only.

**Reading:** screenshots Miras sends (profile grid plus the best 3–5 posts per
account, every carousel slide, captions), or Miras's browser when this runs
on the desktop app. Per post: account, followers, the account's usual
likes/comments (median of recent posts), this post's numbers, format,
the picture's headline word for word, the layout, caption length, how it
ends.

**Ranking:** by how far a post beat its own account's usual numbers (the
outlier multiple), not raw numbers.

**Output: the client's style guide**, with:

- **Reader:** who they are and 20–30 topics from their day (problems,
  questions, seasonal moments), each tied to something the client offers.
- **Post types:** 3–5, each with when to use it, format (single or carousel),
  structure, headline formula and which Canva template it uses. Examples:
  a "problem → fix" carousel, a "before / after" single, a "myth vs fact",
  a "behind the build". An owner's photo post happens when the owner sends a
  photo, as today; it is not in Plan Post's rotation, and no photo library is
  built for now (Claude's call, pending open question 2).
- **Headline formulas:** 5–8, each with an example and the account it was
  learned from.
- **Caption rules:** length, tone, language, emoji, how a post ends (the
  client's `call_to_action`), and a list of banned phrases (stock AI
  phrasing such as "Here's how", "game-changer", "in today's fast-paced").
- **Picture rules:** photo or illustration, what Gemini should draw, what
  never to show.
- **Example posts:** 3–5 written to the standard, used as examples in the
  prompt.

The guide is written as markdown for people and saved to the client's
`content_settings` row for the workflows (fields below). Azolute's guide is
also kept in the repo at `docs/content-engine/style-guides/azolute.md`;
clients' guides live only in n8n.

### Part 2: Canva templates per client

For each client, 3–5 **brand templates** in Azolute's Canva account, one per
post type, plus a 1080×1920 story template. Designed with Miras, in Canva or
in a chat with the Canva MCP connected, following the style guide's picture
rules and the client's brand (fonts, colours, logo).

Each template has named data fields that n8n fills, the same names across
clients:

- Single picture post (1080×1350): `headline`, `subline`, `picture`.
- Carousel (one multi-page design, 1080×1350): cover `headline`,
  `subline`, `picture`; body slides `slide1_title`, `slide1_body` … up to 6;
  a recap slide; a closing slide with the client's call to action.
- Story (1080×1920): `story_line`, `picture`.

The template ids and the fields each one has are saved in the client's
`content_settings` row.

### Part 3: Content Engine changes

**`content_settings`, new columns:** `style_guide` (the guide's text for the
prompt), `post_types` (JSON: name, format, template id, fields, how often),
`topic_bank` (JSON list), `example_posts` (text), `language` (e.g. `de`,
`en`). The old `themes` column stays for clients without a guide.

**Plan Post:**

1. Picks the post type: rotates through the client's post types by their
   weights, never the same type twice in a row; picks a topic from the bank
   that wasn't used in the last 15 posts.
2. Claude writes, with the style guide and example posts in the prompt, in a
   shape that depends on the post type: `headline`, `subline`, `slides`
   (title and body per slide, carousels only), `caption`, `image_prompt`,
   `alt_text`, `story_text`, `topic`, `post_type`.
3. **Check pass:** a second Claude call checks the draft against a list
   (does the headline alone say what this is about? would the reader stop
   for it? any banned phrase? does it sound like a person? right length and
   language? any invented client, number or promise?) and rewrites it once if
   it fails. The result and the reasons are saved on the row.

**Render & Preview:**

1. Gemini draws the picture from `image_prompt` (no text in it), unless the
   post uses the owner's photo.
2. The picture is uploaded to Canva as an asset; n8n starts an autofill job
   on the post type's template with the text fields and the asset; waits for
   the job; exports PNG (one per page); downloads them.
3. Each page is stored and served from a public link Instagram can fetch at
   Approve time (Canva's export links expire, so Canva can't be the store);
   `content_posts` gets the list of slide URLs. **Storage moves to an S3
   bucket in Frankfurt** (Claude's call): carousels mean up to ~10 images
   per post, times 3 waiting drafts, times each client, which outgrows n8n's
   data-table size limit (about 50 MB by default; not yet checked on this
   instance). Miras creates the bucket and a write-only key, as already
   proposed for reels. Until then, `content_media` and the Media Server keep
   working for Azolute alone.
4. The story picture comes from the story template the same way; Story
   Picture stays as its fallback.
5. **If Canva fails** (error, limit, expired login): the headline is drawn over
   the Gemini picture the way Story Picture draws its line, the post still
   reaches the owner, and the error is recorded and sent to Alerts. The
   fallback makes **single posts only**: a carousel post type falls back to
   its cover as a single post. (Claude's call: a full carousel renderer in n8n
   would double the build for a path that should be rare. If Canva needs a
   long review, Miras decides then whether to build it.)
6. The WhatsApp preview shows the cover with the caption and Approve / Edit /
   Skip; for a carousel it says how many slides there are and, inside the
   24-hour window, sends the other slides as images first.

**Owner Replies:**

- Approve publishes a single post as today, or a carousel (child containers,
  then the carousel container, then publish), then the story.
- Edit: Claude revises the text fields from the owner's note, the check pass
  runs again, the design is re-rendered.
- A photo from the owner goes into the client's photo template.

### Part 4: the Canva test (before 29 December 2026)

While Teams is still active:

1. Turn on MFA on Miras's Canva account; create an integration in Canva's
   developer portal with the autofill, brand template, asset and export
   scopes.
2. Connect it from n8n as an OAuth2 credential with Miras's login.
3. Make one test brand template; from n8n, upload a Gemini picture, autofill
   the template, export the PNG.
4. **Check it on Pro too**, before 29 Dec: repeat step 3 on a Pro account
   (a Pro trial on a second account, if Canva offers one). If that isn't
   possible, Teams lapses with the risk accepted and the fallback renderer in
   place, and the test is repeated on 30 Dec. (Claude's call.)
5. **If it works without Canva's review:** Pro is enough; Teams can lapse.
   **If Canva requires review:** submit the integration, keep Teams (service
   app, API credits) or use the fallback renderer until the review passes;
   Miras decides with the cost of API credits in hand.

## Order of work

The new pipeline is built as **copies** of the live workflows and switched
over after its test, so the approval flow that runs today is never broken
mid-build (Claude's call).

1. The Canva test (before 29 Dec).
2. The trend radar (Part 5) with the big-news previews, writing into
   today's Plan Post, so Azolute's posts get real facts before the redesign.
3. The research skill, then its first run on Azolute (reference accounts:
   AI and tech education creators) (needs Miras's
   screenshots or browser) → Azolute's style guide.
4. Azolute's Canva templates.
5. Plan Post: post types, style guide, check pass.
6. Render & Preview through Canva with the fallback; Owner Replies carousels.
7. A 3–4 day run on Azolute's Instagram, logged in
   `docs/content-engine-test-log.md`.
8. The first client's onboarding with the skill.

## How we'll know it worked

- Shown only the picture for 3 seconds, people who don't know Azolute can
  say what the post is about (try with 3 people).
- Miras approves most posts without Edit, and doesn't call them AI-written.
- Over two weeks no two posts in a row share a post type or layout.

## Azolute's own account: free knowledge (Miras, 3 Dec, later the same day)

Azolute's posts stop inviting customers. The goal is **followers and reach**
by giving useful knowledge away for free; customers follow from seeing what
we know. The reader is anyone curious about AI tools, not only business
owners; English.

- **Topics:** what is trending in AI and software that ordinary people can
  use. First: Claude skills (the most popular ones, why people use them, how
  to get the best out of them), then tech and software news explained simply.
  Be **earlier** than other creators.
- **Look:** Azolute's palette on everything, so the account is recognisable.
- **Hooks everywhere:** every post, carousel cover, story and (once unpaused)
  reel opens with a hook that makes people read or watch the whole thing,
  and the content pays it off.

**Done the same evening (interim, before the rebuild):** Azolute's
`content_settings` row moved to free-knowledge themes, audience, voice,
hashtags and a "save and follow" ending; Plan Post's writing rules now put
the hook first (shapes to rotate, specific, paid off, a second line that
keeps people reading), teach one thing, ban hype and AI filler, and forbid
counts, dates or features that weren't given; Owner Replies' Edit and photo
prompts keep the same hook rules. Published, so the 10:00 run on 4 Dec uses
them. Daily posting continues during the rebuild (answers the earlier
question 3).

### Part 5: the trend radar (Azolute)

Without fresh facts, Claude can only write evergreen tips from what it
already knows, and must not claim anything is new or popular. The radar
supplies the facts.

- **Sources (public, no scraping):** GitHub's search API (repositories with
  skills, by stars, and which gained the most stars in the last days),
  the skills.sh chart (install counts), Anthropic's news and release notes,
  other AI companies' blogs and changelogs (RSS), Hacker News (Algolia API).
- **Each run:** fetch, drop what was already covered (`content_posts` and a
  new `radar_items` table), score each new item for size (stars gained per
  day, points on Hacker News, an official launch) and fit for a
  non-developer reader.
- **Daily post:** Plan Post gets the best fresh items as a facts block.
  Claude writes only from those facts, and the check pass compares every
  number and claim in the draft with them.
- **Big news, any time of day (Miras, 3 Dec: "message me whenever something
  big appears"):** the radar runs several times a day (every 2–3 hours,
  08:00–22:00 Berlin; Claude's call). When an item passes a "big" threshold,
  it drafts a post at once and sends the usual WhatsApp preview, marked as
  breaking news, so Miras can approve it within the hour. At most two extra
  posts a day, so the account doesn't flood (Claude's call).
- **Safety:** a skill or tool is only recommended if it comes from a
  well-known source or is widely used; posts that recommend installing one
  carry a short safety tip. Posts must not look like they come from
  Anthropic or another company: our palette, no third-party logos.

### Hooks in the check pass

The check pass (Part 3) grades the hook first: is it specific, does it name
the tool, task or result, would the reader need the rest, does the post pay
it off, is it a different hook shape from the last three posts? A draft
whose hook fails is rewritten before anything else. Carousel covers, story
lines and reel openings are graded the same way.

## Open for Miras

1. **Clients' pictures:** do clients send their own photos regularly (their
   food, room, team), with the engine adding the headline, or does the engine
   make every picture? Until answered, an owner's photo becomes a post when
   it is sent, as today, and no photo library is built.

## Left to the builder

The exact prompt wording, the check list's final items, the JSON shapes,
how many slides a carousel gets per post type, the polling interval for
Canva jobs, and how the skill stores its working notes (outside git).
