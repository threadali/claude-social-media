"""Measure how a person writes from their own posts, for a voice sheet.
Standard library only.

Usage:
    python voice_stats.py samples.txt

samples.txt holds the posts the person wrote, separated by a line that holds
only three hyphens. Three posts is the least that works. Five to ten is better.

It counts what can be counted. Post length, sentence length, short sentences,
how posts open and close, I or we, emoji, hashtags, lists, dashes and the
words the person uses most. It does not describe tone or humour. Read the
posts for that.

Exit code 0 means the numbers were printed. Exit code 1 means fewer than
three samples were found, so the sheet is a first guess.
"""
import re
import statistics
import sys

WORD = re.compile(r"[A-Za-z][A-Za-z'\u2019-]*")
HASHTAG = re.compile(r"(?<![\w&])#[A-Za-z_]\w*")
URL = re.compile(r"https?://\S+")
EMOJI = re.compile("[\U0001F1E6-\U0001F1FF]{2}|[\U0001F000-\U0001FAFF\u2600-\u27BF\u2B00-\u2BFF\u2300-\u23FF]\uFE0F?")
STOP = set("""a about after all also am an and any are as at be been before but by can could did do does don't for from get
got had has have he her here him his how i i'm i've if in into is it it's its just like me more most my no not now of on one
only or our out over she so some than that that's the their them then there these they this to too up us was we we're were
what when which who why will with would you your you're""".split())


def sentences(text):
    out = []
    for line in text.split("\n"):
        line = line.strip()
        if line:
            out += [s.strip() for s in re.split(r"(?<=[.!?])\s+", line) if s.strip()]
    return out


def kind_of_opening(line):
    if line.endswith("?"):
        return "a question"
    if re.match(r"^[^A-Za-z]*\d", line) or re.search(r"\b\d[\d,.]*%?", " ".join(line.split()[:6])):
        return "a number"
    if re.match(r"(?i)^(i|we|my|our)\b", line):
        return "I or we"
    if re.match(r"(?i)^(how to|\d+ (ways|tips|things|steps))\b", line):
        return "a how to"
    return "a statement"


def kind_of_close(line):
    if line.endswith("?"):
        return "a question"
    if re.search(r"(?i)\b(book|call|visit|message|dm|sign up|subscribe|link in|comment|share)\b", line):
        return "an ask"
    return "a statement"


def spread(values):
    values = sorted(values)
    if len(values) < 4:
        return f"{values[0]} to {values[-1]}"
    return f"{values[len(values) // 4]} to {values[(3 * len(values)) // 4]}, least {values[0]}, most {values[-1]}"


def main():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    if len(sys.argv) != 2 or sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        return 0 if len(sys.argv) == 2 else 2
    try:
        with open(sys.argv[1], encoding="utf-8") as fh:
            raw = fh.read().replace("\r\n", "\n").lstrip("\ufeff")
    except OSError as exc:
        print(f"cannot read {sys.argv[1]}: {exc}")
        return 2
    posts = [b.strip() for b in re.split(r"(?m)^\s*---\s*$", raw) if b.strip()]
    if not posts:
        print("no posts found")
        return 2

    post_words, sent_words, short, total_sents = [], [], 0, 0
    openings, closes, counts = {}, {}, {}
    emoji_posts = tag_posts = list_posts = dash_posts = link_posts = 0
    i_count = we_count = emoji_total = tag_total = 0
    for post in posts:
        clean = URL.sub(" ", HASHTAG.sub(" ", post))
        words = [w.lower().replace("\u2019", "'") for w in WORD.findall(clean)]
        post_words.append(len(words))
        sents = [s for s in sentences(clean) if WORD.search(s)]
        total_sents += len(sents)
        for s in sents:
            n = len(WORD.findall(s))
            sent_words.append(n)
            short += 1 if n <= 3 else 0
        lines = [l.strip() for l in post.split("\n") if l.strip() and not HASHTAG.fullmatch(l.strip().split()[0])]
        if lines:
            o, c = kind_of_opening(lines[0]), kind_of_close(lines[-1])
            openings[o] = openings.get(o, 0) + 1
            closes[c] = closes.get(c, 0) + 1
        i_count += sum(1 for w in words if w in ("i", "i'm", "i've", "i'd", "i'll", "my", "me"))
        we_count += sum(1 for w in words if w in ("we", "we're", "we've", "we'd", "we'll", "our", "us"))
        e, t = len(EMOJI.findall(post)), len(HASHTAG.findall(post))
        emoji_total, tag_total = emoji_total + e, tag_total + t
        emoji_posts += 1 if e else 0
        tag_posts += 1 if t else 0
        list_posts += 1 if re.search(r"(?m)^\s*(?:[-*\u2022]|\d{1,2}[.)])\s+", post) else 0
        dash_posts += 1 if re.search(r"\u2014|\s\u2013\s|\s--\s", post) else 0
        link_posts += 1 if URL.search(post) else 0
        for w in words:
            if w not in STOP and len(w) > 3:
                counts[w] = counts.get(w, 0) + 1

    n = len(posts)
    print(f"samples {n}" + ("" if n >= 3 else ", fewer than three, so call the sheet a first guess"))
    print(f"post length in words: usually {spread(post_words)}, middle {statistics.median(post_words):.0f}")
    if sent_words:
        print(f"sentence length in words: usually {spread(sent_words)}, middle {statistics.median(sent_words):.0f}")
        print(f"very short sentences, 3 words or fewer: {short} of {total_sents}, about {short / n:.1f} a post")
    print("opens with: " + ", ".join(f"{k} {v}" for k, v in sorted(openings.items(), key=lambda kv: -kv[1])))
    print("closes with: " + ", ".join(f"{k} {v}" for k, v in sorted(closes.items(), key=lambda kv: -kv[1])))
    print(f"says I {i_count} times and we {we_count} times")
    print(f"emoji in {emoji_posts} of {n} posts, {emoji_total} in all")
    print(f"hashtags in {tag_posts} of {n} posts, {tag_total} in all")
    print(f"lists in {list_posts} of {n} posts, dashes as punctuation in {dash_posts}, links in {link_posts}")
    top = [f"{w} {c}" for w, c in sorted(counts.items(), key=lambda kv: (-kv[1], kv[0])) if c >= 2][:15]
    print("words used in more than one place: " + (", ".join(top) or "none repeated"))
    print("not measured here: tone, humour and what the person never says. Read the posts for those")
    return 0 if n >= 3 else 1


if __name__ == "__main__":
    sys.exit(main())
