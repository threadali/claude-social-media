---
name: social-bio-writer
description: Write the bio for an Instagram, X, TikTok, Facebook, Threads, Bluesky or YouTube account inside each platform's character limit, with three options that say who it is for, what they get and what to do next, and a counted length on every option from a script. Use when asked for an Instagram bio, a Twitter or X bio, a TikTok bio, a Facebook page intro, a YouTube channel description, a link in bio line, a social media bio for a business, to fit a bio into the limit, or to make the bios match across platforms.
metadata:
  version: 1.0.0
---

# Social bio writer

A bio is read in about three seconds by someone deciding whether to follow, message or leave. This skill writes bios that say what the account is, who it is for and what to do next, and that fit the limit on the first try.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## What to ask for first
- What the account is and who it is for, in the person's own words.
- One or two proofs, such as years trading, a count from their own records or a place.
- The one thing a visitor should do, and the link it leads to.
- The platforms, and the current bios when they exist.

A missing proof is asked for. An award, a follower count or a client name is never invented to fill a bio.

## The method
1. **Write the promise in one sentence.** What this account gives, and to whom. Every bio is that sentence cut to a different length.
2. **Put the search words in the name field** where the platform searches it. On Instagram and TikTok the name field is searched, so a shop called Example Cycles gets found for bike repair only when those words sit in the name field next to the name.
3. **Build each bio from three parts.** What it is and for whom, one proof, one next step that points at the link.
4. **Write three options** for each platform in different styles. Plain, proof first, and one with more personality.
5. **Count every option with the script** below. Never count by eye.
6. **Line the platforms up.** Same name, same photo, same promise. Only the length and the next step change.
7. **Say what the link opens.** A bio that says "link below" tells nobody anything. Say "Book a slot" or "Price list".

## Limits

| Field | Characters | Note |
|---|---|---|
| Instagram bio | 150 | Line breaks are allowed and count |
| Instagram name | 64 | Searched, so add the category and the place |
| X bio | 160 | The name holds 50 |
| TikTok bio | 80 | The shortest, so the promise and one next step only |
| Facebook page intro | 101 | Shown at the top of the page |
| Threads bio | 150 | |
| Bluesky bio | 256 | |
| YouTube channel description | 1,000 | The first line or two show in search, so lead with the promise |

These are the limits as of December 2026. The edit screen on each platform shows its own counter, and that counter wins. A LinkedIn headline or About section belongs to `linkedin-profile-optimization`.

## Count with the script
It needs Python 3 and nothing else. Put each bio in a text file with the field name on the first line and a line of three hyphens between bios.

```
python scripts/check_bio.py bios.txt
```

Run on `assets/sample-bios.txt` it prints this.

```
instagram-name           34/64    ok          Example Cycles | Bike Repair Leeds
instagram               146/150   ok          Bike repairs in Leeds since 2011. / Most jobs back the same ...
x                       127/160   ok          Two person bike repair shop in Leeds. We fix what we would r...
tiktok                   96/80    OVER by 16  Leeds bike repair shop. Fixes, honest verdicts and the odd d...
facebook                 98/101   ok          Bike repairs in Leeds since 2011. Most jobs back the same we...
FAIL with 1 problem(s)
```

Cut the bio it marks OVER and run it again until it prints PASS. It counts an emoji as 2 to stay on the safe side, and it reports fancy letter styles, because screen readers and search cannot read them.

## A worked example
A two person bike repair shop in Leeds, trading since 2011, with one booking link. The shop and its facts are made up for the example.

| Field | Bio | Count |
|---|---|---|
| Instagram name | Example Cycles \| Bike Repair Leeds | 34 of 64 |
| Instagram | Bike repairs in Leeds since 2011. Most jobs back the same week. 41 of our last 100 repairs were brakes, so we check yours free. Book a slot below. | 146 of 150 |
| X | Two person bike repair shop in Leeds. We fix what we would ride home ourselves and we tell you what we found. Book at the link. | 127 of 160 |
| TikTok, after the cut | Leeds bike repair shop. Fixes and honest verdicts. Book via the link. | 69 of 80 |
| Facebook | Bike repairs in Leeds since 2011. Most jobs back the same week. Free brake check with any service. | 98 of 101 |

The promise is the same everywhere. The Instagram bio has room for the proof, and the TikTok bio keeps only the promise and the next step.

## Rules that matter
- Every claim in a bio comes from the facts supplied. No "award winning", no "trusted by thousands" and no follower counts without proof.
- Plain letters only. No fancy Unicode fonts and no symbols standing in for words.
- Emoji follow the brand's habit. With no habit known, use none or one.
- One hashtag at most, and only a branded one. A row of hashtags in a bio reads as spam.
- No "DM for collabs" unless the person really wants those messages.
- One link and one next step. Two asks halve the clicks on both.
- Nothing is changed on the account. The person pastes the bio in.

## Output format
For each platform a table with the three options, the style and the count from the script. Then the name field, the recommended option with one line of reason, and a note on what the link should open. When the script could not be run, say the counts are estimates.
