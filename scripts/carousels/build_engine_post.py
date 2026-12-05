#!/usr/bin/env python3
"""One Content Engine post for @azolute.ai, designed by Claude: a 1080x1350 post picture
with the headline on it and a 1080x1920 story picture, in the Autopilot look (5 Dec 2026):
the horizon (Sky above 62 %, Ground below), Sora hooks, Inter text, the white symbol and
@azolute.ai in the footer (scripts/carousels/autopilot.py). Used while the Canva step of the
Content Engine isn't built (docs/superpowers/specs/2026-12-03-content-engine-quality-design.md).

Same rule as build_dec2026.py: the HTML goes to a folder OUTSIDE the repo.
render.mjs turns <out>/<slug>/post/01.html and story/01.html into JPEGs; hooks and lists
shrink to fit by themselves (FIT_JS) and render.mjs still reports anything that overflows.

Usage: python3 scripts/carousels/build_engine_post.py <html-out-dir>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from autopilot import BASE_CSS, FIT_JS, NIGHT, SOFT_GROUND, CLOUD, brand_row, e  # noqa: E402

W, H_POST, H_STORY = 1080, 1350, 1920
HZ_POST, HZ_STORY = round(H_POST * 0.62), round(H_STORY * 0.62)   # 837, 1190

POST_CSS = BASE_CSS + f"""
html, body {{ width: {W}px; height: {H_POST}px; }}
.slide {{ width: {W}px; height: {H_POST}px; }}
.sky {{ width: {W}px; height: {HZ_POST}px; }}
.label {{ left: 80px; top: 80px; font-size: 28px; }}
.sky-zone {{ position: absolute; left: 80px; width: 920px; bottom: {H_POST - HZ_POST + 56}px; }}
.hook {{ font-size: 104px; }}
.sub {{ margin-top: 26px; font-size: 34px; line-height: 1.35; color: rgba(255,255,255,.9); }}
.ground-zone {{ position: absolute; left: 80px; width: 920px; top: {HZ_POST + 36}px; font-size: 26px; }}
.row {{ display: grid; grid-template-columns: 300px 1fr; gap: 32px; align-items: baseline; padding: .85em 0; border-top: 2px solid rgba(255,255,255,.14); }}
.row:first-child {{ border-top: none; padding-top: .4em; }}
.row .t {{ font-family: 'Sora', sans-serif; font-weight: 600; font-size: 1.32em; line-height: 1.2; }}
.row .n {{ font-family: 'Sora', sans-serif; font-weight: 700; color: #A78BFA; margin-right: .5em; }}
.row .d {{ font-size: 1em; line-height: 1.42; color: {SOFT_GROUND}; }}
.foot {{ left: 80px; right: 80px; bottom: 72px; font-size: 30px; }}
"""

STORY_CSS = BASE_CSS + f"""
html, body {{ width: {W}px; height: {H_STORY}px; }}
.slide {{ width: {W}px; height: {H_STORY}px; }}
.sky {{ width: {W}px; height: {HZ_STORY}px; }}
.label {{ left: 88px; top: 270px; font-size: 30px; }}
.sky-zone {{ position: absolute; left: 88px; width: 904px; bottom: {H_STORY - HZ_STORY + 64}px; }}
.hook {{ font-size: 120px; }}
.ground-zone {{ position: absolute; left: 88px; width: 904px; top: {HZ_STORY + 52}px; }}
.sub {{ font-size: 42px; line-height: 1.38; color: {SOFT_GROUND}; }}
.pill {{ display: inline-block; margin-top: 36px; font-size: 34px; font-weight: 600; color: {NIGHT}; background: {CLOUD}; border-radius: 999px; padding: 22px 40px; }}
.foot {{ left: 88px; right: 88px; top: 1536px; font-size: 32px; }}
"""


def page(css, size, margin, body):
    body = body.replace("'", "’")  # typographic apostrophes; the markup uses only double-quoted attributes
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="slide-size" content="{size}"><meta name="safe-margin" content="{margin}"><style>{css}</style></head>
<body><div class="slide"><div class="sky"></div>
{body}
</div><script>{FIT_JS}
document.fonts.ready.then(() => {{ fitAll(); document.body.dataset.fit = 'done'; }});</script></body></html>"""


def post_html(p):
    rows = "".join(f'<div class="row"><div class="t"><span class="n">{k}</span>{e(t)}</div><div class="d">{d}</div></div>'
                   for k, (t, d) in enumerate(p["rows"], 1))
    return page(POST_CSS, f"{W}x{H_POST}", 80,
                f'<p class="label top">{e(p["label"])}</p>'
                f'<div class="main">'
                f'<div class="sky-zone"><h1 class="hook fit" data-top="160" data-min="56">{p["hook"]}</h1><p class="sub">{e(p["sub"])}</p></div>'
                f'<div class="ground-zone fit" data-bottom="{H_POST - 150}" data-min="20">{rows}</div>'
                f'</div>'
                f'<div class="foot">{brand_row(52, 30)}<span>Save for later</span></div>')


def story_html(p):
    return page(STORY_CSS, f"{W}x{H_STORY}", 88,
                f'<p class="label top">{e(p["label"])}</p>'
                f'<div class="main">'
                f'<div class="sky-zone"><h1 class="hook fit" data-top="360" data-min="64">{p["story_hook"]}</h1></div>'
                f'<div class="ground-zone"><p class="sub">{e(p["story_sub"])}</p><span class="pill">{e(p["story_cta"])}</span></div>'
                f'</div>'
                f'<div class="foot">{brand_row(56, 32)}</div>')


POSTS = {
    "prompt-project-skill": {
        "label": "AI basics",
        "hook": 'Prompt, project or <span class="a">skill?</span>',
        "sub": "Ask one question: what do I repeat?",
        "rows": [
            ("Prompt", "A task you do once. Just ask in a chat."),
            ("Project", "One topic for weeks. Your files and instructions stay together."),
            ("Skill", "The same method on any topic. Claude loads it when a task matches."),
        ],
        "story_hook": 'Retyping the same <span class="a">AI instructions</span> every week?',
        "story_sub": "One question tells you if it belongs in a prompt, a project or a skill.",
        "story_cta": "The answer is in our new post",
    },
}


def main():
    out = sys.argv[1]
    for slug, p in POSTS.items():
        for kind, make in (("post", post_html), ("story", story_html)):
            d = os.path.join(out, slug, kind)
            os.makedirs(d, exist_ok=True)
            with open(os.path.join(d, "01.html"), "w") as f:
                f.write(make(p))
        print(slug, "post + story")


if __name__ == "__main__":
    main()
