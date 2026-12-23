---
name: linkedin-post-writer
description: Write a LinkedIn post that sounds like the person posting it, built from real facts, with angle options first, a first line that works before "see more", short paragraphs and the link in the first comment. Use when asked to write a LinkedIn post, a LinkedIn post for a founder or a company page, a thought leadership post, a post about a win, a launch or a lesson, to turn notes into a LinkedIn post, or to fix a LinkedIn post that sounds like AI. Load it before writing any LinkedIn post, however short.
metadata:
  version: 1.1.0
---

# LinkedIn post writer

A LinkedIn post works when one real person says one specific thing to people who do the same kind of work. This skill gets there from your facts, in your voice, and stops before anything is posted.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## What to ask for first
- The facts. What happened, the numbers, the names that may be used.
- Who it is for and what the post should do, such as trust, demand or recruiting.
- Whether it goes on a personal profile or a company page.
- Two or three earlier posts by the same person, or a voice sheet from `social-voice-profile`.

When the facts are missing, ask for them. Do not fill the gap with an invented client, number or feeling.

## The method
1. **Offer two or three angles** on the same facts, one line each, and let the person pick. For example the result, the mistake behind it, or the method.
2. **Write the first line** with `hook-writing`. It must make sense in about 140 characters, before the cut.
3. **Build the body** in the shape that fits. The four most used shapes are below.
4. **Keep it to 150 to 300 words.** One idea. Paragraphs of one to three lines with a blank line between them.
5. **Close** with a real question the writer wants answered, or one next step. Never both.
6. **Place the link** in a first comment and write that comment too.
7. **Add tags** with `hashtag-research`, three at most, at the end.
8. **Check** the draft with `post-quality-gate` and fix what it finds before showing it.

## Four shapes that cover most posts

| Shape | Order |
|---|---|
| Argument | Claim, why it matters to the reader, one specific proof, question |
| Story | The moment, what went wrong or right, what changed, the lesson in one line |
| How to | The result, the steps as a short list, the one step people skip |
| Proof | The number, how it was measured, what caused it, what it does not prove |

## A worked example
From a real run with Claude Sonnet on 22 December 2026. The bike repair shop and its numbers are made up, so no client is involved. The facts supplied were a job sheet count of 41 brake faults in the last 100 repairs, a two minute home check in three steps, an audience of people who cycle to work, and a link.

The angles it offered.

| Angle | One line | Verdict |
|---|---|---|
| Proof | The 41 of 100 figure leads | Picked. It is specific, it is the shop's own data and readers can act the same day |
| Mistake | Why people ride on worn brakes | Needs a story that was not supplied |
| How to | The check alone | Useful, but it has no hook without the number |
| Cost | A cheap check against a bigger repair | No costs were supplied, so it was left out |

The post it wrote, unedited.

```
41 of our last 100 repairs were brake faults.

I run a two person repair shop, and I counted this from our job sheet.

Most of those faults would have shown up in a two minute check at home, before the bike ever came to us.

If you cycle to work, try this before your next ride in.

Squeeze both levers. If one feels soft or pulls further than you expect, that's worth a look.

Look at the pads. Check how much is left and whether they sit properly on the rim or disc.

Spin each wheel and listen. Rubbing or scraping means something is off.

That's all it takes. You use these brakes every morning in traffic, so two minutes seems a fair trade.

What's the last thing you checked on your bike before riding to work?
```

The first comment held the link, the three tags came labelled niche or broad, and the gate verdict was ship with two warnings. The first line is 45 characters, so it shows whole before the cut, and the post closes on one question with no second ask.

## Rules that matter
- A personal profile says I and speaks from one person's work. A company page says we and leans on proof.
- No engagement bait such as "comment YES" or "agree?". No tagging people who are not part of the story.
- No one word lines stacked for drama and no emoji as bullet points unless the voice sheet shows the person writes that way.
- Do not open with "I'm excited to share". Open with the thing.
- No setup line that stops on a colon before the point, such as "Here is what I learned". Say the point.
- Numbers and names come only from the facts supplied.
- Nothing is posted or scheduled. The person copies the post when happy with it.

## Output format
The angle options first. After the pick, the post in a code block ready to copy, the first comment with the link, the tags, the word count, and the gate verdict with any open warnings.
