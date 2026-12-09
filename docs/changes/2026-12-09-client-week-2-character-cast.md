# 9 Dec 2026: client week 2, a recurring cartoon cast, and an n8n Image Studio

Second session on the first content client (see
`2026-12-09-first-content-client-kickoff.md`). Miras sent the client's ImmerseMe
promo video (a 6-second 3D-cartoon clip: a hotel host puts a VR headset on a
boy while his mother watches) and asked for week 2 with AI pictures in that
style, and the same characters in every post from now on, on Instagram and LinkedIn.

## What was done

- **The cast.** From one video frame, Gemini made a character sheet:
  - **Layla**, the ImmerseMe host (black suit, gold badge)
  - **Omar**, 8 (curly hair, red t-shirt)
  - **Mariam**, Omar's mum (beige hijab and abaya)
  - the black ImmerseMe kiosk

  The names are suggestions for the client to change. Every later picture is
  generated with that sheet as the reference, so faces and outfits stay the same.
  The prompts always say "no text, letters or logos": AI-drawn text is garbled,
  so all words go in the HTML layer.
- **Week 2 posts**, in the Corvanta look from week 1:
  1. Meet Layla, Omar and Mariam (5 slides)
  2. Hotels: "Long check-in queue? Omar didn't notice." (6 slides)
  3. Play centres: "A new attraction. No VR arena needed." (6 slides)

  Each post has a story and a caption. The four-week calendar moved along by
  one: "How it works" is now week 3, and "Birthday packages" became one row of
  the play-centre post.
- **`build_client_post.py` takes pictures.** A cover, point, cta or story can add
  `img` (a path relative to posts.json) and `img_pos`.
  - A cover with a picture is full-bleed, with the hook over a shaded bottom.
  - A point or cta shows the picture in a rounded frame above the text (`img_h`),
    and a point can use `kicker` instead of the big number.
  - A story frames the picture above the hook.

  Ask for scenes with the characters in the top 55% of the frame, or the hook
  covers them (the first hotel picture had to be redone for this).
- **Review page updated**: a "The characters" section with the cast sheet, a
  Week 2 section and the new calendar.
  https://azolute.one/clients/corvanta-instagram-plan.html (images `?v=20261209d`).

## n8n: Content Engine · Image Studio (manual only)

Workflow `WigfOyX7Ae8WhLvN`. **Never publish it.** Claude runs it from the n8n MCP
with `execute_workflow` in manual mode, trigger "Studio In":

```
{ action: "generate" | "models", model: "gemini-3-pro-image", aspect: "4:5",
  key: "client-w3-scene", prompt: "...", refs: [{ media_key }] or [{ mime, b64 }] }
```

- **How it works.** It calls the Gemini API with the stored "Google Gemini(PaLM) Api
  account" credential. The picture goes into the `content_media` data table
  (post_id `studio`), and the Media Server serves it at
  `/webhook/content-media?f=<key>.jpg`; curl fetches it from there.
- **References.** A reference picture is easiest stored once in `content_media`:
  pass it as `{media_key}`, so large base64 never goes through a tool call again.
  Only one stored ref per call.
- **Stored references:**
  - `corvanta-ref-frame0.jpg`: the video frame
  - `corvanta-cast-sheet-v1.jpg`: **the character sheet to use for every new picture of this cast**
- **Models.** `action: "models"` lists the image models. On 9 Dec they included
  gemini-3-pro-image (Nano Banana Pro, used here), gemini-3.1-flash-image and
  gemini-nano-banana-3. A picture takes about a minute and comes back at 928x1152 for 4:5.

The client's brand JSON, posts JSON and generated pictures are kept outside the
repo (scratchpad). Only the rendered slides on the review page are committed.

## Next

- Client feedback on weeks 1 and 2, the cast and the names.
- The open questions on the page still stand: which account, the approver's
  WhatsApp number, where leads go, real footage, and Arabic.
- Week 3: How it works (Layla sets up a venue), Car dealerships, Physio and rehab.
  Use the same sheet as the reference.
- LinkedIn: the same pictures in 4:5 slides, exported as PDF document posts.
