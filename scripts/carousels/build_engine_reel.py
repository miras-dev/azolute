#!/usr/bin/env python3
"""Reels for Claude-designed engine posts, in the same look as the Dec 2026 reels.

Reuses build_dec2026_reels.py (layout, motion, timing rule, timeline.md) with
a new REELS table. Writes HTML OUTSIDE the repo (every .html in the repo deploys).

Usage:
  python3 scripts/carousels/build_engine_reel.py <html-out-dir>
  node scripts/carousels/render_reel.mjs <html-out-dir> docs/content-drafts/2026-12-engine-posts
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_dec2026_reels as R  # noqa: E402
from build_dec2026_reels import chip  # noqa: E402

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
    R.REELS = REELS
    R.main()
