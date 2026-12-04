#!/usr/bin/env python3
"""One Content Engine post for @azolute.ai, designed by Claude: a 1080x1350
post picture with the headline on it and a 1080x1920 story picture, in the
same look as the December carousels. Used while the Canva step of the Content
Engine isn't built (docs/superpowers/specs/2026-12-03-content-engine-quality-design.md).

Same rule as build_dec2026.py: the HTML goes to a folder OUTSIDE the repo.
render.mjs turns <out>/<slug>/post/01.html and story/01.html into JPEGs.

Usage: python3 scripts/carousels/build_engine_post.py <html-out-dir>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_dec2026 import CSS, e  # noqa: E402
from build_dec2026_stories import STORY_CSS, DECO_OPEN  # noqa: E402

# Rings kept in the top-right corner, clear of the headline.
DECO_POST = ('<div class="ring" style="width:500px;height:500px;right:-300px;top:-330px;opacity:.55"></div>'
             '<div class="ring" style="width:300px;height:300px;right:-170px;top:-200px;opacity:.3"></div>'
             '<div class="dot" style="width:40px;height:40px;right:178px;top:126px"></div>')

POST_CSS = CSS + """
.hook { font-size: 108px; }
.sub { margin-top: 30px; font-size: 40px; }
.list { margin-top: 56px; gap: 18px; }
.row { padding: 24px 30px; align-items: flex-start; }
.row .n { margin-top: 4px; }
.row .t { font-size: 44px; }
.row .d { font-size: 32px; margin-top: 6px; }
"""


def doc(css, size, label, inner, deco, foot_right):
    inner = inner.replace("'", "’")
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="slide-size" content="{size}"><style>{css}</style></head>
<body><div class="slide">{deco}
<div class="top"><span class="label">{e(label)}</span></div>
<div class="main">{inner}</div>
<div class="foot"><span>azolute.one</span><span class="swipe">{foot_right}</span></div>
</div></body></html>"""


POSTS = {
    "prompt-project-skill": {
        "label": "AI basics",
        "post": ('<h1 class="hook">Prompt, project or <span class="a">skill?</span></h1>'
                 '<p class="sub">Ask one question: what do I repeat?</p>'
                 '<div class="list">'
                 '<div class="row"><div class="n">1</div><div><div class="t">Prompt</div>'
                 '<div class="d">A task you do once. Just ask in a chat.</div></div></div>'
                 '<div class="row"><div class="n">2</div><div><div class="t">Project</div>'
                 '<div class="d">One topic for weeks. Your files and instructions stay together.</div></div></div>'
                 '<div class="row"><div class="n">3</div><div><div class="t">Skill</div>'
                 '<div class="d">The same method on any topic. Claude loads it when a task matches.</div></div></div>'
                 '</div>'),
        "story": ('<h1 class="hook" style="font-size:120px">Retyping the same <span class="a">AI instructions</span> every week?</h1>'
                  '<p class="sub">One question tells you if it belongs in a prompt, a project or a skill.</p>'
                  '<div class="tip"><div class="v">The answer is in our new post.</div></div>'),
    },
}


def main():
    out = sys.argv[1]
    for slug, p in POSTS.items():
        for kind, css, size, deco, right in (("post", POST_CSS, "1080x1350", DECO_POST, "Save for later"),
                                              ("story", STORY_CSS, "1080x1920", DECO_OPEN, "")):
            d = os.path.join(out, slug, kind)
            os.makedirs(d, exist_ok=True)
            with open(os.path.join(d, "01.html"), "w") as f:
                f.write(doc(css, size, p["label"], p[kind], deco, right))
        print(slug, "post + story")


if __name__ == "__main__":
    main()
