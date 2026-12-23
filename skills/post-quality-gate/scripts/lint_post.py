"""Lint a social media post draft for the faults a machine can find.
Standard library only.

Usage:
    python lint_post.py draft.txt --platform linkedin
    python lint_post.py draft.txt --platform linkedin --facts facts.txt
    python lint_post.py draft.txt --platform x --earlier earlier-posts.txt
    python lint_post.py draft.txt --platform facebook --banned do-not-say.txt --allow-link

draft.txt holds the post exactly as it would be published. For X, separate the
posts of a thread with a line that holds only three hyphens. A block after such
a line that starts with "reply:" or "first comment:" is where the link lives. It
is left out of the link check.
--facts    a text file with the facts the writer was given. Every figure in
           the draft must appear in it.
--earlier  a text file with earlier posts on the same account, separated by a
           line of three hyphens, oldest first. The last 10 are compared.
--banned   a text file with one word or phrase a line that the brand never says.
--allow-link  for a brand that keeps the link in the body of the post.

It checks length, the first line before the cut, links, hashtags, the common
AI tells, engagement bait, guarantees, repeats inside the post and sameness
against earlier posts. It does not judge whether a claim is true, whether a
line is generic or how the post scores. A person or the model still does that.

Exit code 0 means no error and no sameness flag. Warnings do not change it.
"""
import argparse
import difflib
import re
import statistics
import sys
import unicodedata

# words: usual band low, usual band high. An error starts at 1.5 times the high end.
BANDS = {
    "linkedin": (150, 300),
    "facebook": (60, 250),
    "instagram": (40, 200),
    "reddit": (200, 350),
}
CHAR_LIMITS = {"linkedin": 3000, "instagram": 2200, "x": 280}
FIRST_LINE_CUT = {"linkedin": 140, "instagram": 125}
TAG_LIMITS = {"linkedin": 3, "x": 1, "facebook": 2, "instagram": 5, "reddit": 0}
LINK_HOME = {
    "linkedin": "the first comment",
    "facebook": "the first comment",
    "x": "a reply",
    "instagram": "the bio, a link in a caption cannot be clicked",
}

URL = re.compile(r"https?://[^\s<>\"']+|(?<![\w@.])(?:[a-z0-9-]+\.)+(?:com|org|net|io|co|ai|app|dev|uk|us|ca|de|fr|au|in|me|info|shop|store|blog)\b(?:/[^\s<>\"']*)?", re.IGNORECASE)
HASHTAG = re.compile(r"(?<![\w&])#([A-Za-z_]\w*)")
WORD = re.compile(r"[A-Za-z0-9][A-Za-z0-9'\u2019-]*")
FIGURE = re.compile(r"(?<![\w#/.])\d[\d,]*(?:\.\d+)?%?")
PICT = "[\U0001F000-\U0001FAFF\u2600-\u27BF\u2B00-\u2BFF\u2300-\u23FF]"
EMOJI = re.compile("[\U0001F1E6-\U0001F1FF]{2}|" + PICT + "(?:\uFE0F|[\U0001F3FB-\U0001F3FF])?(?:\u200D" + PICT + "\uFE0F?)*")
AP = "['\u2019]"
SUBJ = r"(?:it|this|that|these|those|they|we|you|he|she)"
BE = r"(?:" + AP + r"s|" + AP + r"re| is| are| was| were)"

MIRRORED = [
    re.compile(r"\b" + SUBJ + BE + r" not (?:just |only |merely |simply |really )?[^.!?\n]{1,90}?[,.;:\u2014\u2013-]\s*" + SUBJ + BE + r"\b", re.IGNORECASE),
    re.compile(r"\b(?:is|are|was|were)n" + AP + r"t (?:just |only |about |really )?[^.!?\n]{1,90}?[,.;:\u2014\u2013-]\s*" + SUBJ + BE + r"\b", re.IGNORECASE),
    re.compile(r"\bnot about [^.!?\n]{1,90}?[,.;:\u2014\u2013-]\s*(?:it|this|that)" + BE + r" about\b", re.IGNORECASE),
    re.compile(r"\bstop [^.!?\n]{1,60}[.,]\s*start \w+", re.IGNORECASE),
]
SOFT_CONTRAST = [
    re.compile(r"\bnot (?:just|only|merely|simply) [^.!?\n]{1,90}?\bbut\b", re.IGNORECASE),
    re.compile(r"\bless about [^.!?\n]{1,70}?\bmore about\b", re.IGNORECASE),
    re.compile(r"\bnot because [^.!?\n]{1,90}?\bbut because\b", re.IGNORECASE),
]
FILLER_OPENERS = re.compile(
    r"^(?:in today" + AP + r"s|in the (?:fast[- ]paced |ever[- ]changing |modern )?world of|in a world|while [^,.]{1,60} (?:is|are) important|let" + AP + r"?s dive in|"
    r"have you ever wondered|it" + AP + r"?s no secret|as we all know|we" + AP + r"?ve all been there|picture this|let" + AP + r"?s be honest|let" + AP + r"?s face it|"
    r"here" + AP + r"?s the thing|the truth is|in the age of|now more than ever)",
    re.IGNORECASE,
)
ANNOUNCE = re.compile(r"^(?:i" + AP + r"?m|i am|we" + AP + r"?re|we are)?\s*(?:so |super |very |beyond )?(?:thrilled|excited|delighted|proud|happy|humbled|honou?red|pleased) to (?:announce|share|say|introduce|tell)", re.IGNORECASE)
RESTATING = re.compile(r"^(?:in short|ultimately|in conclusion|to sum up|in summary|all in all|at the end of the day|the bottom line|bottom line|to wrap up|in the end)\b", re.IGNORECASE)
REVEAL_STARTS = re.compile(r"^(?:here|the|my|our|one|this|that|what|why|bottom|truth|lesson|result|reality|fact|and)\b", re.IGNORECASE)
BAIT = re.compile(
    r"comment\s+[\"\u201c']?(?:yes|me|\w+)[\"\u201d']?\s+(?:below|if|to|and)|comment\s+[\"\u201c'][^\"\u201d']{1,20}[\"\u201d']|\btype\s+[\"\u201c']?yes\b|tag (?:a friend|someone|a colleague|\d+ friends)|"
    r"like if you|share if you|repost if you|(?:^|[.!?]\s+)agree\?|follow (?:me )?for more|smash (?:that|the) (?:like|follow)|drop an? [^.\n]{1,25} (?:in the comments|below)|"
    r"dm me the word|double tap if|who else\b[^.\n]{0,30}\?\s*$",
    re.IGNORECASE | re.MULTILINE,
)
FEAR = re.compile(
    r"never (?:\w+ ){0,3}again|\bguarantee[ds]?\b|100% (?:safe|secure|guaranteed|risk[- ]free)|risk[- ]free|can" + AP + r"?t fail|fail[- ]proof|fool[- ]proof|"
    r"before it" + AP + r"?s too late|don" + AP + r"?t get left behind|or (?:risk|face) (?:losing|disaster)|\bcatastroph\w+|\bdevastating\b|will never (?:happen|fail|break)",
    re.IGNORECASE,
)
BAIT_TAGS = {"follow4follow", "f4f", "like4like", "l4l", "likeforlike", "followforfollow", "followback", "viral", "fyp", "foryou", "foryoupage", "trending", "giveaway", "instagood", "explorepage"}
TRANSITIONS = {"however", "moreover", "furthermore", "additionally", "also", "instead", "still", "meanwhile", "plus", "yet", "but", "so", "and", "because", "then", "now", "ultimately", "essentially"}
STOP = set("a an and are as at be but by for from had has have he her his i if in is it its me my of on or our she so that the their them they this to was we were what when which who will with you your not no do does did".split())


class Report:
    def __init__(self):
        self.hits = []

    def add(self, severity, rule, quote, message):
        quote = " ".join(str(quote).split())
        if len(quote) > 80:
            quote = quote[:77] + "..."
        self.hits.append((severity, rule, quote, message))

    def count(self, severity):
        return sum(1 for h in self.hits if h[0] == severity)


def read_text(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read().replace("\r\n", "\n").lstrip("\ufeff")


def split_blocks(raw):
    return [b.strip() for b in re.split(r"(?m)^\s*---\s*$", raw) if b.strip()]


def words(text):
    return [w.lower() for w in WORD.findall(text)]


def sentences(text):
    out = []
    for line in text.split("\n"):
        line = line.strip()
        if not line:
            continue
        marker = re.match(r"^(?:[-*\u2022]|\d{1,2}[.)])\s+", line)
        rest = line[marker.end():] if marker else line
        parts = [s.strip() for s in re.split(r"(?<=[.!?])\s+(?=[\"\u201c(A-Z0-9])", rest) if s.strip()]
        if marker and parts:
            parts[0] = marker.group(0) + parts[0]
        out += parts
    return out


def is_list_line(line):
    return bool(re.match(r"^\s*(?:[-*\u2022]|\d{1,2}[.)])\s+", line))


def variation(values):
    mean = statistics.mean(values)
    return statistics.pstdev(values) / mean if mean else 0.0


def x_weight(text):
    text = unicodedata.normalize("NFC", text.strip())
    total, pos = 0, 0
    for m in URL.finditer(text):
        url = m.group(0).rstrip(".,;:!?)]}'\"")
        total += x_plain(text[pos:m.start()]) + 23
        pos = m.start() + len(url)
    return total + x_plain(text[pos:])


def x_plain(text):
    total, pos = 0, 0
    for m in EMOJI.finditer(text):
        total += sum(char_weight(c) for c in text[pos:m.start()]) + 2
        pos = m.end()
    return total + sum(char_weight(c) for c in text[pos:])


def char_weight(ch):
    cp = ord(ch)
    return 1 if (cp <= 4351 or 8192 <= cp <= 8205 or 8208 <= cp <= 8223 or 8242 <= cp <= 8247) else 2


def ratio(a, b):
    return difflib.SequenceMatcher(None, a, b, autojunk=False).ratio() if a and b else 0.0


def figures(text):
    """Figures in the text, without list numbers and thread numbering."""
    found = []
    for line in text.split("\n"):
        line = re.sub(r"^\s*\d{1,2}\s*[.)/]\s*\d{0,2}\s+", "", line)
        line = URL.sub(" ", line)
        for m in FIGURE.finditer(line):
            found.append(m.group(0))
    return found


def norm_figure(fig):
    return fig.replace(",", "").rstrip("%").rstrip(".")


def check_length(rep, platform, blocks, body, stats):
    if platform == "x":
        for n, post in enumerate(blocks, 1):
            size = x_weight(post)
            if size > CHAR_LIMITS["x"]:
                rep.add("error", "length", post, f"post {n} is {size} weighted characters, the limit is 280")
        if len(blocks) > 1 and not 4 <= len(blocks) <= 7:
            rep.add("warn", "thread-size", f"{len(blocks)} posts", "a thread reads best with 4 to 7 posts")
        return
    low, high = BANDS[platform]
    n = stats["words"]
    if n > high * 1.5:
        rep.add("error", "length", f"{n} words", f"more than 1.5 times the top of the {low} to {high} word band")
    elif n > high:
        rep.add("warn", "length", f"{n} words", f"over the usual {low} to {high} word band, cut before adding")
    elif n < low:
        stats["notes"].append(f"{n} words is under the usual {low} to {high} band, which is fine for a short post")
    limit = CHAR_LIMITS.get(platform)
    if limit and len(body) > limit:
        rep.add("error", "length", f"{len(body)} characters", f"the platform limit is {limit} characters")


def check_first_line(rep, platform, body):
    first = next((l.strip() for l in body.split("\n") if l.strip()), "")
    cut = FIRST_LINE_CUT.get(platform)
    if cut and len(first) > cut:
        rep.add("warn", "first-line-cut", first, f"the first line is {len(first)} characters, about {cut} show before the cut on a phone")
    if FILLER_OPENERS.search(first):
        rep.add("warn", "filler-opener", first, "open with the point, this opener could sit on any post")
    if ANNOUNCE.search(first):
        rep.add("warn", "announcement-opener", first, "open with the news itself")
    return first


def check_links_and_tags(rep, platform, blocks, body, allow_link, max_tags):
    links = [m.group(0) for m in URL.finditer(body)]
    if links and not allow_link:
        if platform in LINK_HOME:
            rep.add("error", "link-in-body", links[0], f"move the link to {LINK_HOME[platform]}")
        else:
            rep.add("warn", "link-in-body", links[0], "a link in a Reddit post is fine only where the subreddit allows it")
    tags = HASHTAG.findall(body)
    limit = TAG_LIMITS[platform] if max_tags is None else max_tags
    if len(tags) > limit:
        severity = "error" if limit == 0 else "warn"
        rep.add(severity, "hashtag-count", " ".join("#" + t for t in tags), f"{len(tags)} hashtags, this platform takes {limit} at most")
    for tag in tags:
        if tag.lower() in BAIT_TAGS:
            rep.add("error", "bait-hashtag", "#" + tag, "a spam or bait tag, remove it")
    for block in blocks:
        hit = False
        for m in HASHTAG.finditer(block):
            rest = HASHTAG.sub("", block[m.end():]).strip()
            if len(WORD.findall(rest)) > 3:
                rep.add("warn", "hashtag-in-body", m.group(0), "hashtags go at the end of the post, not inside a sentence")
                hit = True
                break
        if hit:
            break
    return tags


def check_tells(rep, body, sents, paras):
    spans = []
    for pattern in MIRRORED:
        for m in pattern.finditer(body):
            if any(a < m.end() and m.start() < b for a, b in spans):
                continue
            spans.append(m.span())
            rep.add("error", "not-x-it-is-y", m.group(0), "a mirrored contrast line, say the point directly")
    for pattern in SOFT_CONTRAST:
        for m in pattern.finditer(body):
            if not any(a <= m.start() < b for a, b in spans):
                rep.add("warn", "not-just-x-but-y", m.group(0), "the softer mirrored contrast, say the point directly")
    lines = [l for l in body.split("\n") if l.strip()]
    for i, line in enumerate(lines):
        text = line.strip()
        if text.endswith(":") and not is_list_line(text):
            nxt = lines[i + 1] if i + 1 < len(lines) else ""
            if not is_list_line(nxt):
                rep.add("warn", "colon-reveal", text, "a setup line that stops on a colon, say the point instead")
    for s in sents:
        m = re.match(r"^([^:.!?]{2,45}):\s+\S", s)
        if m and len(m.group(1).split()) <= 6 and REVEAL_STARTS.search(m.group(1)) and not is_list_line(s):
            rep.add("warn", "colon-reveal", m.group(1) + ":", "a setup before a colon, say the point instead")
    for s in sents[1:]:
        if FILLER_OPENERS.search(s):
            rep.add("warn", "filler-opener", s, "a filler line, cut it")
    openers = {}
    for s in sents:
        first = re.match(r"^[\"\u201c(]?([A-Za-z]+)", s)
        if first and first.group(1).lower() in TRANSITIONS:
            openers.setdefault(first.group(1).lower(), []).append(s)
    for word, group in openers.items():
        if len(group) >= 2:
            rep.add("warn", "repeated-transition", word.capitalize(), f"opens {len(group)} sentences, vary or cut")
    if len(paras) >= 3 and RESTATING.search(paras[-1]):
        rep.add("warn", "restating-closer", paras[-1], "the last paragraph restates the post, end on the question or the next step")
    plain = [s for s in sents if not is_list_line(s) and not HASHTAG.fullmatch(s.strip())]
    short = [s for s in plain if 0 < len(words(s)) <= 3]
    if len(short) >= 3:
        rep.add("warn", "fragments", " / ".join(short[:4]), f"{len(short)} sentences of 3 words or fewer, join some of them")
    for i in range(len(plain) - 2):
        heads = [tuple(words(x)[:2]) for x in plain[i:i + 3]]
        if len(heads[0]) == 2 and heads[0] == heads[1] == heads[2]:
            rep.add("warn", "stacked-repeats", " ".join(plain[i:i + 3]), "three sentences in a row open with the same words")
            break
    lengths = [len(words(s)) for s in plain if words(s)]
    if len(lengths) >= 6 and variation(lengths) < 0.2:
        rep.add("warn", "ladder-rhythm", f"{len(lengths)} sentences", "almost every sentence is the same length, vary the rhythm")
    para_lengths = [len(words(p)) for p in paras if len(words(HASHTAG.sub("", p))) > 0]
    if len(para_lengths) >= 4 and variation(para_lengths) < 0.15:
        rep.add("warn", "uniform-paragraphs", f"{len(para_lengths)} paragraphs", "every paragraph is almost the same length")
    for s in plain:
        w = words(s)
        if len(w) > 40 and sum(w.count(x) for x in ("and", "but", "because")) >= 3:
            rep.add("warn", "chained-sentence", s, f"{len(w)} words chained with and, but or because, split it")
    triples = []
    for s in plain:
        triples += re.findall(r"\b[\w'\u2019-]+(?: [\w'\u2019-]+){0,3}, (?!and |or )[\w'\u2019-]+(?: [\w'\u2019-]+){0,3},? (?:and|or) [\w'\u2019-]+", s)
    if len(triples) >= 3:
        rep.add("warn", "habitual-triples", triples[0], f"{len(triples)} lists of three in one post")
    for m in FEAR.finditer(body):
        rep.add("error", "fear-or-guarantee", m.group(0), "fear language or a promise nobody can keep")
    for m in BAIT.finditer(body):
        rep.add("error", "engagement-bait", m.group(0), "engagement bait, ask a real question or nothing")
    w = words(URL.sub(" ", body))
    seen, skip_until = {}, -1
    for i in range(len(w) - 4):
        gram = " ".join(w[i:i + 5])
        if gram in seen and i - seen[gram] >= 5 and i > skip_until:
            rep.add("warn", "repeated-phrase", gram, "the same five word phrase appears twice")
            skip_until = i + 5
        seen.setdefault(gram, i)
    if re.search(r"\u2014|\s\u2013\s|\s--\s", body):
        dash = re.search(r"[^\n]{0,25}(?:\u2014|\s\u2013\s|\s--\s)[^\n]{0,25}", body).group(0)
        rep.add("warn", "dash-setting", dash, "a dash used as punctuation, keep it only if the voice sheet shows the writer uses them")
    emoji_bullets = [l for l in lines if EMOJI.match(l.strip())]
    if len(emoji_bullets) >= 3:
        rep.add("warn", "emoji-bullets", emoji_bullets[0], f"{len(emoji_bullets)} lines open with an emoji as a bullet")


def check_facts(rep, body, facts_text, stats):
    found = figures(body)
    stats["figures"] = found
    if facts_text is None:
        return
    allowed = {norm_figure(f) for f in figures(facts_text)}
    for fig in dict.fromkeys(found):
        if norm_figure(fig) not in allowed:
            rep.add("error", "unsupported-figure", fig, "this figure is not in the facts file, give the source or remove it")


def check_banned(rep, body, banned):
    for phrase in banned:
        m = re.search(r"(?<!\w)" + re.escape(phrase) + r"(?!\w)", body, re.IGNORECASE)
        if m:
            rep.add("error", "do-not-say", m.group(0), "on the brand's do not say list")


def longest_shared_run(a, b):
    match = difflib.SequenceMatcher(None, a, b, autojunk=False).find_longest_match(0, len(a), 0, len(b))
    return match.size, " ".join(a[match.a:match.a + match.size])


def check_source(rep, body, source_text):
    size, run = longest_shared_run(words(body), words(source_text))
    if size >= 14:
        rep.add("error", "pasted-evidence", run, f"{size} words copied in a row from the source, put it in your own words or quote it properly")
    elif size >= 9:
        rep.add("warn", "pasted-evidence", run, f"{size} words copied in a row from the source")


def last_question(text):
    qs = [s for s in sentences(text) if s.endswith("?")]
    return qs[-1] if qs else ""


def check_sameness(rep, body, first, tags, earlier):
    draft_words = words(body)
    draft_topic = {w for w in draft_words if w not in STOP and len(w) > 3}
    draft_grams = {" ".join(draft_words[i:i + 5]) for i in range(len(draft_words) - 4)}
    for n, old in enumerate(earlier, 1):
        label = f"earlier post {n}"
        old_words = words(old)
        full = ratio(draft_words, old_words)
        if full >= 0.55:
            rep.add("flag", "similarity", f"{full:.2f} against {label}", "too close to an earlier post, rewrite or drop")
        old_first = next((l.strip() for l in old.split("\n") if l.strip()), "")
        opening = ratio(words(first), words(old_first))
        if opening >= 0.5:
            rep.add("flag", "same-opening", f"{opening:.2f} against {label}", f"the opening repeats \"{old_first[:50]}\"")
        q_new, q_old = last_question(body), last_question(old)
        if q_new and q_old and ratio(words(q_new), words(q_old)) >= 0.6:
            rep.add("flag", "same-closing-question", q_new, f"the closing question repeats {label}")
        old_tags = {t.lower() for t in HASHTAG.findall(old)}
        new_tags = {t.lower() for t in tags}
        if new_tags and old_tags and len(new_tags & old_tags) / len(new_tags | old_tags) >= 0.6 and len(new_tags) > 1:
            rep.add("warn", "same-hashtags", " ".join("#" + t for t in sorted(new_tags & old_tags)), f"nearly the same hashtag set as {label}")
        old_topic = {w for w in old_words if w not in STOP and len(w) > 3}
        if draft_topic and old_topic and len(draft_topic & old_topic) / len(draft_topic | old_topic) >= 0.6:
            rep.add("warn", "topic-overlap", label, "the same subject in nearly the same words")
        old_grams = {" ".join(old_words[i:i + 5]) for i in range(len(old_words) - 4)}
        shared = draft_grams & old_grams
        if len(shared) >= 3 and full < 0.55:
            rep.add("warn", "reused-phrases", sorted(shared)[0], f"{len(shared)} five word phrases reused from {label}")


def main():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description="Lint a social media post draft.")
    ap.add_argument("draft")
    ap.add_argument("--platform", required=True, choices=["linkedin", "x", "reddit", "facebook", "instagram"])
    ap.add_argument("--facts", help="text file with the facts supplied")
    ap.add_argument("--source", help="text file with a source the post draws on, to catch pasted passages")
    ap.add_argument("--earlier", help="text file with earlier posts separated by a line of ---")
    ap.add_argument("--banned", help="text file with one do not say phrase a line")
    ap.add_argument("--allow-link", action="store_true", help="the brand keeps links in the body")
    ap.add_argument("--max-tags", type=int, help="override the hashtag limit")
    args = ap.parse_args()

    try:
        raw = read_text(args.draft)
        facts_text = read_text(args.facts) if args.facts else None
        source_text = read_text(args.source) if args.source else None
        earlier = split_blocks(read_text(args.earlier))[-10:] if args.earlier else []
        banned = [l.strip() for l in read_text(args.banned).split("\n") if l.strip() and not l.startswith("#")] if args.banned else []
    except OSError as exc:
        print(f"cannot read a file: {exc}")
        return 2
    blocks = split_blocks(raw)
    # a block that starts with "reply:" or "first comment:" holds the link and is not part of the post
    extra = [b for b in blocks if re.match(r"(?i)^(reply|first comment|comment)\s*:", b)]
    blocks = [b for b in blocks if b not in extra]
    if not blocks:
        print("the draft is empty")
        return 2
    body = "\n\n".join(blocks)
    paras = [p.strip() for p in re.split(r"\n\s*\n", body) if p.strip()]
    sents = sentences(body)
    stats = {"words": len(words(URL.sub(" ", HASHTAG.sub(" ", body)))), "notes": [], "figures": []}

    rep = Report()
    if args.platform == "x":
        for b in extra:
            if x_weight(re.sub(r"(?i)^\w[\w ]*:\s*", "", b, count=1)) > CHAR_LIMITS["x"]:
                rep.add("error", "length", b, "the reply is over 280 weighted characters")
    check_length(rep, args.platform, blocks, body, stats)
    first = check_first_line(rep, args.platform, body)
    tags = check_links_and_tags(rep, args.platform, blocks, body, args.allow_link, args.max_tags)
    check_tells(rep, body, sents, paras)
    check_facts(rep, body, facts_text, stats)
    if banned:
        check_banned(rep, body, banned)
    if source_text:
        check_source(rep, body, source_text)
    if earlier:
        check_sameness(rep, body, first, tags, earlier)

    print(f"platform {args.platform}, {stats['words']} words, {len(body)} characters, {len(paras)} paragraphs, "
          f"first line {len(first)} characters, {len(tags)} hashtags")
    order = {"error": 0, "flag": 1, "warn": 2}
    for severity, rule, quote, message in sorted(rep.hits, key=lambda h: order[h[0]]):
        print(f"{severity:5}  {rule:22}  \"{quote}\"  {message}")
    for note in stats["notes"]:
        print("note   " + note)
    if facts_text is None:
        shown = ", ".join(dict.fromkeys(stats["figures"])) or "none"
        print(f"note   no facts file given, so figures were not checked. Figures found: {shown}")
    if not earlier:
        print("note   no earlier posts given, so the sameness check was not run")
    print("note   not checked here: whether claims are true, generic lines and the blind score")
    errors, flags, warns = rep.count("error"), rep.count("flag"), rep.count("warn")
    if errors or flags:
        print(f"REWRITE  {errors} error(s), {flags} sameness flag(s), {warns} warning(s)")
        return 1
    print(f"PASS  {warns} warning(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
