---
name: social-media-report
description: Turn a month of social media numbers into a short report a business owner can read, with what moved, which posts caused it, what the numbers do not prove and what to keep, stop and test next month. A script works out the month against the month before. Use when asked for a social media report, a monthly social report for a client, social media analytics or KPIs for a month, engagement rate, which posts performed best this month, this month compared with last month, or to sum up one month's export from LinkedIn, X, Facebook or Instagram. Not for a first review of an account or for finding what works across several months (use social-media-audit).
metadata:
  version: 1.1.0
---

# Social media report

A report should tell the owner what happened and what to do about it in two minutes. This skill reads the export, picks the numbers that match the goal and writes the page.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## What to ask for
- The export or pasted numbers for the month and for the month before, post by post where possible.
- The goal the account is working towards.
- Followers at the start and at the end of the month.
- Website or lead numbers that came from social, when the person has them.

## The method
1. **Check the data.** State the dates covered, how many posts, and which numbers are missing.
2. **Pick the numbers for the goal** from the table. Report those first and keep the rest in an appendix.
3. **Compare** with the month before and with the account's own median over the last three months. The script below does both.
4. **Find the cause.** Name the three posts that moved the numbers most and what they share. Name the three weakest and what they share.
5. **Say what the numbers do not prove.** A viral post is not a trend. A small month is not a failure.
6. **Decide.** One thing to keep, one to stop and one to test next month, each tied to a post in the data.
7. **Write it** with the conclusion in the first two lines.

## Numbers by goal

| Goal | Report first | Then |
|---|---|---|
| Awareness | Impressions, new followers | Share of followers who match the audience |
| Trust | Comments, saves, shares | Who commented |
| Demand | Link clicks, profile visits, messages | Site visits and leads from social |
| Community | Replies, repeat commenters | Posts made by members |

## How the numbers are worked out

| Number | Sum |
|---|---|
| Engagement rate | Reactions plus comments plus shares, divided by impressions |
| Click rate | Link clicks divided by impressions |
| Follower growth | New followers divided by followers at the start |
| Reply rate | Comments answered divided by comments received |

## Work out the month with the script
It needs Python 3 and nothing else. It reads a CSV with one row for each post and matches column names loosely, so most platform exports work as they are. The layout it expects is in `assets/sample-posts.csv`.

```
python scripts/social_stats.py month posts.csv --month 2026-11 --followers-start 1840 --followers-end 1902
```

Run on the sample file it prints this.

```
columns read: date, impressions, reactions, comments, shares, saves, clicks, replies_sent, platform, type, pillar, text
month 2026-11 against 2026-10
                       2026-11     2026-10    change
posts                       11          10      +10%
impressions              7,200       5,830      +23%
reactions                  261         169      +54%
comments                    84          68      +24%
shares                      34          14     +143%
saves                       39          25      +56%
clicks                      28          22      +27%
engagement rate           5.3%        4.3%  +1.0 pts
click rate                0.4%        0.4%  +0.0 pts
median for one post over the three months before: 575 seen, 3.4% engagement rate, from 19 posts
median for one post this month: 580 seen, 3.5% engagement rate
followers 1,840 to 1,902, growth +3.4%
three best posts by engagement rate
  2026-11-20    9.2%    1,020 seen  story       A customer brought back a bike we sold in 2011. It still ...
  2026-11-11    8.3%    1,180 seen  proof       212 sets of winter tyres fitted so far. The riders who ca...
  2026-11-27    7.6%      700 seen  question    What did you wish someone had told you before your first ...
three weakest posts by engagement rate
  2026-11-25    1.2%      405 seen  offer       Two days left of Black Friday week. example.com/book
  2026-11-16    1.9%      470 seen  offer       Black Friday week. 20 percent off every service. example....
  2026-11-23    2.7%      510 seen  tip         Reflective tape costs almost nothing. Put it on the cranks.
reply rate: 59 of 84 comments answered, 70%. The month before, 48 of 68 comments answered, 71%
```

Leave out `--month` to report the latest month in the file. With fewer than 10 posts or under 1,000 impressions in either month it prints raw counts and no percentage change. A missing column is printed as not counted. When no shell is available, do the sums by hand and say the script was not run.

## A worked example
The report written from the numbers above, for a shop whose goal is trust.

**November in two lines.** People engaged more with fewer kinds of post. Comments, saves and shares all rose, and two posts, a customer story and a count of tyres fitted, did most of the work.

| Trust numbers | November | October | Change |
|---|---|---|---|
| Comments | 84 | 68 | Up 24 percent |
| Saves | 39 | 25 | Up 56 percent |
| Shares | 34 | 14 | Up 143 percent |
| Engagement rate | 5.3 percent | 4.3 percent | Up 1.0 point |
| Comments answered | 59 of 84 | 48 of 68 | Level at about 70 percent |

**What caused it.** The three best posts were a story about a bike sold in 2011, a count of 212 sets of winter tyres and a question about a first winter ride. Each opened with a real moment or a real number. The three weakest were two Black Friday offers with the link in the text and one tip.

**What the numbers do not prove.** A typical post reached 580 people against 575 in the three months before, so reach did not grow. The month looks better because of three strong posts, and shares rose from a small base of 14.

**Keep** one customer story a month. **Stop** putting the booking link in the text of offer posts and move it to the first comment. **Test** opening two tips with the number behind them, to see whether tips can reach the median.

**Not counted.** Profile visits, messages and leads from social. Followers went from 1,840 to 1,902, which is 3.4 percent.

## Rules that matter
- Missing data is written as "not counted". It is never estimated or carried over from last month.
- With fewer than 10 posts or under 1,000 impressions in the month, give the raw counts and no percentage change.
- A number is never reported without the one before it for comparison.
- Followers and likes are never the headline unless the goal is awareness.
- No claim that a post caused a sale without a click, a message or a lead that shows it.
- Plain words. Say "people who saw it", then give the platform's own term once.

## Output format
Two lines of conclusion. A table of the goal numbers with this month, last month and the change. The three best and three weakest posts with the reason. Keep, stop and test. What was not counted. For a first look at an account use `social-media-audit`.
