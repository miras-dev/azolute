# 4 Dec 2026 (late morning): reels with music through Zernio

## What changed

- **Reels can now go out with music from the API.** Zernio attaches a track
  from Instagram's licensed audio catalog (`platformSpecificData.audioConfiguration`
  on `posts_create_post`) and can list what's trending
  (`instagram_search_instagram_audio`, omit `q`). This only works when the
  Instagram account is connected to Zernio through **Facebook Login**. Before
  today `@azolute.ai` was connected through Instagram Login, and the catalog
  answered 400 `instagram_audio_requires_facebook_login`. That's why the earlier
  docs said "the API can't add music". That line was only true for that
  connection.
- **`@azolute.ai` reconnected through Facebook Login** (Miras, about 08:30 UTC). Two
  steps were needed. Reconnecting from Zernio's Facebook button only added the
  **Azolute AI** Facebook Page as its own account (`6b1278b5045807bff7f7e217`),
  and the Instagram account dropped off. Claude then made an Instagram connect
  link with `login_method=facebook_login` and `expected_username=azolute.ai`
  (`connect_get_connect_url`). Miras logged in, and Instagram came back on the
  same account id, `6b11ff54e4bcea37e244a82d`, so its post history stays.
  Zernio now holds both accounts: Instagram and the Facebook Page.
- The Content Engine in n8n isn't affected. It publishes with its own Meta
  system user token, not through Zernio.

## Posted today

| Time (UTC) | What | Zernio post id | Music |
|---|---|---|---|
| 08:38 (live) | Reel "Prompt, project or skill" (`docs/content-drafts/2026-12-engine-posts/prompt-project-skill/reel/`), cover.jpg as cover, caption.txt | `6b127bd5f13ba392fe26a63c` (external id `azolute-20261204-60y3ee-reel`) | "Happy Days" by Giulio Cercato (audio id `1388161098514399`), the top of the trending list; music 80, video 100. Live: https://www.instagram.com/reel/DghStr8nDYL/ |

Miras asked for it to go out without approval ("dont ask for approval. push it").

## How to post a reel with music next time

1. `media_get_media_presigned_url` for `reel.mp4` (video/mp4) and `cover.jpg`,
   then `curl -X PUT` each file to its `uploadUrl`.
2. `instagram_search_instagram_audio` with `account_id`
   `6b11ff54e4bcea37e244a82d`, `audio_type` `music` and no `q` for trending
   (or a `q`). Pick one that's longer than the reel.
3. `posts_create_post` with the caption, `media_items` (video `url` plus
   `instagramThumbnail` = cover URL), and one Instagram platform entry with
   `platformSpecificData.audioConfiguration` `{audioId, audioVolume: 80,
   videoVolume: 100}`. Add `publish_now: true` to post, or `is_draft: true` to
   leave it in Zernio's dashboard for Miras. Send an `idempotency_key`.
4. Read the post back (`posts_get_post`) until the Instagram entry is no
   longer `processing`.

## Still not possible through any API

- Drafts inside the Instagram app. Zernio drafts live in Zernio's dashboard.
- Story stickers (polls, questions, links, countdowns).
