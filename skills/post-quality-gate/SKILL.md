---
name: post-quality-gate
description: Check a social post or short article draft before it goes to a person, using the owner's lint rules, channel checks, repetition and variety guards and a blind critic score, and rewrite once if it fails. Use when asked to review, QA, score or sanity-check a LinkedIn, X or Reddit post draft, to find AI tells or repetition, to decide ship, rewrite or drop, or to set up a post approval checklist. Pairs with social-post-rules.
metadata:
  version: 1.0.0
---

# Post quality gate

A draft is judged by rules and a blind read, not by trust in the writer. Any error forces one rewrite; a person still approves.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## Run in this order
1. **Facts**: every figure, name and claim must come from the facts supplied. An unsupported figure is an error. Evidence pasted from a source: warn at 9 words, error at 14.
2. **Lint**: banned phrases and the brand's do-not-say list; AI tells (chiasmus, "it's not X, it's Y" as error, "not just X but Y" as warning, manufactured aphorisms, habitual lists of three, filler like "While X is important"); repeated transition openers (2 or more); a restating closer ("In short", "Ultimately"); 3 or more fragments of 3 words or fewer; ladder rhythm (6 or more sentences with almost the same length); a chained sentence over 40 words; fear words; prevention or guarantee claims; repeated five-word phrases; other brands; hashtag count over the limit.
3. **Channel**: length band, first line before "see more", link placement, X weighted characters and thread size, Reddit mode rules (mode C names no brand, no product in the title, disclosure for mode B), emoji and em-dash settings.
4. **Sameness**: compare with the last 10 drafts for opening, structure, closing question, phrases and hashtags. Over a threshold forces a rewrite. Similarity of 0.55 or more to an earlier draft is flagged.
5. **Variety and bias**: rotate hook style, close and reframe. Suggest, never force, a neighbouring post type when one type exceeds 40 percent of the last 20.
6. **Critic**: score hook, information, specificity, voice, platform fit and brand safety from 1 to 5, blind (no knowledge of who wrote it, no owner taste notes). Quote any unsupported claim or generic sentence.

## Fail when
Any error hit; a similarity flag; a score under 3; more than one score of exactly 3; specificity or brand safety under 4; platform-fit scores under 4; verdict "drop"; high risk; more than 2 generic sentences; a forced repetition rewrite.

## Output
`ship`, `rewrite` or `drop`; each hit as rule, severity (error or warn), the quote and a plain message; the six scores; at most 6 fixes ordered by impact. After one rewrite, run it once more. If it still fails, stop and give the person the two versions and the reasons. Do not loop.

## Rules
- Always close with: "A person approves this before anything is posted."
- Do not soften the critic to pass a draft.
- Do not invent facts to fix a missing proof; ask for the fact or change the post type.
- Word lists are tuned for web and monitoring topics; say when the brand's industry differs.
- Checks can be tuned per brand; record the change.

## Related skills
`social-post-rules`, `humanizer`, `no-ai-slop`, `copy-editing`, `red-flag-detector`.
