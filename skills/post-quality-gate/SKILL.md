---
name: post-quality-gate
description: Check a social media post draft before a person sees it, with a fact check, a lint for AI tells, platform checks, a repetition check against recent posts and a blind score, then one rewrite if it fails. Use when asked to review, QA, score, proofread or sanity check a LinkedIn, X, Reddit, Facebook or Instagram post, to find what makes a post sound like AI, to check a post does not repeat earlier ones, or to decide ship, rewrite or drop. Load it before judging any post draft, even one that looks fine.
metadata:
  version: 1.1.0
---

# Post quality gate

A draft is judged by rules and a blind read, never by trust in whoever wrote it. Any error forces one rewrite, and a person still approves the result.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## Run the checks in this order
1. **Facts.** Every figure, name and claim must come from the facts the person supplied. A figure with no source is an error. Text pasted word for word from a source gets a warning at 9 words and an error at 14.
2. **Lint.** Look for the brand's own do not say list and for AI tells. The ones that show up most are a mirrored contrast line such as "it's not X, it's Y", a setup line that stops on a colon before the point, stacked short fragments, lists of three, a filler opener and a closer that restates the post. Read `references/rules.md` for the full list with severities before giving a verdict.
3. **Platform.** Check the length band, the first line before the cut, where the link sits, weighted characters and thread size on X, Reddit disclosure and the brand's emoji setting. The numbers come from `social-post-rules`.
4. **Sameness.** Compare with the last 10 posts for opening, structure, closing question, phrases and hashtags. A similarity of 0.55 or more to an earlier post is flagged and forces a rewrite.
5. **Variety.** Rotate the hook style and the close. When one post type is more than 40 percent of the last 20 posts, suggest a neighbouring type. Suggest, never force.
6. **Blind score.** Score hook, information, specificity, voice, platform fit and brand safety from 1 to 5 without knowing who wrote the draft. Quote every unsupported claim and every sentence that could sit in anyone's post.

## The post fails when
- Any error is hit
- A similarity flag is raised
- Any score is under 3, or more than one score is exactly 3
- Specificity, brand safety or platform fit is under 4
- More than two sentences are generic
- The verdict from the blind read is drop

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
