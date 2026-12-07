# Start here: where Azolute stands (5 December 2026)

Read this first in any new chat. **7 Dec 2026, newest: a new direction in draft.** Miras wants Azolute to be a forward-deployed engineer for owner-run businesses, selling revenue (customer retention first, e.g. café win-back by spend) rather than utilities like booking confirmations. Direction: `docs/azolute-direction-fde.md`, **confirmed by Miras on 7 Dec**: any kind of owner-run business, a free revenue check that doubles as our data, and **Germany as the main market** again (India and the Gulf are referral markets; this replaces the 1 Dec "India and the Gulf first"). **Later on 7 Dec Miras clarified: everything is fully custom per client, with no templates or pre-built systems, and nothing is built before a client pays a token advance.** The brochure (https://claude.ai/artifact/YGaDkyNEEngni9nCoDdRzj, source `stash/brochure/`) was rebuilt that way: capabilities with examples, café retention as the lead example. German version: https://claude.ai/artifact/MhWkpy5UoaC9G6n4BWGav7 (needs an Impressum before it's shared widely). Website pages: `brochure.html` (live after the merge to `main`) and `de/broschuere.html` (off the live site until the German launch); A4 PDFs for WhatsApp in `stash/brochure/`: `docs/changes/2026-12-07-brochure-pages-and-pdfs.md`. The website, German page and price cards still describe the older packages. Log: `docs/changes/2026-12-07-fde-direction-and-retention.md`. **7 Dec 2026: a shareable brochure** for family, friends and new owners (who we are, what we do, a message to forward), in the Autopilot look, published as a private Claude artifact; source in `stash/brochure/`: `docs/changes/2026-12-07-brochure.md`. **Newest (5 Dec 2026, afternoon): the
heading font is now Sora, not Panchang.** Miras didn't like Panchang; Sora
(Google Fonts, SIL Open Font License, so its files may be committed) now sets
the headings on the website and the logo's "AZOLUTE" wordmark (redrawn; the
A symbol is unchanged), and the link preview was rebuilt: **live on `main`
since 5 Dec**. The brand guidelines deck is updated to Sora too.
Details: `docs/changes/2026-12-05-sora-font-and-wordmark.md`. Wherever the docs
below say Panchang, read Sora. **Instagram is in the new brand too** (merged
7 Dec): posts, stories and reels come out in the Autopilot look from the same
builders, and the profile picture is option B, the app icon
(`docs/brand/profile-picture/azolute-profile-b-app-icon.png`), to upload by hand
in the Instagram and WhatsApp Business apps:
`docs/changes/2026-12-05-instagram-autopilot-look.md`.

**Earlier on 5 Dec 2026: Azolute has a new
brand, "Autopilot".** The A is the aircraft on a cockpit attitude indicator,
flying level over the horizon: your business on autopilot, you stay the
captain. The logo files are in `img/brand/` (plus new favicons), the 35-slide
brand guidelines are a Claude artifact in Miras's account, and the website is
restyled in the new brand (logo, Panchang headings, Inter text, Night
background, a branded link preview): **merged to `main` and live since 5 Dec**
(branch `claude/inspiring-archimedes-6e837m`). Panchang's licence forbids
publishing its files and this repo is public: never commit them, the site loads
Panchang from Fontshare. Details, the colours and type scale, and what's left:
`docs/changes/2026-12-05-autopilot-brand-and-website.md`.

**4 Dec 2026, late morning: reels can
now go out with music from the API.** `@azolute.ai` was reconnected to Zernio
through Facebook Login, which opens Instagram's licensed music catalog
(trending tracks included). The "Prompt, project or skill" reel went live with
"Happy Days" at 08:38 UTC: https://www.instagram.com/reel/DghStr8nDYL/. How to do
it again, and what still can't be done (drafts in the Instagram app, story
stickers): `docs/changes/2026-12-04-reels-with-music-through-zernio.md`.

**Earlier on 4 Dec (morning): Plan Post is paused, and Azolute's posts are
designed by Claude until the Canva step is built.** The daily 10:00 Berlin run
still made the old flat Gemini illustrations, so Miras skipped it. **Don't run
Plan Post for Azolute, by schedule or by hand.** Design the post and story in the
carousel look (`scripts/carousels/build_engine_post.py`), render them, and send them for
approval with the manual-only workflow **Send Prepared Post** (`4QemLCurpCpgPhik`,
never publish). Approve, Edit and Skip work as before. Reels:
`scripts/carousels/build_engine_reel.py`; since late morning Claude posts them with a
trending track through Zernio (see above) instead of sending files.
Details and how to run it:
`docs/changes/2026-12-04-claude-designed-posts-and-plan-post-paused.md`. First one
sent 4 Dec 06:49 UTC: "Prompt, project or skill" (`azolute-20261204-60y3ee`).

**Also 4 Dec: lighter chat setup.** The Azolute cloud environment now installs
only the `claude-api` and `ui-ux-pro-max` plugins (claude-mem, superpowers and
four skill bundles dropped), and unrelated connectors were turned off, so new
chats start with less context used: `docs/changes/2026-12-04-lighter-chat-setup.md`.

**3 Dec 2026, night: three Instagram
carousel drafts** for `@azolute.ai` (Claude skills, skill-creator step by
step, this week in Claude), each with a 5-frame story and a ~30 s reel version, in
`docs/content-drafts/2026-12-carousels/`. **Posted to Instagram through Zernio
on 4 Dec 2026, 00:00–00:23 UTC** (stories without stickers, reels without
music: the API can't add stickers, and music only through a Facebook Login
connection, added later on 4 Dec; post IDs in
`docs/changes/2026-12-03-first-carousel-drafts.md`). **Late on 3 Dec 2026 Azolute's Instagram
changed direction:** free-knowledge posts about AI tools (Claude skills
first), a hook on every post, story and reel, alerts for big news, and a plan
for Canva layouts with Gemini pictures and per-client style guides:
`docs/changes/2026-12-03-content-engine-quality-and-free-knowledge.md` and the
plan `docs/superpowers/specs/2026-12-03-content-engine-quality-design.md`
(approved by Miras; step 1, the Canva test, is built and waits for his Canva
setup in `docs/your-steps.md` section 0b). Azolute's settings and Plan Post's
writing rules were switched live that night.
**Earlier that evening the Content Engine
published its first post** after Gemini billing reached Tier 1
(`docs/changes/2026-12-03-content-engine-first-post.md`). **The same night
stories and interactive previews went live:** inside the owner's 24-hour
window the preview is a free interactive message (Meta's marketing limit,
131049, only hits the template outside it), and Approve now publishes the post
and then its story. Tested with Miras's Approve tap (post and story live);
reels stay paused: `docs/changes/2026-12-03-stories-and-interactive-previews.md`.
**Earlier on 3 Dec:** Miras set up the Meta side (Page, `@azolute.ai`, the
"Azolute WA" app, a system user token in n8n) and Claude wired the Content
Engine to Meta's test number (`docs/changes/2026-12-03-content-engine-wired.md`);
the live WhatsApp account turned out to be **billed in USD through Twilio's
line of credit**, with the rupee plan and Twilio ticket in
`docs/changes/2026-12-03-meta-token-check-and-inr.md`.
Also on 3 Dec Meta's new MCP servers were
checked: useful for WhatsApp setup, not connected yet (see "Meta's MCP
servers" below). On 1 Dec 2026 the German page branch was
merged (page kept off the live site) and the website chat stopped calling
itself the product: `docs/changes/2026-12-01-german-page-merge-and-chat-wording.md`.
Later that day Miras paused reels, chose stories as a story version of each
post (the story picture step is built), and turned Azolute's posts into
skill showcases that end with "DM us" and "follow":
`docs/changes/2026-12-01-content-engine-stories.md`.
The December working list is `docs/december-2026.md`; Miras's own steps are
`docs/your-steps.md`.

It joins the work from 23–24 November 2026,
the **market research and strategy for 2026–2028**, the **n8n automations**
(Content Engine and the WhatsApp move off Twilio) and the **website update to
the new prices**, into one picture, and points to the detailed docs. Where this file and a detailed doc
disagree, the detailed doc's newer date wins; update this file when that
happens.

## In one paragraph

Azolute (Miras's AI automation studio) has two working engines on n8n: the
**WhatsApp booking desk** (**correction, 1 Dec, from Miras: not implemented at
the café.** Toasty Turtle Cafe has not paid the advance; only a WhatsApp alert
to the owner runs there. The café is a prospect, not a client or a proof;
the research's "founding client where the desk already runs" is not true yet.) (today on
Twilio) and the **Content Engine** (Claude drafts Instagram posts, the owner
approves on WhatsApp). The research says: stop pricing like an Indian
freelancer, sell those two engines to independent cafés, restaurants and bars
in **Berlin** in 2027 at fixed price cards (Booking Desk €199/month + €990
setup), and reach a **€5,000 recurring monthly floor by October 2028**. The
WhatsApp number is ready to move from Twilio to Meta's Cloud API through a new
**WhatsApp Hub** on n8n: everything is built and tested, but nothing is
switched on until Miras does the runbook steps. **app.azolute.one is paused**
until about ten clients (Miras, 24 Nov, to follow the research's build order).
**Since 1 Dec the way to find customers is an inbound showcase, India and
the Gulf first** (see the top of `docs/december-2026.md`); Germany waits for
proof. Now: the **December list** (`docs/december-2026.md`), starting with a 3–4 day
**Content Engine test on Azolute's own Instagram** (running since 3 Dec: first
post live, stories and interactive previews built the same night; log in
`docs/content-engine-test-log.md`), and a **German
Booking Desk page** built and kept off the live site until launch in late
January (`docs/de-launch-checklist.md`). The website
(`ecosystem.html`) and its chat assistant were moved to the new prices on
24 Nov and now present only built features as available.

## The plan (research, 2026–2028)

Full detail: `docs/azolute-market-research-2026.md` (public edition, with
sources) and `docs/changes/2026-11-24-strategy-and-pricing.md` (the decisions).
The private edition, with client-specific deal terms, is kept outside git
(`research_notes/` and `reports/` are in `.gitignore`).

- **Main market:** Germany, Berlin hospitality first. India and Qatar/GCC are
  referral markets with their own cards. Avoid medical/dental, trades and
  salons (platforms there bundle AI phone agents).
- **Pitch:** a managed result ("bookings and guest messages on WhatsApp,
  answered at once, approved by you with one tap, EU hosting, AVV and AI
  disclosure included"), not features and minutes.
- **Germany card (net):** Booking Desk €199/mo + €990 setup; Booking Desk +
  Phone €349/mo + €1,490 (from Q3 2027, only if three clients ask); Content
  add-on €290/mo or €390 with 2 AI reels; website €2,900; demo video €1,490;
  care €49–99/mo; custom work €90/hour. Founding client only: €149/mo for 12
  months, no setup fee.
- **India / Qatar:** booking desk ₹6,000/mo + ₹40,000 setup; QAR 750/mo + QAR
  6,000 setup. Full cards in the research doc.
- **Deal rules:** quote only from the cards (valid 14 days); concede scope or
  free months, never price; prices change only on 1 January and 1 July.
- **Sales:** no cold email, WhatsApp or LinkedIn (UWG § 7). Warm calls only,
  then founding-client introductions, BNI, Google Business Profile, letters,
  one German LinkedIn post a week. Referral fee ~10% of the first setup fee.
- **Milestones (base case):** ~€1,300 MRR by 30 Jun 2027; ~€2,750 by 31 Dec
  2027 (niche review: add property managers / Tenant Desk in 2028?); ~€3,900
  by 30 Jun 2028; **€5,000 by 31 Oct 2028**; ~€6,500 by 31 Mar 2029.
- **Build order:** Dec 2026 reel automation in the Content Engine; Feb–Mar
  2027 missed-call text-back and the owner's daily report; Q2 2027 per-client
  message/Meta-cost log and review requests; Q3 2027 phone module on demand;
  2028 admin/client portal and retention engine.

Docs updated to these prices: `docs/azolute-ecosystem-offer.md` (v2),
`docs/azolute-business-plan.md`, `docs/azolute-sales-playbook.md` and
`docs/app-azolute-one-plan.md`. The website is below.

## The website (azolute.one), as of 24 Nov 2026

**Brand (live since 5 Dec 2026):**
the header and footer show the Autopilot lockup; headings, prices and big
numbers are Panchang (from Fontshare's CSS), everything else Inter (Google
Fonts); highlighted words are solid Glow `#A78BFA`; the background is Night
`#0b0b12`. All eight pages load `css/azolute.css`, `css/demo.css`, the
favicons and (home) `js/landing.js` as `?v=20261205-brand`; bump it again
with the next change. The link preview is `img/brand/azolute-og-1200x630.jpg`.
Details: `docs/changes/2026-12-05-autopilot-brand-and-website.md`.

Detail: `docs/changes/2026-11-24-website-pricing.md`. All live (deploys
succeeded).

**The rule now:** the site and the chat assistant show only built features as
available. Planned ones carry a date label and are never offered as on sale.

`ecosystem.html`:

- **Pricing:** three cards: Booking Desk €199/mo + €990 setup (featured);
  Booking Desk + Phone €349/mo + €1,490 marked "Planned for the second half of
  2027" with a "Register interest" button; Content add-on €290/mo or €390 with
  2 AI reels, no setup fee. Note under the cards: net of VAT, three-month
  minimum then monthly, 15% off a year paid ahead, Meta fees paid directly,
  +50% per extra location, a separate local-currency list for India and the
  Gulf. FAQ answers match. The old Starter / Growth / Full plans (€149 / €299 /
  €499) and "cancel anytime" are gone.
- **"What's inside" cards:** Bookings You Approve and Instagram Content as
  available; the WhatsApp AI Agent labelled "Planned" since 1 Dec (it isn't
  built and has no date; the pricing card and scenes say the same, and
  bookings come "from your website", not "and WhatsApp"); Missed-Call Text-Back and Owner's Daily
  Report labelled "From March 2027"; AI Phone Receptionist labelled "Planned
  for 2027". The Retention Engine card was removed. The labels use a new
  `.card-status` style; `ecosystem.html` loads `css/azolute.css?v=20261124-modules`
  (bump the `?v=` whenever that file changes, because assets are cached for a
  year).
- **Before/after scenes and description:** the meta, Open Graph and hero lines
  now say "replies on WhatsApp, takes bookings you approve with one tap, and
  keeps your Instagram posting". The scenes cover bookings, the WhatsApp agent,
  the one-tap approvals and Instagram posting; no phone, daily report or
  retention engine.
- **Deliberately not on the page:** "EU hosting" (until Miras confirms the
  n8n server's location; on 1 Dec its address looked up as Düsseldorf,
  Germany), the founding-client rate, and the INR/QAR prices.

**Website chat assistant** (n8n "Azolute Site Chat"; Booking Desk facts corrected and published 1 Dec: no WhatsApp AI agent or chat booking yet): MCP access is on. Its
instructions carry the same card and terms, call the phone and retention
engine planned, and forbid discounts. Tested and published on 24 Nov; the repo
copy `docs/n8n/azolute-site-chat.json` matches the live workflow.

**Don't call the chat assistant the product** (Miras, 1 Dec 2026). The site
chat is a small helper for questions about Azolute; a chatbot is at most a
small part of what Azolute sells. The widget now says "Questions about
Azolute? Ask here." and "Prefer a person? Email miras@azolute.one"
(`js/chat-widget.js`, loaded as `?v=20261201-caption`), and the Site Chat
instructions tell it to say the same if asked what it is (published 1 Dec,
export refreshed). Don't bring back lines like "This assistant is the
product" or "the same kind we install for clients".

**German page** (`de/index.html`, draft `de/impressum.html` and
`de/datenschutz.html`): merged to `main` on 1 Dec but **not live**:
`deploy.yml` excludes `de/*` and the pages are `noindex`. Launch in late
January with `docs/de-launch-checklist.md` (19 placeholders to fill, EU
server, lawyer check, then the deploy steps). Tests: `node --test tests/*.test.mjs`.

**When a planned feature ships**, update all three places together: the
`ecosystem.html` cards (remove the label) and pricing card, the Site Chat
instructions (then refresh its export), and `docs/azolute-ecosystem-offer.md`.
Add "EU hosting" to the Booking Desk card once the n8n server is confirmed to be in the EU (hPanel).

## The automations (n8n)

Instance: `https://n8n-jrkw.srv2144760.hstgr.cloud` (Hostinger VPS; address located in Düsseldorf, Germany, on 1 Dec, to confirm in hPanel). Detail:
`docs/changes/2026-11-24-whatsapp-content-engine.md`,
`docs/content-engine-setup.md`, `docs/whatsapp-cutover-runbook.md`,
`docs/superpowers/specs/2026-11-24-whatsapp-off-twilio-design.md`.

State checked live on 24 Nov 2026:

| Workflow | Id | Active | Git export |
|---|---|---|---|
| WhatsApp Hub | `IorCSvwB305dpU5g` | **yes since 3 Dec** (test number only; the live number's webhooks still go to Twilio) | `docs/n8n/whatsapp-hub.json` (3 Dec) |
| WhatsApp Hub · Inbox API | `BuatfauT1gooTQ9q` | no (built, tested) | `docs/n8n/whatsapp-hub-inbox-api.json` (24 Nov) |
| WhatsApp Hub · Alerts | `M8FOdndi0Jfx2Qv6` | **yes** (only acts on failures) | `docs/n8n/whatsapp-hub-alerts.json` (24 Nov) |
| Content Engine · Owner Replies | `7b7LKdOUEbPPUctx` | **yes since 3 Dec**; called by the Hub | `docs/n8n/content-engine-owner-replies.json` (3 Dec) |
| Content Engine · Plan Post | `dJQEkHIlElhTMr14` | **no, paused 4 Dec** (ran every day 10:00 Berlin; makes old-style flat pictures, so don't run it for Azolute until the Canva step is in) | `docs/n8n/content-engine-plan-post.json` (1 Dec) |
| Content Engine · Story Picture | `s7xDECpwJp1SUwaH` | no (sub-workflow, built and tested 1 Dec; not called yet) | `docs/n8n/content-engine-story-picture.json` |
| Content Engine · Send Prepared Post (manual only) | `4QemLCurpCpgPhik` | no, **never publish** (built 4 Dec; sends a Claude-designed post for approval) | `docs/n8n/content-engine-send-prepared-post.json` (4 Dec) |
| Content Engine · Admin (manual only) | `dzGhNoPcVXjO4KAI` | no, **never publish** (Claude's row-edit helper) | `docs/n8n/content-engine-admin.json` |
| Content Engine · Render & Preview | `7MMg2MhNJJQfXw3A` | **yes since 3 Dec** (sub-workflow; image model `gemini-3.1-flash-lite-image`) | `docs/n8n/content-engine-render-preview.json` |
| Azolute · Rückruf (DE) | `g6aCvYQvXV608TYn` | no (publish at the German launch) | `docs/n8n/azolute-rueckruf-de.json` |
| Content Engine · Canva Test (manual only) | `z9liZnjG2gjN2Y1W` | no, **never publish** (built 3 Dec; waits for the Canva credential and test template) | not yet (export after its first passing run) |
| Content Engine · Media Server | `OB4FHohps9OJxdh5` | **yes** | `docs/n8n/content-engine-media-server.json` |
| Azolute Site Chat | `BNbSX6whgbJNrmA7` | **yes** | `docs/n8n/azolute-site-chat.json` (matches live, 1 Dec) |
| Azolute Contact Intake | `FK6950GDFlPL3Ur8` | **yes** | `docs/n8n/azolute-contact-intake.json` (matches live, 24 Nov) |

Data tables: `wa_messages` (`Cql2asOYThN8DQAY`, the message log; Meta keeps
none), `hub_settings` (`SzK9AOIHvuDsOEGi`, values still `SET_ME`),
`content_settings` (`FgcxxifTQHm8YADN`), `content_posts`
(`RGzZbSzf1Ho4U9Ml`), `content_media` (`NrQdF12IGWYP5nca`),
`callback_requests` (`oyOxvgiGgATXEcRt`, the German call-back requests with
their consent record; one test row to delete before launch).

Notes from the 24 Nov check:

- The Content Engine exports match the latest saved n8n versions. Owner
  Replies also has the Alerts workflow as its error workflow; that setting was
  added to its export.
- Site Chat and Contact Intake now allow MCP access, so every Azolute
  workflow can be read and edited from Claude. Both exports were compared and
  refreshed on 24 Nov. Contact Intake's logic already matched; only canvas
  positions changed. On 24 Nov its webhook was restricted to azolute.one and
  www.azolute.one (it was `*`), the same as Site Chat; tested with preflight
  checks and a honeypot POST, which took the silent-drop path (no email).
- The Hub, Inbox API and Alerts were exported on 24 Nov, so every Azolute
  workflow now has a copy in `docs/n8n/`. They hold no secrets: the café's
  shared secret, phone number id and alert address are read from
  `hub_settings` at run time, and keys live in n8n credentials. On a fresh
  import, pick the credentials again: the WhatsApp trigger, the WhatsApp API
  (Meta calls), the Inbox Key header credential on the four Inbox API
  webhooks, and SMTP.

### Meta's MCP servers (checked 3 Dec 2026; not connected)

Detail: `docs/changes/2026-12-03-meta-mcp-servers.md`.

- Meta hosts official MCP servers that Claude signs in to with Miras's
  Facebook login. Two matter here, both in beta: **WhatsApp Business Tools**
  (`https://mcp.facebook.com/whatsapp_business_tools`: templates, account and
  phone number ids, webhooks, number registration, business verification) and
  **Meta Social Technologies** (`https://mcp.facebook.com/devtools`: create
  the Meta app, webhooks and a real test event, app review status, docs
  search). The Ads server isn't needed.
- **A setup helper only.** n8n is not a supported client; the Hub and the
  Content Engine keep calling Meta's API with the token as built. No
  Instagram tools; the system user token and the n8n credentials stay
  Miras's steps.
- **If a chat has these tools** (names start `whatsapp_biz_` or `devtools_`):
  they reach every business Miras administers, including the live Azolute
  number that messages the café. Read freely; ask Miras before any write
  (send, create, delete, webhook change) and prefer the test account. Then
  record in that change log what worked.
- **If it doesn't:** Miras adds the two addresses at
  <https://claude.ai/customize/connectors> and starts a new chat. Not yet
  known: whether his account is in Meta's rollout, whether a cloud chat is
  accepted as a client, and whether the free test number works with it.

### Other repos in this work

- **Café:** `miras-dev/toasty`, branch `claude/whatsapp-meta` (Apps Script with
  `WHATSAPP_PROVIDER=twilio|meta` and optional owner approval; 25 tests). Not
  merged.
- **Inbox app:** `miras-dev/whatsapp-inbox`, branch `claude/whatsapp-meta`
  (`INBOX_SOURCE=twilio|hub`, Twilio import; 12 tests). Not merged.
- **ClashCWL:** `miras-dev/clash-cwl`, no change; it left WhatsApp for Discord.
  Remove its `TWILIO_*` and `WATCH_WHATSAPP_TO` settings on cutover day.

## app.azolute.one: paused

- Paused on 24 Nov 2026 until about ten paying clients (the research's build
  order: the portal would take 2–4 months of all 2027 build time).
- Plan: `docs/app-azolute-one-plan.md`. Phase 1 design, finished and parked:
  `docs/superpowers/specs/2026-11-24-app-azolute-one-phase1-design.md`.
  Recheck it then, especially AWS versus the EU server n8n moves to.

## What to do next, in order

**Miras, December 2026** (step by step, with links: `docs/your-steps.md`)

1. Content Engine test setup. Done 3 Dec: Page, Instagram (id read), the
   app, the token. Still to do: Gemini key; the test number's two ids; the
   four **named** n8n credentials (only a generic "Header Auth account"
   exists; add `business_management` to the token if it's made again);
   `content_review` on the **test** account (the live one has a Marketing
   copy made through Twilio); then
   3–4 days of daily posts and a decision on reels and clients. Optional
   shortcut before step 0.4: connect Meta's two MCP servers so Claude makes
   the template and reads the ids (see "Meta's MCP servers" above).
2. **Rupee billing, hard deadline 31 Dec.** Checked 3 Dec: USD, on
   Twilio's line of credit. Meta's page confirms the rule (Sold-To India →
   INR by 31 Dec). By 5 Dec: read the Sold-To in Billing Hub and send the
   Twilio ticket; decide by 12 Dec; if Twilio can't confirm, cutover then
   Meta's currency migration by 23 Dec
   (`docs/changes/2026-12-03-meta-token-check-and-inr.md`).
3. The WhatsApp cutover (`docs/whatsapp-cutover-runbook.md`); the test setup
   above already covers most of Part A.
4. Decide who owns the café's WhatsApp sending before the café's paid plan
   starts.
5. Business set-up: Udyam registration; shortlist a Steuerberater and get IT
   liability quotes.
6. **The new brand** (5 Dec): the website is live in it (merged at Miras's
   go-ahead). Still to do: look through the guidelines deck and correct its
   placeholders, listed in `docs/changes/2026-12-05-autopilot-brand-and-website.md`.

**Build (Claude), December 2026** (the full list: `docs/december-2026.md`)

1. Run the Content Engine test; keep `docs/content-engine-test-log.md`.
   Since 3 Dec night, Azolute's posts give free knowledge about AI tools
   (Claude skills first), open with a strong hook, sell nothing and end with
   "save and follow" (Miras, 3 Dec). Next, by the approved plan
   (`docs/superpowers/specs/2026-12-03-content-engine-quality-design.md`):
   the Canva test before 29 Dec (built; waits for Miras's Canva setup,
   `docs/your-steps.md` 0b; plan `docs/superpowers/plans/2026-12-03-canva-test.md`),
   then the trend radar with big-news alerts, the research skill, Canva
   templates.
2. Stories: a story version of every approved post
   (`docs/superpowers/specs/2026-12-01-content-engine-stories-design.md`,
   plan in `docs/superpowers/plans/2026-12-01-content-engine-stories.md`);
   the story picture step is built first, the rest after the test's first
   post. Reels are **paused** (Miras, 1 Dec): `docs/december-2026.md` item 6.
3. ~~Plan the move of n8n to an EU server~~: probably not needed, the server looks to be in Germany already (Miras confirms).
4. German sales kit: the page is built and merged (launch in late January);
   the AVV (`docs/legal/avv-booking-desk-de.md`) and the German guest notices
   (`docs/legal/ai-notice-texts-de.md`) are drafted for the lawyer; the price
   card is done (`docs/sales/azolute-preisliste-de.pdf`). All 1 Dec.
   Also drafted on 1 Dec: the Booking Desk service agreement, the
   founding-client addendum and the direct-debit mandate (`docs/legal/`,
   summary `vertrag-summary-en.md`), to be signed by 29 Jan.
5. Once the server's EU location is confirmed, add "EU hosting" to the website's Booking Desk
   card and the Site Chat facts.
6. Brand follow-ups, once Miras agrees (none started): the horizon hero with the
   instrument on the home page (as in the guide); the German pages in the new
   brand before their launch; the Instagram profile picture and the carousel
   look (`scripts/carousels/build_engine_post.py`) in the new logo, fonts and palette.

**Q1 2027:** German business set-up (Gewerbe, ELSTER, VAT choice, insurance,
Impressum); founding-client agreement and first euro invoice on 1 February;
missed-call text-back and daily report (then remove their "From March 2027"
labels on the website and update the Site Chat); case study; BNI, Google Business
Profile, letters, LinkedIn; 90-day review in early April.

## How to work in this repo

- `main` deploys the website to AWS S3 on every push
  (`.github/workflows/deploy.yml`). `docs/`, `.claude/`, `scripts/` and
  `stash/` are not uploaded, but any `.html` change goes live.
- Work on a `claude/...` branch, then merge to `main`. Before merging, check
  that no other branch has newer versions of the same docs (several chats
  often run at once).
- Never commit `research_notes/`, `reports/`, secrets or client deal terms.
  This repo is the public edition.
- Never commit the Panchang font files (TTF, OTF, WOFF, WOFF2): its ITF Free
  Font License forbids making them available in a public repository or
  converting them. The site loads Panchang from Fontshare; the logo files are
  outlines and need no font.
- Change logs live in `docs/changes/` (one file per day and topic); add one
  for each session's work and update this file.

## Branches on 24 Nov 2026

Every `claude/...` branch was checked against `main`. Everything newer was
merged into `main` (the new prices in the offer, business plan, playbook and
app plan; the phase 1 design answers). The remaining branches only hold older
copies of files that `main` already has in newer form, or the 9 Nov plugin
experiment (`claude/adoring-pasteur-ufbafo`), whose last commit removed the
plugin config again. Nothing on them needs merging. The website changes later
that day were made on `claude/loving-mccarthy-r13c5v` and pushed to `main`.

On 1 Dec 2026 `claude/modest-carson-h77yr8` (the German page, the December
list, Miras's steps, the image-model switch and the app pause) was merged
into `main`. Its two conflicts were the image-model lines in the business
plan and the offer: the new model was kept with `main`'s newer Veo wording.

On 5 Dec 2026 `claude/inspiring-archimedes-6e837m` (the Autopilot brand: logo
files, favicons, the restyled website and the link preview) was merged into
`main` as a fast-forward. Every branch updated since 3 Dec was already in `main`.
