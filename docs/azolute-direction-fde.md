# Azolute's direction: the forward-deployed engineer for owner-run businesses

Draft, 7 December 2026, from Miras's direction in chat. **Not yet adopted:**
the strategy of 24 Nov 2026 (`docs/changes/2026-11-24-strategy-and-pricing.md`),
the price cards, the website and the build order still follow the older plan
until Miras confirms this one. What's still open is listed at the end.

## What Miras said

- Azolute should work like a **forward-deployed engineer (FDE)**: go into a
  business, find what would grow its revenue, build it, and keep it running.
  Not one category waiting for that same category to ask.
- **Revenue, not utilities.** Booking confirmations are useful, but owners can
  live without them and won't pay much for them. Owners pay to keep the
  business going and to earn more. Customer retention for cafés (profiles from
  billing records, offers sized to spend) is one example, not the whole
  company.

## The picture in one sentence

**Azolute is the engineer an owner-run business can't afford to hire full-time:
we find where the business is losing money, build the system that wins it
back, run it for the owner, and show the money it brought in every month.**

The Autopilot brand already says this: the business runs itself, the owner
stays the captain and approves with one tap, and Azolute is the engineer.

## The revenue equation: one way of seeing every business

Every owner-run business earns roughly:

> **revenue = customers who find you × share who buy × spend per visit × how often they come back**

and loses some of it through **leaks**: missed calls, unanswered messages,
no-shows, quotes never followed up.

Each of these is a lever we can build a system for. That is what makes the
FDE model general: we're not selling a café product or a salon product, we
find the weakest lever in this business's equation and fix it.

| Lever | What we build (examples) | Café | Salon or clinic* | Shop or online store | Coach, tutor or service firm |
|---|---|---|---|---|---|
| **Get found** | Content engine, Google profile and reviews, website | Daily posts, review requests | Before/after posts | Product posts | Expert posts |
| **Convert** | Answer every enquiry fast, follow-ups, booking or quote flow | Bookings you approve | Online booking | Product questions answered on WhatsApp | Quote and lead follow-up in minutes |
| **Spend more** | Upsells, bundles, VIP tiers | Pairing offers, set menus | Add-on treatments | Cross-sell after purchase | Upgrade packages |
| **Come back** | Customer profiles, win-back, birthdays, loyalty, rebooking | Win-back by spend | "Time for your next cut" | Repeat-purchase reminders | Renewal and re-enrolment |
| **Plug leaks** | Missed-call text-back, reminders, no-show control | No-show reminders | Appointment reminders | Abandoned-cart messages | Missed-call text-back |

\* The research advises against medical and dental work in Germany (Doctolib
and others bundle these tools), and health data brings extra rules in India
from May 2027. Salons, clinics and trades are crowded in Germany. These cells
are examples of the method, not markets chosen.

The café retention idea is the "come back" row for cafés.

## How we work: five steps for every client

1. **Revenue check (the way in).** A short look at the business: how
   customers arrive, buy and return, where money leaks, and what data the
   owner already has (billing system, WhatsApp, Instagram, bookings). The
   output is one page with **one number** ("about 40 regulars a month stop
   coming; bringing back a quarter of them is worth about ₹X") and one
   proposed play. This is the FDE's embed, made short enough for a small
   business.
2. **Agree one play.** One system, one target number, one fixed price in
   writing (the deal rules from 24 Nov stay: quote from the cards, concede
   scope, never price).
3. **Deploy in about two weeks** on our shared stack (below), wired into the
   tools the owner already uses.
4. **Run it and prove it.** The owner approves on WhatsApp with one tap; every
   offer and message is tracked; a monthly report shows customers won back and
   money brought in. (Vendasta's study, quoted in the research: regular
   proof-of-performance reports raised client retention by 38%.)
5. **Add the next play.** When the first one works, the revenue check points to
   the next weakest lever. The research says one product keeps ~30% of clients
   after two years and four products keep ~80%; a second module per client
   matters as much as new clients.

## The shared stack: why this isn't a custom-dev agency

An FDE is only profitable when every deployment reuses the same platform.
Without it, Azolute becomes an agency that rebuilds everything for every
client, and the 35–52 hours a month of delivery time run out after a handful
of clients. Every play sits on five layers:

| Layer | What it does | Built today? |
|---|---|---|
| **1. Capture** | Gets customers and their activity in: WhatsApp, website forms, table or counter QR, bills on WhatsApp, imports from billing systems (Petpooja, Foodics), Shopify, booking tools | Partly: WhatsApp Hub, website booking form |
| **2. Customer ledger** | One record per customer: contact, consent, visits, spend, what they bought, last seen, group (new, regular, VIP, slipping, lost) | **No: the main thing to build** |
| **3. Plays** | Reusable automations: win-back, birthday, first-visit thank-you, review request, missed-call text-back, follow-up, rebooking, content | Partly: Content Engine, booking flow |
| **4. Owner loop** | Everything goes to the owner on WhatsApp first: Approve, Edit, Skip | **Yes**: the core of the Booking Desk and Content Engine |
| **5. Proof** | Codes and tracking on every offer, a monthly revenue report | **No: build with the ledger** |

What's built so far fits: the WhatsApp Hub is capture plus the owner loop; the
Content Engine is a "get found" play; the Booking Desk is capture and
"convert". What's missing is the ledger and the proof, and those are what turn
utilities into revenue.

**The rule for building:** a play is built custom the first time, cleaned up
into a template the second time, and from the third client on it's a product
with a fixed price. The play library grows from real client work, not
guesses.

## Wide offer, narrow message

The FDE offer can be wide, but the marketing can't be. An owner needs to
recognise themselves in the first line, or they never call. The research
quotes Vendasta: specialists in one vertical kept clients 34% better.

- **Company line (wide):** "We build and run the systems that bring your
  customers back and your revenue up. You approve everything with one tap."
- **Showcase (narrow, one or two at a time):** cafés and restaurants first,
  because the content, the Booking Desk and Miras's network are already there.
  Pick the second showcase from the first non-café clients who actually pay.
- **Entry offer (same for everyone):** the revenue check.
- **Content:** each post shows one problem from one kind of business and the
  system that fixed it. Over time the feed shows the range without losing the
  focus of each post.

## Pricing shape (to decide)

- **Revenue check:** free at first (it's the sales call), later paid and
  credited against the setup fee.
- **Each play:** one-time setup plus a monthly fee, from the market cards
  (India, Gulf, Germany).
- **Performance pricing** (a share of tracked revenue): only once tracking is
  proven with a few clients. Arguments over attribution can sour a
  relationship, so fixed fees plus a monthly proof report come first.

## What changes if this is adopted

1. **Build order:** the customer ledger and proof report come first (they
   were planned for 2028), with café retention as the first play on them.
   Missed-call text-back and the daily report move behind them or become plays
   on the same ledger.
2. **Offer and price cards:** from three fixed packages (Booking Desk, Phone,
   Content) to "revenue check + plays", with the existing packages becoming
   plays.
3. **Website and brochure:** the message moves from bookings and Instagram to
   revenue and customers coming back, built features still marked
   honestly as available or planned.
4. **Content:** problem-and-solution posts across business types, cafés
   first.
5. **Docs:** `docs/azolute-ecosystem-offer.md`, `docs/azolute-business-plan.md`,
   `docs/azolute-sales-playbook.md` and the strategy notes, once Miras confirms.

## Open questions for Miras

- Which two or three kinds of business, besides cafés, does your network
  actually reach in India and the Gulf? That picks the second showcase.
- Which billing systems do those businesses use? That decides the first
  capture integrations.
- Is the revenue check free or paid?
- Does Germany stay the main market for 2027 (the research), or do India and
  the Gulf lead (the direction since 1 Dec)?
