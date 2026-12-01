# AVV for Booking Desk clients: English summary for Miras

The binding text is German: `docs/legal/avv-booking-desk-de.md` (Word copy for
the lawyer: `docs/legal/avv-booking-desk-de.docx`). It's a **draft**: a German
lawyer checks it before the first client signs (the founding café, by
29 January 2027). Design: `docs/superpowers/specs/2026-12-01-avv-booking-desk-design.md`.

## What it says, section by section

| § | In short |
|---|---|
| 1 | You run the Booking Desk (and, if booked, the Content add-on) for the venue under the main contract, and process personal data on its behalf. Lasts as long as the main contract. |
| 2 | Purpose, the data (guests: name, phone, WhatsApp name, booking details, message text, delivery status; owner/staff: name, phone, decisions) and who it concerns. The Content add-on handles no guest data. |
| 3 | You act only on the venue's instructions (the contracts, plus anything it sends in writing). You flag an instruction you think is unlawful. |
| 4 | Confidentiality; today only you process the data. |
| 5 | Security measures in Appendix 1; you may improve them, never weaken them. |
| 6 | The venue approves the services in Appendix 2. You announce a new one 30 days ahead; the venue can object and, failing agreement, cancel. |
| 7–8 | You help with guests' requests (access, correction, deletion) and with the venue's security, breach and impact-assessment duties. |
| 9 | You report a data breach to the venue without delay, aiming for **24 hours**. |
| 10 | Deletion: during the contract after a period still to fix (proposed **12 months after a number's last message**); after the contract, an export on request, then deletion within **30 days**. |
| 11 | You provide evidence on request; the venue may audit with 14 days' notice, mainly by documents. |
| 12 | Data is stored in the EU. **Access from India** is a transfer outside the EU and is left for the lawyer to settle. |
| 13–14 | Liability per Art. 82 GDPR and the main contract; written form, German law, place of jurisdiction to fill. |

**Appendix 1** describes the system as it really works: HTTPS everywhere,
the café's taps signed, alerts without message text, every message logged,
keys only in n8n, nothing to AI services from guests.

**Appendix 2** lists Hostinger (n8n, Germany once confirmed), the email
provider, and Meta in two versions: **A**, the venue owns its WhatsApp
account (Meta works for the venue directly, not on your list), or **B**, guest
messages go from the Azolute number (Meta is on your list). Anthropic, Google
(Gemini) and Instagram publishing apply to the Content add-on only.

## What you fill in or decide before the lawyer sees it

1. Your full name and address (from the Gewerbe registration).
2. Which email service sends the alerts (the n8n "SMTP account" credential).
3. Whether n8n's login has two-step verification. If not, switch it on first:
   n8n → your avatar → **Settings → Personal → Two-factor authentication**.
4. Hostinger's backup settings: hPanel → **VPS → Backups** (how often, how
   long kept).
5. The deletion period in § 10 (12 months is my proposal).
6. Meta variant A or B (the number-ownership decision, December item 3).

## What the lawyer should look at closely

- § 12 and the access from India (which basis, which extra measures).
- § 10 and backups (is overwriting old backups enough as "deletion"?).
- The Meta variants and the US transfers (Data Privacy Framework).
- The 24-hour breach report and 30-day objection period (market practice?).
- Whether the main contract (terms, liability) needs to exist first; this
  AVV refers to it.

## Making the Word copy again after edits

```bash
cd docs/legal && sed 's/^\\newpage$/```{=openxml}\n<w:p><w:r><w:br w:type="page"\/><\/w:r><\/w:p>\n```/' avv-booking-desk-de.md | pandoc -f markdown -o avv-booking-desk-de.docx
```
