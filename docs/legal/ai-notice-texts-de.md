# German guest notices: WhatsApp templates and the booking-form text

December list item 10. Date: 1 Dec 2026. **Draft:** the lawyer checks the
wording together with the AVV and the German pages
(`docs/de-launch-checklist.md`, step 8). This is not legal advice.

## The rule behind the wording

- Guests must know they're dealing with a machine, not a person. Today the
  Booking Desk's guest messages are **fixed texts** sent automatically; no AI
  writes them. So the honest notice now is "an automatic assistant, not a
  person", and every message says the venue's team makes the decision.
- The EU AI Act's transparency duty (Art. 50) bites when an **AI system**
  talks to people, for example the planned WhatsApp AI agent answering guests
  in its own words. For that day there is a second version of the
  introduction below (version B). Switch to it in the same release as the
  agent.
- Guest messages stay **transactional**: no offers, no marketing. Anything
  promotional needs separate express consent (UWG § 7) and Meta's opt-in.
- Meta requires an **opt-in** before a business messages someone on WhatsApp.
  The booking form's line below is that opt-in.

## WhatsApp templates (German, `de`, category **Utility**)

One set for every venue: the venue's name is a variable, so the same
templates work whether the venue owns its WhatsApp account (variant A in the
AVV) or messages go from the Azolute number (variant B). Meta rules kept: no
variable at the very start or end, each variable used once, no line breaks
inside a variable.

Create them in WhatsApp Manager → **Message templates → Create** in the
account that will send them. Sample values for Meta are given for each.

### 1. `buchung_vorstellung_de`: introduction for a guest we've never messaged

**Version A (now: fixed messages)**

```
Hallo, hier schreibt der digitale Buchungsassistent von {{1}}: ein automatisches System, kein Mensch. Über Ihre Reservierung entscheidet das Team persönlich; hier bekommen Sie die Antwort dazu.
```

Sample: `{{1}}` = `Café Beispiel`.

**Version B (only once an AI agent answers guests in its own words)**: create
as a separate template, `buchung_vorstellung_ki_de`:

```
Hallo, hier schreibt der KI-Assistent von {{1}}. Ich bin ein System mit künstlicher Intelligenz, kein Mensch. Über Ihre Reservierung entscheidet das Team persönlich, und auf Wunsch übernimmt jederzeit ein Mensch.
```

English meaning (A): "Hello, this is the digital booking assistant of {{1}}:
an automatic system, not a person. The team decides on your reservation in
person; you'll get the answer here."

### 2. `buchung_bestaetigt_de`: booking confirmed

```
Ihre Reservierung bei {{1}} ist bestätigt: {{2}} Personen am {{3}}. Wir freuen uns auf Sie!
```

Samples: `Café Beispiel`, `2`, `24.12.2026 um 19:00 Uhr`.

### 3. `buchung_abgelehnt_de`: booking declined

```
Leider kann {{1}} Ihre Reservierung für {{2}} nicht annehmen. Für eine andere Zeit erreichen Sie uns telefonisch unter {{3}}. Vielen Dank für Ihr Verständnis.
```

Samples: `Café Beispiel`, `24.12.2026 um 19:00 Uhr`, `030 1234567`.

### 4. `buchung_anfrage_de`: to the venue owner, with buttons

```
Neue Reservierung: {{1}}, {{2}}, {{3}} Personen. Telefon: {{4}}. Tippen Sie auf Bestätigen, dann bekommt der Gast sofort Bescheid.
```

Samples: `Anna`, `24.12.2026 um 19:00 Uhr`, `2`, `+49 151 2345678`.
Buttons: two **Quick replies**, in this order: `Bestätigen`, `Ablehnen`.
(The button texts can be German; the hidden payload the café script sets,
e.g. `toasty:confirm:<id>`, doesn't change.)

## The booking form on the venue's website

Put this directly under the phone field, before the send button
(`[Betrieb]` = the venue's name):

> Wir schicken Ihnen die Antwort auf Ihre Anfrage per WhatsApp an diese
> Nummer. Mit dem Absenden sind Sie einverstanden, Nachrichten zu dieser
> Reservierung per WhatsApp von [Betrieb] zu erhalten. Die Nachrichten
> verschickt ein automatischer Assistent; über Ihre Reservierung entscheidet
> das Team persönlich. Mehr in der [Datenschutzerklärung](…).

English meaning: "We'll send the answer to your request by WhatsApp to this
number. By sending, you agree to receive messages about this reservation by
WhatsApp from [venue]. An automatic assistant sends the messages; the team
decides on your reservation in person."

**For the lawyer:** a separate, unticked checkbox ("Ja, ich möchte
Nachrichten zu meiner Reservierung per WhatsApp erhalten") is the stronger
opt-in. It needs a small change in the café script (no WhatsApp to the guest
without the tick), in `miras-dev/toasty`. The line above works without code
changes.

The venue's own privacy page then needs a paragraph on the booking desk
(WhatsApp, Azolute as processor, the services in the AVV's Appendix 2).

## Content add-on

- The Content Engine's pictures are flat illustrations in the brand style,
  not realistic images of people or places, so no "AI-made" label is legally
  required (Art. 50(4) concerns realistic "deepfakes").
- If a venue's posts ever use realistic AI images or video (people, dishes,
  the venue), add the line `Bild mit KI erstellt.` at the end of the caption
  and switch on Instagram's AI label when publishing by hand. Real dishes are
  shown with real photos (the offer's content guardrail).

## Where these are used, and what's still to do

| Text | Used by | To do |
|---|---|---|
| Templates 1–3 | the café script's guest messages, once guests are German-speaking | Submit to Meta in the sending account once the number-ownership decision is made (December item 3); the café script picks the template names from its Script Properties |
| Template 4 | the owner's Confirm / Decline message | Only if the owner prefers German; the English `toasty_booking_request` stays otherwise |
| Booking-form line | the venue's website | Add to the café's booking form (its website repo) |
| Version B intro | the WhatsApp AI agent | When that agent is built |
