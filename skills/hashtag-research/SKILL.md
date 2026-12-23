---
name: hashtag-research
description: Pick hashtags for a LinkedIn, X, Facebook or Instagram post as a short scored list, with one niche tag and one broad tag where the limit allows and no spam tags. Use when asked for hashtags for a post, which hashtags to use on LinkedIn or Instagram, how many hashtags to add, whether hashtags still work, for a hashtag strategy, or to clean up a hashtag list.
metadata:
  version: 1.1.0
---

# Hashtag research

A few tags that match the post help the right people find it. A wall of tags makes a post look like spam. This skill picks the few.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## The method
1. **Collect candidates.** Take up to 10 from the words of the post, the brand's topics, tags seen on recent posts in the niche and the broad tags of the industry.
2. **Score them.** A tag taken from the post itself scores 1.0. A brand topic scores 0.8. A broad industry tag scores 0.6. A tag seen on recent posts in the niche scores 0.5 for each sighting, up to 2.0. Add 1 when the tag shares a word with the post.
3. **Write them** in CamelCase, between 2 and 40 characters.
4. **Drop** any tag that meets one of these, and give the first reason that applies.
   - Engagement bait or spam such as follow4follow, f4f, like4like, viral, fyp, trending or giveaway
   - A competitor's name or a phrase on the brand's do not say list
   - A tag already used in most of the last 10 posts
   - A tag that is not about this post
5. **Label** each tag broad or niche. Broad means one short word, or a tag seen on 3 or more recent posts in the niche.
6. **Choose** one niche tag and one broad tag when the limit allows two or more, then fill by score up to the limit.
7. **Stop early** when too few tags are relevant. Say "only 2 relevant tags found" instead of padding the list.

## A worked example
A LinkedIn post about 41 brake faults in the last 100 repairs and a two minute check at home. The brand's topics are bike maintenance, commuting and local business in Leeds. Two recent posts in the niche carried BikeCommute.

| Candidate | Where it came from | Score | Label | Result |
|---|---|---|---|---|
| BrakeCheck | The post itself, and shares a word with it | 1.0 plus 1, so 2.0 | Niche | Picked as the niche tag |
| BikeCommute | Seen on 2 recent posts, and shares a word | 1.0 plus 1, so 2.0 | Niche | Picked, next by score |
| BikeMaintenance | Brand topic, and shares a word | 0.8 plus 1, so 1.8 | Niche | Not picked, the limit of 3 was reached |
| Cycling | Broad industry tag | 0.6 | Broad | Picked as the broad tag |
| LeedsBusiness | Brand topic | 0.8 | Niche | Dropped, not about this post |
| Viral | Asked for by the person | Not scored | Not labelled | Refused as a bait tag |

The post goes out with BrakeCheck, BikeCommute and Cycling at the end. No volume is stated for any of them, because LinkedIn publishes no counts.

## Limits

| Platform | Tags |
|---|---|
| LinkedIn | 0 to 3 |
| X | 0 to 1 |
| Facebook | 0 to 2 |
| Instagram | 0 to 5 |
| Reddit | 0 |

## Output format
One table for each platform asked for, with the hashtag, broad or niche, and the reason it was picked. Then one line listing what was dropped and why.

## Rules that matter
- Refuse bait tags outright. Do not list them, even as an option to copy.
- LinkedIn and X publish no free tag counts. Never state a volume without a source. Where a platform shows a public count, give the number with where it came from and the date.
- Tags go at the end of the post, never inside a sentence.
- Reddit has no hashtags. Offer flair or title keywords instead.
- Zero tags is a valid answer. Say so when the post reads better without them.
