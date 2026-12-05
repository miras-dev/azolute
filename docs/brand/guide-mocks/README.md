# Post and story designs from the brand guidelines (5 Dec 2026)

Reference for Azolute's Instagram posts, stories and reels in the Autopilot
brand. These are the mock-ups on the guidelines deck's "Social Media" and "App
and Messages" slides (the deck is a Claude artifact in Miras's account:
https://claude.ai/artifact/M8KPe8qS23h9TdbFW6RL14#slide-32). The brand itself is
described in `docs/changes/2026-12-05-autopilot-brand-and-website.md`.

> **Font change, 5 Dec 2026 (afternoon):** Miras replaced Panchang with
> **Sora** (Google Fonts, SIL Open Font License) for headings and the logo's
> wordmark: `docs/changes/2026-12-05-sora-font-and-wordmark.md`. These mock-ups
> still show Panchang; read "Panchang" below as "Sora" (Bold for hooks,
> SemiBold or Medium for subheads). Sora is narrower, so hooks can be larger.

| File | What it shows |
|---|---|
| `post1-cover-on-the-horizon.png` | Cover post (1080×1350): Sky above the horizon at 62 %, Ground below. Label in Inter Semibold capitals at the top left, the hook in Panchang Bold above the line, a one-line promise in Inter (#C9C3E8) below it, the white one-colour symbol with @azolute.ai at the bottom left, "Swipe →" at the bottom right. |
| `post2-tip-on-night.png` | Tip post (1080×1350) on Night #0B0B12: label in Glow, the colour symbol at the top right, one idea in Panchang Bold, a short explanation in Inter (#B9B9C9), a hairline, a save prompt, the footer. |
| `post3-product-on-sky.png` | Product post (1080×1350) on Sky: the WhatsApp approval card (Approve / Edit / Skip) on Night at the top, the line in Panchang Bold at the bottom, the footer. |
| `story-on-the-horizon.png` | Story (1080×1920) with the horizon: label, the post's hook above the line, a white "See the post" pill below it, the footer. |
| `chat-approval-in-whatsapp.png` | How the approval message looks in WhatsApp ("App and Messages" slide), for reference. |
| `home-app-icon.png` | The app icon (just the A, no scale) on a phone home screen, for reference. |

## The rules they follow

- **Colours:** Sky `#8050F0`, Ground `#24194F`, Night `#0B0B12`, Glow `#A78BFA`,
  Cloud `#FFFFFF`. Soft text on Ground `#C9C3E8`, on Night `#B9B9C9`.
- **Type:** Panchang Bold for the hook (Medium for subheads), Inter for
  everything else; labels in Inter Semibold capitals with wide tracking.
  Panchang is wide: short hooks in sentence case, at most about four words a line.
- **Horizon:** on covers and stories the line sits at 62 % of the height: the
  headline above it, details and actions below it.
- **Logo:** on Sky and Ground the symbol is one colour, white (the colour
  symbol would vanish there); the colour symbol only on Night. No gradients or
  shadows on the logo, never retype the wordmark. Logo files: `img/brand/`.
- **Margins:** 40 px of 540 (80 px at 1080) on posts, 44 px on stories.

## Their HTML (exact sizes and positions)

Each was rendered with Playwright at 540 px wide and `deviceScaleFactor: 2`.
`PANCHANG_BOLD_FILE` and `PANCHANG_MEDIUM_FILE` stand for Panchang-Bold and
Panchang-Medium from Fontshare's download (the font files are not in this repo:
their licence forbids publishing them, see the change log above). Inter came from
Google Fonts. Don't save these as `.html` files in the repo: every `.html` file
is uploaded to the live website.

### Cover post

```html
<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
@font-face { font-family: 'Panchang'; src: url('PANCHANG_BOLD_FILE'); font-weight: 700; }
@font-face { font-family: 'Panchang'; src: url('PANCHANG_MEDIUM_FILE'); font-weight: 500; }
* { margin: 0; padding: 0; box-sizing: border-box; }
html, body { background: transparent; }
.P { font-family: 'Panchang', sans-serif; font-weight: 700; }
.PM { font-family: 'Panchang', sans-serif; font-weight: 500; }
.I, body { font-family: 'Inter', sans-serif; }
.abs { position: absolute; }
</style></head><body><div style="width:540px;height:675px;position:relative;overflow:hidden"><div class="abs" style="left:0;top:0;width:540px;height:675px;background:#24194F"></div><div class="abs" style="left:0;top:0;width:540px;height:418px;background:#8050F0"></div>
<p class="abs" style="left:40px;top:40px;font-size:15px;font-weight:600;letter-spacing:0.12em;color:rgba(255,255,255,0.85)">CLAUDE TOOLS</p>
<p class="P abs" style="left:40px;bottom:287px;width:460px;font-size:46px;line-height:1.08;color:#fff">Prompt, project or skill?</p>
<p class="abs" style="left:40px;top:448px;width:460px;font-size:21px;line-height:1.4;color:#C9C3E8">Which one to use, in 30 seconds.</p>
<div class="abs" style="left:40px;bottom:36px;display:flex;align-items:center;gap:10px"><span style="display:inline-block;line-height:0;"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="28" height="28" role="img" aria-label="Azolute"><title>Azolute</title><path fill="#FFFFFF" fill-rule="evenodd" d="M0 50 A50 50 0 1 1 100 50 A50 50 0 1 1 0 50 Z M5 50 A45 45 0 1 0 95 50 A45 45 0 1 0 5 50 Z"/><path fill="#FFFFFF" fill-rule="evenodd" d="M1.461 62 A50 50 0 0 0 98.539 62 Z M29.799 62 L24.95 74 L33.794 74 L38.643 62 Z M70.201 62 L75.05 74 L66.206 74 L61.357 62 Z"/><path fill="#FFFFFF" d="M13.1 46.75 H86.9 A1.1 1.1 0 0 1 88 47.85 V52.15 A1.1 1.1 0 0 1 86.9 53.25 H13.1 A1.1 1.1 0 0 1 12 52.15 V47.85 A1.1 1.1 0 0 1 13.1 46.75 Z M29.799 62 L50 12 L70.201 62 L61.357 62 L50 33.89 L38.643 62 Z"/></svg></span><span style="font-size:16px;font-weight:600;color:#fff">@azolute.ai</span></div><p class="abs" style="right:40px;bottom:40px;font-size:16px;font-weight:600;color:#fff">Swipe →</p></div></body></html>
```

### Tip post on Night

```html
<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
@font-face { font-family: 'Panchang'; src: url('PANCHANG_BOLD_FILE'); font-weight: 700; }
@font-face { font-family: 'Panchang'; src: url('PANCHANG_MEDIUM_FILE'); font-weight: 500; }
* { margin: 0; padding: 0; box-sizing: border-box; }
html, body { background: transparent; }
.P { font-family: 'Panchang', sans-serif; font-weight: 700; }
.PM { font-family: 'Panchang', sans-serif; font-weight: 500; }
.I, body { font-family: 'Inter', sans-serif; }
.abs { position: absolute; }
</style></head><body><div style="width:540px;height:675px;position:relative;overflow:hidden;background:#0B0B12">
<p class="abs" style="left:40px;top:44px;font-size:15px;font-weight:600;letter-spacing:0.12em;color:#A78BFA">TIP 01</p>
<div class="abs" style="right:40px;top:36px"><span style="display:inline-block;line-height:0;"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="40" height="40" role="img" aria-label="Azolute"><title>Azolute</title><circle cx="50" cy="50" r="50" fill="#24194F"/><path fill="#8050F0" d="M1.461 62 A50 50 0 1 1 98.539 62 Z"/><path fill="#FFFFFF" d="M13.1 46.75 H86.9 A1.1 1.1 0 0 1 88 47.85 V52.15 A1.1 1.1 0 0 1 86.9 53.25 H13.1 A1.1 1.1 0 0 1 12 52.15 V47.85 A1.1 1.1 0 0 1 13.1 46.75 Z M24.95 74 L50 12 L75.05 74 L66.206 74 L50 33.89 L33.794 74 Z"/></svg></span></div>
<p class="P abs" style="left:40px;top:120px;width:460px;font-size:40px;line-height:1.12;color:#fff">Write it once as a skill. Use it every day.</p>
<p class="abs" style="left:40px;top:330px;width:440px;font-size:19px;line-height:1.45;color:#B9B9C9">A skill is a set of instructions Claude loads only when a task needs it.</p>
<div class="abs" style="left:40px;right:40px;top:418px;height:2px;background:#2A2A3E"></div>
<p class="abs" style="left:40px;top:446px;font-size:17px;color:#B9B9C9">Save this for your next project.</p>
<div class="abs" style="left:40px;bottom:36px;display:flex;align-items:center;gap:10px"><span style="display:inline-block;line-height:0;"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="28" height="28" role="img" aria-label="Azolute"><title>Azolute</title><path fill="#FFFFFF" fill-rule="evenodd" d="M0 50 A50 50 0 1 1 100 50 A50 50 0 1 1 0 50 Z M5 50 A45 45 0 1 0 95 50 A45 45 0 1 0 5 50 Z"/><path fill="#FFFFFF" fill-rule="evenodd" d="M1.461 62 A50 50 0 0 0 98.539 62 Z M29.799 62 L24.95 74 L33.794 74 L38.643 62 Z M70.201 62 L75.05 74 L66.206 74 L61.357 62 Z"/><path fill="#FFFFFF" d="M13.1 46.75 H86.9 A1.1 1.1 0 0 1 88 47.85 V52.15 A1.1 1.1 0 0 1 86.9 53.25 H13.1 A1.1 1.1 0 0 1 12 52.15 V47.85 A1.1 1.1 0 0 1 13.1 46.75 Z M29.799 62 L50 12 L70.201 62 L61.357 62 L50 33.89 L38.643 62 Z"/></svg></span><span style="font-size:16px;font-weight:600;color:#fff">@azolute.ai</span></div></div></body></html>
```

### Product post on Sky

```html
<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
@font-face { font-family: 'Panchang'; src: url('PANCHANG_BOLD_FILE'); font-weight: 700; }
@font-face { font-family: 'Panchang'; src: url('PANCHANG_MEDIUM_FILE'); font-weight: 500; }
* { margin: 0; padding: 0; box-sizing: border-box; }
html, body { background: transparent; }
.P { font-family: 'Panchang', sans-serif; font-weight: 700; }
.PM { font-family: 'Panchang', sans-serif; font-weight: 500; }
.I, body { font-family: 'Inter', sans-serif; }
.abs { position: absolute; }
</style></head><body><div style="width:540px;height:675px;position:relative;overflow:hidden;background:#8050F0">
<div class="abs" style="left:40px;right:40px;top:56px"><div style="background:#0B0B12;border-radius:22px;padding:20px 20px 18px;display:flex;flex-direction:column;gap:10px;box-shadow:0 18px 40px rgba(11,11,18,0.35)"><div style="display:flex;align-items:center;gap:10px"><span style="display:inline-block;line-height:0;border-radius:6px;overflow:hidden"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="28" height="28" role="img" aria-label="Azolute app icon"><title>Azolute app icon</title><rect width="100" height="100" fill="#24194F"/><rect width="100" height="62" fill="#8050F0"/><path fill="#FFFFFF" d="M13.1 46.75 H86.9 A1.1 1.1 0 0 1 88 47.85 V52.15 A1.1 1.1 0 0 1 86.9 53.25 H13.1 A1.1 1.1 0 0 1 12 52.15 V47.85 A1.1 1.1 0 0 1 13.1 46.75 Z M24.95 74 L50 12 L75.05 74 L66.206 74 L50 33.89 L33.794 74 Z"/></svg></span><span style="font-size:12px;font-weight:600;letter-spacing:0.1em;color:#C9C9D6">AZOLUTE</span><span style="font-size:12px;color:#8A8AA0;margin-left:auto">now</span></div><p style="font-size:17px;font-weight:600;color:#fff">Post ready: “Prompt, project or skill?”</p><p style="font-size:14px;line-height:1.4;color:#B9B9C9">Approve and it goes out at 10:00.</p><div style="display:flex;gap:8px;margin-top:2px"><span style="flex:1;text-align:center;font-size:14px;font-weight:600;color:#fff;background:#8050F0;border-radius:10px;padding:9px 0">Approve</span><span style="flex:1;text-align:center;font-size:14px;font-weight:600;color:#fff;background:rgba(255,255,255,0.1);border-radius:10px;padding:9px 0">Edit</span><span style="flex:1;text-align:center;font-size:14px;font-weight:600;color:#fff;background:rgba(255,255,255,0.1);border-radius:10px;padding:9px 0">Skip</span></div></div></div>
<p class="P abs" style="left:40px;bottom:96px;width:460px;font-size:44px;line-height:1.08;color:#fff">You approve.<br>We post.</p>
<div class="abs" style="left:40px;bottom:36px;display:flex;align-items:center;gap:10px"><span style="display:inline-block;line-height:0;"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="28" height="28" role="img" aria-label="Azolute"><title>Azolute</title><path fill="#FFFFFF" fill-rule="evenodd" d="M0 50 A50 50 0 1 1 100 50 A50 50 0 1 1 0 50 Z M5 50 A45 45 0 1 0 95 50 A45 45 0 1 0 5 50 Z"/><path fill="#FFFFFF" fill-rule="evenodd" d="M1.461 62 A50 50 0 0 0 98.539 62 Z M29.799 62 L24.95 74 L33.794 74 L38.643 62 Z M70.201 62 L75.05 74 L66.206 74 L61.357 62 Z"/><path fill="#FFFFFF" d="M13.1 46.75 H86.9 A1.1 1.1 0 0 1 88 47.85 V52.15 A1.1 1.1 0 0 1 86.9 53.25 H13.1 A1.1 1.1 0 0 1 12 52.15 V47.85 A1.1 1.1 0 0 1 13.1 46.75 Z M29.799 62 L50 12 L70.201 62 L61.357 62 L50 33.89 L38.643 62 Z"/></svg></span><span style="font-size:16px;font-weight:600;color:#fff">@azolute.ai</span></div></div></body></html>
```

### Story

```html
<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
@font-face { font-family: 'Panchang'; src: url('PANCHANG_BOLD_FILE'); font-weight: 700; }
@font-face { font-family: 'Panchang'; src: url('PANCHANG_MEDIUM_FILE'); font-weight: 500; }
* { margin: 0; padding: 0; box-sizing: border-box; }
html, body { background: transparent; }
.P { font-family: 'Panchang', sans-serif; font-weight: 700; }
.PM { font-family: 'Panchang', sans-serif; font-weight: 500; }
.I, body { font-family: 'Inter', sans-serif; }
.abs { position: absolute; }
</style></head><body><div style="width:540px;height:960px;position:relative;overflow:hidden"><div class="abs" style="left:0;top:0;width:540px;height:960px;background:#24194F"></div><div class="abs" style="left:0;top:0;width:540px;height:595px;background:#8050F0"></div>
<p class="abs" style="left:44px;top:72px;font-size:16px;font-weight:600;letter-spacing:0.12em;color:rgba(255,255,255,0.85)">NEW POST</p>
<p class="P abs" style="left:44px;bottom:405px;width:452px;font-size:52px;line-height:1.08;color:#fff">Prompt, project or skill?</p>
<span class="abs" style="left:44px;top:643px;font-size:20px;font-weight:600;color:#0B0B12;background:#fff;border-radius:999px;padding:14px 26px">See the post</span>
<div class="abs" style="left:44px;bottom:56px;display:flex;align-items:center;gap:10px"><span style="display:inline-block;line-height:0;"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="30" height="30" role="img" aria-label="Azolute"><title>Azolute</title><path fill="#FFFFFF" fill-rule="evenodd" d="M0 50 A50 50 0 1 1 100 50 A50 50 0 1 1 0 50 Z M5 50 A45 45 0 1 0 95 50 A45 45 0 1 0 5 50 Z"/><path fill="#FFFFFF" fill-rule="evenodd" d="M1.461 62 A50 50 0 0 0 98.539 62 Z M29.799 62 L24.95 74 L33.794 74 L38.643 62 Z M70.201 62 L75.05 74 L66.206 74 L61.357 62 Z"/><path fill="#FFFFFF" d="M13.1 46.75 H86.9 A1.1 1.1 0 0 1 88 47.85 V52.15 A1.1 1.1 0 0 1 86.9 53.25 H13.1 A1.1 1.1 0 0 1 12 52.15 V47.85 A1.1 1.1 0 0 1 13.1 46.75 Z M29.799 62 L50 12 L70.201 62 L61.357 62 L50 33.89 L38.643 62 Z"/></svg></span><span style="font-size:17px;font-weight:600;color:#fff">@azolute.ai</span></div></div></body></html>
```
