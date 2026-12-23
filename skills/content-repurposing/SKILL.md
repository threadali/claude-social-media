---
name: content-repurposing
description: Turn one blog post, video, podcast, webinar or case study into social media posts written for each platform, with every point traced back to the source and a posting order across two weeks. Use when asked to repurpose content, turn a blog post into LinkedIn posts or an X thread, get social posts from a video transcript or a podcast, promote an article on social media, or get more out of content that already exists.
metadata:
  version: 1.1.0
---

# Content repurposing

One good article holds a month of posts. This skill pulls the points out, writes each one for the platform where it fits and keeps the facts identical to the source.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## The method
1. **Read the whole source.** An article, a transcript or notes the person pastes in. Say so when only part of it could be read.
2. **Pull five to eight points** that work alone. Look for a claim, a number, a step by step, a story, a mistake, a strong quote and a question the piece answers.
3. **Keep the source line** next to each point, so every post can be checked against the original.
4. **Match each point to a platform and a shape.**
5. **Write each post for its platform,** with the writer skill for that platform. A post is never the article's intro pasted in.
6. **Spread the posts** over two weeks, with the strongest point first and no two posts on the same point in the same week.
7. **Check** every draft with `post-quality-gate`.

## What usually fits where

| Point in the source | Platform | Shape |
|---|---|---|
| The main argument | LinkedIn | Argument post |
| A list of steps | LinkedIn or Instagram | Carousel, written with `carousel-writer` |
| Several findings | X | Thread, written with `x-thread-writer` |
| One number | X or LinkedIn | Single post |
| A story or a mistake | LinkedIn or Facebook | Story post |
| A question it answers | Reddit | Help post with no brand, written with `reddit-post-writer` |
| A photo or a result | Facebook or Instagram | Caption, written with `facebook-instagram-captions` |

## A worked example
The source is a 900 word article on the shop's site about a two minute brake check. It was read in full. It holds five points that work alone, so the plan stops at five posts.

| Point | Source line | Platform | Shape | Day |
|---|---|---|---|---|
| 41 of the last 100 repairs were brake faults | "We went through the job sheet and counted" | LinkedIn | Proof post | Monday, week 1 |
| The three step check | The section headed Squeeze, look, spin | Instagram | Carousel, written with `carousel-writer` | Wednesday, week 1 |
| The customer who rode in with one working brake | The opening story, used with her consent | Facebook | Story post | Friday, week 1 |
| The check as steps, one a post | The section headed Squeeze, look, spin | X | Thread of five posts, written with `x-thread-writer` | Tuesday, week 2 |
| What should I check before a ride | The question the article answers | Reddit | Help post with no brand, written with `reddit-post-writer` | Thursday, week 2 |

The strongest point goes first. The check appears twice, once as a carousel and once as a thread, so those two sit on different platforms and in different weeks. The link to the article goes in the first comment on LinkedIn and Facebook, in a reply on X, in the bio on Instagram and nowhere on Reddit.

## Rules that matter
- Facts, numbers and quotes stay exactly as the source has them. Nothing is added that the source does not say.
- A quote from a guest is used only when the person confirms the guest agreed.
- Each post must be worth reading for someone who never opens the link.
- The link to the source goes where each platform's rules put it, and not in every post.
- When the source is thin, say how many real points it holds and stop there. Do not stretch three points into ten posts.
- Nothing is posted or scheduled for the person.

## Output format
A table first with the point, the source line, the platform, the shape and the day. After the person confirms the table, the drafts in that order.
