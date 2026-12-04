# 4 Dec 2026: lighter chat setup (less context used at the start)

## Why

New azolute chats started with about 30% of the 200k context already used.
Almost none of it was the repo (`.claude/CLAUDE.md` is about 350 tokens).
Most of it was what the account and the environment load into every session:
plugin skill lists, the claude-mem tools and banner, the superpowers startup
hook, and tools from connectors that have nothing to do with Azolute. Those
splits are estimates, not measured counts.

## What changed

1. **Azolute cloud environment, setup script** (changed by Claude, approved
   by Miras): it now installs only two plugins at user scope:
   - `claude-api@anthropic-agent-skills` (the n8n site chat and Content Engine
     call the Claude API)
   - `ui-ux-pro-max@ui-ux-pro-max-skill` (website and app design work is
     still going)

   No longer installed: `claude-mem`, `superpowers`, `example-skills`,
   `document-skills`, `academy-guide` and `discernment-nudge`. The Word, PDF,
   PowerPoint and Excel skills still come from the account's own
   `anthropic-skills`. The script only runs when a fresh container is built,
   so the change shows from the next new chat.
2. **claude.ai connectors** (Miras, at claude.ai/customize/connectors):
   AI_builder, Booking.com, Indeed and Upwork were turned off. n8n and Zernio
   stay on. Connectors apply to every chat, ClashCWL included.

## Expected result

A new azolute chat should start at roughly 15–20% instead of 30% (estimate).
The platform's own tools (cloud session, memory, artifacts) stay at about
25–35k tokens whatever is changed.

## If a plugin is needed again

Add it back to the Azolute environment's setup script (environment menu, edit
Azolute, Setup script), or ask Claude to propose the edit.

Note: older docs mention `docs/superpowers/specs/...`. That folder name stays;
only the plugin is gone.
