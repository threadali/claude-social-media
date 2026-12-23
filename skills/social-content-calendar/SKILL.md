---
name: social-content-calendar
description: Build a social media content calendar for two or four weeks, with a day, platform, pillar, post type, topic and proof for every slot, a healthy mix checked by a script and room left for news. Use when asked for a content calendar, a social media calendar, a posting schedule, a 30 day content plan, a weekly LinkedIn plan, what to post each day, a calendar as a CSV or spreadsheet, or to plan next month's posts.
metadata:
  version: 1.1.0
---

# Social content calendar

A calendar is only useful when every slot can really be filled. This skill plans the weeks from ideas that already have proof and keeps the mix balanced.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## What to ask for first
- The platforms and how many posts a week the team can keep up.
- The content pillars. Without them, run `social-media-strategy` first or agree three in one message.
- The ideas on hand. Without them, run `social-content-ideas`.
- Fixed dates such as launches, events, holidays and days off.

## The method
1. **Lay out the slots.** Posts per week for each platform, on days the team can reply to comments.
2. **Place the fixed dates** first.
3. **Fill from the shortlist,** strongest proof first. Every slot gets a topic and the proof behind it.
4. **Check the mix** against the limits in the table and swap slots until it passes. Use the script below when a shell is available.
5. **Leave one open slot a week** for news or a quick reaction. Write the word open as its topic.
6. **Mark what each post still needs,** such as a number to confirm, a photo, a quote or a sign off, and who owns it.
7. **Plan the making.** Group writing into one or two sittings a week, with posts ready three days before their slot.

## Mix limits

| Check | Limit |
|---|---|
| One pillar | Half the posts at most |
| One post type | 40 percent at most |
| Posts that sell | One in five at most |
| Same topic on two platforms | Not in the same week |
| Open slots | At least one a week |

## Check the mix with the script
It needs Python 3 and nothing else. Save the calendar as a CSV with the columns `date`, `platform`, `pillar`, `type`, `topic` and `proof`. The columns `owner` and `status` are welcome and ignored by the check.

```
python scripts/check_calendar.py calendar.csv
```

Run on `assets/sample-calendar.csv`, a two week calendar with faults left in on purpose, it prints this.

```
slots 12, posts 11, open slots 1, weeks 2, 2026-12-07 to 2026-12-19
posts a week: facebook 3.5, instagram 2.0
FAIL  one pillar: repairs is 6 of 11 posts, 55%, limit 50% (repairs 6, offers 3, shop life 1, safety 1)
FAIL  one post type: tip is 6 of 11 posts, 55%, limit 40% (tip 6, offer 3, story 1, question 1)
FAIL  posts that sell: 3 of 11, 27%, limit 20%
FAIL  same topic on two platforms in one week: "Two minute brake check" on facebook and instagram in the week of 2026-12-07
FAIL  open slot every week: none in week 2026-W51
needs proof: 2 slot(s)
  2026-12-10  instagram   How to check a tyre for cuts
  2026-12-16  facebook    Chain lube for winter
FAIL with 5 limit(s) broken
```

Swap slots until it prints PASS. In this sample that means turning two tips into a story and a proof post, moving one offer out, moving the second brake check post to the next week and freeing one slot in the second week. Use the sample file as the template for a new calendar.

## A worked example
One week for a two person bike repair shop that posts three times a week on Facebook and twice on Instagram, after the fixes.

| Date | Platform | Pillar | Type | Topic | Proof | Needs | Owner |
|---|---|---|---|---|---|---|---|
| Mon 7 Dec | Facebook | Repairs | Proof | 41 of our last 100 repairs were brake faults | Job sheet count | Nothing | Sam |
| Tue 8 Dec | Instagram | Safety | Tip | Lights check before the dark commute | Photo of a charged and a flat light | Photo | Sam |
| Wed 9 Dec | Facebook | Offers | Offer | Winter service 15 percent off until 19 December | Price list | Sign off | Jo |
| Thu 10 Dec | Instagram | Shop life | Story | The bike we sold in 2011 came back | Customer agreed to be named | Photo | Jo |
| Fri 11 Dec | Facebook | | | Open | Kept free for news | Nothing | Jo |

One offer in four posts is over the limit for this week alone, and it evens out over the fortnight, which is the period the check runs on.

## Rules that matter
- A slot with no proof is marked "needs proof". It is not filled with a vague topic.
- Best time to post is taken from the account's own numbers. Without them, say the times are a starting guess and set a review after four weeks.
- The calendar never promises results.
- Nothing is scheduled or posted. The calendar is a plan for a person to act on.

## Output format
A table with the date, day, platform, pillar, post type, topic, proof, what is needed, owner and status. Then the mix check with each limit shown as passed or failed. Offer the same table as CSV for a spreadsheet when asked, with the column names the script reads.
