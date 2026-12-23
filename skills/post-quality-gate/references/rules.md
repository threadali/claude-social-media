# Rule list and thresholds

The last column says whether `scripts/lint_post.py` finds the rule by itself. A rule marked read is judged by reading the draft.

| Rule | Severity | Trigger | Found by |
|---|---|---|---|
| unsupported-figure | error | A number or claim that is not in the supplied facts | Script for numbers when a facts file is given, read for claims |
| pasted-evidence | warn at 9 words, error at 14 | A long word for word passage from a source | Script when a source file is given |
| not-x-it-is-y | error | "It's not X, it's Y" and other mirrored contrast lines | Script |
| not-just-x-but-y | warn | The softer form of the same pattern | Script |
| made-up-aphorism | warn | A neat quotable line that says nothing specific | Read |
| filler-opener | warn | "While X is important", "In today's world", "Let's dive in" | Script |
| announcement-opener | warn | "I'm thrilled to announce", "Excited to share" | Script |
| colon-reveal | warn | A setup line that stops on a colon before the point, such as "The part that bothers me:" or "Here is the thing:" | Script |
| stacked-repeats | warn | Three sentences in a row that open with the same words | Script |
| repeated-transition | warn | The same transition opens 2 or more sentences | Script |
| restating-closer | warn | 3 or more paragraphs and the last opens with "In short" or "Ultimately" | Script |
| fragments | warn | 3 or more sentences of 3 words or fewer | Script |
| ladder-rhythm | warn | 6 or more sentences with almost the same length (variation under 0.2) | Script |
| uniform-paragraphs | warn | 4 or more paragraphs with almost the same length (variation under 0.15) | Script |
| chained-sentence | warn | Over 40 words with 3 or more of and, but, because | Script |
| habitual-triples | warn | 3 or more lists of three in one post | Script |
| dash-setting | warn | A dash used as punctuation when the voice sheet does not show the writer uses them | Script |
| emoji-bullets | warn | 3 or more lines that open with an emoji as a bullet | Script |
| fear-or-guarantee | error | Fear language, "never again", a promise that something cannot happen | Script for the common phrases, read for the rest |
| engagement-bait | error | "Comment YES", "Tag a friend", "Like if you agree" | Script |
| repeated-phrase | warn | The same five word phrase twice | Script |
| do-not-say | error | A word or phrase on the brand's do not say list | Script when the list is given |
| other-brand | error | Another company named when the brand settings do not allow it | Script when the names are on the do not say list, read otherwise |
| hashtag-count | warn, error where the limit is 0 | More tags than the platform limit | Script |
| bait-hashtag | error | A spam tag such as follow4follow, like4like, viral or fyp | Script |
| hashtag-in-body | warn | A hashtag inside a sentence and not at the end | Script |
| link-in-body | error | A link in the body where the brand moves links to a comment or reply | Script |
| first-line-cut | warn | The first line runs past the cut, about 140 characters on LinkedIn and 125 on Instagram | Script |
| length | warn over the band, error past 1.5 times its top | The post is longer than the length band, or over the platform limit | Script |
| thread-size | warn | An X thread with fewer than 4 or more than 7 posts | Script |
| similarity | flag | 0.55 or more against an earlier post | Script when earlier posts are given |

Variation is the spread of the lengths divided by their average. A value near 0 means every sentence or paragraph is the same size.

## Sameness thresholds over the last 10 posts

Similarity is the share of words that line up in the same order in two texts, from 0 for nothing shared to 1 for the same text. The script uses the sequence matcher in the Python standard library on the two word lists. Overlap of two sets, such as hashtags, is the number shared divided by the number in either.

| What is compared | Flag at | Found by |
|---|---|---|
| Whole post | 0.55 | Script |
| Opening line | 0.5 | Script |
| Structure, meaning the order of the moves | 0.5 | Read |
| Closing question | 0.6 | Script |
| Hashtag set | 0.6 | Script |
| Topic overlap, shared content words | 0.6 | Script |
| Phrases reused from an earlier post | 3 | Script |
| Same phrase inside one post | 3 | Read, the script warns at 2 |

## Keeping the blind score steady
The scorer is told nothing about the writer or about anyone's taste. The anchors for a 1 to a 5 on each of the six scores are in `score-anchors.md` in this folder. Read them before scoring, so scores do not drift from week to week.
