---
name: social-media-audit
description: Audit a social media account from its profile and its recent posts, work out its own median, winners and misses with a script, score what works and what does not, and name the one fix to make first. Use when asked for a social media audit, a company page or Instagram account review, why posts get no reach or engagement, what is wrong with our Facebook page, what is working and what is not, to analyse a post export or CSV that covers several weeks or months, or a health check before planning. Not for one month against the month before (use social-media-report) and not for other brands (use competitor-social-analysis).
metadata:
  version: 1.1.0
---

# Social media audit

An audit is only worth having when it ends in one clear thing to change. This skill reads the account the way a new visitor would, then reads the numbers, and tells you where to start.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## What to ask for
- The profile text and link, pasted or as a screenshot.
- The last 20 to 30 posts with their dates, and whatever numbers exist for each, such as impressions, reactions, comments, shares, saves and clicks. An export from the platform is best.
- What the account is for.

With no numbers the audit covers the profile and the posts as written, and every number line is marked not checked.

## Where the export lives

| Platform | Where to look |
|---|---|
| LinkedIn company page | Analytics, then Content, then Export |
| LinkedIn personal profile | Analytics for posts, then Export. Shown to people with creator analytics |
| Facebook and Instagram | Meta Business Suite, then Insights, then Content, then Export data |
| X | Analytics, then the download button. Shown to paid accounts |

Menus move. When the export is not where the table says, ask the person to search the platform's help for export analytics, or to paste the numbers by hand in the column layout of the sample file.

## The method
1. **Profile.** In five seconds can a stranger tell who this is, who it is for, why to trust it and what to do next. Check the name, photo, headline or bio, link and pinned post. For a full rewrite hand over to `linkedin-profile-optimization` or `social-bio-writer`.
2. **Rhythm.** Posts per week over the period and the longest gap.
3. **Mix.** Share of posts by pillar and by type. Flag any type over 40 percent and any run of selling posts.
4. **First lines.** Read the first line of every post alone. Count how many say something specific.
5. **Baseline.** Find the account's own median for impressions and for engagement rate. Use the median, never the average, so one lucky post does not bend it.
6. **Outliers.** A post at twice the median or more is a winner. A post at half or less is a miss. Read both groups and name what each group shares.
7. **Conversation.** How many comments got a reply and how fast.
8. **Links.** What happened to posts that carried a link.
9. **Rank the fixes** by effect and effort. Name one to do first.

Steps 2, 3, 5, 6, 7 and 8 are sums. Let the script do them and spend the reading time on steps 1, 4 and 9.

## Work out the numbers with the script
It needs Python 3 and nothing else. It reads a CSV with one row for each post and matches column names loosely, so most platform exports work as they are. The layout it expects is in `assets/sample-posts.csv`.

```
python scripts/social_stats.py audit posts.csv
```

Run on the sample file, three months of posts from a bike repair shop, it prints this.

```
columns read: date, impressions, reactions, comments, shares, saves, clicks, replies_sent, platform, type, pillar, text
posts 30
period 2026-09-01 to 2026-11-30, 2.3 posts a week
longest gap 10 days, from 2026-10-30 to 2026-11-09
mix by post type:
  tip                 15    50%  OVER the 40% limit
  offer                6    20%
  story                3    10%
  question             3    10%
  proof                2     7%
  notice               1     3%
mix by pillar:
  repairs             11    37%
  shop life            7    23%
  safety               6    20%
  offers               6    20%
selling posts in a row: 2
first lines: 8 of 30 hold a number, 5 are questions, 0 run past 140 characters
first lines: read each one yourself for whether it is specific, a count cannot judge that
median impressions 578, median engagement rate 3.4%
engagement rate is reactions plus comments plus shares, divided by impressions
winners, twice the median rate or more: 8
  2026-09-29   10.0%    1,450 seen  proof       We counted our job sheet. 41 of our last 100 repairs were...
  2026-11-20    9.2%    1,020 seen  story       A customer brought back a bike we sold in 2011. It still ...
  2026-09-08    8.7%      980 seen  story       A rider walked in on Tuesday pushing a bike with no back ...
  2026-10-27    8.6%      760 seen  question    Do you ride through the winter or hang the bike up?
  2026-11-11    8.3%    1,180 seen  proof       212 sets of winter tyres fitted so far. The riders who ca...
misses, half the median rate or less: 4
  2026-09-25    1.1%      380 seen  offer       Last days of the autumn service offer. example.com/book
  2026-11-25    1.2%      405 seen  offer       Two days left of Black Friday week. example.com/book
  2026-10-16    1.3%      395 seen  offer       Only 12 sets of winter tyres left in the popular size. ex...
  2026-09-04    1.7%      410 seen  offer       Autumn service is 15 percent off until Friday. Book at ex...
widest reach, twice the median impressions or more: 2
  2026-09-29    1,450 seen   10.0%  We counted our job sheet. 41 of our last 100 repairs were...
  2026-11-11    1,180 seen    8.3%  212 sets of winter tyres fitted so far. The riders who ca...
conversation: 170 of 239 comments answered, 71%
links: median 408 seen for 6 posts with a link in the text, 605 for 24 without
```

Add `--platform facebook` to keep one platform from a mixed file and `--dayfirst` when dates are written as 24/11/2026. A missing column is printed as not counted. Nothing is estimated. When no shell is available, do the sums by hand from the pasted numbers and say the script was not run.

## Scorecard

| Area | Score 0 to 5 | Evidence |
|---|---|---|
| Profile | | What a stranger sees |
| Rhythm | | Posts per week and longest gap |
| Mix | | Share by pillar and type |
| First lines | | Share that are specific |
| Engagement against own median | | Winners and misses |
| Conversation | | Share of comments answered |

Score 5 when nothing needs to change, 3 when it works with one clear weakness and 1 when it is holding the account back. Give the evidence for every score.

## A worked example
The audit written from the numbers above.

**The one fix to make first.** Half of the posts are tips, and not one tip is among the eight winners. Swap two tips a month for a proof post or a customer story, because those two types hold four of the top five places.

| Area | Score | Evidence |
|---|---|---|
| Profile | Not checked | No profile text was supplied |
| Rhythm | 3 | 2.3 posts a week, with one gap of 10 days from 30 October to 9 November |
| Mix | 2 | Tips are 50 percent of posts against a limit of 40. Offers are 20 percent, at the limit, with two in a row in October |
| First lines | 3 | 8 of 30 hold a number. The winners open with a count or a moment, the tips open with a topic |
| Engagement against own median | 4 | Median rate 3.4 percent. Eight winners, all proof, story or question posts. All four misses are offers with a link in the text |
| Conversation | 4 | 170 of 239 comments answered, 71 percent |

**Next fixes in order.** Move the link in offer posts to the first comment, since posts with a link in the text had a median of 408 people against 605 without. Fill the gap after a closure with one scheduled story. Open each tip with the number or the moment behind it. Answer the remaining 29 percent of comments within a day.

**Not checked.** The profile, reply speed and saves by post type.

## Rules that matter
- Compare the account with itself. An industry benchmark is used only with a source and a date.
- With fewer than 20 posts, patterns are called early signs, not findings.
- Anything that could not be seen is marked not checked. Nothing is estimated.
- A competitor review uses only what is public and makes no claim about their reach. Use `competitor-social-analysis` for that job.
- Engagement rate is reactions plus comments plus shares, divided by impressions. Say so in the report, and say when followers had to be used instead.

## Output format
The one fix to make first, in one sentence. Then the scorecard, three winners and three misses with what they share, the next four fixes in order, and what was not checked. Hand the fixes to `social-media-strategy` when the plan itself needs changing.
