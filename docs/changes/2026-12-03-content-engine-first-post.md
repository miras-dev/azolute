# 3 Dec 2026: the Content Engine's first post

## What happened

- **Pictures:** Gemini kept answering "too many requests" (HTTP 429) while
  the key's project was on the free tier, which allows 0 pictures with
  `gemini-3.1-flash-lite-image`. After Miras's projects all showed **Tier 1**
  in AI Studio, the next draft drew its picture in 2.7 s.
- **Preview not delivered:** Meta accepted the `content_review` template, then
  refused delivery with **131049** ("healthy ecosystem engagement"): Meta's
  per-person limit on **Marketing** templates, common for Indian numbers. So
  Meta treats `content_review` as Marketing on the test account too.
- **Workaround that worked:** Miras sent "Hi" to the test number. The Hub
  logged it and routed it to Owner Replies (inbound path proven). A new
  preview sent inside the 24-hour window was delivered; Miras tapped Approve;
  the post went live: https://www.instagram.com/p/Dgf8pSyG9cU/ (Instagram id
  `18093933344697686`).
- The undelivered draft `azolute-20261203-1t9827` was set to `skipped`; two
  drafts from the 429 period stay `preview_failed`.
- **Plan Post published** (daily 10:00 Berlin). Tomorrow's 10:00 run falls
  inside the window Miras's tap opened (until about 21:05 on 4 Dec).

## What's next

1. **Preview delivery that doesn't depend on luck:** inside the 24-hour window
   send the preview as a normal interactive message (image + Approve / Edit /
   Skip buttons; no template, no marketing limit, free); outside it, fall back
   to a template reworded to pass as Utility. Check `content_review`'s
   category in WhatsApp Manager.
2. **Stories:** switch on the story path after a post is approved (Story
   Picture is built, not yet published).
3. A prospective content-only client (details and terms kept out of git)
   waits on the one-day demo's result.
