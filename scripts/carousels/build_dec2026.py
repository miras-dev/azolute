#!/usr/bin/env python3
"""Build the December 2026 Instagram carousel slides for @azolute.ai as HTML.

The HTML goes to a folder OUTSIDE the repo (every .html in the repo deploys,
see .claude/CLAUDE.md). render.mjs then turns each file into a 1080x1350 JPEG
in docs/content-drafts/2026-12-carousels/<slug>/.

Usage: python3 scripts/carousels/build_dec2026.py <html-out-dir>
"""
import html
import os
import sys

BG, CARD, TEXT, MUTED, VIOLET, SOFT = "#07070d", "#10101c", "#f2f2f8", "#a7a7bb", "#8050f0", "#a78bfa"

CSS = f"""
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@600;700&family=Inter:wght@400;500&display=swap');
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{ width: 1080px; height: 1350px; background: {BG}; }}
body {{ font-family: 'Inter', sans-serif; color: {TEXT}; -webkit-font-smoothing: antialiased; }}
.slide {{ position: relative; width: 1080px; height: 1350px; overflow: hidden; padding: 120px 120px 150px; display: flex; flex-direction: column; }}
.top {{ display: flex; justify-content: space-between; align-items: center; font-weight: 500; font-size: 28px; letter-spacing: .14em; text-transform: uppercase; }}
.top .label {{ color: {SOFT}; }}
.top .count {{ color: {MUTED}; letter-spacing: .06em; }}
.foot {{ position: absolute; left: 120px; right: 120px; bottom: 64px; display: flex; justify-content: space-between; align-items: center; font-size: 28px; color: {MUTED}; font-weight: 500; }}
.foot .swipe {{ color: {SOFT}; }}
.main {{ flex: 1; display: flex; flex-direction: column; justify-content: center; }}
h1, h2, h3 {{ font-family: 'Space Grotesk', sans-serif; font-weight: 700; letter-spacing: -0.02em; }}
.hook {{ font-size: 124px; line-height: 1.0; max-width: 840px; }}
.hook .a, h2 .a {{ color: {SOFT}; }}
.sub {{ margin-top: 48px; font-size: 42px; line-height: 1.3; color: {MUTED}; max-width: 800px; }}
.eyebrow {{ display: inline-flex; align-self: flex-start; align-items: center; gap: 16px; border: 2px solid {VIOLET}; color: {SOFT}; border-radius: 999px; padding: 12px 28px; font-size: 30px; font-weight: 500; margin-bottom: 40px; }}
h2 {{ font-size: 84px; line-height: 1.04; }}
.body {{ margin-top: 36px; font-size: 40px; line-height: 1.4; color: {MUTED}; }}
.body b {{ color: {TEXT}; font-weight: 500; }}
.tip {{ margin-top: 52px; background: {CARD}; border: 1px solid rgba(167,139,250,.28); border-radius: 28px; padding: 38px 44px; }}
.tip .k {{ font-size: 28px; font-weight: 500; letter-spacing: .14em; color: {SOFT}; text-transform: uppercase; margin-bottom: 14px; }}
.tip .v {{ font-size: 40px; line-height: 1.35; font-weight: 500; }}
.src {{ margin-top: 36px; font-size: 28px; color: {MUTED}; }}
.stat {{ font-family: 'Space Grotesk', sans-serif; font-weight: 700; font-size: 64px; color: {SOFT}; margin-bottom: 18px; }}
.list {{ margin-top: 32px; display: flex; flex-direction: column; gap: 12px; }}
.row {{ display: flex; gap: 26px; align-items: center; background: {CARD}; border-radius: 22px; padding: 16px 26px; }}
.row .n {{ flex: none; width: 52px; height: 52px; border-radius: 50%; background: {VIOLET}; color: {TEXT}; font-family: 'Space Grotesk'; font-weight: 700; font-size: 30px; display: flex; align-items: center; justify-content: center; }}
.row .t {{ font-family: 'Space Grotesk'; font-weight: 600; font-size: 38px; line-height: 1.15; }}
.row .d {{ font-size: 32px; line-height: 1.3; color: {MUTED}; margin-top: 4px; }}
.note {{ margin-top: 24px; font-size: 32px; line-height: 1.35; color: {MUTED}; }}
.note b {{ color: {SOFT}; font-weight: 500; }}
.ring {{ position: absolute; border-radius: 50%; border: 3px solid {VIOLET}; }}
.dot {{ position: absolute; border-radius: 50%; background: {VIOLET}; }}
/* mock-ups */
.mock {{ margin-top: 52px; background: {CARD}; border-radius: 28px; padding: 36px 40px; border: 1px solid rgba(167,139,250,.22); }}
.mock .lbl {{ font-size: 28px; color: {MUTED}; letter-spacing: .1em; text-transform: uppercase; margin-bottom: 12px; }}
.mock .val {{ font-size: 36px; line-height: 1.35; }}
.mock .sep {{ height: 1px; background: rgba(167,139,250,.18); margin: 26px 0; }}
.toggle {{ display: flex; justify-content: space-between; align-items: center; gap: 30px; }}
.toggle .tt {{ font-size: 34px; line-height: 1.3; }}
.toggle .tt small {{ display: block; font-size: 28px; color: {MUTED}; margin-top: 4px; }}
.sw {{ flex: none; width: 104px; height: 58px; border-radius: 999px; background: {VIOLET}; position: relative; }}
.sw::after {{ content: ''; position: absolute; right: 7px; top: 7px; width: 44px; height: 44px; border-radius: 50%; background: {TEXT}; }}
.bubble {{ background: {VIOLET}; color: {TEXT}; border-radius: 28px 28px 8px 28px; padding: 30px 36px; font-size: 36px; line-height: 1.35; align-self: flex-end; margin-left: 80px; }}
.path {{ display: flex; flex-wrap: wrap; gap: 14px; align-items: center; }}
.chip {{ background: {BG}; border: 2px solid rgba(167,139,250,.45); border-radius: 16px; padding: 12px 22px; font-size: 32px; font-weight: 500; }}
.chip.on {{ background: {VIOLET}; border-color: {VIOLET}; }}
.arrow {{ color: {SOFT}; font-size: 32px; }}
.date {{ display: inline-flex; flex-direction: column; align-items: center; justify-content: center; width: 220px; height: 220px; border-radius: 32px; background: {CARD}; border: 2px solid {VIOLET}; }}
.date .m {{ font-size: 30px; letter-spacing: .16em; color: {SOFT}; font-weight: 500; }}
.date .d {{ font-family: 'Space Grotesk'; font-weight: 700; font-size: 104px; line-height: 1; margin-top: 6px; }}
.cta-h {{ font-size: 150px; line-height: 1; }}
.cta-s {{ margin-top: 40px; font-family: 'Space Grotesk'; font-weight: 600; font-size: 60px; line-height: 1.15; }}
.cta-s .a {{ color: {SOFT}; }}
"""


def e(s):
    return html.escape(s, quote=False).replace("'", "\u2019")


def page(label, i, n, inner, deco="", last=False):
    inner = inner.replace("'", "\u2019")  # typographic apostrophes; inner HTML uses only double-quoted attributes
    swipe = "" if last else '<span class="swipe">Swipe &rarr;</span>' if i == 1 else f'<span class="swipe">&rarr;</span>'
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head>
<body><div class="slide">{deco}
<div class="top"><span class="label">{e(label)}</span><span class="count">{i}/{n}</span></div>
<div class="main">{inner}</div>
<div class="foot"><span>azolute.one</span>{swipe}</div>
</div></body></html>"""


DECO_COVER = ('<div class="ring" style="width:620px;height:620px;right:-260px;top:-230px;opacity:.55"></div>'
              '<div class="ring" style="width:380px;height:380px;right:-140px;top:-110px;opacity:.3"></div>'
              '<div class="dot" style="width:46px;height:46px;right:150px;top:330px"></div>')
DECO_STAKE = '<div class="ring" style="width:520px;height:520px;left:-300px;bottom:-280px;opacity:.4"></div>'
DECO_CTA = ('<div class="ring" style="width:760px;height:760px;right:-380px;bottom:-360px;opacity:.45"></div>'
            '<div class="dot" style="width:40px;height:40px;right:240px;bottom:470px"></div>')

BOOKMARK = (f'<svg width="120" height="150" viewBox="0 0 120 150" style="margin-bottom:56px">'
            f'<path d="M14 10 h92 a4 4 0 0 1 4 4 v126 l-50 -32 l-50 32 v-126 a4 4 0 0 1 4 -4 z" '
            f'fill="none" stroke="{VIOLET}" stroke-width="10" stroke-linejoin="round"/></svg>')


def cover(hook_html, sub):
    return f'<h1 class="hook">{hook_html}</h1><p class="sub">{e(sub)}</p>', DECO_COVER


def stake(head_html, body):
    return f'<h2>{head_html}</h2><p class="body" style="font-size:46px;color:{TEXT}">{e(body)}</p>', DECO_STAKE


def idea(head, body, eyebrow=None, stat=None, tip=None, src=None, extra=""):
    out = ""
    if eyebrow:
        out += f'<span class="eyebrow">{e(eyebrow)}</span>'
    if stat:
        out += f'<div class="stat">{e(stat)}</div>'
    out += f'<h2>{e(head)}</h2><p class="body">{body}</p>'
    out += extra
    if tip:
        out += f'<div class="tip"><div class="k">Tip</div><div class="v">{tip}</div></div>'
    if src:
        out += f'<p class="src">{e(src)}</p>'
    return out, ""


def recap(head, rows, note=""):
    r = "".join(f'<div class="row"><div class="n">{k}</div><div><div class="t">{e(t)}</div><div class="d">{d}</div></div></div>'
                for k, (t, d) in enumerate(rows, 1))
    return f'<h2 style="font-size:64px;margin-top:20px">{e(head)}</h2><div class="list">{r}</div>' + (f'<p class="note">{note}</p>' if note else ""), ""


def cta():
    return (f'{BOOKMARK}<h1 class="cta-h">Save this</h1>'
            f'<p class="cta-s">Follow <span class="a">@azolute.ai</span><br>for daily AI tips</p>'), DECO_CTA


SRC = "Installs: skills.sh, 3 Dec 2026"

POSTS = {
    "claude-skills-most-installed": ("Claude skills", [
        cover('<span class="a">1.2M</span> installs for one Claude skill',
              "The 6 most-installed skills in Anthropic's official repo, what each does, and one tip for each."),
        stake('Same Claude.<br><span class="a">Better results.</span>',
              "A skill is a set of instructions Claude opens only when your task needs it. Less explaining, more consistent work."),
        idea("Pages that don't look templated",
             "For anyone making a landing page, a site or an app screen. It pushes Claude toward a clear design direction.",
             eyebrow="#1 · frontend-design", stat="1.2M installs",
             tip="Tell it the subject, the audience and the page's one job.", src=SRC),
        idea("Build and test your own skills",
             "For anyone who keeps giving Claude the same instructions. It interviews you, writes the skill and tests it.",
             eyebrow="#2 · skill-creator", stat="450.3K installs",
             tip="After a chat that went well, say: &ldquo;turn this into a skill.&rdquo;", src=SRC),
        idea("Create, read and edit PowerPoint",
             "For founders, teams and teachers. It builds .pptx decks, edits existing ones and pulls the text out of slides.",
             eyebrow="#3 · pptx", stat="270.4K installs",
             tip="Upload your own template so new decks match your style.", src=SRC),
        idea("Merge, split, fill and read PDFs",
             "For everyday desk work. It pulls out text and tables, merges or splits files, fills forms and reads scans.",
             eyebrow="#4 · pdf", stat="243.8K installs",
             tip="Ask it to make a scanned PDF searchable.", src=SRC),
        idea("Word and Excel files",
             "",
             eyebrow="#5 · docx   ·   #6 · xlsx",
             extra=(
                 '<div class="mock" style="margin-top:44px"><div class="lbl">docx · 231.7K installs</div>'
                 '<div class="val">Word files, tracked changes included.</div>'
                 f'<div class="val" style="color:{SOFT};margin-top:10px">Tip: ask for edits as tracked changes.</div>'
                 '<div class="sep"></div><div class="lbl">xlsx · 211.6K installs</div>'
                 '<div class="val">Builds, cleans and fixes spreadsheets.</div>'
                 f'<div class="val" style="color:{SOFT};margin-top:10px">Tip: hand it a messy export to tidy.</div></div>'),
             src=SRC),
        recap("The 6 skills, in one list", [
            ("frontend-design", "Distinctive pages · give subject, audience, job"),
            ("skill-creator", "Your own skills · &ldquo;turn this into a skill&rdquo;"),
            ("pptx", "Decks · upload your template"),
            ("pdf", "Merge, split, fill · make scans searchable"),
            ("docx", "Word · ask for tracked changes"),
            ("xlsx", "Spreadsheets · tidy messy exports"),
        ], note="Find them in Claude: <b>Customize &gt; Skills</b>.<br>"
                "<b>Safety:</b> skills can run code. Use trusted sources only."),
        cta(),
    ]),
    "make-your-own-claude-skill": ("How to · skill-creator", [
        cover('Stop pasting the <span class="a">same prompt</span>',
              "Turn it into a Claude skill in 5 steps. No code needed."),
        stake('Write it once.<br><span class="a">Claude reuses it.</span>',
              "A skill stores your instructions. Claude loads it by itself when a task matches, so you stop correcting the same things every week."),
        idea("Pick one task you repeat",
             "A weekly report, a client email, an invoice check. Write it in one sentence, plus what a good result looks like.",
             eyebrow="Step 1",
             extra=('<div class="mock"><div class="lbl">Task</div><div class="val">Turn meeting notes into a client recap email.</div>'
                    '<div class="sep"></div><div class="lbl">Good result</div>'
                    '<div class="val">Under 150 words, 3 action items, friendly tone.</div></div>')),
        idea("Turn on two switches",
             "<b>Settings &gt; Capabilities</b>: file creation. Then <b>Customize &gt; Skills</b>: skill-creator.",
             eyebrow="Step 2",
             extra=('<div class="mock"><div class="toggle"><div class="tt">Code execution and file creation'
                    '<small>Called &ldquo;Create and edit files&rdquo; in the new layout</small></div><div class="sw"></div></div>'
                    '<div class="sep"></div><div class="toggle"><div class="tt">skill-creator'
                    '<small>Anthropic&rsquo;s skill for making skills</small></div><div class="sw"></div></div></div>')),
        idea("Ask Claude to build it",
             "Type the line below, then answer its questions about format and edge cases.",
             eyebrow="Step 3",
             extra='<div class="mock" style="display:flex;flex-direction:column"><div class="bubble">Use skill-creator to make a skill for my client recap emails.</div></div>',
             tip="Great chat already? Say &ldquo;turn this into a skill.&rdquo;"),
        idea("Test it on real work",
             "Run two or three real requests. Fix what's off: highlight text in the skill file, click <b>Edit with Claude</b>, say what to change.",
             eyebrow="Step 4",
             extra=('<div class="mock"><div class="lbl">Try</div><div class="val">&ldquo;Write the recap for today&rsquo;s call with Maya.&rdquo;</div>'
                    f'<div class="sep"></div><div class="lbl">Check</div><div class="val">150 words? 3 action items? <span style="color:{SOFT}">Edit, rerun.</span></div></div>')),
        idea("Save it to your skills",
             "Ask Claude for the skill as a ZIP file. Upload it, then turn it on.",
             eyebrow="Step 5",
             extra=('<div class="mock"><div class="path"><span class="chip">Customize</span><span class="arrow">&rsaquo;</span>'
                    '<span class="chip">Skills</span><span class="arrow">&rsaquo;</span><span class="chip">+</span><span class="arrow">&rsaquo;</span></div>'
                    '<div class="path" style="margin-top:16px"><span class="chip">Create skill</span><span class="arrow">&rsaquo;</span><span class="chip on">Upload a skill</span></div></div>')),
        recap("Your own skill in 5 steps", [
            ("Pick one task you repeat", "One sentence + what a good result looks like"),
            ("Turn on two switches", "File creation, then skill-creator"),
            ("Ask Claude to build it", "&ldquo;Use skill-creator to make a skill for &hellip;&rdquo;"),
            ("Test it on real work", "2&ndash;3 real requests, then Edit with Claude"),
            ("Save it to your skills", "Get a ZIP, upload in Customize &gt; Skills"),
        ], note="<b>Safety:</b> skills can run code. Only upload skills you&rsquo;ve read."),
        cta(),
    ]),
    "claude-this-week-dec-2026": ("This week in Claude", [
        cover('<span class="a">2 Claude deadlines</span> this month. Ready?',
              "Sonnet 4.6 leaves the menu Dec 8. claude.ai/design closes Dec 14. Plus: Claude on Apple Watch."),
        stake('Claude changed<br><span class="a">3 things</span> this week',
              "Two come with a deadline and take a minute to handle. One you can try today, on your wrist."),
        idea("Claude Design moved into Claude",
             "Since Dec 1 it's an artifact type inside Claude, on every plan. The standalone site, claude.ai/design, closes on December 14.",
             eyebrow="Change 1 · Dec 1",
             extra='<div style="margin-top:56px"><div class="date"><span class="m">DEC</span><span class="d">14</span></div></div>'),
        idea("Two ways to keep projects",
             "In each project you own, choose <b>Move to Claude</b> or download a <b>ZIP</b>. Chats and comments aren't included. A move can't be undone.",
             eyebrow="Before Dec 14",
             extra=('<div class="mock"><div class="path"><span class="chip on">Move to Claude</span>'
                    f'<span class="arrow" style="padding:0 8px">or</span><span class="chip">Download ZIP</span></div></div>')),
        idea("Dec 8: Sonnet 4.6 leaves the menu",
             "On Free, Pro, Max and Ultra. Nothing is deleted. Some chats and scheduled tasks won't switch alone: pick Sonnet 5.5 in each.",
             eyebrow="Change 2 · Dec 8",
             extra='<div style="margin-top:56px"><div class="date"><span class="m">DEC</span><span class="d">8</span></div></div>'),
        idea("Claude is now on Apple Watch",
             "Since Dec 1, on every plan. Start a voice chat or approve actions from your wrist. Update Claude on your iPhone first.",
             eyebrow="Change 3 · Dec 1",
             extra=(f'<div style="margin-top:56px;display:flex;align-items:center;gap:0">'
                    f'<div style="width:150px;height:180px;border-radius:44px;border:8px solid {VIOLET};display:flex;align-items:center;justify-content:center">'
                    f'<div style="width:62px;height:62px;border-radius:50%;background:{SOFT}"></div></div>'
                    f'<div style="width:14px;height:44px;background:{VIOLET};border-radius:4px"></div></div>')),
        recap("This week in Claude", [
            ("Dec 1 · Claude Design moved into Claude", "Now an artifact type, every plan"),
            ("Dec 1 · Claude on Apple Watch", "Voice chats from your wrist, every plan"),
            ("Dec 8 · Sonnet 4.6 leaves the menu", "Pick Sonnet 5.5 in chats that don&rsquo;t switch"),
            ("Dec 14 · claude.ai/design closes", "Move to Claude or download a ZIP first"),
        ]),
        cta(),
    ]),
}


def main():
    out = sys.argv[1]
    for slug, (label, slides) in POSTS.items():
        d = os.path.join(out, slug)
        os.makedirs(d, exist_ok=True)
        n = len(slides)
        for i, (inner, deco) in enumerate(slides, 1):
            with open(os.path.join(d, f"{i:02d}.html"), "w") as f:
                f.write(page(label, i, n, inner, deco, last=(i == n)))
        print(slug, n, "slides")


if __name__ == "__main__":
    main()
