# Azolute: project notes for Claude

Before starting any task, read `docs/START-HERE.md`. It says where the
business plan, the 2026–2028 market research, the n8n automations and the
app.azolute.one build stand, and what comes next.

- A push to `main` deploys the website (`.github/workflows/deploy.yml`).
  `docs/` and `.claude/` are not uploaded, **except `.html` files: every
  `.html` anywhere in the repo is uploaded** (only `stash/` and `de/` are
  skipped). Never put a working `.html` file under `docs/`; any `.html`
  change goes live.
- Several chats often work at once: before merging to `main`, check other
  `claude/...` branches for newer versions of the same files.
- Never commit `research_notes/`, `reports/`, secrets or client deal terms.
- After a session's work, add a change log in `docs/changes/` and update
  `docs/START-HERE.md`.
- Azolute's Instagram (since 4 Dec 2026): don't run Content Engine · Plan Post
  (paused; it makes the old flat Gemini pictures). Until the Canva step is
  built, Claude designs each post and story in the Autopilot brand look (since
  5 Dec: the horizon, Sora hooks, Inter text; `scripts/carousels/build_engine_post.py`,
  reels `build_engine_reel.py`, style in `scripts/carousels/autopilot.py`) and
  sends it for approval with the manual-only n8n workflow Send Prepared Post. See
  `docs/changes/2026-12-04-claude-designed-posts-and-plan-post-paused.md` and
  `docs/changes/2026-12-05-instagram-autopilot-look.md`. The heading font is
  Sora, not Panchang.
  Reels go out through Zernio with a trending track from Instagram's catalog
  (`@azolute.ai` is connected through Facebook Login since 4 Dec):
  `docs/changes/2026-12-04-reels-with-music-through-zernio.md`.
