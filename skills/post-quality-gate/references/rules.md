# Rule list and thresholds

| Rule | Severity | Trigger |
|---|---|---|
| unsupported-figure | error | number or claim not in supplied facts |
| pasted-evidence | warn 9 words, error 14 | long verbatim quote |
| chiasmus / "it's not X, it's Y" | error | pattern present |
| "not just X but Y" | warn | pattern present |
| restating-closer | warn | 3 or more paragraphs, last opens "In short", "Ultimately" |
| fragments | warn | 3 or more sentences of 3 words or fewer |
| ladder-rhythm | warn | 6 or more sentences, length variation under 0.2 |
| uniform-paragraphs | warn | 4 or more paragraphs, variation under 0.15 |
| chained-sentence | warn | over 40 words with 3 or more and/but/because |
| habitual-triples | warn | 3 or more lists of three |
| fear / guarantee | error | fear language, "never again", prevention promise |
| repeated-phrase | warn | same five-word phrase twice |
| other-brand | error | other company named without setting |
| hashtag-count | warn, error at limit 0 | over the platform limit |
| link-in-body | error | link where links must move to comment |
| length | error | beyond 1.5 times the band maximum |
| similarity | flag | 0.55 or more against earlier drafts |

Repetition thresholds over the last 10 drafts: opening 0.5, structure 0.5, closing question 0.6, phrase reuse 3, hashtag 0.6, topic overlap 0.6, within post 3.

Critic calibration: anchors for each score should be shown (what a 2, 3, 4, 5 look like) so scores do not drift. Tell the critic nothing about the writer or the owner's taste.
