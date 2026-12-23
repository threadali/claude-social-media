---
name: post-quality-gate
description: Check a social media post draft before a person sees it, with a lint script for AI tells, a fact check, platform checks, a repetition check against recent posts and a blind score, then one rewrite if it fails. Use when asked to review, QA, score, proofread or sanity check a LinkedIn, X, Reddit, Facebook or Instagram post, to find what makes a post sound like AI, to check a post does not repeat earlier ones, to set up a post approval checklist, or to decide ship, rewrite or drop. Load it before judging any post draft, even one that looks fine.
metadata:
  version: 1.1.0
---

# Post quality gate

A draft is judged by rules and a blind read, never by trust in whoever wrote it. Any error forces one rewrite, and a person still approves the result.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## What to ask for
- The draft, and the platform it is for.
- The facts the writer was given. Without them the fact check cannot run, so say so.
- The last 10 posts on the account, when the person has them.
- The brand's do not say list and whether the brand keeps links in the body.

## Run the checks in this order
1. **Lint with the script.** It finds the faults a machine can find, so run it first when a shell is available. The command and a sample are below.
2. **Facts.** Every figure, name and claim must come from the facts the person supplied. A figure with no source is an error. Text pasted word for word from a source gets a warning at 9 words and an error at 14.
3. **AI tells.** Look for the brand's own do not say list and for AI tells. The ones that show up most are a mirrored contrast line such as "it's not X, it's Y", a setup line that stops on a colon before the point, stacked short fragments, lists of three, a filler opener and a closer that restates the post. Read `references/rules.md` for the full list with severities before giving a verdict.
4. **Platform.** Check the length band, the first line before the cut, where the link sits, weighted characters and thread size on X, Reddit disclosure and the brand's emoji setting. The numbers come from `social-post-rules`.
5. **Sameness.** Compare with the last 10 posts for opening, structure, closing question, phrases and hashtags. A similarity of 0.55 or more to an earlier post is flagged and forces a rewrite.
6. **Variety.** Rotate the hook style and the close. When one post type is more than 40 percent of the last 20 posts, suggest a neighbouring type. Suggest, never force.
7. **Blind score.** Score hook, information, specificity, voice, platform fit and brand safety from 1 to 5 without knowing who wrote the draft, using the anchors in `references/score-anchors.md`. Quote every unsupported claim and every sentence that could sit in anyone's post.

## Lint with the script
It needs Python 3 and nothing else. Save the draft as a text file exactly as it would be posted.

```
python scripts/lint_post.py draft.txt --platform linkedin --facts facts.txt --earlier earlier-posts.txt
```

| Option | What it does |
|---|---|
| `--platform` | `linkedin`, `x`, `reddit`, `facebook` or `instagram`. Sets the length band, the cut, the link rule and the hashtag limit |
| `--facts` | A text file with the facts supplied. Every figure in the draft must appear in it |
| `--earlier` | Earlier posts in one text file with a line of three hyphens between them. The last 10 are compared |
| `--source` | A source the post draws on, to catch passages pasted word for word |
| `--banned` | The brand's do not say list, one phrase a line |
| `--allow-link` | For a brand that keeps the link in the body |

Run on the samples in this skill, `assets/sample-draft.txt` with `assets/sample-facts.txt` and `assets/sample-earlier-posts.txt`, it prints this.

```
platform linkedin, 112 words, 657 characters, 6 paragraphs, first line 65 characters, 4 hashtags
error  link-in-body            "https://example.com/brake-check"  move the link to the first comment
error  bait-hashtag            "#Viral"  a spam or bait tag, remove it
error  not-x-it-is-y           "It's not just a bike service, it's"  a mirrored contrast line, say the point directly
error  fear-or-guarantee       "never get stranded again"  fear language or a promise nobody can keep
error  engagement-bait         "Agree?"  engagement bait, ask a real question or nothing
error  engagement-bait         "Comment YES below"  engagement bait, ask a real question or nothing
error  unsupported-figure      "73%"  this figure is not in the facts file, give the source or remove it
flag   same-opening            "0.92 against earlier post 2"  the opening repeats "I'm thrilled to share something we learned in the "
warn   announcement-opener     "I'm thrilled to share something we learned in the shop this year."  open with the news itself
warn   hashtag-count           "#BikeRepair #Cycling #Commute #Viral"  4 hashtags, this platform takes 3 at most
warn   colon-reveal            "Here is the thing:"  a setup before a colon, say the point instead
warn   stacked-repeats         "They wait for a noise. They wait for a scare. They wait for a bill."  three sentences in a row open with the same words
warn   habitual-triples        "Squeeze both levers, look at the pads, and spin"  3 lists of three in one post
warn   same-hashtags           "#bikerepair #commute #cycling"  nearly the same hashtag set as earlier post 2
warn   reused-phrases          "i'm thrilled to share something"  7 five word phrases reused from earlier post 2
note   112 words is under the usual 150 to 300 band, which is fine for a short post
note   not checked here: whether claims are true, generic lines and the blind score
REWRITE  7 error(s), 1 sameness flag(s), 7 warning(s)
```

The script ends with PASS or REWRITE. It does not judge whether a claim is true, whether a line is generic or how the post scores. Those stay with the read in steps 2 and 7. When no shell is available, do every check by reading and say the script was not run.

## The post fails when
- Any error is hit
- A similarity flag is raised
- Any score is under 3, or more than one score is exactly 3
- Specificity, brand safety or platform fit is under 4
- More than two sentences are generic
- The verdict from the blind read is drop

## A worked example
The sample draft above fails on seven errors, so it gets one rewrite. The rewrite keeps only what the facts support.

```
41 of our last 100 repairs were brake faults.

I counted them off our job sheet. Most would have shown up in a two minute check at home.

Squeeze both levers. Look at the pads. Spin each wheel and listen.

If anything feels off, bring the bike in before your next ride to work.

What do you check before you set off?
```

Run through the script again with the same facts and earlier posts, the rewrite prints PASS with no warnings and a note that 62 words is under the usual band. The read then scores it hook 4, information 4, specificity 4, voice 3 because no voice sheet was given, platform fit 4 and brand safety 5. The verdict is ship, and the link goes into a first comment.

## Output format
The verdict first, as ship, rewrite or drop. Then each hit with the rule, its severity, the quoted words and a plain message. Then the six scores and at most six fixes ordered by impact. After one rewrite, run the gate once more. If the draft still fails, stop and show the person both versions with the reasons. Do not loop.

## Rules that matter
- Close every review with the line "A person approves this before anything is posted."
- Do not soften a score to pass a draft.
- Do not invent a fact to fix a missing proof. Ask for the fact or change the post type.
- With no earlier posts to compare, say the sameness check was not run.
- Checks can be tuned per brand. Record every change with its reason.

## Related skills
The platform numbers are in `social-post-rules`. A voice sheet from `social-voice-profile` makes the voice score fair. For long copy such as landing pages and articles use [Human Touch](https://github.com/threadali/human-touch-copywriting-claude-skills).
