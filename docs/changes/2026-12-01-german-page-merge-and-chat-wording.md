# 1 Dec 2026: German page merged; the chat no longer called the product

## German page merged to `main` (still off the live site)

The branch `claude/modest-carson-h77yr8` (24 Nov) was merged into `main`. It
brings the German Booking Desk page (`de/index.html`), the draft Impressum and
privacy pages, the call-back form (`js/rueckruf-form.js`), self-hosted fonts,
`css/de.css`, the tests in `tests/`, the n8n export
`docs/n8n/azolute-rueckruf-de.json` (workflow not published), the launch
checklist `docs/de-launch-checklist.md`, the December list
`docs/december-2026.md`, Miras's guide `docs/your-steps.md`, the pause of
app.azolute.one and the switch of the Content Engine's image model to
`gemini-3.1-flash-lite-image`.

Nothing German goes live: `deploy.yml` excludes `de/*` from the HTML upload
and the pages are `noindex`. The fonts, `css/de.css` and `js/rueckruf-form.js`
are uploaded with the other assets but only the `de/` pages use them; the new
`callbackForm` key in `js/site-config.js` is only read there.

Conflicts: `docs/azolute-business-plan.md` and `docs/azolute-ecosystem-offer.md`
(the image-model paragraph). Kept the new model, which was switched live in
n8n on 24 Nov, with `main`'s newer Veo "Fast or Lite" and reel wording.

Tests: `node --test tests/*.test.mjs`, 18 pass.

Is the page ready? Built and tested, but not launchable before late January:
19 placeholders in the Impressum and privacy page, the EU server move, the
Meta template, the AVV, the VAT line and a lawyer's check come first
(`docs/de-launch-checklist.md`).

## The site chat is not the product

Miras: a chatbot is only one of the products, and a very small part; stop
labelling it as the product.

- `js/chat-widget.js`: the caption next to the chat button was "This
  assistant is the product. Yours would know your business."; it is now
  "Questions about Azolute? Ask here." The line under the chat box is now
  "Prefer a person? Email miras@azolute.one". The greeting no longer says
  "the same kind we install for clients"; it says "Hi, I'm Azolute's AI
  assistant. Ask me about the Booking Desk, prices or how we work."
  The six pages that load the widget now use `?v=20261201-caption`.
- n8n "Azolute Site Chat" (`BNbSX6whgbJNrmA7`): the opening of the
  instructions called the bot "a working demo ... the same kind of assistant
  Azolute installs for its clients" and told it to say so. It now says it is a
  small assistant for questions about Azolute and must never present itself as
  the product. Published 1 Dec; `docs/n8n/azolute-site-chat.json` refreshed.
  Live test ("What is this chat? Is this what you sell?") answered that it is
  a small assistant, not the product, and pointed to the Booking Desk.
- Left as they are: the contact form's "same intake automation we install for
  clients" lines (about the intake automation, not the chat) and the AI
  Chatbot Integration block on `services.html` (already a scoped custom
  project).
