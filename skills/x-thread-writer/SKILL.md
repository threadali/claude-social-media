---
name: x-thread-writer
description: Write posts and threads for X (Twitter) that fit the character limit, put the point in the first line and read like a person wrote them, with a real character count on every post from a counting script. Use when asked to write a tweet, an X post, a Twitter thread, tweet ideas from an article or a launch, to turn a blog post into a thread, to shorten a post to 280 characters, to count the characters of a tweet, to fix a thread that loses people after the first post, or to write a short post for Threads or Bluesky. Load it before writing anything for X, Threads or Bluesky, however short.
metadata:
  version: 1.1.0
---

# X thread writer

On X the first line is the whole pitch. This skill decides whether the idea is one post or a thread, writes it inside the limit and shows the count for every post.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## What to ask for first
- The facts. The numbers, the names that may be used and the link, if there is one.
- Who it is for.
- Whether the account has longer posts turned on. Without an answer, write for 280.

## One post or a thread
- **One post** when there is one point. Most ideas are one post.
- **A thread** when there are four to seven points that each make sense alone, such as steps, findings or the beats of a story.
- **Neither** when the idea needs a long argument. Suggest LinkedIn or an article and offer one post that points to it.

## The method for one post
1. Write the point as one sentence with no warm up.
2. Add the one detail that makes it believable, such as a number or a name from the facts supplied.
3. Count the characters with the script below. Never count by eye.
4. Give three versions in different styles and let the person pick.

## The method for a thread
1. **Post 1** is a complete claim that works alone. It says what the reader gets and why this writer can say it.
2. **Posts 2 to 6** make one point each. Start each with the point, then the detail.
3. **The last post** gives the takeaway or asks one question. The link goes in a reply under it.
4. Number the posts only when the order matters.
5. Check that any single post could be quoted alone and still be true.
6. Run the script on the whole thread and fix every problem it prints.

## How X counts characters

| What | Counts as |
|---|---|
| A letter, a digit, a space or common punctuation | 1 |
| An emoji, including one built from several parts such as a flag or a family | 2 |
| A Chinese, Japanese or Korean character | 2 |
| Any link, whatever its length | 23 |
| A line break | 1 |

The limit is 280. Paid accounts can post up to 25,000 characters, but only the first 280 or so show before the cut, so the first lines still carry the post.

## Count with the script
It needs Python 3 and nothing else. Save the post in a text file. For a thread, put a line with three hyphens between posts. Start the last block with `reply:` when it is the reply that holds the link.

```
python scripts/count_x_chars.py thread.txt
```

Run on `assets/sample-thread.txt`, a thread with faults left in on purpose, it prints this.

```
platform x, limit 280, posts 5, plus a reply
post      count          text
   1    24/280   ok      A thread on bike brakes.
   2   299/280   OVER    41 of our last 100 repairs were brake faults....
   3    99/280   ok      Squeeze both levers. If one pulls further tha...
   4   144/280   ok      it usually means the cable has stretched or t...
   5    98/280   ok      Spin each wheel and listen. Rubbing means the...
   r    69/280   ok      The full two minute check with photos is here...
problem  post 2 is 299 characters, 19 over the limit of 280
problem  2 hashtags found, X posts take one at most
problem  post 1 opens with the word thread, start with the claim
problem  post 3 runs on into post 4, do not split one sentence over two posts
FAIL with 4 problem(s)
```

Fix what it lists and run it again until it prints PASS. Use `--limit 25000` for an account with longer posts.

## A worked example
The facts supplied were a job sheet count of 41 brake faults in the last 100 repairs, a two minute home check in three steps, and a link. The thread after one fix round, with the counts the script printed.

| Post | Text | Count |
|---|---|---|
| 1 | 41 of our last 100 bike repairs were brake faults. Most would have shown up in a two minute check at home. This is the check we do in the shop. | 143 |
| 2 | Squeeze both levers. If one feels soft or pulls back further than the other, it needs a look. | 93 |
| 3 | Look at the pads. You want to see pad left on both sides, sitting square on the rim or the disc. | 96 |
| 4 | Spin each wheel and listen. Rubbing or scraping means something is out of line. | 79 |
| 5 | That is the whole check. Two minutes, no tools. What do you check before you ride to work? | 90 |
| Reply | The check step by step, with photos, is at example.com/brake-check | 66 |

Post 1 works alone, every post makes one point, there is no hashtag and the link sits in the reply.

## Threads and Bluesky
The same method fits other short text platforms. Only the limit changes, and both count every character as 1.

| Platform | Limit | Run |
|---|---|---|
| Threads | 500 | `python scripts/count_x_chars.py post.txt --platform threads` |
| Bluesky | 300 | `python scripts/count_x_chars.py post.txt --platform bluesky` |

Say that the count is plain characters and that the person should confirm it in the app before posting. The thread rules for X, such as one hashtag at most, are only checked for X.

## Rules that matter
- No "A thread" and no thread emoji as an opener. Start with the claim.
- No "Let's dive in", no "Here's what I learned" with nothing after it, no "Follow me for more" as the last post.
- One hashtag at most. Usually none.
- Do not split one sentence over two posts.
- Longer posts exist for paid accounts. Ask whether the account has them before using that length.
- Figures and names come only from the facts supplied.
- Check the draft with `post-quality-gate`. Nothing is posted for the person.

## Output format
A table with the post number, the text and the weighted character count from the script. Any post over the limit is rewritten before it is shown. Then the reply that holds the link. When the script could not be run, say the counts are estimates.
