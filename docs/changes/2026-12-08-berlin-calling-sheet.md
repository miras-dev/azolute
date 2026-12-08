# 8 Dec 2026: Berlin calling sheet for a caller working for Azolute

Miras found a salesperson (a friend) who will phone the Berlin leads on
Azolute's behalf. The October lead tracker was rebuilt for that, in the
forward-deployed-engineer direction of 7 Dec (`docs/azolute-direction-fde.md`
on its branch): the caller sells only the **free revenue check** with Michu,
never a website, a price or a promised result.

## What was made

A new Google Sheet in Miras's Drive, **"Azolute Berlin calling sheet"**
(the original "Berlin-Lead-Tracker" is unchanged):

- **Leads**: the eight October leads, with a new Status list (New, No
  answer, Call back, Check booked, Check done, Proposal sent, Won, Lost),
  "Checks booked" in place of "Interested" in the counters, a revenue angle
  per lead, what each one uses online today, and a link to each call sheet.
- **How to call**: who Azolute is, what the caller sells, a five-minute call
  flow, general questions, answers to common objections, the German rules
  (UWG § 7: calls only where plausibly welcome, no cold email or WhatsApp),
  and what to log after each call.
- **One tab per business** (the two branches of one restaurant share a tab):
  quick facts pulled from the Leads tab by formula, "Where they are now",
  "Where they could be" by revenue lever (getting found, converting, spending
  more, coming back, leaks), a tailored opener, questions with a yellow
  answer column, the pitch, the ask, objections, an "After the call" block
  and sources.

The online facts come from a web search on 8 Dec 2026 using search snippets
only (the session couldn't open the pages), so each tab says to check them
before calling. Several October notes were wrong: most leads already have a
website, online booking or an online shop, so the pitch moved from "build a
website" to direct orders and bookings, regulars coming back, and less
commission to platforms. Two leads share a phone number and may have one
owner; the sheet tells the caller to ask.

## Connector limits found

- The Google Sheets connector could **read** the original sheet but every
  write was refused ("Permission denied"), although Miras owns it and Drive
  reports `canEdit: true`. It also couldn't read a copy made through the
  Drive connector.
- What worked: build the workbook as an .xlsx (openpyxl) and upload it with
  Drive `create_file`, which converts it to a Google Sheet. Formulas,
  dropdowns, conditional colours and links between tabs survived. The Sheets
  connector may not be able to edit this new file either; later changes may
  need the same rebuild-and-upload route, or a manual edit.
- A stray full copy, "Berlin-Lead-Tracker (calling)", was created in Drive
  while testing; it can be deleted.

## Still to do

- Share the new sheet with the caller (editor access, so he can fill in the
  yellow cells).
- Fill in the caller's name in the openers (`[your name]`).
- Check each lead's website and Google listing before the first call.
