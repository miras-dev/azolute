"""A per-client look for Content Engine posts, carousels and stories (Python builder path).

Azolute's own posts use autopilot.py. A client's look comes from a brand JSON kept OUTSIDE
the repo (client names, handles and assets are not committed; this repo is public):

{
  "name": "Brand",                      # wordmark in the footer
  "handle": "",                         # optional, e.g. "@brand"; empty = wordmark only
  "colors": {"bg": "#06121F", "panel": "#0C2236", "accent": "#2EE6D6",
             "highlight": "#FF8A5B", "text": "#FFFFFF", "soft": "#A9BCCB"},
  "fonts": {"heading": "Outfit", "heading_weights": "600;700", "body": "Inter",
            "body_weights": "400;500;600"},
  "logo_svg": "",                       # optional path to a one-colour SVG for the footer
  "logo_img": "",                       # or a PNG/WebP logo (embedded as a data URI), height logo_h
  "logo_h": 40,
  "logo_chip": "",                      # optional badge colour behind the logo, e.g. "#FFFFFF"
  "byline": ""                          # optional small line after the logo, e.g. "by Company"
}
colors may add "accent2": pills and highlighted words then use an accent -> accent2 gradient.

The "lens" motif: a VR-visor window (rounded, with a nose notch) showing an escape scene.
Scenes: beach, space, forest, ocean, city. Words wrapped in *stars* are highlighted.
Fonts must be Google Fonts (SIL OFL) so nothing licensed is committed or embedded.
"""
import html
import re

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


def text(s):
    """Escape, typographic apostrophes, *word* -> highlighted span."""
    s = html.escape(s, quote=False).replace("'", "’")
    return re.sub(r"\*(.+?)\*", r'<span class="a">\1</span>', s)


def fonts_css(b):
    f = b["fonts"]
    fam = lambda n, w: n.replace(" ", "+") + ":wght@" + w
    return (f"@import url('https://fonts.googleapis.com/css2?family={fam(f['heading'], f.get('heading_weights', '600;700'))}"
            f"&family={fam(f['body'], f.get('body_weights', '400;500;600'))}&display=swap');")


# ---- the lens and its scenes -------------------------------------------------------------

SCENES = {
    # sky gradient (top -> bottom), ground/sea colour, sun colour or None, extras
    "beach":  {"sky": ["#FF9A6B", "#FFD3A1"], "ground": "#1FB5C9", "ground2": "#F4D7A6", "sun": "#FFF3D6"},
    "space":  {"sky": ["#120A3A", "#3B1D78"], "ground": None, "sun": "#C9B8FF", "stars": True, "planet": True},
    "forest": {"sky": ["#9AD9C4", "#E8F5D8"], "ground": "#2F7D5B", "ground2": "#1E5A42", "sun": "#FFFBE6", "hills": True},
    "ocean":  {"sky": ["#0F6E8C", "#0A3C5E"], "ground": None, "sun": None, "bubbles": True, "rays": True},
    "city":   {"sky": ["#1A1446", "#E0708A"], "ground": "#141033", "sun": "#FFD6A5", "skyline": True},
}


def lens_path(w, h):
    """VR visor outline in a w x h box: a rounded window with a nose notch at the bottom middle."""
    r = h * 0.30
    nw, nh = w * 0.16, h * 0.20
    cx = w / 2
    return (f"M{r},0 H{w - r} Q{w},0 {w},{r} V{h - r} Q{w},{h} {w - r},{h} "
            f"H{cx + nw} Q{cx + nw * 0.55},{h} {cx + nw * 0.35},{h - nh * 0.7} "
            f"Q{cx},{h - nh * 1.15} {cx - nw * 0.35},{h - nh * 0.7} "
            f"Q{cx - nw * 0.55},{h} {cx - nw},{h} H{r} Q0,{h} 0,{h - r} V{r} Q0,0 {r},0 Z")


def lens(scene, w, h, uid="l", accent="#2EE6D6"):
    s = SCENES.get(scene, SCENES["beach"])
    parts = [f'<rect width="{w}" height="{h}" fill="url(#{uid}sky)"/>']
    hz = h * 0.62
    if s.get("stars"):
        import random
        rnd = random.Random(7)
        for _ in range(70):
            parts.append(f'<circle cx="{rnd.random() * w:.0f}" cy="{rnd.random() * h:.0f}" r="{rnd.choice([1.5, 2, 2.5, 3.5])}" fill="#fff" opacity="{rnd.uniform(.4, 1):.2f}"/>')
    if s.get("planet"):
        parts.append(f'<circle cx="{w * 0.70:.0f}" cy="{h * 0.42:.0f}" r="{h * 0.22:.0f}" fill="url(#{uid}pl)"/>')
        parts.append(f'<ellipse cx="{w * 0.70:.0f}" cy="{h * 0.42:.0f}" rx="{h * 0.38:.0f}" ry="{h * 0.07:.0f}" fill="none" stroke="#FFB38A" stroke-width="6" opacity=".85" transform="rotate(-14 {w * 0.70:.0f} {h * 0.42:.0f})"/>')
    if s.get("rays"):
        for k in range(5):
            x = w * (0.15 + k * 0.18)
            parts.append(f'<polygon points="{x:.0f},0 {x + 60:.0f},0 {x + 180:.0f},{h:.0f} {x + 40:.0f},{h:.0f}" fill="#fff" opacity=".06"/>')
    if s.get("bubbles"):
        import random
        rnd = random.Random(3)
        for _ in range(22):
            parts.append(f'<circle cx="{rnd.random() * w:.0f}" cy="{rnd.random() * h:.0f}" r="{rnd.choice([5, 8, 12, 16])}" fill="none" stroke="#BFF6FF" stroke-width="3" opacity="{rnd.uniform(.35, .8):.2f}"/>')
        parts.append(f'<path d="M0,{h * 0.86:.0f} Q{w * 0.25:.0f},{h * 0.78:.0f} {w * 0.5:.0f},{h * 0.86:.0f} Q{w * 0.75:.0f},{h * 0.90:.0f} {w},{h * 0.84:.0f} V{h} H0 Z" fill="#06283F"/>')
        # a fish
        fx, fy = w * 0.30, h * 0.48
        parts.append(f'<g fill="{accent}"><ellipse cx="{fx:.0f}" cy="{fy:.0f}" rx="46" ry="22"/><polygon points="{fx + 40:.0f},{fy:.0f} {fx + 80:.0f},{fy - 22:.0f} {fx + 80:.0f},{fy + 22:.0f}"/></g>')
        fx, fy = w * 0.66, h * 0.32
        parts.append(f'<g fill="#FF8A5B"><ellipse cx="{fx:.0f}" cy="{fy:.0f}" rx="30" ry="14"/><polygon points="{fx - 26:.0f},{fy:.0f} {fx - 52:.0f},{fy - 14:.0f} {fx - 52:.0f},{fy + 14:.0f}"/></g>')
    if s.get("sun"):
        parts.append(f'<circle cx="{w * 0.5:.0f}" cy="{hz:.0f}" r="{h * 0.17:.0f}" fill="{s["sun"]}" opacity=".95"/>')
    if s.get("skyline"):
        import random
        rnd = random.Random(11)
        x = 0
        while x < w:
            bw, bh = rnd.randint(40, 110), rnd.randint(int(h * .12), int(h * .42))
            parts.append(f'<rect x="{x}" y="{h - bh:.0f}" width="{bw}" height="{bh}" fill="{s["ground"]}"/>')
            for wy in range(int(h - bh + 14), int(h - 10), 26):
                for wx in range(x + 10, x + bw - 10, 22):
                    if rnd.random() < .35:
                        parts.append(f'<rect x="{wx}" y="{wy}" width="8" height="10" fill="#FFD6A5" opacity=".8"/>')
            x += bw + rnd.randint(0, 8)
    elif s.get("hills"):
        parts.append(f'<path d="M0,{hz:.0f} Q{w * 0.3:.0f},{h * 0.42:.0f} {w * 0.6:.0f},{hz:.0f} Q{w * 0.85:.0f},{h * 0.72:.0f} {w},{h * 0.55:.0f} V{h} H0 Z" fill="{s["ground"]}"/>')
        parts.append(f'<path d="M0,{h * 0.80:.0f} Q{w * 0.4:.0f},{h * 0.64:.0f} {w * 0.75:.0f},{h * 0.78:.0f} Q{w * 0.9:.0f},{h * 0.84:.0f} {w},{h * 0.74:.0f} V{h} H0 Z" fill="{s["ground2"]}"/>')
        for k, tx in enumerate([0.12, 0.2, 0.82, 0.9]):
            ty = h * (0.74 if k % 2 else 0.70)
            parts.append(f'<polygon points="{w * tx:.0f},{ty - 70:.0f} {w * tx - 26:.0f},{ty + 10:.0f} {w * tx + 26:.0f},{ty + 10:.0f}" fill="#153F2F"/>')
    elif s.get("ground"):
        parts.append(f'<rect y="{hz:.0f}" width="{w}" height="{h - hz:.0f}" fill="{s["ground"]}"/>')
        for k in range(4):
            y = hz + 14 + k * 22
            parts.append(f'<rect x="{w * (0.3 - k * 0.05):.0f}" y="{y:.0f}" width="{w * (0.4 + k * 0.1):.0f}" height="5" rx="3" fill="#fff" opacity="{.5 - k * .1:.2f}"/>')
        if s.get("ground2"):
            parts.append(f'<path d="M0,{h * 0.88:.0f} Q{w * 0.5:.0f},{h * 0.80:.0f} {w},{h * 0.90:.0f} V{h} H0 Z" fill="{s["ground2"]}"/>')
    top, bot = s["sky"]
    return (f'<svg class="lens" width="{w}" height="{h}" viewBox="0 0 {w} {h}" aria-hidden="true">'
            f'<defs><linearGradient id="{uid}sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bot}"/></linearGradient>'
            f'<radialGradient id="{uid}pl" cx=".35" cy=".35"><stop offset="0" stop-color="#FFC9A8"/><stop offset="1" stop-color="#C2477A"/></radialGradient>'
            f'<clipPath id="{uid}c"><path d="{lens_path(w, h)}"/></clipPath></defs>'
            f'<g clip-path="url(#{uid}c)">{"".join(parts)}</g>'
            f'<path d="{lens_path(w, h)}" fill="none" stroke="{accent}" stroke-width="6"/></svg>')


def mini_lens(size, accent):
    """A small outline visor used as a mark on inner slides."""
    w, h = size, round(size * 0.56)
    return (f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" aria-hidden="true">'
            f'<path d="{lens_path(w, h)}" fill="none" stroke="{accent}" stroke-width="4"/></svg>')


def base_css(b):
    c = b["colors"]
    f = b["fonts"]
    grad_css = ""
    if c.get("accent2"):
        g = f"linear-gradient(90deg, {c['accent']}, {c['accent2']})"
        grad_css = (f".a {{ background: {g}; -webkit-background-clip: text; background-clip: text; color: transparent; }}\n"
                    f".pill {{ background: {g} !important; }}")
    return f"""
{fonts_css(b)}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
body {{ font-family: '{f['body']}', sans-serif; color: {c['text']}; background: {c['bg']}; -webkit-font-smoothing: antialiased; }}
.slide {{ position: relative; overflow: hidden; background: radial-gradient(120% 80% at 50% 0%, {c['panel']} 0%, {c['bg']} 70%); }}
.main {{ display: contents; }}
.h {{ font-family: '{f['heading']}', sans-serif; font-weight: 700; line-height: 1.06; letter-spacing: -0.02em; }}
.a {{ color: {c['highlight']}; }}
{grad_css}
.label {{ position: absolute; font-weight: 600; letter-spacing: .14em; text-transform: uppercase; color: {c['accent']}; }}
.soft {{ color: {c['soft']}; }}
.foot {{ position: absolute; display: flex; justify-content: space-between; align-items: center; font-weight: 600; }}
.mark {{ display: inline-flex; align-items: center; gap: 16px; font-family: '{f['heading']}', sans-serif; font-weight: 700; letter-spacing: -0.01em; }}
.pill {{ display: inline-block; font-weight: 600; color: {c['bg']}; background: {c['accent']}; border-radius: 999px; }}
"""


def mark(b, size=40, text_px=32):
    logo = ""
    if b.get("logo_img"):
        import base64
        import mimetypes
        mt = mimetypes.guess_type(b["logo_img"])[0] or "image/png"
        data = base64.b64encode(open(b["logo_img"], "rb").read()).decode()
        h = round(b.get("logo_h", 40) * size / 40)
        by = f'<span class="soft" style="font-family:inherit;font-weight:500;font-size:.78em">{html.escape(b["byline"])}</span>' if b.get("byline") else ""
        img = f'<img src="data:{mt};base64,{data}" style="height:{h}px;width:auto;display:block" alt="">'
        if b.get("logo_chip"):  # a logo made for light grounds sits on its own badge
            pad = round(h * 0.28)
            img = (f'<span style="display:inline-block;background:{b["logo_chip"]};border-radius:{round(h * 0.3)}px;'
                   f'padding:{pad}px {round(pad * 1.5)}px;line-height:0">{img}</span>')
        return f'<span class="mark" style="font-size:{text_px}px">{img}{by}</span>'
    if b.get("logo_svg"):
        s = open(b["logo_svg"]).read()
        logo = re.sub(r' width="[^"]+" height="[^"]+"', f' width="{size}" height="{size}"', s, count=1)
    else:
        logo = mini_lens(round(size * 1.5), b["colors"]["accent"])
    handle = f'<span class="soft" style="font-family:inherit;font-weight:500;font-size:.8em;margin-left:6px">{html.escape(b["handle"])}</span>' if b.get("handle") else ""
    return f'<span class="mark" style="font-size:{text_px}px">{logo}<span>{html.escape(b["name"])}</span>{handle}</span>'
