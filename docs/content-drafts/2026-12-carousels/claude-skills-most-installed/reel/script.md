# Reel: claude-skills-most-installed (draft, not published)

`reel.mp4`: 1080×1920, 30 fps, H.264, 29.6 s, a silent AAC track. Motion text in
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
| 83.2 STRONG | Negative Command (#1) | Don't skip this Claude skill: 1.2M installs. | 1.2M installs. One Claude skill. | chosen |
| 81.6 STRONG | The Statistic, reworded | Your Claude can't design like this without one skill. 1.2M installs. | - | not used: "can't design like this" overclaims |
| 94.8 STRONG | Negative Command | Stop asking Claude for slides without these six skills. | - | rejected: not true (pptx is built into the app, and only one of the six is about slides) |

## Voiceover script (one line per beat)

```
Don't skip this Claude skill: 1.2M installs.
It's called frontend-design.
Anthropic made it so Claude's pages stop looking like a template.
Brief it properly.
Say the subject, who it's for, and what the page must do.
Number two: skill-creator.
It has over 450,000 installs, and it builds new skills for you.
Then four file skills.
PowerPoint, PDF, Word and Excel are already built into the Claude app.
Switch on file creation.
Save this so you don't skip it again.
```

- Timing (beats.py, target 30 s): Beats 5, 7 and 9 run 4.4 s each; each gets two on-screen cards (beats.py's own fix: change what is on screen inside the line). The last line repeats words from the hook, so the replay loops cleanly.
- Humanizer (ig-human detect.py, first draft -> this script): 46.0 FLAGGED -> 78.9 PASS.
  These are local checks, not any public AI detector.

## On screen, with timings

| Starts | Length | Voiceover / caption | On-screen card(s) |
|---|---|---|---|
| 0.0s | 2.9s | Don't skip this Claude skill: 1.2M installs. | 1.2M installs. One Claude skill. / frontend-design |
| 2.9s | 1.1s | It's called frontend-design. | frontend-design |
| 4.0s | 4.0s | Anthropic made it so Claude's pages stop looking like a template. | Pages that don't look templated |
| 8.0s | 1.1s | Brief it properly. | Brief it properly |
| 9.1s | 4.4s | Say the subject, who it's for, and what the page must do. | Subject. Audience. / The page's one job. |
| 13.5s | 1.1s | Number two: skill-creator. | #2 skill-creator |
| 14.5s | 4.4s | It has over 450,000 installs, and it builds new skills for you. | 450,000+ installs / It builds your own skills |
| 18.9s | 1.4s | Then four file skills. | + 4 file skills |
| 20.4s | 4.4s | PowerPoint, PDF, Word and Excel are already built into the Claude app. | PowerPoint, PDF, Word, Excel / Built into the Claude app |
| 24.7s | 1.4s | Switch on file creation. | Switch on file creation |
| 26.2s | 2.9s | Save this so you don't skip it again. | Save this · Follow @azolute.ai for daily AI tips |

