---
name: social-voice-profile
description: Build a one page voice sheet from a person's or a brand's real posts, with the lengths and habits measured by a script, so every new social media post sounds like them and not like AI. Use when asked to write in my voice, match my writing style, make posts sound like me, analyse how I write, create a brand voice or tone of voice for social media, ghostwrite for a founder, or when drafts keep coming back as too generic or too polished.
metadata:
  version: 1.1.0
---

# Social voice profile

Posts sound like AI when nobody told the writer how this person really writes. This skill reads real posts and turns them into a sheet the other skills write from.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## What to ask for
Five to ten posts the person wrote themselves and likes, pasted as text. Three is the least that works. Ask which ones they like best and whether any were written by someone else or by AI, and leave those out.

## The method
1. **Read every sample** and note only what can be seen in the text.
2. **Measure the basics** with the script below. Usual post length, usual sentence length, how often a very short sentence appears, how posts open and close.
3. **Note how posts open.** With a number, a story, a claim or a question.
4. **Note how posts close.** With a question, a lesson, a joke or nothing.
5. **List the words they use** for their work, their customers and themselves. List the words they never use.
6. **Note the habits.** Emoji, lists, capitals, humour, swearing, first person or we.
7. **Write a do not say list** from the gap between their samples and common AI phrasing.
8. **Test the sheet.** Write three sample lines from it and ask the person which one sounds least like them. Fix the sheet from the answer.

## Measure the basics with the script
It needs Python 3 and nothing else. Save the samples in one text file with a line of three hyphens between posts.

```
python scripts/voice_stats.py samples.txt
```

Run on `assets/sample-posts.txt`, five posts by the owner of a bike repair shop, it prints this.

```
samples 5
post length in words: usually 43 to 62, least 34, most 63, middle 48
sentence length in words: usually 4 to 14, least 2, most 26, middle 8
very short sentences, 3 words or fewer: 5 of 26, about 1.0 a post
opens with: a number 2, a statement 2, I or we 1
closes with: a statement 5
says I 5 times and we 9 times
emoji in 0 of 5 posts, 0 in all
hashtags in 0 of 5 posts, 0 in all
lists in 0 of 5 posts, dashes as punctuation in 0, links in 0
words used in more than one place: ride 3, asked 2, cause 2, check 2, customer 2, home 2, last 2, look 2, month 2, puncture 2, tyre 2, wheel 2
not measured here: tone, humour and what the person never says. Read the posts for those
```

The numbers fill the top rows of the sheet. Tone, humour and the never says list still come from reading. When no shell is available, estimate from the samples and say the numbers are estimates.

## What the sheet holds
The sheet written from the five sample posts and the numbers above.

| Part | Entry |
|---|---|
| Length | 45 to 60 words, never over 70 |
| Sentences | Mostly 4 to 14 words, about one very short sentence a post |
| Opens with | A number from the job sheet or a plain statement of what happened. Never a question |
| Closes with | A plain statement, often an offer to look at the bike. No question and no call to comment |
| Says | Customer, job sheet, bring it in, honest verdict |
| Never says | Clients, solutions, journey, game changer, passionate |
| Person | We for the shop, I for his own opinion and his own bike |
| Habits | No emoji, no hashtags, no lists, no dashes. Names his mechanic. Admits what a product is bad at |
| Sample lines | "We replaced 14 chains last week. Nine were on bikes under two years old." "Honest verdict on the cheap lights. Fine for town, useless on the canal path." "A customer asked why her gears skip in the cold. Fair question." |

The never says row is a suggestion until the person confirms it, because five posts cannot prove a word is never used.

## Rules that matter
- Describe the voice as it is. Do not flatter it and do not tidy it into something more polished.
- With fewer than three samples, say the sheet is a first guess and name what is missing.
- Do not copy the voice of another named person. A style can be studied, a person is not imitated.
- A brand with several writers gets one shared sheet plus a short note for each writer.
- The sheet is the person's to edit. Every line is a suggestion until they confirm it.
- Sample lines on the sheet may show a made up number to show the rhythm. Mark them as samples and never post them.

## Output format
The one page sheet as the table above, the three test lines, and the questions still open. The sheet is then used by `linkedin-post-writer`, `x-thread-writer` and `post-quality-gate`.
