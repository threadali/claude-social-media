# Feed Worthy · Claude Social Media Skills and Agents

Claude social media skills for Claude Code that write LinkedIn posts, X (Twitter) threads, Reddit posts, Facebook posts and Instagram captions that sound like you and not like AI. You get 17 skills and 6 agents for social media marketing, from the strategy and the content calendar to the hook, the post, the quality check and the monthly report. Install once and ask in plain words.

[![License MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-orange.svg)](#install-in-60-seconds)
[![Skills 17](https://img.shields.io/badge/skills-17-brightgreen.svg)](#the-17-social-media-skills)
[![Agents 6](https://img.shields.io/badge/agents-6-brightgreen.svg)](#the-social-media-agent-team)

**Who it is for.** Founders, small business owners, in house marketers, freelancers and agencies who post for a business and are tired of drafts that read like a robot wrote them.

**What you get.**

- LinkedIn posts written from your facts in your voice, with angle options first and the link in the first comment
- X posts and threads that fit the limit, with a character count on every post
- Reddit posts and answers that help first and say honestly who is writing
- Facebook posts and Instagram captions with the details a customer needs and alt text for the picture
- Hooks, LinkedIn carousels, hashtags and a way to turn one article into two weeks of posts
- A voice sheet built from your own past posts, so new drafts sound like you
- A quality gate that catches invented numbers, AI tells and repeats before you see a draft
- A one page strategy, a content calendar you can keep up, an account audit and a monthly report
- No paid social media tool needed, and nothing is ever posted or scheduled without you

## Install in 60 seconds

In Claude Code run

```
/plugin marketplace add threadali/feed-worthy-social-claude-skills
/plugin install feed-worthy-social@feed-worthy-social
```

On Claude Code 2.1.275 or later one line does both.

```
/plugin install feed-worthy-social --marketplace threadali/feed-worthy-social-claude-skills
```

Then just ask. "Write a LinkedIn post about our new opening hours", "Turn this article into an X thread" or "Why do our Instagram posts get no reach". Claude picks the right social media skill by itself.

Already use the [Rank Arrow marketplace](https://github.com/threadali/rankarrow-claude-skills)? Then one line is enough.

```
/plugin install feed-worthy-social@rankarrow
```

Prefer plain files? Copy the skills and agents into your Claude folder instead. This works in macOS, Linux and Git Bash on Windows.

```
git clone https://github.com/threadali/feed-worthy-social-claude-skills
mkdir -p ~/.claude/skills ~/.claude/agents
cp -r feed-worthy-social-claude-skills/skills/* ~/.claude/skills/
cp feed-worthy-social-claude-skills/agents/*.md ~/.claude/agents/
```

<details>
<summary>Update or remove</summary>

```
/plugin marketplace update feed-worthy-social
/plugin uninstall feed-worthy-social@feed-worthy-social
```

</details>

## The 17 social media skills

The skills follow one method from plan to report, so the output of one is the input of the next.

```mermaid
flowchart LR
  A[Plan] --> B[Write]
  B --> C[Check]
  C --> D[Reply and measure]
  D --> A
```

### Social media strategy and content calendar skills

| Skill | Ask it to |
|---|---|
| `social-media-strategy` | Pick the one or two platforms worth your hours, set content pillars and a posting rhythm you can keep |
| `social-content-ideas` | Find what to post about from your own inbox, sales calls and job sheet, scored and shortlisted |
| `social-content-calendar` | Plan two or four weeks of posts with a healthy mix and room left for news |
| `social-voice-profile` | Build a voice sheet from your real posts so every draft sounds like you |

### LinkedIn post, X thread and Reddit post writing skills

| Skill | Ask it to |
|---|---|
| `linkedin-post-writer` | Write a LinkedIn post for a profile or a company page from real facts, angle options first |
| `x-thread-writer` | Write an X post or a Twitter thread inside 280 characters with a count on every post |
| `reddit-post-writer` | Write a Reddit post or answer that helps first and discloses honestly |
| `facebook-instagram-captions` | Write a Facebook post and an Instagram caption with one clear ask and alt text |
| `social-post-rules` | Look up length, first line, link placement, image size and hashtag limits for each platform |

### Hook, carousel, hashtag and content repurposing skills

| Skill | Ask it to |
|---|---|
| `hook-writing` | Write five first lines in different styles, each true to the post, and score them |
| `carousel-writer` | Write a LinkedIn or Instagram carousel slide by slide with a note for the designer |
| `hashtag-research` | Pick a few hashtags that fit the post and refuse the spam ones |
| `content-repurposing` | Turn one blog post, video or podcast into posts for each platform across two weeks |

### AI writing check for social posts

| Skill | Ask it to |
|---|---|
| `post-quality-gate` | Check a draft for invented facts, AI tells, platform fit and repeats, then say ship, rewrite or drop |

### Comment reply, social media audit and report skills

| Skill | Ask it to |
|---|---|
| `comment-reply-writer` | Draft replies to comments and complaints, and comments that add something on other people's posts |
| `social-media-audit` | Review an account against its own numbers and name the one fix to make first |
| `social-media-report` | Turn a month of numbers into a short report with what to keep, stop and test |

## The social media agent team

Talk to the lead. It plans the job, hands each part to a specialist, checks what comes back and gives you one answer. More in [docs/agent-team.md](docs/agent-team.md).

| Agent | Talk to it when |
|---|---|
| `social-media-lead` | A request covers more than one platform or more than one step |
| `linkedin-strategist` | You need LinkedIn posts, carousels or a voice sheet |
| `x-writer` | You need X posts or threads, or an article turned into one |
| `facebook-manager` | You need Facebook posts, Instagram captions or replies to comments |
| `reddit-community-specialist` | You want to help on Reddit without getting banned |
| `social-analyst` | You want an audit, post ideas from your own material or the monthly report |

## A worked example

One request in Claude Code with the plugin installed. The bike repair shop and its numbers are made up for the example, so no client is involved.

```
Write a LinkedIn post for my personal profile. I run a two person bike repair shop.
Facts: our job sheet shows 41 of our last 100 repairs were brake faults, and most would
show up in a two minute check at home (squeeze both levers, look at the pads, spin each
wheel and listen). Audience: people who cycle to work in our city.
Link: example.com/brake-check. Pick the strongest angle yourself and name the other
angles you considered in one line each. Then give me the post, the first comment, the
hashtags and the quality gate result. Keep the whole answer under 450 words.
```

Claude loaded `linkedin-post-writer`, `post-quality-gate` and `hashtag-research` by itself. The post it returned, unedited.

```
41 of our last 100 repairs were brake faults.

I run a two person repair shop, and I counted this from our job sheet.

Most of those faults would have shown up in a two minute check at home, before the bike ever came to us.

If you cycle to work, try this before your next ride in.

Squeeze both levers. If one feels soft or pulls further than you expect, that's worth a look.

Look at the pads. Check how much is left and whether they sit properly on the rim or disc.

Spin each wheel and listen. Rubbing or scraping means something is off.

That's all it takes. You use these brakes every morning in traffic, so two minutes seems a fair trade.

What's the last thing you checked on your bike before riding to work?
```

The quality gate result that came with it, unedited.

```
**Quality gate: ship, with two warnings**
- **Facts:** pass. The only figures are 41 of 100, "most" and two minutes, all from you. The "soft lever" and "pads" notes are general advice, so please confirm they match what you tell customers.
- **Lint:** pass. There is no mirrored contrast line, no colon setup line and no filler opener. The three checks come from your own list.
- **Platform:** pass. The opening line is 43 characters, so it shows in full before the cut. The link is in the comment, not the post.
- **Sameness and variety:** not run, because I have no earlier posts.
- **Blind score:** hook 4, information 4, specificity 4, voice 3, platform fit 4, brand safety 5. Voice is a 3 only because I have no sample of your writing. Send two or three past posts and I'll match your tone.

A person approves this before anything is posted.
```

Before writing it named four angles and picked one. It left out a cost angle because no costs were given, and a story angle because no story was given. The link went into a first comment, and the three hashtags came labelled niche or broad. The full answer is in [docs/examples/first-linkedin-post.md](docs/examples/first-linkedin-post.md).

## How it behaves

Every skill works from the facts you give it. A missing number, name or date is asked for and never invented. Options come before drafts, so you pick the angle. Anything that could not be checked is marked not checked. Nothing is posted, scheduled, liked or sent for you, and no skill promises reach or followers.

## FAQ

### Can Claude write LinkedIn posts that do not sound like AI?

Yes, when it is given real facts and a sample of how you write. `linkedin-post-writer` asks for both, and `post-quality-gate` then checks the draft for the usual AI tells such as mirrored contrast lines, stacked short fragments and lists of three. A post with a tell is rewritten once before you see it.

### How do I get Claude to write in my voice?

Paste five to ten posts you wrote yourself and ask for a voice sheet. `social-voice-profile` notes your sentence length, how you open and close, the words you use and the words you never use. The writing skills then work from that sheet.

### How long should a LinkedIn post be?

Between 150 and 300 words suits most posts, and the hard limit is 3,000 characters. The first line matters more than the length, because only about 140 characters show on a phone before "see more".

### Where should the link go in a LinkedIn post?

This pack puts the link in the first comment by default and writes that comment for you. Some brands prefer the link in the body, and you can say so once and the skills follow it.

### How many hashtags should I use?

Up to 3 on LinkedIn, 1 on X, 2 on Facebook and 5 on Instagram. Reddit has no hashtags. `hashtag-research` picks one niche tag and one broad tag where there is room, and it will tell you when a post reads better with none.

### How do I promote my product on Reddit without getting banned?

Read the subreddit rules first, help before you mention anything, and say that you work for the brand. `reddit-post-writer` offers three honest ways to post and refuses to write as a fake customer, because that is what gets accounts and domains banned.

### Can it build a social media content calendar?

Yes. Ask for a two week or a 30 day content calendar. `social-content-calendar` fills each slot with a topic and the proof behind it, keeps selling posts to one in five and leaves a slot open each week for news.

### Does it post or schedule for me?

No. Every post, reply and calendar is a draft for you to approve and publish from your own account. That keeps your logins out of it and keeps you in charge of what goes out.

### Does it work outside Claude Code?

The skills are plain Markdown in the open Agent Skills format, so tools that read `SKILL.md` folders can use them. The plugin commands and the agents need Claude Code.

### Is it free?

Yes. Everything here is under the MIT licence. You only need your own Claude plan.

## More Claude skills from Rank Arrow

All sets install the same way and work together. The hub that lists them all is [Rank Arrow · Claude Skills](https://github.com/threadali/rankarrow-claude-skills).

| Skill set | What it helps with |
|---|---|
| [Human Touch](https://github.com/threadali/human-touch-copywriting-claude-skills) | Copywriting that reads like a person |
| [Scroll Stopper](https://github.com/threadali/scroll-stopper-video-claude-skills) | Short video scripts for Reels, Shorts and TikTok |
| [Click Magnet](https://github.com/threadali/click-magnet-ads-claude-skills) | Paid ads on Google, Meta and LinkedIn |
| [Inbox Ready](https://github.com/threadali/inbox-ready-email-claude-skills) | Email marketing |
| [Press Worthy](https://github.com/threadali/press-worthy-pr-claude-skills) | Digital PR and earned coverage |
| [Page One](https://github.com/threadali/page-one-seo-claude-skills) | SEO audits, keyword research, topical maps and content briefs |
| [Answerable](https://github.com/threadali/answerable-aeo-claude-skills) | Getting cited by ChatGPT, Perplexity and Google AI |
| [SEO Agency Autopilot](https://github.com/threadali/seo-agency-autopilot-claude-skills) | Running an SEO agency day to day |
| [Converted](https://github.com/threadali/converted-cro-claude-skills) | Conversion rate optimisation |
| [Measured](https://github.com/threadali/measured-analytics-claude-skills) | Analytics and tracking |
| [Pipeline Full](https://github.com/threadali/pipeline-full-sales-claude-skills) | Sales |
| [Fast Lane](https://github.com/threadali/fast-lane-performance-claude-skills) | Web performance and Core Web Vitals |
| [Pixel Perfect](https://github.com/threadali/pixel-perfect-design-claude-skills) | Design |
| [Ship It](https://github.com/threadali/ship-it-webdev-claude-skills) | Web development |
| [Locked Down](https://github.com/threadali/locked-down-security-claude-skills) | Security |

## Why I built this

I run an SEO and marketing agency, and social posts are part of the work. These are the rules my team uses so a draft starts from real facts, sounds like the person posting it and gets checked before anyone sees it. I wanted Claude to work the same way, so the output is something you can post.

## Contributing

Ideas and fixes are welcome as issues or pull requests. Please follow the [Contributor Covenant](https://www.contributor-covenant.org/). Report security problems privately through GitHub security advisories. To check the repo before a pull request run `python scripts/validate.py`.

## Credits

Made by Ali Sheikh. [Rank Arrow](https://rankarrow.com) · [LinkedIn](https://www.linkedin.com/in/thread-ali/) · [YouTube](https://www.youtube.com/@AliSheikhSEO) · [Facebook](https://www.facebook.com/AliSheikhSEO/)

**License** [MIT](LICENSE)
