---
name: carousel-writer
description: Plan and write a LinkedIn carousel or an Instagram carousel slide by slide, with a cover that earns the swipe, one idea on each slide, a visual note for the designer and the caption that goes with it. Use when asked for a LinkedIn carousel, a LinkedIn document post, an Instagram carousel, carousel slide text, a swipe post, or to turn an article, a list or a how to into slides.
metadata:
  version: 1.1.0
---

# Carousel writer

A carousel is read one swipe at a time, and each slide has to earn the next one. This skill writes the words for every slide, so a designer or a template can do the rest.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## Pick the frame

| Frame | Use it for | Slide order |
|---|---|---|
| Steps | A how to | Cover, why it matters, one step per slide, recap, ask |
| List | Tips, mistakes or tools | Cover, one item per slide with the reason, the one to start with, ask |
| Problem to proof | A case study | Cover, the problem, what was tried, the result with its number, how, ask |
| Before and after | A teardown or a rewrite | Cover, before, what is wrong, after, the rule behind it, ask |
| Walkthrough | A product or a process | Cover, each screen or stage with one caption, what it saves, ask |

## The method
1. **State the point** of the whole carousel in one sentence.
2. **Pick the frame** and the slide count. Eight to twelve slides on LinkedIn and up to ten on Instagram, which allows 20 but loses people long before that. Cut slides before you shrink text.
3. **Write the cover.** Twelve words or fewer, written with `hook-writing`. It promises exactly what the slides deliver.
4. **Write each slide** with a headline of up to eight words and a body of up to 30 words. One idea per slide.
5. **Make every slide stand alone.** People screenshot single slides, so no slide starts in the middle of a sentence.
6. **Write the last slide** as a recap in one line plus one ask.
7. **Add a visual note** for each slide, such as a chart, a screenshot or plain text.
8. **Write the caption** that sits above the carousel, with `linkedin-post-writer` or `facebook-instagram-captions`.

## A worked example
A LinkedIn carousel in the steps frame, from a job sheet count of 41 brake faults in the last 100 repairs and a three step check. Eight slides.

| Slide | Headline | Body | Visual note |
|---|---|---|---|
| 1 | 41 of 100 repairs were brake faults | Check yours in two minutes | The number large on a plain background |
| 2 | Most would have shown up at home | Most of those faults would have shown in a two minute check at home, before the bike came to us | Photo of the job sheet |
| 3 | Step 1. Squeeze both levers | A lever that feels soft or pulls back further than the other needs a look | A hand on a brake lever |
| 4 | Step 2. Look at the pads | You want to see pad left on both sides, sitting square on the rim or the disc | Close photo of a worn pad next to a new one |
| 5 | Step 3. Spin each wheel and listen | Rubbing or scraping means something is out of line | A wheel lifted off the ground |
| 6 | Do it at home | A problem found at home costs two minutes. The same problem found on the road costs the ride | Plain text |
| 7 | Squeeze, look, spin | Three checks in two minutes | Three small icons in a row |
| 8 | Not sure what you found | Bring the bike in and we will take a look | Photo of the shop front |

The cover is twelve words and promises exactly what slides 3 to 5 deliver. Every slide makes sense as a screenshot, and no body runs past 30 words. The frame is steps because the source is a how to.

## Rules that matter
- Size every slide at 1080 by 1350 pixels. On LinkedIn a carousel is uploaded as a PDF document.
- Text must be readable on a phone. When a slide needs more than 30 words, split it.
- Numbers and results come only from the facts supplied, with how they were measured on the slide.
- The cover does not say "swipe" as its main message. The promise does that work.
- Slides are words and notes only. This skill does not make the images.
- Check the slide text and the caption with `post-quality-gate`.

## Output format
A table with the slide number, the headline, the body and the visual note. Then the caption, the tags and a one line reason for the frame chosen.
