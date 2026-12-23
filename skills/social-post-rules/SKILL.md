---
name: social-post-rules
description: Platform rules for social media posts on LinkedIn, X (Twitter), Reddit, Facebook and Instagram, covering length, the first line, where the link goes, image sizes, hashtag limits, bio limits and which post types and formats suit a kind of business. Use when asked how long a LinkedIn post should be, what the character limit is on X, where to put the link, what image size to use, which type of post a restaurant, a shop or a software company should make, what the post formats are, or before writing any social post so it is built for the place it is read.
metadata:
  version: 1.1.0
---

# Social post rules

A post built for LinkedIn reads badly on Reddit. These are the defaults for each platform, so every post fits the place it is read. A brand's own settings win over any default here.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## Pick the post before you write
1. **Platform.** One post is written for one platform.
2. **Business category.** Software, ecommerce, local service, agency, B2B services, creator, publisher, restaurant, healthcare, real estate, education or nonprofit.
3. **Post type.** Offer the short list that fits the category, with the full list one step away.
4. **Goal.** Awareness, trust, engagement, demand, community or recruiting.
5. **Angle.** Show two or three options and let the person pick before drafting.

Twelve shapes cover almost every post type. They are argument, announcement, offer, spotlight, proof, how to, story, inside look, question, notice, teaser and appeal. The order of the moves for each shape, its first line, the proof it needs and the short list for each kind of business are in `references/post-shapes.md`. A type that needs proof, such as a customer story, original data or a before and after, must have facts behind it. No facts means no post of that type.

## Platform quick rules

| Platform | Length | First line | Link goes | Format |
|---|---|---|---|---|
| LinkedIn | 150 to 300 words, 3,000 characters at most | Must work before "see more", about 140 characters on a phone and 210 on desktop | First comment | Short paragraphs, image 1080x1350 |
| X | 280 weighted characters, a link counts as 23 | The whole point in the first line | In a reply | One post, or a thread of 4 to 7 posts |
| Reddit | Title up to 300 characters, body 200 to 350 words | A plain title with no product name and no pitch | Only where the subreddit allows it | Text post, answer first |
| Facebook | 60 to 250 words | Hook in the first line | First comment | Image 1080x1350 |
| Instagram | 40 to 200 words | The first 125 characters carry the post | Link in bio | Image or carousel 1080x1350 |

More detail for each platform is in `references/platforms.md`, with the limits for Threads, Bluesky, bios and profiles.

## Hashtag limits

| Platform | Tags |
|---|---|
| LinkedIn | 0 to 3 |
| X | 0 to 1 |
| Facebook | 0 to 2 |
| Instagram | 0 to 5 |
| Reddit | 0, Reddit has no hashtags |

Choosing the tags is the job of `hashtag-research`.

## How often to post
No platform sets this. The right number is the one the team can keep up, worked out from the hours they have. That sum is done in `social-media-strategy`, so hand the question over.

## Voice rules for every platform
- Write like one person talking to a peer. One idea per post.
- Specific beats general. Use a number, a name or a real example from the facts supplied.
- No fear language, no guarantees and no experience the writer did not have.
- A post about competitors criticises behaviour anyone can verify and names no company unless the brand allows it.
- Every figure comes from the facts supplied. A figure with no source is an error.

## Which skill writes what

| Job | Skill |
|---|---|
| A LinkedIn post | `linkedin-post-writer` |
| An X post or thread, or a short post for Threads or Bluesky | `x-thread-writer` |
| A Reddit post or answer | `reddit-post-writer` |
| A Facebook post or an Instagram caption | `facebook-instagram-captions` |
| A carousel | `carousel-writer` |
| A bio | `social-bio-writer` |
| A LinkedIn profile or company page | `linkedin-profile-optimization` |

## Process
1. Confirm platform, post type, angle and facts.
2. Draft with the writer skill for that platform.
3. Check the draft with `post-quality-gate`.
4. Add hashtags and place the link.
5. Show the post, the check results and the hashtags. Everything is a suggestion until the person approves it. Never post.

## Rules that matter
- These numbers were set in December 2026. Platforms change them, so say when a limit could not be confirmed.
- Link placement is a default. Some brands keep the link in the body, and their setting wins.
- When the facts are missing, ask for them before drafting.
