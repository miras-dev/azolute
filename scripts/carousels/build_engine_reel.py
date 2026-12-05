#!/usr/bin/env python3
"""Reels for Claude-designed engine posts, in the Autopilot look (5 Dec 2026).

Reuses build_dec2026_reels.py for the timing rule, cards, captions, timeline.md and safe
zone, and swaps its look for the brand's (autopilot.py): Sky above the horizon at 62 % with
the cards on it, Ground below with the captions, Sora headlines, Inter captions, the white
symbol and @azolute.ai at the top. The progress bar moves on every frame, so no frame is
static. Headlines shrink to fit their card. Writes HTML OUTSIDE the repo (every .html in the
repo deploys).

Usage:
  python3 scripts/carousels/build_engine_reel.py <html-out-dir>
  node scripts/carousels/render_reel.mjs <html-out-dir> docs/content-drafts/2026-12-engine-posts
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import re  # noqa: E402
import build_dec2026_reels as R  # noqa: E402
from build_dec2026_reels import chip  # noqa: E402
from autopilot import FONTS, SKY, GROUND, NIGHT, GLOW, CLOUD, SOFT_NIGHT, brand_row  # noqa: E402

HZ = round(1920 * 0.62)  # 1190

CSS = f"""
{FONTS}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{ width: 1080px; height: 1920px; background: {GROUND}; overflow: hidden; }}
body {{ font-family: 'Inter', sans-serif; color: {CLOUD}; -webkit-font-smoothing: antialiased; }}
.sky {{ position: absolute; left: 0; top: 0; width: 1080px; height: {HZ}px; background: {SKY}; }}
.brand {{ position: absolute; left: 110px; top: 250px; }}
.brand-row {{ display: inline-flex; align-items: center; gap: 16px; }}
.label {{ position: absolute; left: 110px; top: 318px; font-size: 28px; font-weight: 600; letter-spacing: .12em; text-transform: uppercase; color: rgba(255,255,255,.85); }}
.bartrack {{ position: absolute; left: 110px; top: 384px; width: 740px; height: 6px; border-radius: 3px; background: rgba(255,255,255,.25); }}
.bar {{ position: absolute; left: 110px; top: 384px; height: 6px; border-radius: 3px; background: {CLOUD}; }}
.card {{ position: absolute; left: 110px; width: 740px; top: 430px; height: 700px; display: flex; flex-direction: column; justify-content: center; }}
.card h1 {{ font-family: 'Sora', sans-serif; font-weight: 700; letter-spacing: -0.02em; line-height: 1.04; }}
.a {{ color: {NIGHT}; }}
.x {{ margin-top: 44px; }}
.src {{ position: absolute; left: 110px; top: 1140px; font-size: 26px; color: rgba(255,255,255,.8); }}
.cap {{ position: absolute; left: 110px; width: 740px; top: 1240px; height: 190px; display: flex; align-items: flex-start; }}
.cap span {{ font-size: 40px; line-height: 1.34; font-weight: 500; color: {CLOUD}; }}
.ring, .dot {{ display: none; }}
.chip {{ display: inline-block; background: {NIGHT}; color: {CLOUD}; border-radius: 20px; padding: 16px 28px; font-size: 44px; font-weight: 600; }}
.chip.on {{ background: {CLOUD}; color: {NIGHT}; }}
.path {{ display: flex; flex-wrap: wrap; gap: 16px; align-items: center; }}
.arrow {{ color: {CLOUD}; font-size: 44px; }}
.date {{ display: inline-flex; flex-direction: column; align-items: center; justify-content: center; width: 250px; height: 250px; border-radius: 36px; background: {NIGHT}; }}
.date .m {{ font-size: 34px; letter-spacing: .16em; color: {GLOW}; font-weight: 600; }}
.date .d {{ font-family: 'Sora'; font-weight: 700; font-size: 120px; line-height: 1; margin-top: 6px; }}
.toggle {{ display: flex; justify-content: space-between; align-items: center; gap: 30px; background: {NIGHT}; border-radius: 28px; padding: 32px 36px; }}
.toggle .tt {{ font-size: 40px; line-height: 1.25; }}
.toggle .tt small {{ display: block; font-size: 32px; color: {SOFT_NIGHT}; margin-top: 6px; }}
.sw {{ flex: none; width: 116px; height: 64px; border-radius: 999px; background: {SKY}; position: relative; }}
.sw::after {{ content: ''; position: absolute; right: 8px; top: 8px; width: 48px; height: 48px; border-radius: 50%; background: {CLOUD}; }}
.bubble {{ background: {CLOUD}; color: {NIGHT}; border-radius: 34px 34px 10px 34px; padding: 40px 44px; font-size: 54px; line-height: 1.3; font-weight: 500; }}
.note {{ font-size: 40px; color: rgba(255,255,255,.85); }}
.cta h1 {{ font-size: 150px; }}
.cta p {{ margin-top: 40px; font-family: 'Sora'; font-weight: 600; font-size: 60px; line-height: 1.15; }}
"""

BOOKMARK = (f'<svg width="120" height="150" viewBox="0 0 120 150" style="margin-bottom:50px">'
            f'<path d="M14 10 h92 a4 4 0 0 1 4 4 v126 l-50 -32 l-50 32 v-126 a4 4 0 0 1 4 -4 z" '
            f'fill="none" stroke="{CLOUD}" stroke-width="10" stroke-linejoin="round"/></svg>')

JS = r"""
const ease = (x) => 1 - Math.pow(1 - Math.min(Math.max(x, 0), 1), 3);
let fitted = false;
function fitCards() {  // headlines shrink until they fit their card; runs once, after the fonts load
  document.querySelectorAll('.card').forEach((c) => {
    const h = c.querySelector('h1'); if (!h) return;
    let s = parseFloat(getComputedStyle(h).fontSize);
    while ((c.scrollHeight > c.clientHeight + 1 || h.scrollWidth > h.clientWidth + 1) && s > 48) { s -= 2; h.style.fontSize = s + 'px'; }
  });
  fitted = true;
}
function render(t) {
  if (!fitted && document.fonts.status === 'loaded') fitCards();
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
  document.getElementById('bar').style.width = (740 * Math.min(t / TOTAL, 1)) + 'px';  // moves every frame
}
"""

_build = R.build


def build(slug, label, beats):
    page, meta, cards = _build(slug, label, beats)
    page = re.sub(r'<div class="(ring|dot)"[^>]*></div>\n', "", page)
    page = page.replace("<body>\n", '<body>\n<div class="sky"></div>\n', 1)
    page = page.replace('<div class="brand">azolute.one</div>', f'<div class="brand">{brand_row(44, 30)}</div>')
    assert 'class="ring"' not in page and 'class="sky"' in page and "brand-row" in page
    return page, meta, cards

REELS = {
    # Hook: hookscore.py 83.2 STRONG (Negative Command). Script: ig-human 86.6 PASS, ~36 s at 165 wpm.
    "prompt-project-skill": ("AI basics", [
        ("Don't make a Claude project for this.",
         [dict(t='Don&rsquo;t make a <span class="a">project</span> for this', s=124)]),
        ("Make it a skill.", [dict(t='Make it a <span class="a">skill</span>')]),
        ("Your Friday client recap: same 4 headings, a new client every single week.",
         [dict(t='Your <span class="a">Friday</span> client recap'),
          dict(t='Same <span class="a">4</span> headings. New client.')]),
        ("Ask: what do I repeat?", [dict(t='What do I <span class="a">repeat?</span>', s=116)]),
        ("Once? Prompt.", [dict(t="Once?", x=chip("Prompt", True))]),
        ("6 weeks on one topic, like a thesis or a launch? Project.",
         [dict(t='<span class="a">6 weeks</span>, one topic'),
          dict(t="A thesis. A launch.", x=chip("Project", True))]),
        ("Same method, any topic? Skill.", [dict(t="Same method, any topic?", x=chip("Skill", True))]),
        ("It's a SKILL.md file Claude opens by itself when a task matches, so no more pasting.",
         [dict(t="One file", x=chip("SKILL.md", True)),
          dict(t='Claude opens it <span class="a">by itself</span>'),
          dict(t="No more pasting")]),
        ("Project: what you know. Skill: how you work.",
         [dict(t='<span class="a">Project:</span> what you know.<br><span class="a">Skill:</span> how you work.', s=88)]),
        ("One warning, though.", [dict(t="One warning")]),
        ("Skills can run code, so I only add ones I've read, like Anthropic's own on GitHub.",
         [dict(t='Skills can <span class="a">run code</span>'),
          dict(t='Add only ones <span class="a">you&rsquo;ve read</span>')]),
        ("Save this before you make another project.", [dict(cta=True)]),
    ]),
}

if __name__ == "__main__":
    R.REELS, R.CSS, R.JS, R.BOOKMARK, R.build = REELS, CSS, JS, BOOKMARK, build
    R.main()
