# Reel: claude-this-week-dec-2026 (draft, not published)

`reel.mp4`: 1080×1920, 30 fps, H.264, 30.7 s, a silent AAC track. Motion text in
the carousel's brand, captions burned in (most people watch muted first),
no faces. `cover.jpg` is the hook frame, for the reel cover.

**Sound:** the video is silent on purpose. Either add a track from
Instagram's own audio library when you post (licensed there), or record
the voiceover below at about 165 words a minute; the captions are timed to
that pace, so a voiceover lines up with them.

Facts are the carousel's (`../notes.md`, all checked 3 Dec 2026).

## Hooks (scored with the ig-reel skill's hookscore.py)

| Score | Formula | Spoken line | On screen | Note |
|---|---|---|---|---|
| 79.4 STRONG | The Deadline (#18) | Claude Design's old site closes December 14. Move your projects before then. | claude.ai/design closes Dec 14 | chosen (split over beats 1 and 2 so the first beat stays under 3 s) |
| 49.2 WEAK | The Statistic / numbers | Two Claude deadlines land this month, December 8 and December 14. | - |  |
| 40.2 WEAK | The Callout (as a question) | Do you use Claude Design or Sonnet 4.6? You have until December 8 for one of them. | - |  |

## Voiceover script (one line per beat)

```
Claude Design's old site closes December 14.
Move your projects before then.
Claude Design now lives inside Claude itself, and it's on every plan.
Open each project.
Choose Move to Claude, or grab the ZIP if you don't see it.
Chats won't come along.
Comments don't either, and a move to Claude can't be undone.
One more date: December 8.
Sonnet 4.6 leaves the menu.
If an old chat doesn't switch by itself, pick Sonnet 5.5.
Save this before December 14.
```

- Timing (beats.py, target 30 s): Beats 3, 5 and 10 run 4.4-4.7 s; each gets two on-screen cards. The last line repeats words from the hook, so the replay loops cleanly.
- Humanizer (ig-human detect.py, first draft -> this script): 49.6 FLAGGED -> 73.7 PASS.
  These are local checks, not any public AI detector.

## On screen, with timings

| Starts | Length | Voiceover / caption | On-screen card(s) |
|---|---|---|---|
| 0.0s | 2.5s | Claude Design's old site closes December 14. | claude.ai/design closes Dec 14 / Move your projects first |
| 2.5s | 1.8s | Move your projects before then. | Move your projects first / Now inside Claude |
| 4.4s | 4.4s | Claude Design now lives inside Claude itself, and it's on every plan. | Now inside Claude / On every plan |
| 8.7s | 1.1s | Open each project. | Open each project |
| 9.8s | 4.7s | Choose Move to Claude, or grab the ZIP if you don't see it. | Option 1 / Or / Chats don't move |
| 14.5s | 1.4s | Chats won't come along. | Chats don't move |
| 16.0s | 4.0s | Comments don't either, and a move to Claude can't be undone. | Comments don't either / Moves can't be undone |
| 20.0s | 1.8s | One more date: December 8. | One more date / Sonnet 4.6 leaves the menu |
| 21.8s | 2.2s | Sonnet 4.6 leaves the menu. | Sonnet 4.6 leaves the menu |
| 24.0s | 4.4s | If an old chat doesn't switch by itself, pick Sonnet 5.5. | Chat didn't switch? / Pick Sonnet 5.5 |
| 28.4s | 1.8s | Save this before December 14. | Save this · Follow @azolute.ai for daily AI tips |

