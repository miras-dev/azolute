# 3 Dec 2026: Meta's MCP servers checked (useful for setup, not connected yet)

Miras asked whether <https://developers.facebook.com/documentation/mcp> helps
Azolute. Short answer: **yes, as a setup helper for the WhatsApp work; no
change to how the n8n automations run.** Nothing was connected or tested, and
no workflow or website file changed. This note is what the pages said on
2 Dec 2026.

## What it is

Meta hosts three official remote MCP servers. Claude signs in with Miras's
Facebook login (OAuth with PKCE; no app secret or token is pasted anywhere).

| Server | Address | Status | Use for Azolute |
|---|---|---|---|
| WhatsApp Business Tools | `https://mcp.facebook.com/whatsapp_business_tools` | Beta, rolling out gradually | High |
| Meta Social Technologies (was "Meta Developer Tools") | `https://mcp.facebook.com/devtools` | Beta, rolling out gradually | Medium |
| Meta Ads | `https://mcp.facebook.com/ads` | Not read | None for now (the plan has no ads) |

The documentation page itself is not a server; don't add its address as a
connector.

Clients Meta lists as supported: Claude Code, Claude Desktop, ChatGPT, Codex
(app and CLI); Cursor for the Social Technologies server only. **n8n is not
listed**, and Meta says unlisted clients aren't supported.

## What the tools would take over

WhatsApp Business Tools (tool names start `whatsapp_biz_`):

- **Templates:** list, get, create, update, delete. Covers `content_review`
  (`docs/your-steps.md` step 0.4), the cutover templates
  (`docs/whatsapp-cutover-runbook.md` A5) and the German ones
  (`docs/legal/ai-notice-texts-de.md`), and checking when Meta approves them.
- **Ids:** `whatsapp_biz_businesses`, `whatsapp_biz_accounts`,
  `whatsapp_biz_phone_numbers` read the WhatsApp Business Account ID and Phone
  number ID (step 0.3) and show who owns the Azolute number (runbook A2).
- **Business verification:** `whatsapp_biz_verify_business` checks it and can
  start it (runbook A3).
- **Webhooks:** `whatsapp_biz_configure_webhooks`,
  `whatsapp_biz_subscribe_webhook` (point Meta at the WhatsApp Hub).
- **Phone numbers:** add, send verification code, verify, register (cutover
  day).
- **Sending:** `whatsapp_biz_send_message`: free text inside the 24-hour
  window or an approved template; the docs say it confirms the recipient
  first.
- `whatsapp_biz_system_user_token` only returns a link to the Business
  Settings page; it does not create a token.
- `whatsapp_biz_configure_payments` exists; the docs don't say whether it
  shows the billing currency (the rupee check, `docs/your-steps.md` step 1).

Meta Social Technologies (tool names start `devtools_`):

- Create a Meta app (15 a day at most) and add a use case to it (a use case
  can't be removed again through this server).
- List apps, settings, app review status, compliance status, rate limits and
  API deprecations.
- List, subscribe and unsubscribe webhooks; `devtools_webhook_test` sends a
  **real** test event to the callback address (a way to test the Hub).
- Search Meta's developer docs.

## What it does not do

- **Runtime.** The Hub, the Inbox API and the Content Engine keep calling
  Meta's Cloud API from n8n with the system user token, as built. These
  servers are for an assistant doing setup, not for the message flow.
- **Instagram.** No Instagram publishing or account tools. Steps 0.2 and 0.6
  stay manual.
- **Tokens and n8n credentials.** Steps 0.5 and 0.7 stay Miras's.
- **Gemini, AWS, Hostinger.** Not Meta.

## Cautions

- Both useful servers are in beta and rolling out per account. If the account
  isn't included, sign-in answers "It looks like this app isn't available".
- Signing in gives access to **every business Miras administers**, including
  the live number that sends the café's booking messages. The tools can send
  messages and delete templates. Ask before any write on a live account, and
  prefer the test account.
- The WhatsApp server needs: admin of the business, a WhatsApp-enabled app
  Miras is admin of, and the WhatsApp Business Cloud API terms accepted. So
  part of step 0.3 may still have to come first.
- Meta's own warning: webhook payloads and documents can carry instructions
  aimed at the assistant. Treat what the tools return as data.
- Access is removed under Facebook **Settings → Your Activity → Business
  Integrations**.

## Not checked

- Whether a cloud Claude Code session (claude.ai/code) is accepted as a
  client. Meta lists "Claude Code" and "Claude Desktop"; only a try shows it.
- Whether the WhatsApp server works with Meta's free test number or only a
  registered one.
- Whether Miras's account is in the rollout.
- The two Meta Ads pages, and any pricing (none was stated on the pages read).

## To try it (Miras)

1. Open <https://claude.ai/customize/connectors> → add a custom connector for
   each of the first two addresses in the table → sign in with the Facebook
   account that runs Azolute's Meta business.
2. Start a **new** chat on `miras-dev/azolute` (connectors load when a chat
   starts) and say "the Meta connectors are on".
3. That chat first only reads (list businesses, accounts, numbers,
   templates), records what works here, then offers to create
   `content_review` on the test account.

Best moment: before step 0.4 of `docs/your-steps.md`.

## Pages read (2 Dec 2026)

- <https://developers.facebook.com/documentation/mcp>
- <https://developers.facebook.com/documentation/mcp/connect-an-mcp-client>
- <https://developers.facebook.com/documentation/mcp/devtools-mcp>
- <https://developers.facebook.com/documentation/mcp/whatsapp-business-tools-mcp>
