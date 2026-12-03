# Carousel 1: the most-installed official Claude skills

Draft for @azolute.ai, not published. 9 slides, 1080×1350 JPEG. Built by
`scripts/carousels/build_dec2026.py` + `render.mjs` (3 Dec 2026).

**Hook (cover):** "1.2M installs for one Claude skill" · shape: surprising fact · grade 8/10
(specific number and tool, true, slide 3 names the skill; a stranger who uses AI tools wants to know which one).

## Sources (all checked 3 Dec 2026)

| Fact | Source |
|---|---|
| Installs: frontend-design 1.2M, skill-creator 450.3K, pptx 270.4K, pdf 243.8K, docx 231.7K, xlsx 211.6K (anthropics/skills repo page) | https://skills.sh/anthropics/skills |
| frontend-design is the top Anthropic skill on the all-time leaderboard (#16 overall) | https://skills.sh/ |
| What each skill does, and every tip (template support in pptx, tracked changes in docx, formulas/cleaning in xlsx, OCR and forms in pdf, subject/audience/job in frontend-design, "turn this into a skill" in skill-creator's Capture Intent step) | https://github.com/anthropics/skills (read from a clone, commit `6e83444`, 1 Dec 2026), `skills/*/SKILL.md` |
| Word, Excel, PowerPoint and PDF skills are built in for all users once "Code execution and file creation" is on; skills live in Customize > Skills; custom skills upload as a ZIP | https://support.claude.com/en/articles/12512180-use-skills-in-claude |
| Claude loads a skill when the task matches its description; type `/` to pick one; skills you add aren't reviewed by Anthropic, so read SKILL.md first | https://claude.com/docs/skills |

**Couldn't verify, so left out:** GitHub star counts (GitHub's site and API were
blocked from this session). Which plans include skills: the help article says
Free, Pro, Max, Ultra, Team and Enterprise, the docs page leaves out Free, so
no plan is named in the post.

**Note on the numbers:** skills.sh counts installs made through its `skills`
command-line tool (mostly into coding agents), not use inside the Claude app.
The slides say "Installs: skills.sh, 3 Dec 2026" so this is clear.

## Alt text

1. Cover on a near-black background with violet rings: "1.2M installs for one Claude skill". Below: "The 6 most-installed skills in Anthropic's official repo, what each does, and one tip for each."
2. "Same Claude. Better results." A skill is a set of instructions Claude opens only when your task needs it. Less explaining, more consistent work.
3. #1 frontend-design, 1.2M installs. "Pages that don't look templated." For anyone making a landing page, a site or an app screen. Tip: tell it the subject, the audience and the page's one job.
4. #2 skill-creator, 450.3K installs. "Build and test your own skills." It interviews you, writes the skill and tests it. Tip: after a chat that went well, say "turn this into a skill."
5. #3 pptx, 270.4K installs. "Create, read and edit PowerPoint." Builds decks, edits existing ones, pulls text out of slides. Tip: upload your own template so new decks match your style.
6. #4 pdf, 243.8K installs. "Merge, split, fill and read PDFs." Pulls out text and tables, merges or splits files, fills forms, reads scans. Tip: ask it to make a scanned PDF searchable.
7. #5 docx, 231.7K installs: Word files, tracked changes included; tip: ask for edits as tracked changes. #6 xlsx, 211.6K installs: builds, cleans and fixes spreadsheets; tip: hand it a messy export to tidy.
8. Recap list of the 6 skills with one tip each. Find them in Claude under Customize > Skills. Safety: skills can run code; use trusted sources only.
9. Bookmark icon. "Save this. Follow @azolute.ai for daily AI tips."
