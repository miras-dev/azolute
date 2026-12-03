#!/usr/bin/env python3
"""Reel versions (1080x1920 motion text) of the three December 2026 carousels.

Writes one HTML page per reel to a folder OUTSIDE the repo (every .html in
the repo deploys). Each page holds its timeline and a render(t) function;
render_reel.mjs steps it frame by frame and encodes an MP4 with ffmpeg.

Timing: each voiceover line gets words / (165/60) seconds, the same rule as
the ig-reel skill's beats.py, so a voiceover read at ~165 wpm lines up.
Lines over 4 s get two on-screen cards (beats.py: "change what is on screen
inside it").

Safe zone (ig-reel): text between y=230 and y=1440, right 230 px clear.

Usage: python3 scripts/carousels/build_dec2026_reels.py <html-out-dir>
       (also writes <html-out-dir>/<slug>/timeline.md for the notes)
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_dec2026 import BG, CARD, TEXT, MUTED, VIOLET, SOFT  # noqa: E402

WPM = 165
WORD_RE = re.compile(r"[A-Za-z0-9$%'’-]+")  # beats.py tokenizer
TAIL = 0.5  # seconds held after the last line before the loop

SRC = "Installs: skills.sh, 3 Dec 2026"


def secs(line):
    return len(WORD_RE.findall(re.sub(r"(?<=\d),(?=\d)", "", line))) / (WPM / 60)


# Each beat: (voiceover line, [card, card?]). A card is a dict:
#   t: headline HTML (6 words or fewer), x: optional extra HTML under it, s: font size, src: show the source line
def chip(label, on=False):
    return f'<span class="chip{" on" if on else ""}">{label}</span>'


def date(m, d):
    return f'<div class="date"><span class="m">{m}</span><span class="d">{d}</span></div>'


def toggle(label, note):
    return f'<div class="toggle"><div class="tt">{label}<small>{note}</small></div><div class="sw"></div></div>'


REELS = {
    "claude-skills-most-installed": ("Claude skills", [
        ("Don't skip this Claude skill: 1.2M installs.",
         [dict(t='<span class="a">1.2M</span> installs. One Claude skill.', s=128, src=True)]),
        ("It's called frontend-design.", [dict(t='<span class="a">frontend&#8209;design</span>', s=90, src=True)]),
        ("Anthropic made it so Claude's pages stop looking like a template.",
         [dict(t="Pages that don't look templated", src=True)]),
        ("Brief it properly.", [dict(t="Brief it properly")]),
        ("Say the subject, who it's for, and what the page must do.",
         [dict(t='Subject. <span class="a">Audience.</span>'), dict(t='The page&rsquo;s <span class="a">one job.</span>')]),
        ("Number two: skill-creator.", [dict(t='#2 <span class="a">skill&#8209;creator</span>', src=True)]),
        ("It has over 450,000 installs, and it builds new skills for you.",
         [dict(t='<span class="a">450,000+</span> installs', src=True), dict(t="It builds your own skills")]),
        ("Then four file skills.", [dict(t='+ <span class="a">4</span> file skills')]),
        ("PowerPoint, PDF, Word and Excel are already built into the Claude app.",
         [dict(t="PowerPoint, PDF, Word, Excel", s=88),
          dict(t='Built into the <span class="a">Claude app</span>')]),
        ("Switch on file creation.",
         [dict(t="Switch on file creation", x=toggle("Code execution and file creation", "Settings &rsaquo; Capabilities"))]),
        ("Save this so you don't skip it again.", [dict(cta=True)]),
    ]),
    "make-your-own-claude-skill": ("How to · skill-creator", [
        ("Stop pasting the same prompt into Claude.",
         [dict(t='Stop pasting the <span class="a">same prompt</span>', s=124)]),
        ("Make it a skill.", [dict(t='Make it a <span class="a">skill</span>')]),
        ("Claude'll open it by itself every time that task comes up.",
         [dict(t="Claude loads it by itself")]),
        ("1: pick one.", [dict(t='<span class="a">1</span> &middot; Pick one task')]),
        ("It's the task you keep explaining, plus what good looks like.",
         [dict(t="The one you keep explaining"), dict(t='+ what <span class="a">good</span> looks like')]),
        ("2: flip switches.", [dict(t='<span class="a">2</span> &middot; Flip two switches')]),
        ("File creation in Settings, then skill-creator in your list of skills.",
         [dict(t="Settings", x=toggle("Code execution and file creation", "Settings &rsaquo; Capabilities")),
          dict(t="Skills", x=toggle("skill-creator", "Customize &rsaquo; Skills"))]),
        ("3: type this.", [dict(t='<span class="a">3</span> &middot; Type this')]),
        ("Use skill-creator to make a skill for my client recaps.",
         [dict(t="", x='<div class="bubble">Use skill-creator to make a skill for my client recaps.</div>')]),
        ("4: test it.", [dict(t='<span class="a">4</span> &middot; Test it')]),
        ("Run it on 2 real requests, then fix whatever's wrong.",
         [dict(t='<span class="a">2</span> real requests. Fix. Rerun.')]),
        ("5: upload it.", [dict(t='<span class="a">5</span> &middot; Upload it')]),
        ("Ask for a ZIP and upload it under Customize, Skills.",
         [dict(t="Ask for a ZIP", x='<div class="path">' + chip("Customize") + '<span class="arrow">&rsaquo;</span>'
               + chip("Skills") + '<span class="arrow">&rsaquo;</span>' + chip("Upload a skill", True) + "</div>")]),
        ("Save this, and you'll stop pasting that prompt.", [dict(cta=True)]),
    ]),
    "claude-this-week-dec-2026": ("This week in Claude", [
        ("Claude Design's old site closes December 14.",
         [dict(t='claude.ai/design closes <span class="a">Dec 14</span>', s=112, x=date("DEC", "14"))]),
        ("Move your projects before then.", [dict(t="Move your projects first")]),
        ("Claude Design now lives inside Claude itself, and it's on every plan.",
         [dict(t='Now inside <span class="a">Claude</span>'), dict(t="On every plan")]),
        ("Open each project.", [dict(t="Open each project")]),
        ("Choose Move to Claude, or grab the ZIP if you don't see it.",
         [dict(t="Option 1", x='<div class="path">' + chip("Move to Claude", True) + "</div>"),
          dict(t="Or", x='<div class="path">' + chip("Download ZIP") + "</div>")]),
        ("Chats won't come along.", [dict(t="Chats don&rsquo;t move")]),
        ("Comments don't either, and a move to Claude can't be undone.",
         [dict(t="Comments don&rsquo;t either"), dict(t='Moves <span class="a">can&rsquo;t</span> be undone')]),
        ("One more date: December 8.", [dict(t="One more date", x=date("DEC", "8"))]),
        ("Sonnet 4.6 leaves the menu.",
         [dict(t='Sonnet 4.6 leaves the menu', x='<p class="note">Free, Pro, Max and Ultra</p>')]),
        ("If an old chat doesn't switch by itself, pick Sonnet 5.5.",
         [dict(t="Chat didn&rsquo;t switch?"), dict(t='Pick <span class="a">Sonnet 5.5</span>')]),
        ("Save this before December 14.", [dict(cta=True)]),
    ]),
}

CSS = f"""
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@600;700&family=Inter:wght@400;500&display=swap');
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{ width: 1080px; height: 1920px; background: {BG}; overflow: hidden; }}
body {{ font-family: 'Inter', sans-serif; color: {TEXT}; -webkit-font-smoothing: antialiased; }}
.label {{ position: absolute; left: 110px; top: 250px; font-size: 30px; font-weight: 500; letter-spacing: .14em; text-transform: uppercase; color: {SOFT}; }}
.brand {{ position: absolute; left: 110px; top: 300px; font-size: 30px; font-weight: 500; color: {MUTED}; }}
.src {{ position: absolute; left: 110px; top: 1140px; font-size: 30px; color: {MUTED}; }}
.card {{ position: absolute; left: 110px; width: 740px; top: 430px; height: 700px; display: flex; flex-direction: column; justify-content: center; }}
.card h1 {{ font-family: 'Space Grotesk', sans-serif; font-weight: 700; letter-spacing: -0.02em; line-height: 1.02; }}
.a {{ color: {SOFT}; }}
.x {{ margin-top: 44px; }}
.cap {{ position: absolute; left: 110px; width: 740px; top: 1180px; height: 240px; display: flex; align-items: flex-end; }}
.cap span {{ background: {CARD}; border-radius: 22px; padding: 22px 28px; font-size: 40px; line-height: 1.32; font-weight: 500; }}
.ring {{ position: absolute; border-radius: 50%; border: 3px solid {VIOLET}; }}
.dot {{ position: absolute; width: 46px; height: 46px; border-radius: 50%; background: {VIOLET}; }}
.bar {{ position: absolute; left: 110px; top: 360px; height: 6px; border-radius: 3px; background: {VIOLET}; }}
.bartrack {{ position: absolute; left: 110px; top: 360px; width: 740px; height: 6px; border-radius: 3px; background: {CARD}; }}
.chip {{ display: inline-block; background: {BG}; border: 3px solid rgba(167,139,250,.5); border-radius: 20px; padding: 16px 28px; font-size: 44px; font-weight: 500; }}
.chip.on {{ background: {VIOLET}; border-color: {VIOLET}; }}
.path {{ display: flex; flex-wrap: wrap; gap: 16px; align-items: center; }}
.arrow {{ color: {SOFT}; font-size: 44px; }}
.date {{ display: inline-flex; flex-direction: column; align-items: center; justify-content: center; width: 250px; height: 250px; border-radius: 36px; background: {CARD}; border: 3px solid {VIOLET}; }}
.date .m {{ font-size: 34px; letter-spacing: .16em; color: {SOFT}; font-weight: 500; }}
.date .d {{ font-family: 'Space Grotesk'; font-weight: 700; font-size: 120px; line-height: 1; margin-top: 6px; }}
.toggle {{ display: flex; justify-content: space-between; align-items: center; gap: 30px; background: {CARD}; border-radius: 28px; padding: 32px 36px; }}
.toggle .tt {{ font-size: 40px; line-height: 1.25; }}
.toggle .tt small {{ display: block; font-size: 32px; color: {MUTED}; margin-top: 6px; }}
.sw {{ flex: none; width: 116px; height: 64px; border-radius: 999px; background: {VIOLET}; position: relative; }}
.sw::after {{ content: ''; position: absolute; right: 8px; top: 8px; width: 48px; height: 48px; border-radius: 50%; background: {TEXT}; }}
.bubble {{ background: {VIOLET}; border-radius: 34px 34px 10px 34px; padding: 40px 44px; font-size: 54px; line-height: 1.3; font-weight: 500; }}
.note {{ font-size: 40px; color: {MUTED}; }}
.cta h1 {{ font-size: 150px; }}
.cta p {{ margin-top: 40px; font-family: 'Space Grotesk'; font-weight: 600; font-size: 64px; line-height: 1.15; }}
"""

BOOKMARK = (f'<svg width="120" height="150" viewBox="0 0 120 150" style="margin-bottom:50px">'
            f'<path d="M14 10 h92 a4 4 0 0 1 4 4 v126 l-50 -32 l-50 32 v-126 a4 4 0 0 1 4 -4 z" '
            f'fill="none" stroke="{VIOLET}" stroke-width="10" stroke-linejoin="round"/></svg>')

JS = r"""
const ease = (x) => 1 - Math.pow(1 - Math.min(Math.max(x, 0), 1), 3);
function render(t) {
  // one card visible at a time; it slides up and fades in over 0.28 s (the hook is already in place at t=0)
  let cur = 0;
  CARDS.forEach((c, i) => { if (t >= c.t0) cur = i; });
  CARDS.forEach((c, i) => {
    const el = document.getElementById('c' + i);
    if (i !== cur) { el.style.opacity = 0; return; }
    const k = i === 0 ? 1 : ease((t - c.t0) / 0.28);
    el.style.opacity = k;
    el.style.transform = `translateY(${(1 - k) * 46}px)`;
  });
  let line = 0;
  LINES.forEach((l, i) => { if (t >= l.t0) line = i; });
  LINES.forEach((l, i) => { document.getElementById('l' + i).style.opacity = i === line && !l.cta ? 1 : 0; });
  document.getElementById('src').style.opacity = CARDS[cur].src ? 1 : 0;
  // background motion: the ring turns and the dot orbits all the time, so no frame is static
  // the dot slides along the big ring's top-left arc only (centre 1050,160, radius 360), clear of the text area
  const th = (235 + 45 * Math.sin(t * 0.8)) * Math.PI / 180;
  const dot = document.getElementById('dot');
  dot.style.left = (1050 + 360 * Math.cos(th) - 23) + 'px';
  dot.style.top = (160 + 360 * Math.sin(th) - 23) + 'px';
  document.getElementById('ring2').style.transform = `scale(${1 + 0.05 * Math.sin(t * 2.2)})`;
  document.getElementById('bar').style.width = (740 * Math.min(t / TOTAL, 1)) + 'px';
}
"""


def build(slug, label, beats):
    cards, lines, clock = [], [], 0.0
    for text, cs in beats:
        d = secs(text)
        lines.append(dict(t0=round(clock, 3), text=text, cta=any(c.get("cta") for c in cs), dur=round(d, 2)))
        for j, c in enumerate(cs):
            cards.append(dict(c, t0=round(clock + d * j / len(cs), 3)))
        clock += d
    total = clock + TAIL

    card_html = ""
    for i, c in enumerate(cards):
        if c.get("cta"):
            inner = (f'<div class="cta">{BOOKMARK}<h1>Save this</h1>'
                     f'<p>Follow <span class="a">@azolute.ai</span><br>for daily AI tips</p></div>')
        else:
            h = f'<h1 style="font-size:{c.get("s", 100)}px">{c["t"]}</h1>' if c.get("t") else ""
            inner = h + (f'<div class="x">{c["x"]}</div>' if c.get("x") else "")
        card_html += f'<div class="card" id="c{i}" style="opacity:0">{inner}</div>'
    cap_html = "".join(f'<div class="cap" id="l{i}" style="opacity:0"><span>{l["text"]}</span></div>'
                       for i, l in enumerate(lines))
    # typographic apostrophes in the visible text only; this markup uses double-quoted attributes
    card_html, cap_html = (h.replace("'", "’") for h in (card_html, cap_html))
    meta = dict(cards=[dict(t0=c["t0"], src=bool(c.get("src"))) for c in cards], lines=lines, total=total)
    page = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div class="ring" style="width:720px;height:720px;right:-330px;top:-200px;opacity:.5"></div>
<div class="ring" id="ring2" style="width:430px;height:430px;right:-185px;top:-55px;opacity:.3"></div>
<div class="dot" id="dot"></div>
<div class="ring" style="width:640px;height:640px;left:-360px;bottom:-330px;opacity:.35"></div>
<div class="label">{label}</div><div class="brand">azolute.one</div>
<div class="bartrack"></div><div class="bar" id="bar"></div>
{card_html}{cap_html}<div class="src" id="src" style="opacity:0">{SRC}</div>
<script>const CARDS={json.dumps(meta["cards"])};const LINES={json.dumps(lines)};const TOTAL={total:.3f};{JS}
render(0);</script></body></html>"""
    return page, meta, cards


def main():
    out = sys.argv[1]
    for slug, (label, beats) in REELS.items():
        page, meta, cards = build(slug, label, beats)
        d = os.path.join(out, slug)
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "reel.html"), "w") as f:
            f.write(page)
        # timing table for the notes
        rows = []
        ci = 0
        for l in meta["lines"]:
            these = [c for c in cards if l["t0"] <= c["t0"] < l["t0"] + l["dur"] - 1e-6]
            on = " / ".join("Save this · Follow @azolute.ai for daily AI tips" if c.get("cta") else
                            re.sub(r"<[^>]+>", "", c.get("t") or "(chat bubble mock-up)")
                            .replace("&rsquo;", "'").replace("&middot;", "·").replace("&#8209;", "-")
                            for c in these)
            rows.append(f"| {l['t0']:.1f}s | {l['dur']:.1f}s | {l['text']} | {on} |")
            ci += len(these)
        with open(os.path.join(d, "timeline.md"), "w") as f:
            f.write("| Starts | Length | Voiceover / caption | On-screen card(s) |\n|---|---|---|---|\n" + "\n".join(rows) + "\n")
        print(slug, f"{meta['total']:.1f}s", len(cards), "cards")


if __name__ == "__main__":
    main()
