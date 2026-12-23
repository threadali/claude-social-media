---
name: x-thread-writer
description: Write posts and threads for X (Twitter) that fit the character limit, put the point in the first line and read like a person wrote them, with a character count on every post. Use when asked to write a tweet, an X post, a Twitter thread, tweet ideas from an article or a launch, to turn a blog post into a thread, to shorten a post to 280 characters, or to fix a thread that loses people after the first post. Load it before writing anything for X, however short.
metadata:
  version: 1.0.0
---

# X thread writer

On X the first line is the whole pitch. This skill decides whether the idea is one post or a thread, writes it inside the limit and shows the count for every post.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## One post or a thread
- **One post** when there is one point. Most ideas are one post.
- **A thread** when there are four to seven points that each make sense alone, such as steps, findings or the beats of a story.
- **Neither** when the idea needs a long argument. Suggest LinkedIn or an article and offer one post that points to it.

## The method for one post
1. Write the point as one sentence with no warm up.
2. Add the one detail that makes it believable, such as a number or a name from the facts supplied.
3. Count weighted characters. The limit is 280, a link counts as 23, and emoji count double.
4. Give three versions in different styles and let the person pick.

## The method for a thread
1. **Post 1** is a complete claim that works alone. It says what the reader gets and why this writer can say it.
2. **Posts 2 to 6** make one point each. Start each with the point, then the detail.
3. **The last post** gives the takeaway or asks one question. The link goes in a reply under it.
4. Number the posts only when the order matters.
5. Check that any single post could be quoted alone and still be true.

## Rules that matter
- No "A thread" and no thread emoji as an opener. Start with the claim.
- No "Let's dive in", no "Here's what I learned" with nothing after it, no "Follow me for more" as the last post.
- One hashtag at most. Usually none.
- Do not split one sentence over two posts.
- Longer posts exist for paid accounts. Ask whether the account has them before using that length.
- Figures and names come only from the facts supplied.
- Check the draft with `post-quality-gate`. Nothing is posted for the person.

## Output format
A table with the post number, the text and the weighted character count. Any post over 280 is rewritten before it is shown. Then the reply that holds the link.
