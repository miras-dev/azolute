# Carousel 2: make your own Claude skill with skill-creator

Draft for @azolute.ai, not published. 9 slides, 1080×1350 JPEG.

**Hook (cover):** "Stop pasting the same prompt" · shape: a mistake people make / do this instead · grade 8/10
(names a habit most Claude users have, the subline promises 5 steps with no code, and the post gives exactly 5 steps).

**Why this skill:** skill-creator is the #2 most-installed skill in Anthropic's
repo (450.3K on skills.sh, 3 Dec 2026), it's useful to anyone who repeats a
task, and it ends with something the reader keeps (their own skill).

## Sources (all checked 3 Dec 2026)

| Fact | Source |
|---|---|
| A skill pays off for tasks you repeat and keep correcting; write the task in one sentence plus what a good result looks like; the description is what Claude reads to decide; ask Claude to use skill-creator; check skill-creator is on in your skills on claude.ai; upload as a ZIP with the folder at the top level; one-off tasks and every-chat rules don't need a skill | https://claude.com/docs/skills/how-to.md |
| Settings > Capabilities > "Code execution and file creation" ("Create and edit files" in the new layout); Customize > Skills; "+" > "Create skill" > "Upload a skill" | https://support.claude.com/en/articles/12512180-use-skills-in-claude |
| "Edit with Claude" on skill files beside the chat; Record a skill (Cowork on Mac; Pro, Max, Ultra, Team) | https://support.claude.com/en/articles/12512198-how-to-create-custom-skills |
| skill-creator interviews you (intent, triggers, output format, edge cases) and can build a skill from the current chat ("turn this into a skill"); on claude.ai it runs test prompts one by one | https://github.com/anthropics/skills/tree/main/skills/skill-creator (SKILL.md, commit `6e83444`) |

**Couldn't verify, so worded around it:** whether claude.ai shows a one-click
"save skill" button after skill-creator finishes. skill-creator packages a
`.skill` file (a ZIP inside) and the help center documents ZIP upload, so the
post tells people to ask for a ZIP and upload it.

The task on slides 3–6 (client recap emails, "today's call with Maya") is an
illustrative example, not a real person.

## Alt text

1. Cover on a near-black background with violet rings: "Stop pasting the same prompt". Below: "Turn it into a Claude skill in 5 steps. No code needed."
2. "Write it once. Claude reuses it." A skill stores your instructions; Claude loads it by itself when a task matches.
3. Step 1, "Pick one task you repeat." Example card: Task, turn meeting notes into a client recap email. Good result, under 150 words, 3 action items, friendly tone.
4. Step 2, "Turn on two switches." Mock-up of two switches turned on: "Code execution and file creation" in Settings > Capabilities, and "skill-creator" in Customize > Skills.
5. Step 3, "Ask Claude to build it." Chat bubble: "Use skill-creator to make a skill for my client recap emails." Tip: great chat already? Say "turn this into a skill."
6. Step 4, "Test it on real work." Run two or three real requests; highlight text in the skill file, click Edit with Claude, say what to change.
7. Step 5, "Save it to your skills." Ask for a ZIP, then the path Customize, Skills, plus, Create skill, Upload a skill.
8. Recap of the 5 steps. Safety: skills can run code; only upload skills you've read.
9. Bookmark icon. "Save this. Follow @azolute.ai for daily AI tips."
