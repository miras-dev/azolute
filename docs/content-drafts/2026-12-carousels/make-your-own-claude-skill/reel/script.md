# Reel: make-your-own-claude-skill (draft, not published)

`reel.mp4`: 1080×1920, 30 fps, H.264, 35.8 s, a silent AAC track. Motion text in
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
| 83.2 STRONG | Negative Command (#1) | Stop pasting the same prompt into Claude. Make it a skill. | Stop pasting the same prompt | chosen (86.8 with the first draft's second line, "Save it as a skill instead.") |
| 45.8 WEAK | If This, Then Watch (#9) | If you paste the same prompt into Claude every week, these five steps fix it. | - |  |
| 44.2 WEAK | The Steal (#8) | Steal this one line that turns your repeat prompt into a Claude skill. | - |  |

## Voiceover script (one line per beat)

```
Stop pasting the same prompt into Claude.
Make it a skill.
Claude'll open it by itself every time that task comes up.
1: pick one.
It's the task you keep explaining, plus what good looks like.
2: flip switches.
File creation in Settings, then skill-creator in your list of skills.
3: type this.
Use skill-creator to make a skill for my client recaps.
4: test it.
Run it on 2 real requests, then fix whatever's wrong.
5: upload it.
Ask for a ZIP and upload it under Customize, Skills.
Save this, and you'll stop pasting that prompt.
```

- Timing (beats.py, target 35 s): No flags at a 35 s target. The last line repeats words from the hook, so the replay loops cleanly.
- Humanizer (ig-human detect.py, first draft -> this script): 40.8 FLAGGED -> 75.6 PASS.
  These are local checks, not any public AI detector.

## On screen, with timings

| Starts | Length | Voiceover / caption | On-screen card(s) |
|---|---|---|---|
| 0.0s | 2.5s | Stop pasting the same prompt into Claude. | Stop pasting the same prompt / Make it a skill |
| 2.5s | 1.4s | Make it a skill. | Make it a skill |
| 4.0s | 4.0s | Claude'll open it by itself every time that task comes up. | Claude loads it by itself |
| 8.0s | 1.1s | 1: pick one. | 1 · Pick one task |
| 9.1s | 4.0s | It's the task you keep explaining, plus what good looks like. | The one you keep explaining / + what good looks like |
| 13.1s | 1.1s | 2: flip switches. | 2 · Flip two switches |
| 14.2s | 4.0s | File creation in Settings, then skill-creator in your list of skills. | Settings / Skills |
| 18.2s | 1.1s | 3: type this. | 3 · Type this |
| 19.3s | 3.6s | Use skill-creator to make a skill for my client recaps. | (chat bubble mock-up) / 4 · Test it |
| 22.9s | 1.1s | 4: test it. | 4 · Test it |
| 24.0s | 3.6s | Run it on 2 real requests, then fix whatever's wrong. | 2 real requests. Fix. Rerun. / 5 · Upload it |
| 27.6s | 1.1s | 5: upload it. | 5 · Upload it |
| 28.7s | 3.6s | Ask for a ZIP and upload it under Customize, Skills. | Ask for a ZIP / Save this · Follow @azolute.ai for daily AI tips |
| 32.4s | 2.9s | Save this, and you'll stop pasting that prompt. | Save this · Follow @azolute.ai for daily AI tips |

