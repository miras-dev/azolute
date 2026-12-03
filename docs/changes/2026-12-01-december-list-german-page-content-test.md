# What changed: 24 November to 1 December 2026

One chat, working as Miras's co-founder against the 24 Nov strategy
(`docs/changes/2026-11-24-strategy-and-pricing.md`). Branch
`claude/modest-carson-h77yr8`, pull request
<https://github.com/miras-dev/azolute/pull/4>.

**Read next:** `docs/your-steps.md` (everything only Miras can do, with links)
and `docs/december-2026.md` (the working list).

## Decisions made with Miras

| Decision | Choice |
|---|---|
| How Claude works | As co-founder: every new idea is checked against the 24 Nov strategy, and a change of direction is named as one. The plan changes only at the April 2027 and December 2027 reviews. |
| app.azolute.one | **Paused** until about ten clients. The phase 1 design was finished (builder check, Miras's answers: AWS Frankfurt, chats kept until deleted, no phone push) and parked. |
| December | Work the strategy's December list (`docs/december-2026.md`). |
| German page | Approved: one German page at `/de/`, call-back form with consent, draft Impressum and privacy pages; built now, live in late January with the Impressum. |
| Content Engine | Test it on Azolute's own Instagram first: 3–4 days of daily posts, approved on WhatsApp through Meta's free test number (option 1 of 3), then decide on reels and clients. |

## Changes, by place

### n8n

| Item | Id | Change | State |
|---|---|---|---|
| Content Engine · Render & Preview | `7MMg2MhNJJQfXw3A` | Image model `gemini-2.5-flash-image` (shuts down 15 Mar 2027) → `gemini-3.1-flash-lite-image` (Google's named replacement, ~$0.034/image). Not test-drawn yet: no Gemini key in n8n. | unpublished |
| Content Engine · Plan Post | `dJQEkHIlElhTMr14` | Every day 10:00 Europe/Berlin for the test run (was Mon/Wed/Fri). | unpublished |
| Azolute · Rückruf (DE) | `g6aCvYQvXV608TYn` | New: receives the German call-back form; stores the request and the exact consent wording in `callback_requests`; emails Miras. No email to the address in the form (a review showed it let anyone mail from miras@azolute.one). Successful runs not saved. Tested: valid, no consent, honeypot, address list. | unpublished until launch |
| `callback_requests` table | `oyOxvgiGgATXEcRt` | New. One test row ("TEST Claude (bitte löschen)") for Miras to delete. | created |

Checked, unchanged: the WhatsApp Hub routes a message from Miras's number on
the test number to Owner Replies once `content_settings.wa_phone_number_id`
holds the test number's id; the café fields can stay `SET_ME` for the test.
Gemini is used only for the Content Engine's pictures (text is Claude), so
Google's December/January price rises don't apply.

### This repo

- `de/index.html`, `de/impressum.html`, `de/datenschutz.html`, `css/de.css`,
  `fonts/` (self-hosted Inter and Space Grotesk, OFL), `js/rueckruf-form.js`,
  `js/site-config.js` (`callbackForm`): the German page. No request to any
  third-party host.
- `.github/workflows/deploy.yml`: skips `de/*` until launch, and `tests/*`.
- `tests/`: `node --test tests/*.test.mjs`, 18 tests (form logic; page checks
  in Chromium with Playwright).
- Docs: `docs/december-2026.md`, `docs/your-steps.md`,
  `docs/de-launch-checklist.md`, `docs/content-engine-test-log.md`; designs
  and plan in `docs/superpowers/` (app phase 1, German page, Content Engine
  test); app plan and phase 1 design marked paused; image model updated in the
  offer, business plan and Content Engine setup.

### Later on 1 Dec

- `docs/legal/avv-booking-desk-de.md` (+ `.docx`, English summary): the AVV
  draft for Booking Desk clients. `docs/legal/ai-notice-texts-de.md`: four
  German WhatsApp templates, the booking-form opt-in line, the content rule.
  Both go to the lawyer with the German pages.
- `docs/sales/azolute-preisliste-de.pdf`: the German price card (source
  `preisliste-de.html`, rebuilt with `node docs/sales/build-preisliste.cjs`).
- The n8n server's address is in Düsseldorf, Germany, so December item 7
  (move to the EU) is probably a one-minute check for Miras, not a move.
- The German page's guest notice now says "an automatic assistant, not a
  person": today's guest messages are fixed texts, not AI.
- **`ecosystem.html` (live when merged; Miras approved):** the Booking Desk
  card no longer lists a WhatsApp AI agent or bookings by WhatsApp chat as
  included. Neither is built: guests book through the website form, and the
  agent has no build date. The card now lists what runs, with the agent as
  "(planned)"; the "What's inside" grid leads with Bookings You Approve and
  labels the agent "Planned"; the agent's before/after scene says "Planned".
  The offer doc's Booking Desk table says the same.
- **Site Chat (n8n `BNbSX6whgbJNrmA7`), published 1 Dec on Miras's OK:** its
  facts said the same as the old card. Now: website bookings with one-tap
  approval, the guest told on WhatsApp, replies passed on, AVV; the WhatsApp
  AI agent is planned with no date, and guests can't yet book by chat. Tested
  before and after publishing (three questions); `docs/n8n/azolute-site-chat.json`
  refreshed. Until this branch merges, the live page still shows the old
  card while the chat already gives the new answer.
- Left as they are: the hero line "replies on WhatsApp" and the FAQ "Will the
  AI say something wrong…".

- **Founding-client agreement drafted (item 2):** `docs/legal/dienstleistungsvertrag-buchungsdesk-de.md`
  (the standard Booking Desk contract), `gruendungskunden-zusatz-de.md`
  (the founding rate, case study and naming, three introductions) and
  `sepa-lastschriftmandat-de.md`, each with a Word copy
  (`bash docs/legal/build-docx.sh`) and the English summary
  `vertrag-summary-en.md`. No client name in the repo. The PR with the plans
  page fix (#4) was merged and deployed on 1 Dec.

## Correction from Miras, 1 Dec: the café is not a client

The booking desk is **not implemented** at Toasty Turtle Cafe: the café has not
paid the advance, and only the WhatsApp alert to the owner runs there. Earlier
docs (START-HERE, the market research's "founding client where the booking desk
already runs") overstated it, and this chat repeated that. Consequences: no
case study, introductions or 1 Feb invoice can be counted on; nothing is built
for the café until it pays (the deal rules); the German page's line "läuft
bereits in einem Berliner Café" stays blocked by launch gate 1. Miras's
direction instead: showcase what Azolute can do (the problem owners face, the
solution) so businesses contact us.

Decided the same day: **India and the Gulf first** for the showcase (Miras's
network, English, the India and Gulf price cards). See "Direction since 1 Dec"
in `docs/december-2026.md`.

**A mistake fixed:** `docs/sales/preisliste-de.html` (the price card's source)
went live at azolute.one/docs/sales/… when PR #4 merged, because the deploy
uploads every `.html` in the repo, not only the site's pages. It held only
public prices and nothing linked to it. The source is now `preisliste-de.tpl`,
so the next deploy deletes the live copy, and `tests/no-html-in-docs.test.mjs`
fails if a working `.html` file appears under `docs/`, `tests/` or `scripts/`.
(`.claude/CLAUDE.md` says "docs/ is not uploaded": true for assets, not for
`.html`.)

## Still to do

**Miras** (all in `docs/your-steps.md`): the Content Engine test setup;
rupee billing for the Azolute number before 31 Dec; delete the test row;
the German launch in late January.

**Claude:** run and log the Content Engine test once the setup is in; then
reels; the rest of the German sales kit (AVV, AI disclosure text, price card).

**Left for later** (none blocks anything): one error message for every form
field, and phone numbers with dots rejected in the browser; Impressum and
privacy points for the lawyer; checking the stored consent wording on the
server; automated tests for a hanging or failing form request.
