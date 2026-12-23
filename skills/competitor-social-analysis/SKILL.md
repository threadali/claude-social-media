---
name: competitor-social-analysis
description: Compare three to five competitors on social media from their public posts, measure each one against its own usual numbers with a script, find what earns them outsized engagement and what they all skip, and turn it into angles the brand can own without copying. Use when asked for a competitor social media analysis, to see what competitors post on LinkedIn, Instagram or Facebook, why a competitor gets more engagement than us, a content gap on social, to benchmark our posts against competitors, or for a teardown of another brand's social media.
metadata:
  version: 1.0.0
---

# Competitor social analysis

Looking at competitors is only useful when it ends in something the brand can do that they are not doing. This skill reads what is public, measures each account against itself and hands back a short list of angles to own.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## What to ask for first
- The brand, what it sells and to whom.
- Three to five competitors and one platform to start with. One platform at a time gives a fair comparison.
- The last 20 to 30 public posts of each, pasted, as screenshots or as a spreadsheet. For each post the date, the type, the first line and the public counts of reactions, comments and shares.
- The follower count of each account on that platform.

When the person names no competitors, suggest two direct ones with the same offer and buyer, one bigger account they look up to and one creator in the niche, and ask them to confirm.

## The method
1. **Collect only what is public.** Read the pages when a browsing tool is available and the platform allows it. Otherwise work from what the person pastes in. No logins, no private groups and no tools that break a platform's terms.
2. **Measure each account against itself.** Find its median engagements for a post, where engagements are reactions plus comments plus shares. The script below does this.
3. **Make the sizes comparable.** Divide the median by followers and multiply by 1,000. A small account with 47 engagements for each 1,000 followers is doing better than a large one with 5.
4. **Find each account's outliers.** A post at twice its own median or more. Read them and name what they share, such as the type, the first line, the format and the subject.
5. **Read the rhythm and the mix.** Posts a week and the share of each post type.
6. **Read the comments under the top posts.** Note the questions people ask and the words they use. These are the audience talking, and they feed `social-content-ideas`.
7. **Fill the grid.** What everyone does, what one account does well and what nobody does.
8. **Turn the gaps into three to five angles** the brand can own. Each one needs the evidence from the grid, the proof the brand already holds, and a first post.

## Run the numbers with the script
It needs Python 3 and nothing else. Put every post in one CSV with the columns `account`, `followers`, `date`, `type`, `text`, `reactions`, `comments` and `shares`.

```
python scripts/social_stats.py compare competitor-posts.csv
```

Run on `assets/sample-competitor-posts.csv`, three made up bike shops on Instagram, it prints this.

```
columns read: date, reactions, comments, shares, type, text, account, followers
accounts 3, posts 20
only public numbers are used, so engagements are reactions plus comments plus shares. Reach is not public and is not counted
account                posts  a week  median  per 1,000  most used type
Bike Shop C                8     2.3     274       23.3  meme 62%
Bike Shop A                8     2.3      20        4.8  offer 62%
Bike Shop B                4     1.3      88       46.6  story 75%
median is engagements for a typical post. Per 1,000 is that median for each 1,000 followers, the fair way to compare accounts of different sizes
Bike Shop C has 8 posts, under 20, so call its patterns early signs
Bike Shop C: 1 post(s) at twice its own median or more
  2026-11-15     840 engagements  video       We rode the new canal path end to end
Bike Shop A has 8 posts, under 20, so call its patterns early signs
Bike Shop A: 2 post(s) at twice its own median or more
  2026-11-16     156 engagements  video       Watch us true a buckled wheel in 60 seconds
  2026-11-23      45 engagements  tip         How to lock your bike properly
Bike Shop B has 4 posts, under 20, so call its patterns early signs
Bike Shop B: 0 post(s) at twice its own median or more
post types only one account uses: meme, question, story, tip
a post that was paid for can look like a winner. Check for a sponsored label before drawing a lesson from it
```

To read one account in depth, run `python scripts/social_stats.py audit competitor-posts.csv --account "Bike Shop C"`. When no shell is available, work the medians out by hand and say the script was not run.

## The grid

| Row | What to write |
|---|---|
| What everyone does | The table stakes. Doing it too earns nothing, skipping it may cost |
| What one account does well | A lesson. Name the account, the evidence and why it works for them |
| What nobody does | A gap. Check that the brand has the proof to fill it before calling it an opening |
| What gets them complaints | The weak spot, read from the comments. Never mocked, only answered better |

## A worked example
Written from the sample output above for a fourth shop, a two person repair shop in the same city.

| Row | Finding | Evidence |
|---|---|---|
| What everyone does | Offers, and they fall flat | Offers are the most used type at Bike Shop A, and four of its five fell below its median of 20 |
| What one account does well | People and stories at Bike Shop B | 46.6 engagements for each 1,000 followers, twice the rate of the biggest account, with three of four posts about a named person or a real repair |
| What one account does well | Local video at both larger shops | The strongest post at each was a video, a wheel repair in 60 seconds and a ride along a new path, each far above its own median |
| What nobody does | Numbers from the workshop | Not one of 20 posts opens with a count from the shop's own records |
| What nobody does | Answers to repair questions | No post answers a question a customer asked |

**Angles to own.**

1. **The job sheet count.** Nobody posts their own numbers. The brand has its job sheet, such as 41 brake faults in the last 100 repairs. First post, the count and the two minute check behind it.
2. **The repair in one minute.** Video won at two shops, and one of those was a repair. The brand has a workshop and a phone. First post, a brake pad change filmed at the bench.
3. **Asked at the counter.** Nobody answers customer questions. The brand hears them daily. First post, why a puncture repair costs more than a kit.

**Not checked.** Reach, paid promotion and anything from before November. Every account has fewer than 20 posts in the sample, so these are early signs.

## Rules that matter
- Public information only. Nothing behind a login, and no claim about a competitor's reach, revenue or ad spend.
- Never copy a post, its wording or its picture. A subject can be shared, the angle and the proof are the brand's own.
- A boosted post can look like a winner. Check for a sponsored label and say so when it cannot be ruled out.
- Compare each account with itself first, then across accounts for each 1,000 followers. Raw totals flatter the biggest account.
- With fewer than 20 posts for an account, call the patterns early signs.
- Criticise posts, never people. The analysis is not shared in public and no competitor is named in the brand's own posts unless the brand allows it.
- An angle with no proof behind it at the brand is dropped, however large the gap.

## Output format
The one angle to start with, in one sentence. Then the comparison table from the script, the outliers for each account with what they share, the grid, three to five angles with evidence, proof and a first post, and what was not checked. Hand the angles to `social-content-ideas` or `social-content-calendar`.
