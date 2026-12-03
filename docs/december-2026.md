# December 2026: the working list

Started 2026-11-24. The plan behind it: `docs/changes/2026-11-24-strategy-and-pricing.md`
(build only what earns money next; app.azolute.one is paused until about ten
clients). Tick items here as they're done. Anything new that isn't on this list
is checked against the strategy first.

Your step-by-step guide, with links: `docs/your-steps.md`.

Owner: **M** = Miras (needs your accounts, a signature or a live call),
**C** = Claude (can be done from a chat), **M+C** = Claude prepares, Miras acts.

## Direction since 1 Dec (Miras)

The café is not a client (it hasn't paid the advance; nothing but an owner
alert runs there). **How we find customers now: an inbound showcase.** Show the
problem owners face and the solution, so businesses contact us; **India and the
Gulf first** (Miras's own network, where there is trust), in English, at the
India and Gulf price cards. What we sell and the prices don't change. Germany
(the page, the contracts, the letters) waits for proof.

| # | Item | Owner | Status |
|---|---|---|---|
| S1 | Content Engine live on Azolute's Instagram (item 5b): the daily problem-and-solution posts | M setup, then C | waiting for Miras's setup |
| S2 | A demo venue, labelled as a demo, and recordings of the real flow (booking in, owner taps, guest told) for reels and the website | C (design first) | to do |
| S3 | Where it's seen: Miras's network in India and the Gulf, WhatsApp status, LinkedIn, Google Business Profile | M+C | to do |
| S4 | Three or four problems for one kind of owner; built things shown as available, the rest as "we build this for you", priced from the cards | C | to do |

## Hard deadlines

| # | Item | Owner | By | Status |
|---|---|---|---|---|
| 1 | Check the billing currency of the Meta account behind the Azolute number (+91). Meta stops delivering messages from Indian accounts not billed in INR from 1 Jan 2027. If it isn't INR, switch it. | M | 31 Dec | **checked 3 Dec: USD, paid on Twilio's line of credit.** Plan with dates: `docs/changes/2026-12-03-meta-token-check-and-inr.md` (Sold-To check and Twilio ticket by 5 Dec, decide by 12 Dec, cutover then INR migration by 23 Dec) |
| 2 | Founding-client agreement (€149/month for 12 months, no setup fee, for a case study, a Google review and three introductions), so the first euro invoice goes out on 1 Feb | M+C | 29 Jan | **drafted 1 Dec**: service agreement, founding addendum and direct-debit mandate in `docs/legal/` (summary `vertrag-summary-en.md`); Miras fills the blanks, then the lawyer, then both sign **On hold (1 Dec):** the café hasn't paid the advance and nothing but the owner alert runs there; no work for the café until it pays. |
| 3 | Decide who owns the café's WhatsApp sending: the café's own number and Meta account (the research's advice) or the Azolute number (today) | M | before the café's paid plan | to do |

## Product

| # | Item | Owner | Status |
|---|---|---|---|
| 4 | WhatsApp cutover off Twilio (`docs/whatsapp-cutover-runbook.md`, Parts A and B) | M (C helps on the n8n steps) | to do |
| 5 | Gemini check: the only Gemini call is the Content Engine's image step; text is Claude everywhere, so Google's price rises don't apply. Image model switched from `gemini-2.5-flash-image` (shuts down 15 Mar 2027) to `gemini-3.1-flash-lite-image` in n8n and the docs. | C | **done 24 Nov** (test with the first real picture once the Gemini credential is set) |
| 5b | **Content Engine test run on Azolute's Instagram**: daily posts with WhatsApp approval on Meta's test number, 3–4 days before 1 Dec; then decide on reels and clients | M (setup, `docs/your-steps.md` section 0), then C | **running since 3 Dec**: first post live (`docs/changes/2026-12-03-content-engine-first-post.md`); since that evening the preview goes as a free interactive message while the owner's 24-hour window is open, the template only outside it. Log: `docs/content-engine-test-log.md` |
| 5c | **Stories**: a story version of every approved post, same tap (Miras, 1 Dec; design and plan in `docs/superpowers/`) | C | **built and live 3 Dec**: Claude writes the story line, every preview carries the story picture's line, and Approve publishes the post, then the story (a story failure keeps the post; Approve again retries the story). First real story publish waits on Miras's next Approve tap. `docs/changes/2026-12-03-stories-and-interactive-previews.md` |
| 6 | Reel automation in the Content Engine | C | **paused (Miras, 1 Dec)**: posts and stories run first; reels wait until they do and a client wants the €390 tier. Design notes so far: reels = the owner's real photos for food plus one AI-animated atmosphere shot (Miras's choice); Veo is gone from the Gemini API (shut down 22 Oct 2026), so the AI shot would use Gemini Omni Flash (~$0.07/s at 720p); n8n can't run FFmpeg, so joining would run on AWS Lambda with the files in S3 Frankfurt. |
| 7 | Move n8n and its data to an EU server (Hostinger VPS in an EU location), before more German clients join | M (1-min check) | **probably not needed** (1 Dec): the server's address is in Düsseldorf, Germany (Hostinger). Miras confirms in hPanel (`docs/your-steps.md`, 2b); then "EU hosting" can go on the website |

## German sales kit

| # | Item | Owner | Status |
|---|---|---|---|
| 8 | One-page Booking Desk site in German on azolute.one | C, then M to launch | **built 24 Nov**, off the live site until the Impressum is complete (late Jan): `docs/de-launch-checklist.md` |
| 9 | Data processing agreement (AVV) with technical measures and a sub-processor list; a German lawyer checks it | M+C | **drafted 1 Dec**: `docs/legal/avv-booking-desk-de.md` (+ `.docx` for the lawyer, English summary `docs/legal/avv-summary-en.md`); Miras fills six blanks, then the lawyer |
| 10 | AI disclosure text for the guest messages and the site | C | **drafted 1 Dec**: `docs/legal/ai-notice-texts-de.md` (four German WhatsApp templates, the booking-form opt-in line, the content rule); submit to Meta after the number-ownership decision |
| 11 | German price card (from the market research) as a one-page PDF | C | **done 1 Dec**: `docs/sales/azolute-preisliste-de.pdf` (source `preisliste-de.tpl`, rebuild with `node docs/sales/build-preisliste.cjs`) |

## Business setup

| # | Item | Owner | Status |
|---|---|---|---|
| 12 | Shortlist three Steuerberater; get IT liability quotes (at least €500,000, covering pure financial loss) | M | to do |
| 13 | Register on Udyam before the next Indian invoice | M | to do |
| 14 | Adopt the three price cards; update the older docs that still show the old offer (ecosystem offer, business plan, sales playbook) | C | **done 24 Nov** in another chat (offer, business plan, sales playbook, app plan and the website moved to the new cards; see `docs/changes/2026-11-24-website-pricing.md`) |
