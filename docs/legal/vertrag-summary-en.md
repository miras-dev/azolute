# Booking Desk agreement, founding-client addendum and direct-debit mandate: English summary for Miras

The binding texts are German and are **drafts** for the lawyer:

| File (in `docs/legal/`) | What it is | Pages |
|---|---|---|
| `dienstleistungsvertrag-buchungsdesk-de.md` / `.docx` | The service agreement for the Booking Desk: the standard contract for every venue | 5 |
| `gruendungskunden-zusatz-de.md` / `.docx` | The one-time addendum for the founding client | 2 |
| `sepa-lastschriftmandat-de.md` / `.docx` | The direct-debit mandate the venue signs | 1 |
| `avv-booking-desk-de.md` / `.docx` | The data processing agreement (Appendix 1 of the service agreement); summary in `avv-summary-en.md` | 9 |

No client name or private deal terms are in these files (project rule). Fill
the café's details into **your own copy outside the repo**.

## The service agreement, section by section

| § | In short |
|---|---|
| 1 | What the venue gets: website bookings on WhatsApp with one-tap Confirm / Decline (nothing confirmed without the tap), the guest told on WhatsApp with the "automatic assistant" note, guests' replies passed on, monitoring, setup and support. Missed-call text-back and the daily report are included and come "expected from March 2027". No promise of results. Extra locations +50%. |
| 2 | Setup: what it covers; live once the venue approves the test; aim of about two weeks. |
| 3 | What the venue does: a contact person and the numbers allowed to tap; the WhatsApp account (version A or B); the booking form with the WhatsApp opt-in line; its own privacy page; decides on requests itself; no marketing through the desk. |
| 4 | Money: €199 a month, €990 setup, net. Monthly in advance by SEPA direct debit, 2 days' notice of each debit. Meta's fees: paid by the venue directly (A) or passed on at cost (B). 15% off for a year paid ahead. Price changes only on 1 Jan and 1 Jul with six weeks' notice and a right to cancel. Statutory late interest plus €40; service may pause after 30 days' default and 7 days' warning. |
| 5 | Three-month minimum from go-live, then cancel to the end of any month with 14 days' notice (my proposal), in writing (email is enough). Data export on request. |
| 6 | Careful operation, no promised uptime. Meta outages or rule changes aren't your fault; if they make the desk impossible, either side can cancel with 14 days' notice and prepaid fees come back. |
| 7 | The venue is the data controller; the AVV is attached and wins on data protection. |
| 8 | Guests are always told an automatic assistant (later: an AI) is writing; the venue can't ask to drop that. |
| 9 | The venue's data is the venue's; your automations stay yours. |
| 10 | Liability: unlimited for intent, gross negligence and injury; for slight negligence only for essential duties, limited to foreseeable damage, with a proposed cap of twelve months' fees. |
| 11–12 | Confidentiality; the venue is named as a reference only with written consent; written form, German law, place of jurisdiction to fill. |

## The founding-client addendum

- **€149 a month for twelve months, no setup fee**, from the start date; then the
  price list, with a reminder six weeks ahead. Minimum term and cancelling stay
  as in the main agreement.
- **Case study and naming:** one 30-minute conversation and the booking numbers
  (no guest data published). Permission to name the café, with logo, approved
  photos and quotes, on your websites, in offers and on LinkedIn. You show the
  café the case study before publishing. The café can withdraw the naming for
  the future; you remove it within 14 days. **This is the permission the German
  page is waiting for** to name the café.
- **Three introductions** within six months, to venue owners who have told the
  café they agree to be contacted. That agreement is what makes your call
  lawful in Germany.
- **Monthly 15-minute feedback call** for the first three months.
- **Google review: asked for, never a condition.** A review given in return for
  a benefit breaks Google's rules, so the rate does not depend on it.
- **If the café drops the case study before it's published, or doesn't make the
  introductions despite a reminder:** you may end the special rate with four
  weeks' notice (no setup fee charged afterwards), and the café may cancel at
  the same time. **Your decision:** keep this, or let the rate run twelve
  months whatever happens.

## Before the lawyer sees them: what you fill in or decide

1. Your full name and address (from the Gewerbe registration), and the café's.
2. The VAT line in § 4 (from the Steuerberater).
3. WhatsApp version **A or B** in § 3 and § 4 (December item 3), the same as
   in the AVV.
4. The notice period in § 5 (14 days proposed) and the liability cap in § 10
   (check it against the liability insurance you buy).
5. The addendum's start date, the six-month window for introductions, and the
   decision on § 5 above.
6. Check that the addendum matches what you actually agreed with the café.

## Direct debit: two things to set up first

1. **A creditor identifier** (Gläubiger-Identifikationsnummer) from the
   Bundesbank: free, online, needs a German bank account. Start here:
   <https://www.bundesbank.de/de/aufgaben/unbarer-zahlungsverkehr/serviceangebot/sepa/glaeubiger-identifikationsnummer>
2. **Your bank's agreement to collect direct debits** (ask the business
   account's support for "Lastschrifteinzug / Inkassovereinbarung"). Not every
   online bank offers it; services such as GoCardless do it for a fee.

If neither is ready by 1 February, invoice the founding client for a bank
transfer and move to direct debit later; § 4 (3) then needs one sentence
changed.

## Making the Word copies again after edits

```bash
bash docs/legal/build-docx.sh
```
