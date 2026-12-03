#!/usr/bin/env python3
"""Story versions (1080x1920) of the three December 2026 carousels.

Same rule as build_dec2026.py: the HTML goes to a folder OUTSIDE the repo.
Writes <html-out-dir>/<slug>/story/NN.html; render.mjs mirrors that into
docs/content-drafts/2026-12-carousels/<slug>/story/NN.jpg.

Text stays between y=250 and y=1600 (Instagram's profile row sits above,
the reply bar below). Frame 4 of each story leaves empty space for a sticker
that Miras adds in the Instagram app (see each story/notes.md).

Usage: python3 scripts/carousels/build_dec2026_stories.py <html-out-dir>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_dec2026 import BG, CARD, TEXT, MUTED, VIOLET, SOFT, CSS, BOOKMARK, e  # noqa: E402

STORY_CSS = CSS.replace("height: 1350px", "height: 1920px") + f"""
.slide {{ padding: 270px 110px 330px; }}
.foot {{ left: 110px; right: 110px; bottom: 360px; }}
.hook {{ font-size: 136px; max-width: 860px; }}
.sub {{ font-size: 46px; }}
h2 {{ font-size: 96px; }}
.body {{ font-size: 46px; }}
.tip .v {{ font-size: 44px; }}
.bubble {{ font-size: 42px; margin-left: 40px; }}
.sticker-space {{ height: 420px; }}
.big {{ font-family: 'Space Grotesk'; font-weight: 700; font-size: 200px; line-height: .95; color: {SOFT}; letter-spacing: -0.03em; }}
.opts {{ margin-top: 44px; display: flex; flex-direction: column; gap: 18px; }}
.opt {{ background: {CARD}; border-radius: 24px; padding: 26px 32px; font-size: 42px; font-weight: 500; }}
.opt .k {{ color: {SOFT}; font-family: 'Space Grotesk'; font-weight: 700; margin-right: 18px; }}
"""

DECO_OPEN = ('<div class="ring" style="width:700px;height:700px;right:-300px;top:-150px;opacity:.55"></div>'
             '<div class="ring" style="width:420px;height:420px;right:-160px;top:-10px;opacity:.3"></div>'
             '<div class="dot" style="width:50px;height:50px;right:150px;top:470px"></div>')
DECO_LOW = '<div class="ring" style="width:620px;height:620px;left:-340px;bottom:-310px;opacity:.4"></div>'


def frame(label, inner, deco="", nxt=True):
    inner = inner.replace("'", "’")  # inner HTML uses only double-quoted attributes
    arrow = '<span class="swipe">Tap &rarr;</span>' if nxt else ""
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="slide-size" content="1080x1920"><style>{STORY_CSS}</style></head>
<body><div class="slide">{deco}
<div class="top"><span class="label">{e(label)}</span></div>
<div class="main">{inner}</div>
<div class="foot"><span>azolute.one</span>{arrow}</div>
</div></body></html>"""


def open_(hook_html, sub):
    return f'<h1 class="hook">{hook_html}</h1><p class="sub">{sub}</p>', DECO_OPEN


def mid(head, body, eyebrow=None, extra="", tip=None):
    out = f'<span class="eyebrow">{e(eyebrow)}</span>' if eyebrow else ""
    out += f'<h2>{e(head)}</h2>'
    if body:
        out += f'<p class="body">{body}</p>'
    out += extra
    if tip:
        out += f'<div class="tip"><div class="k">Tip</div><div class="v">{tip}</div></div>'
    return out, ""


def ask(kicker, head, body=""):
    # The sticker itself is added in the Instagram app, in the empty space under the text.
    out = f'<span class="eyebrow">{e(kicker)}</span><h2>{e(head)}</h2>'
    if body:
        out += f'<p class="body">{body}</p>'
    out += '<div class="sticker-space"></div>'
    return out, DECO_LOW


def close(head_html, body, point):
    return (f'{BOOKMARK}<h2>{head_html}</h2><p class="body">{body}</p>'
            f'<div class="tip"><div class="v">{point}</div></div>'), DECO_LOW


STORIES = {
    "claude-skills-most-installed": ("Claude skills", [
        open_('<span class="a">1.2M</span> installs for one Claude skill',
              "Anthropic made it. Can you guess what it does?"),
        mid("A skill is a saved how-to",
            "Instructions Claude opens only when your task needs them. Less explaining, same result every time."),
        mid("The file skills are big too",
            "",
            extra=('<div class="opts">'
                   '<div class="opt"><span class="k">pptx</span>270.4K installs</div>'
                   '<div class="opt"><span class="k">pdf</span>243.8K installs</div>'
                   '<div class="opt"><span class="k">docx</span>231.7K installs</div>'
                   '<div class="opt"><span class="k">xlsx</span>211.6K installs</div></div>'
                   f'<p class="src" style="font-size:32px">Installs: skills.sh, 3 Dec 2026</p>')),
        ask("Quick quiz", "Which one has 1.2M installs?"),
        close('It&rsquo;s<br><span class="a">frontend&#8209;design</span>',
              "It pushes Claude toward pages that don't look templated. Tip: give it the subject, the audience and the page's one job.",
              "All 6 skills, with one tip each, are in today&rsquo;s post. Save it."),
    ]),
    "make-your-own-claude-skill": ("How to · skill-creator", [
        open_('Stop pasting the <span class="a">same prompt</span>',
              "Turn it into a Claude skill in 5 steps. No code needed."),
        mid("Write it once. Claude reuses it.",
            "A skill stores your instructions. Claude loads it by itself whenever a task matches."),
        mid("The one line to type",
            "",
            extra='<div class="mock" style="display:flex;flex-direction:column"><div class="bubble">Use skill-creator to make a skill for my client recap emails.</div></div>',
            tip="Already had a great chat? Say &ldquo;turn this into a skill.&rdquo;"),
        ask("Tell me", "What do you ask Claude for every week?",
            "I&rsquo;ll pick a few answers and show how each one becomes a skill."),
        close('All <span class="a">5 steps</span> are in today&rsquo;s post',
              "Which switches to turn on, how to test it, and where to upload it.",
              "Save the post for when you sit down to build your first skill."),
    ]),
    "claude-this-week-dec-2026": ("This week in Claude", [
        open_('<span class="a">2 Claude deadlines</span> this month. Ready?',
              "Two dates and what to do before each. Tap through."),
        mid("Dec 8: Sonnet 4.6 leaves the menu",
            "On Free, Pro, Max and Ultra. Nothing is deleted. In chats and scheduled tasks that don't switch alone, pick Sonnet&nbsp;5.5.",
            eyebrow="Deadline 1"),
        mid("Dec 14: claude.ai/design closes",
            "Claude Design now lives inside Claude. In each project you own, choose <b>Move to Claude</b> or download a <b>ZIP</b>.",
            eyebrow="Deadline 2"),
        ask("Reminder", "Want a nudge before Dec 14?", "Tap the countdown and Instagram reminds you."),
        close('Also new: Claude on <span class="a">Apple Watch</span>',
              "Since Dec 1, on every plan. Start a voice chat from your wrist.",
              "All three changes, with what to do, are in today&rsquo;s post."),
    ]),
}


def main():
    out = sys.argv[1]
    for slug, (label, frames) in STORIES.items():
        d = os.path.join(out, slug, "story")
        os.makedirs(d, exist_ok=True)
        for i, (inner, deco) in enumerate(frames, 1):
            with open(os.path.join(d, f"{i:02d}.html"), "w") as f:
                f.write(frame(label, inner, deco, nxt=(i < len(frames))))
        print(slug, len(frames), "story frames")


if __name__ == "__main__":
    main()
