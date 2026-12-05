"""The Autopilot look for Azolute's Instagram posts, stories and reels (brand of 5 Dec 2026).

Shared by build_engine_post.py and build_engine_reel.py. Brand: Sora Bold for hooks and
headlines, Sora SemiBold for subheads, Inter for text and labels (both SIL OFL, loaded from
Google Fonts); Sky #8050F0, Ground #24194F, Night #0B0B12, Glow #A78BFA, Cloud #FFFFFF;
the horizon layout (Sky above 62 %, Ground below); the one-colour white symbol plus
@azolute.ai in the footer. See docs/changes/2026-12-05-instagram-autopilot-look.md.

The logo is inlined from img/brand/ (never redrawn). On Sky, highlighted words are Night
(Glow would vanish on Sky); on Ground and Night they are Glow.
"""
import html
import os
import re

SKY, GROUND, NIGHT, GLOW, CLOUD = "#8050F0", "#24194F", "#0B0B12", "#A78BFA", "#FFFFFF"
SOFT_GROUND, SOFT_NIGHT = "#C9C3E8", "#B9B9C9"
HANDLE = "@azolute.ai"

FONTS = "@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Sora:wght@600;700&display=swap');"

_BRAND = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "img", "brand")


def symbol(size, name="azolute-symbol-one-colour-white.svg"):
    s = open(os.path.join(_BRAND, name)).read().strip()
    s = re.sub(r"<title>.*?</title>", "", s)
    s = s.replace('role="img" aria-label="Azolute"', 'aria-hidden="true"')
    return re.sub(r' width="[^"]+" height="[^"]+"', f' width="{size}" height="{size}"', s, count=1)


def e(s):
    return html.escape(s, quote=False).replace("'", "’")


def brand_row(size=52, text=30):
    return (f'<span class="brand-row"><span style="line-height:0">{symbol(size)}</span>'
            f'<span style="font-size:{text}px;font-weight:600;color:{CLOUD}">{HANDLE}</span></span>')


# Shrinks every .fit element until it fits: no word wider than its box, its top at or below
# data-top (when set), its bottom at or above data-bottom (when set). Font sizes only go down.
FIT_JS = r"""
function fitAll(root) {
  (root || document).querySelectorAll('.fit').forEach((el) => {
    const top = el.dataset.top ? +el.dataset.top : null, bottom = el.dataset.bottom ? +el.dataset.bottom : null;
    const min = +(el.dataset.min || 24);
    let size = parseFloat(getComputedStyle(el).fontSize);
    const bad = () => {
      const r = el.getBoundingClientRect();
      const wide = [...el.querySelectorAll('*'), el].some((k) => k.scrollWidth > k.clientWidth + 1);
      return wide || (top !== null && r.top < top) || (bottom !== null && r.bottom > bottom);
    };
    while (bad() && size > min) { size -= 2; el.style.fontSize = size + 'px'; }
  });
}
"""

BASE_CSS = f"""
{FONTS}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
body {{ font-family: 'Inter', sans-serif; color: {CLOUD}; -webkit-font-smoothing: antialiased; }}
.slide {{ position: relative; overflow: hidden; background: {GROUND}; }}
.sky {{ position: absolute; left: 0; top: 0; background: {SKY}; }}
.main {{ display: contents; }}
.label {{ position: absolute; font-weight: 600; letter-spacing: .12em; text-transform: uppercase; color: rgba(255,255,255,.85); }}
.hook {{ font-family: 'Sora', sans-serif; font-weight: 700; line-height: 1.06; letter-spacing: -0.02em; color: {CLOUD}; }}
.sky-zone .a {{ color: {NIGHT}; }}
.ground-zone .a {{ color: {GLOW}; }}
.brand-row {{ display: inline-flex; align-items: center; gap: 18px; }}
.foot {{ position: absolute; display: flex; justify-content: space-between; align-items: center; font-weight: 600; }}
"""
