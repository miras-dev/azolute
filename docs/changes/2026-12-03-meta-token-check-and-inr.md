# 3 Dec 2026: Meta token checked from n8n; rupee (INR) billing plan

Miras finished most of the Meta setup on 3 Dec (Page, Instagram, the
"Azolute WA" app, a system user token in n8n) and handed testing to Claude.
Claude ran **read-only** checks from n8n and read Meta's and Twilio's own
pages on the rupee deadline. Nothing was sent, created or changed at Meta or
Twilio. No website file and no live workflow changed.

The numeric ids (business, WhatsApp account, phone number, Page, Instagram,
app) are kept out of git; they are in the private pending-list artifact and
can be read again with the token at any time.

## The token check (n8n, 3 Dec, 12:17 UTC)

Two temporary manual workflows ("Meta token check", "Meta account lookup")
made GET calls with the new credential and were **archived** afterwards.

| Check | Result |
|---|---|
| Who the token is | system user `n8n` (so `me/accounts` fails: a system user has no "me" Pages list; ask for the Page by its id instead) |
| The Azolute WhatsApp account | name Azolute AI, **currency USD**, review APPROVED, business verified, ownership **CLIENT_OWNED**, owned by Azolute's own business (type SELF) |
| The number +91 94003 34868 | CONNECTED, Cloud API, quality GREEN (= High), name APPROVED |
| Apps subscribed to its webhooks | **only Twilio's three** (Twilio, Twilio Message Events, Twilio Voice). The Azolute WA app is not subscribed, so today all incoming messages still go to Twilio. |
| Templates on the live account | four, all APPROVED: the three café templates (`reservation_toasty_…`, `contact_toasty_…`, `franchise_toasty_…`) and **`content_review_…` as MARKETING** (made through Twilio earlier) |
| Page → Instagram | Azolute AI Page → `@azolute.ai` (0 followers, 0 posts) |
| Instagram publishing limit | 0 of 100 posts used in 24 h, so the token can publish |
| Listing all of the business's WhatsApp accounts | **refused**: the token lacks `business_management` (`docs/your-steps.md` step 0.5 asks for it; it was left out) |

Also seen:

- **Graph API v23.0 is deprecated.** Meta answered every call as v27.0
  ("auto-upgraded"). The Hub and Inbox API fall back to `v23.0` when
  `hub_settings.graph_version` is empty. Set it to `v27.0` when filling
  `hub_settings` at the cutover (runbook B-steps).
- **The n8n credential is a generic "Header Auth account"** (header
  `Authorization`, value `Bearer <token>`). It works for HTTP Request nodes.
  The built workflows instead expect the named credentials from
  `docs/your-steps.md` step 0.7 (WhatsApp API, WhatsApp OAuth / app secret,
  Facebook Graph API for Instagram, Gemini); none of these exist yet. The same
  token can go into the WhatsApp API and Facebook Graph API credentials.
- The **test number** (+1 555-639-7803) exists, but its WhatsApp account id
  and phone number id weren't read (no `business_management`). Miras copies
  them from the app's **WhatsApp → API Setup** page, or adds
  `business_management` to the token.

## Rupee billing: what Meta and Twilio say (pages read 3 Dec)

**Meta** (pricing page, "Billing localization for India", and
"Change billing currency"):

- In scope: "Solution Providers and directly-integrated businesses whose
  **Sold-To country is India** in Billing Hub". They "must ensure all
  Messaging accounts in their business portfolio are migrated to INR by
  December 31, 2026 … as of January 1, 2027 Meta will no longer deliver the
  messages of non-INR Messaging accounts of eligible customers."
- **How:** the Currency Migration API makes a new Messaging account on the
  same WhatsApp account and copies the templates (and Flows they use), app
  installs and users. **"Your business phone numbers stay where they are."**
  Completing it switches billing to the new account; "the old Messaging
  account can no longer send messages."
  1. `POST /<WABA_ID>/set_payment_method_migration_intent` with
     `currency=INR` (optional `extended_credit_id` for a line of credit)
  2. `GET /<MIGRATION_ID>` until `READY_TO_COMPLETE`
  3. add a payment method to the new account (cards only by hand in Business
     Manager; lines of credit are always USD)
  4. `POST /<MIGRATION_ID>/resume_migration` (the switch)
- Needs a token with `whatsapp_business_management` and
  `whatsapp_business_messaging` and admin access to the account. The n8n
  token has both permissions.
- Template ids change on the new account. Coexistence and "Authorized Agents"
  accounts can't use this API. Webhooks, quality rating and display name are
  not mentioned. No downtime figure is given.
- Not said anywhere: how an account paid through a **partner's credit line**
  (Twilio's) is treated, and whether its Sold-To country is India or the
  partner's.
- INR rates don't change on 1 Jan 2027.

**Twilio** (key-concepts page, updated 1 Dec 2026): nothing about INR, India
or Meta's migration API. It says "Currency settings on existing Twilio
accounts and WABAs are permanent" and a new currency needs "a new Twilio
account and … a new WABA in the target currency". Its currency table lists
USD, BRL, EUR, GBP, AUD, MXN, JPY, but **not INR**.

Third-party guides (Monty Mobile, LogicLaunch, ChatMaxima and others) repeat
the 31 Dec deadline and the Sold-To rule.

## What this means

1. The account is in USD, paid through Twilio's line of credit. Whether Meta
   counts it as "eligible" (Sold-To India) is the open question, and only
   Billing Hub (Sold-To on the invoice) or Twilio/Meta support can answer it.
2. Azolute owns the account itself (CLIENT_OWNED, SELF), so Azolute's own
   token could start Meta's migration. But Twilio pays the bills, and the
   migration needs a payment method on the new account. Starting it while
   Twilio still bills would cut across Twilio's credit line. **Don't start
   it** without Twilio's written answer, or until Twilio is removed.
3. Twilio doesn't list INR at all. If Twilio can't bill in INR, staying on
   Twilio after 31 Dec is only safe if the account is out of scope.
4. The cleanest path that doesn't depend on Twilio is the one already built:
   **the cutover off Twilio** (`docs/whatsapp-cutover-runbook.md`), then
   Meta's migration with Azolute's own INR payment method, **before 31 Dec**.

## Plan (dates are latest-by)

| By | Step | Who |
|---|---|---|
| 5 Dec | Billing Hub: read the **Sold-To** entity and country on the WhatsApp account's billing/invoices, and whether a payment method of Azolute's own exists | Miras |
| 5 Dec | Send the Twilio ticket (text in the pending list) and, in parallel, a Meta Business Support ticket (WhatsApp Business Platform → Billing) | Miras |
| 12 Dec | Decide: Twilio confirms in writing that delivery continues (or that it migrates the account to INR) → stay until the planned cutover. No clear answer → go to the cutover now. | Miras + Claude |
| 19 Dec | If cutover: runbook Part A and B (the Content Engine test setup covers most of Part A) | Miras, Claude on n8n |
| 23 Dec | After Twilio is off: add an INR card, run the migration (steps 1–4 above), send a test message, check `currency=INR` with a GET | Miras + Claude |
| 31 Dec | Hard deadline | |

Leave a week before 31 Dec for Meta support delays and the holidays.

## Sources

- <https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing>
- <https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing/change-billing-currency>
- <https://www.twilio.com/docs/whatsapp/key-concepts>
- <https://montymobile.com/blogs/whatsapp-business-api-pricing-in-india-inr-rates-gst-and-the-2026-currency-migration-deadline/>
- <https://logiclaunch.in/blog/whatsapp-inr-billing-deadline-31-december-2026-india>
- <https://chatmaxima.com/blog/whatsapp-api-pricing-january-2027/>
