# Rule list and thresholds

| Rule | Severity | Trigger |
|---|---|---|
| unsupported-figure | error | A number or claim that is not in the supplied facts |
| pasted-evidence | warn at 9 words, error at 14 | A long word for word quote from a source |
| not-x-it-is-y | error | "It's not X, it's Y" and other mirrored contrast lines |
| not-just-x-but-y | warn | The softer form of the same pattern |
| made-up-aphorism | warn | A neat quotable line that says nothing specific |
| filler-opener | warn | "While X is important", "In today's world", "Let's dive in" |
| announcement-opener | warn | "I'm thrilled to announce", "Excited to share" |
| colon-reveal | warn | A setup line that stops on a colon before the point, such as "The part that bothers me:" or "Here is the thing:" |
| repeated-transition | warn | The same transition opens 2 or more sentences |
| restating-closer | warn | 3 or more paragraphs and the last opens with "In short" or "Ultimately" |
| fragments | warn | 3 or more sentences of 3 words or fewer |
| ladder-rhythm | warn | 6 or more sentences with almost the same length (variation under 0.2) |
| uniform-paragraphs | warn | 4 or more paragraphs with almost the same length (variation under 0.15) |
| chained-sentence | warn | Over 40 words with 3 or more of and, but, because |
| habitual-triples | warn | 3 or more lists of three in one post |
| fear-or-guarantee | error | Fear language, "never again", a promise that something cannot happen |
| engagement-bait | error | "Comment YES", "Tag a friend", "Like if you agree" |
| repeated-phrase | warn | The same five word phrase twice |
| other-brand | error | Another company named when the brand settings do not allow it |
| hashtag-count | warn, error where the limit is 0 | More tags than the platform limit |
| link-in-body | error | A link in the body where the brand moves links to a comment or reply |
| length | error | More than 1.5 times the top of the length band |
| similarity | flag | 0.55 or more against an earlier post |

## Sameness thresholds over the last 10 posts

| What is compared | Flag at |
|---|---|
| Opening line | 0.5 |
| Structure | 0.5 |
| Closing question | 0.6 |
| Hashtag set | 0.6 |
| Topic overlap | 0.6 |
| Reused phrases across posts | 3 |
| Same phrase inside one post | 3 |

## Keeping the blind score steady
Show the scorer what a 2, a 3, a 4 and a 5 look like for each of the six scores, so scores do not drift from week to week. Tell the scorer nothing about the writer or about anyone's taste. A 5 for specificity has a number, a name or a real example from the supplied facts in nearly every paragraph. A 3 has one. A 2 has none.
