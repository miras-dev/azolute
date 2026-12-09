#!/usr/bin/env python3
"""Carousels and stories for a Content Engine client, in that client's own look (client_look.py).

The client's brand and posts are JSON files kept OUTSIDE the repo (this repo is public: no
client names, handles or deal terms in git). The HTML also goes outside the repo; render.mjs
turns it into JPEGs and reports anything that overflows.

posts.json:
{"posts": [{"slug": "kids-at-dinner", "label": "Restaurants & cafés", "scene": "ocean",
            "slides": [{"type": "cover", "hook": "Kids bored at *dinner?*", "sub": "..."},
                       {"type": "point", "title": "...", "body": "...", "where": "..."},
                       {"type": "list", "title": "...", "items": [["Left", "Right"], ...]},
                       {"type": "cta", "title": "...", "body": "...", "pill": "DM us DEMO"}],
            "story": {"hook": "...", "sub": "...", "cta": "..."},
            "caption": "..."}]}

Pictures (e.g. AI-made character scenes): any cover, point, cta or story may add
"img": "path/to/picture.jpg" (relative to posts.json) and "img_pos": "50% 30%" (which part
stays in view). A cover with a picture goes full-bleed with the hook over a shaded bottom;
a point or cta shows the picture in a rounded frame above the text ("img_h" sets its
height; a point then shows "kicker" instead of the big number); a story frames it above
the hook.

Usage: python3 scripts/carousels/build_client_post.py <brand.json> <posts.json> <html-out-dir>
then:  node scripts/carousels/render.mjs <html-out-dir> <jpg-out-dir>
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from client_look import FIT_JS, base_css, lens, mark, mini_lens, text  # noqa: E402

W, H_POST, H_STORY, M = 1080, 1350, 1920, 80
BASE = "."  # folder of posts.json; picture paths are relative to it


def img_uri(path):
    import base64
    import mimetypes
    path = path if os.path.isabs(path) else os.path.join(BASE, path)
    mt = mimetypes.guess_type(path)[0] or "image/jpeg"
    return f"data:{mt};base64," + base64.b64encode(open(path, "rb").read()).decode()


def picture(s, cls, style=""):
    pos = s.get("img_pos", "50% 35%")
    return f'<img class="{cls}" src="{img_uri(s["img"])}" style="object-position:{pos};{style}" alt="">'


def shade_css(b):
    bg = b["colors"]["bg"]
    return f"""
.bleed {{ position: absolute; left: 0; top: 0; width: 100%; height: 100%; object-fit: cover; }}
.shade {{ position: absolute; inset: 0; background:
  linear-gradient(to bottom, {bg}cc 0px, {bg}00 230px),
  linear-gradient(to top, {bg} 0%, {bg}f2 24%, {bg}99 40%, {bg}00 58%); }}
.frame {{ position: absolute; left: {M}px; width: {W - 2 * M}px; object-fit: cover; border-radius: 36px;
  box-shadow: 0 24px 60px rgba(0,0,0,.35); border: 2px solid rgba(255,255,255,.12); }}
.kicker {{ font-weight: 600; letter-spacing: .14em; text-transform: uppercase; font-size: .7em; color: {b['colors']['accent']}; }}
"""


def post_css(b):
    c = b["colors"]
    return base_css(b) + f"""
html, body {{ width: {W}px; height: {H_POST}px; }}
.slide {{ width: {W}px; height: {H_POST}px; }}
.label {{ left: {M}px; top: 76px; font-size: 26px; }}
.count {{ position: absolute; right: {M}px; top: 76px; font-size: 26px; font-weight: 600; color: {c['soft']}; }}
.cover-lens {{ position: absolute; left: {M}px; top: 150px; line-height: 0; }}
.cover-zone {{ position: absolute; left: {M}px; width: {W - 2 * M}px; top: 720px; }}
.cover-zone {{ font-size: 36px; }}
.cover-zone .h {{ font-size: 3.1em; }}
.sub {{ margin-top: .78em; font-size: 1em; line-height: 1.38; }}
.point-zone {{ position: absolute; left: {M}px; width: {W - 2 * M}px; top: 680px; transform: translateY(-50%); font-size: 40px; }}
.num {{ font-family: '{b['fonts']['heading']}', sans-serif; font-weight: 700; font-size: 3.75em; line-height: 1; color: {c['accent']}; opacity: .95; }}
.point-zone .h {{ margin-top: .9em; font-size: 2.15em; }}
.body {{ margin-top: .9em; font-size: 1em; line-height: 1.45; }}
.where {{ margin-top: 1.4em; padding-top: .9em; border-top: 2px solid rgba(255,255,255,.14); font-size: .78em; line-height: 1.45; }}
.where b {{ color: {c['accent']}; font-weight: 600; letter-spacing: .1em; text-transform: uppercase; font-size: .8em; display: block; margin-bottom: .4em; }}
.list-zone {{ position: absolute; left: {M}px; width: {W - 2 * M}px; top: 170px; font-size: 36px; }}
.list-zone .h {{ font-size: 2.2em; margin-bottom: .6em; }}
.rows {{ font-size: 1em; }}
.row {{ display: grid; grid-template-columns: 9.6em 1fr; gap: .9em; align-items: baseline; padding: .8em 0; border-top: 2px solid rgba(255,255,255,.14); }}
.row .t {{ font-family: '{b['fonts']['heading']}', sans-serif; font-weight: 600; font-size: 1.15em; line-height: 1.2; color: {c['text']}; }}
.row .d {{ line-height: 1.42; color: {c['soft']}; }}
.cta-lens {{ position: absolute; left: {(W - 600) // 2}px; top: 150px; line-height: 0; }}
.cta-zone {{ position: absolute; left: {M}px; width: {W - 2 * M}px; top: 560px; text-align: center; font-size: 40px; }}
.cta-zone .h {{ font-size: 2.35em; }}
.cta-zone .body {{ margin-left: auto; margin-right: auto; max-width: 21.5em; }}
.cta-zone .pill {{ margin-top: 1.2em; font-size: 1em; padding: .65em 1.3em; }}
.foot {{ left: {M}px; right: {M}px; bottom: 64px; font-size: 28px; }}
.foot .go {{ color: {c['accent']}; }}
.img-cover-zone {{ position: absolute; left: {M}px; width: {W - 2 * M}px; bottom: 190px; font-size: 36px; }}
.img-cover-zone .h {{ font-size: 2.9em; }}
.img-zone {{ position: absolute; left: {M}px; width: {W - 2 * M}px; font-size: 38px; }}
.img-zone .h {{ margin-top: .45em; font-size: 1.9em; }}
.img-zone.center {{ text-align: center; }}
.img-zone .pill {{ margin-top: 1em; font-size: 1em; padding: .6em 1.3em; }}
""" + shade_css(b) + (f"""
.foot {{ left: 0; right: 0; bottom: 0; padding: 30px {M}px; background: {b['foot_band']}; }}
.foot .go {{ color: {c['bg']}; }}
""" if b.get("foot_band") else "")


def story_css(b):
    c = b["colors"]
    return base_css(b) + f"""
html, body {{ width: {W}px; height: {H_STORY}px; }}
.slide {{ width: {W}px; height: {H_STORY}px; }}
.label {{ left: 88px; top: 270px; font-size: 30px; }}
.story-lens {{ position: absolute; left: 88px; top: 340px; line-height: 0; }}
.story-zone {{ position: absolute; left: 88px; width: 904px; top: 900px; font-size: 42px; }}
.story-zone .h {{ font-size: 2.76em; }}
.story-zone .sub {{ margin-top: .8em; font-size: 1em; }}
.story-zone .pill {{ margin-top: 1.05em; font-size: .86em; padding: .66em 1.2em; }}
.foot {{ left: 88px; right: 88px; top: 1496px; font-size: 32px; }}
.story-frame {{ position: absolute; left: 88px; top: 340px; width: 904px; height: 680px; object-fit: cover; border-radius: 40px;
  box-shadow: 0 24px 60px rgba(0,0,0,.35); border: 2px solid rgba(255,255,255,.12); }}
.story-zone.below {{ top: 1070px; }}
"""


def page(css, size, margin, body):
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="slide-size" content="{size}"><meta name="safe-margin" content="{margin}"><style>{css}</style></head>
<body><div class="slide">
{body}
</div><script>{FIT_JS}
document.fonts.ready.then(() => {{ fitAll(); document.body.dataset.fit = 'done'; }});</script></body></html>"""


def slide_html(b, p, k, n):
    s = p["slides"][k]
    c = b["colors"]
    last = k == n - 1
    foot_right = "" if last else '<span class="go">Swipe &rarr;</span>'
    foot = f'<div class="foot">{mark(b, 40, 30)}{foot_right}</div>'
    head = f'<p class="label top">{text(p["label"])}</p>'
    if s["type"] != "cover":
        head += f'<p class="count">{k + 1:02d} / {n:02d}</p>'
    t = s["type"]
    if s.get("img"):
        return page(post_css(b), f"{W}x{H_POST}", M, img_slide(b, p, s, t, k, head, foot))
    if t == "cover":
        main = (f'<div class="cover-lens">{lens(p["scene"], W - 2 * M, 520, "c", c["accent"])}</div>'
                f'<div class="cover-zone fit" data-bottom="1160" data-min="20"><h1 class="h">{text(s["hook"])}</h1>'
                + (f'<p class="sub soft">{text(s["sub"])}</p>' if s.get("sub") else "") + '</div>')
    elif t == "point":
        num = s.get("n", f"{k:02d}")
        where = f'<div class="where soft"><b>{text(s.get("where_label", "Where it fits"))}</b>{text(s["where"])}</div>' if s.get("where") else ""
        main = (f'<div class="point-zone fit" data-top="150" data-bottom="1160" data-min="20"><div class="num">{text(num)}</div>'
                f'<h2 class="h">{text(s["title"])}</h2><p class="body soft">{text(s["body"])}</p>{where}</div>')
    elif t == "list":
        rows = "".join(f'<div class="row"><div class="t">{text(a)}</div><div class="d">{text(d)}</div></div>' for a, d in s["items"])
        main = (f'<div class="list-zone fit" data-bottom="1160" data-min="16"><h2 class="h">{text(s["title"])}</h2>'
                f'<div class="rows">{rows}</div></div>')
    elif t == "cta":
        main = (f'<div class="cta-lens">{lens(s.get("scene", p["scene"]), 600, 340, "t", c["accent"])}</div>'
                f'<div class="cta-zone fit" data-bottom="1160" data-min="24"><h2 class="h">{text(s["title"])}</h2>'
                f'<p class="body soft">{text(s["body"])}</p><span class="pill">{text(s["pill"])}</span></div>')
    else:
        raise ValueError(f"unknown slide type {t}")
    return page(post_css(b), f"{W}x{H_POST}", M, f'{head}<div class="main">{main}</div>{foot}')


def img_slide(b, p, s, t, k, head, foot):
    if t == "cover":
        return (f'{picture(s, "bleed")}<div class="shade"></div>{head}<div class="main">'
                f'<div class="img-cover-zone fit" data-top="560" data-bottom="1170" data-min="20"><h1 class="h">{text(s["hook"])}</h1>'
                + (f'<p class="sub soft">{text(s["sub"])}</p>' if s.get("sub") else "") + f'</div></div>{foot}')
    ih = s.get("img_h", 560)
    top = 150 + ih + 50
    if t == "point":
        kick = f'<p class="kicker">{text(s["kicker"])}</p>' if s.get("kicker") else ""
        inner = f'{kick}<h2 class="h">{text(s["title"])}</h2><p class="body soft">{text(s["body"])}</p>'
        cls = "img-zone"
    elif t == "cta":
        inner = (f'<h2 class="h">{text(s["title"])}</h2><p class="body soft">{text(s["body"])}</p>'
                 f'<span class="pill">{text(s["pill"])}</span>')
        cls = "img-zone center"
    else:
        raise ValueError(f"slide type {t} takes no picture")
    return (f'{head}<div class="main">{picture(s, "frame", f"top:150px;height:{ih}px")}'
            f'<div class="{cls} fit" style="top:{top}px" data-bottom="1160" data-min="18">{inner}</div></div>{foot}')


def story_html(b, p):
    st = p["story"]
    c = b["colors"]
    if st.get("img"):
        return page(story_css(b) + shade_css(b), f"{W}x{H_STORY}", 88,
                    f'<p class="label top">{text(p["label"])}</p>'
                    f'<div class="main">{picture(st, "story-frame")}'
                    f'<div class="story-zone below fit" data-bottom="1440" data-min="20"><h1 class="h">{text(st["hook"])}</h1>'
                    f'<p class="sub soft">{text(st["sub"])}</p><span class="pill">{text(st["cta"])}</span></div></div>'
                    f'<div class="foot">{mark(b, 44, 34)}</div>')
    return page(story_css(b), f"{W}x{H_STORY}", 88,
                f'<p class="label top">{text(p["label"])}</p>'
                f'<div class="main"><div class="story-lens">{lens(st.get("scene", p["scene"]), 904, 500, "s", c["accent"])}</div>'
                f'<div class="story-zone fit" data-bottom="1440" data-min="20"><h1 class="h">{text(st["hook"])}</h1>'
                f'<p class="sub soft">{text(st["sub"])}</p><span class="pill">{text(st["cta"])}</span></div></div>'
                f'<div class="foot">{mark(b, 44, 34)}</div>')


def main():
    global BASE
    brand_path, posts_path, out = sys.argv[1:4]
    BASE = os.path.dirname(os.path.abspath(posts_path))
    b = json.load(open(brand_path))
    posts = json.load(open(posts_path))["posts"]
    for p in posts:
        n = len(p["slides"])
        d = os.path.join(out, p["slug"], "post")
        os.makedirs(d, exist_ok=True)
        for k in range(n):
            with open(os.path.join(d, f"{k + 1:02d}.html"), "w") as f:
                f.write(slide_html(b, p, k, n))
        if p.get("story"):
            d = os.path.join(out, p["slug"], "story")
            os.makedirs(d, exist_ok=True)
            with open(os.path.join(d, "01.html"), "w") as f:
                f.write(story_html(b, p))
        print(p["slug"], f"{n} slides", "+ story" if p.get("story") else "")


if __name__ == "__main__":
    main()
