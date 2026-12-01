# AVV for Booking Desk clients: short design

Date: 2026-12-01. Status: **approved by Miras, 2026-12-01.** December list
item 9 (`docs/december-2026.md`).

## Why

German venue owners check legal hygiene before price: a provider that runs
automations on their guests' data is a processor and needs a data processing
agreement (AVV, Art. 28 GDPR). The founding café's agreement is due by
29 January 2027; the German page promises an AVV "mit allen Diensten, die wir
nutzen".

## Goals, non-goals, anti-goals

- Goals: a German AVV template for Booking Desk clients with Appendix 1
  (technical and organisational measures, as actually built) and Appendix 2
  (sub-processors); a one-page English summary for Miras; a Word copy for the
  lawyer.
- Non-goals: the main service contract (terms, prices, liability); the
  privacy page; legal advice.
- Anti-goals: measures or services the system doesn't really have or use; a
  document that looks final before the lawyer's check.

## Design (approved calls)

- German only for the binding text; English summary separate.
- Blanks `[[…]]` for what isn't known: parties, the mail provider, two-step
  login on n8n, retention period (proposed: 12 months after the last message),
  backup details.
- Meta in two variants, because number ownership is undecided: A, the venue
  owns its WhatsApp account (Meta is the venue's own processor); B, messages go
  from Azolute's number (Meta is Azolute's sub-processor).
- Access from India: its own section, for the lawyer (third-country transfer).
- Draft marking on every page until the lawyer's written OK.
- Files: `docs/legal/avv-booking-desk-de.md` (source),
  `docs/legal/avv-booking-desk-de.docx` (for the lawyer, made with pandoc),
  `docs/legal/avv-summary-en.md`.
