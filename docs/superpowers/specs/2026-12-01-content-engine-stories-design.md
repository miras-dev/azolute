# Content Engine stories: short design

Date: 2026-12-01. Status: approach chosen by Miras (option a); design for
approval.

## Why

The Content add-on (€290/month, and the €390 version) promises "8 Instagram
stories a month, built from the same material and approved in the same
flow". The Content Engine makes only feed posts today. Miras paused reels on
1 Dec so that posts and stories run first.

## Goals, non-goals, anti-goals

- Goals: every approved post also goes up as an Instagram story, with no
  extra work for the owner; 8 posts a month means 8 stories.
- Non-goals: stories with their own content (specials, behind the scenes,
  reminders); a story-only path where the owner sends a photo marked "story"
  (option c, later if clients ask); stickers, polls or link stickers (the
  Instagram API can't add them); reels.
- Anti-goals: anything published without the owner's tap; a second tap or
  extra messages for every post; a change to the `content_review` template
  (it would need Meta's approval again and delay the test run).

## Approaches

1. **Chosen (Miras, 1 Dec): a story version of each post.** The post's
   picture on a tall branded frame with one short line; the same Approve
   tap publishes post and story.
2. Stories with their own content: more useful to a café, but needs its own
   planner, its own previews and more taps from the owner.
3. Option 1 plus a story-only path for photos the owner sends with the word
   "story": possible later, on top of option 1.

## Design

- **What a story looks like:** 1080×1920 JPEG. The post's picture (1080×1080
  for AI pictures, 1080×1350 for the owner's photos) sits in the upper part
  of the frame on the client's brand colour; under it one short line
  (`story_text`, at most about 60 characters, no hashtags) and the client's
  Instagram handle. Drawn with n8n's Edit Image node, the same node that
  crops posts today.
- **Where the line comes from:** Claude writes `story_text` together with the
  caption in all three places that write or rewrite a post: Plan Post, the
  owner's photo path, and the Edit revision in Owner Replies. An Edit note
  can change the story line too.
- **When the story picture is made:** in Render & Preview, right after the
  post picture, stored in `content_media` like the post picture and served by
  the Media Server under its own key.
- **What the owner sees** *(my call)*: the preview stays the approved
  `content_review` template, with the post picture. The story line is added
  to the template's caption text as "Story: …" so the owner reads it before
  tapping. The story picture itself is a fixed layout of the picture they
  see. After Approve, the "Published" reply includes the story picture and
  both links; the owner's tap opens WhatsApp's 24-hour window, so this needs
  no template.
- **Publishing:** on Approve, Owner Replies publishes the post first (as
  today), then the story (`media_type=STORIES`, `image_url` = the story
  picture), then tells the owner. Both pictures are deleted from
  `content_media` after publishing, or after Skip.
- **If the story fails but the post went up:** the post stays; the owner is
  told "The post is live; the story didn't go up", and tapping Approve again
  retries only the story. *(my call)*
- **Per client:** `stories_enabled` in `content_settings` (on by default),
  so a client can have posts without stories. *(my call)*
- **New fields:** `content_posts`: `story_text`, `story_media_url`,
  `story_status`, `story_ig_id`. `content_settings`: `stories_enabled`,
  `story_bg_color`, `story_text_color`.

## Constraints

- Built after the test run's first post has gone through (posts, WhatsApp
  preview and Instagram publish working), so this chat and the test-run chat
  don't edit Render & Preview and Owner Replies at the same time. The story
  picture step can be tried on its own in n8n before then, because it needs
  no Meta account.
- Instagram stories disappear after 24 hours; the story is published at the
  same moment as the post.
- The exports in `docs/n8n/` are refreshed after the change, and
  `docs/content-engine-setup.md` describes stories.

## Left to the builder

The exact layout (margins, line position, font: check which fonts n8n's
image node has on the server; if no good one, the frame without the text
line is acceptable for the first version), the field names in Claude's
output schemas, the wait time before publishing the story, and how the
story status is shown in the post row.
