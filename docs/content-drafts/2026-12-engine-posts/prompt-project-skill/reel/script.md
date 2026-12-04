# Reel: prompt-project-skill (for review, not published)

`reel.mp4`: 1080×1920, 30 fps, H.264, 36.5 s, a silent AAC track. It has the same
look and motion as the three 4 Dec reels (`scripts/carousels/build_engine_reel.py`
reuses `build_dec2026_reels.py`). Captions are burned in. `cover.jpg` is the hook
frame, for the reel cover.

**Sound:** post it from the Instagram app and add a track from Instagram's audio
library there (the API can't add library music). Or record the voiceover below
at about 165 words a minute; the captions are timed to that pace.

It goes with the post sent through the engine on 4 Dec (`azolute-20261204-60y3ee`).
The topic is the same, but the hook is different, so the reel doesn't repeat the post.

## Hooks (ig-reel hookscore.py)

| Score | Spoken line | Note |
|---|---|---|
| 83.2 STRONG | Don't make a Claude project for this. Make it a skill. | chosen; "this" is answered in beat 3 (the Friday recap) |
| 80.2 STRONG | Stop retyping the same instructions into Claude. | too close to the 4 Dec "Stop pasting the same prompt" reel |
| 76.4 STRONG | Prompt, project or skill? Pick wrong and you'll retype it every week. | |
| 39.2 WEAK | Prompt, project or skill? One question decides. | the post's headline; weak as a spoken hook |

## Voiceover script (one line per beat)

```
Don't make a Claude project for this.
Make it a skill.
Your Friday client recap: same 4 headings, a new client every single week.
Ask: what do I repeat?
Once? Prompt.
6 weeks on one topic, like a thesis or a launch? Project.
Same method, any topic? Skill.
It's a SKILL.md file Claude opens by itself when a task matches, so no more pasting.
Project: what you know. Skill: how you work.
One warning, though.
Skills can run code, so I only add ones I've read, like Anthropic's own on GitHub.
Save this before you make another project.
```

- Timing (beats.py, target 35 s): 36.0 s, on target. The last line repeats "make … project" from the hook, so the replay loops.
- Humanizer (ig-human detect.py): script 62.3 REVIEW → 86.6 PASS; caption 79.8 PASS
  (both scored with "SKILL.md" as one word, because the dot otherwise counts as a sentence end).
  These are local checks, not any public AI detector.

## On screen, with timings

| Starts | Length | Voiceover / caption | On-screen card(s) |
|---|---|---|---|
| 0.0s | 2.5s | Don't make a Claude project for this. | Don't make a project for this / Make it a skill |
| 2.5s | 1.4s | Make it a skill. | Make it a skill |
| 4.0s | 4.7s | Your Friday client recap: same 4 headings, a new client every single week. | Your Friday client recap / Same 4 headings. New client. / What do I repeat? |
| 8.7s | 1.8s | Ask: what do I repeat? | What do I repeat? / Once? |
| 10.5s | 0.7s | Once? Prompt. | Once? / 6 weeks, one topic |
| 11.3s | 4.4s | 6 weeks on one topic, like a thesis or a launch? Project. | 6 weeks, one topic / A thesis. A launch. |
| 15.6s | 1.8s | Same method, any topic? Skill. | Same method, any topic? / One file |
| 17.5s | 6.2s | It's a SKILL.md file Claude opens by itself when a task matches, so no more pasting. | One file / Claude opens it by itself / No more pasting |
| 23.6s | 2.9s | Project: what you know. Skill: how you work. | Project: what you know.Skill: how you work. / One warning |
| 26.5s | 1.1s | One warning, though. | One warning |
| 27.6s | 5.8s | Skills can run code, so I only add ones I've read, like Anthropic's own on GitHub. | Skills can run code / Add only ones you've read / Save this · Follow @azolute.ai for daily AI tips |
| 33.5s | 2.5s | Save this before you make another project. | Save this · Follow @azolute.ai for daily AI tips |
