---
name: social-voice-profile
description: Build a one page voice sheet from a person's or a brand's real posts, so every new social media post sounds like them and not like AI. Use when asked to write in my voice, match my writing style, make posts sound like me, create a brand voice for social media, set a tone of voice for LinkedIn or X, or when drafts keep coming back as too generic or too polished.
metadata:
  version: 1.0.0
---

# Social voice profile

Posts sound like AI when nobody told the writer how this person really writes. This skill reads real posts and turns them into a sheet the other skills write from.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## What to ask for
Five to ten posts the person wrote themselves and likes, pasted as text. Three is the least that works. Ask which ones they like best and whether any were written by someone else or by AI, and leave those out.

## The method
1. **Read every sample** and note only what can be seen in the text.
2. **Measure the basics.** Usual post length, usual sentence length, how often a very short sentence appears, how paragraphs are broken.
3. **Note how posts open.** With a number, a story, a claim or a question.
4. **Note how posts close.** With a question, a lesson, a joke or nothing.
5. **List the words they use** for their work, their customers and themselves. List the words they never use.
6. **Note the habits.** Emoji, lists, capitals, humour, swearing, first person or we.
7. **Write a do not say list** from the gap between their samples and common AI phrasing.
8. **Test the sheet.** Write three sample lines from it and ask the person which one sounds least like them. Fix the sheet from the answer.

## What the sheet holds

| Part | Example entry |
|---|---|
| Length | 120 to 180 words, never over 220 |
| Sentences | Mostly 8 to 14 words, one short line per post |
| Opens with | A moment from the workshop, never a question |
| Closes with | One plain lesson, no call to comment |
| Says | Customers, fix, honest price |
| Never says | Clients, solutions, journey, game changer |
| Habits | No emoji, no hashtags in the body, writes I |
| Sample lines | Three lines in the voice |

## Rules that matter
- Describe the voice as it is. Do not flatter it and do not tidy it into something more polished.
- With fewer than three samples, say the sheet is a first guess and name what is missing.
- Do not copy the voice of another named person. A style can be studied, a person is not imitated.
- A brand with several writers gets one shared sheet plus a short note for each writer.
- The sheet is the person's to edit. Every line is a suggestion until they confirm it.

## Output format
The one page sheet as the table above, the three test lines, and the questions still open. The sheet is then used by `linkedin-post-writer`, `x-thread-writer` and `post-quality-gate`.
