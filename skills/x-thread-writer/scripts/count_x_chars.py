"""Count the characters of X posts the way X counts them, and check a thread.
Standard library only.

Usage:
    python count_x_chars.py thread.txt
    python count_x_chars.py thread.txt --limit 25000
    python count_x_chars.py post.txt --platform bluesky

The file holds one post, or several posts separated by a line that holds
only three hyphens. A block whose first line starts with "reply" and a colon
is the reply that carries the link. It is counted but it is not part of the
thread.

X counts by weight. Most letters, digits and punctuation count 1. Emoji and
scripts such as Chinese, Japanese and Korean count 2. Any link counts 23,
whatever its length. Threads and Bluesky count every character as 1.

Exit code 0 means every post fits and no rule was broken.
"""
import argparse
import re
import sys
import unicodedata

LIMITS = {"x": 280, "threads": 500, "bluesky": 300}
LINK_WEIGHT = 23

TLDS = "com|org|net|io|co|ai|app|dev|uk|us|ca|de|fr|es|it|nl|au|in|me|info|biz|shop|store|blog|tv|ly|gg|xyz"
URL = re.compile(
    r"https?://[^\s<>\"']+|(?<![\w@.])(?:[a-z0-9-]+\.)+(?:" + TLDS + r")\b(?:/[^\s<>\"']*)?",
    re.IGNORECASE,
)
PICT = "[\U0001F000-\U0001FAFF\u2600-\u27BF\u2B00-\u2BFF\u2300-\u23FF\u2190-\u21FF\u25A0-\u25FF\u2900-\u297F]"
MOD = "(?:\uFE0F|[\U0001F3FB-\U0001F3FF])?"
EMOJI = re.compile(
    "[\U0001F1E6-\U0001F1FF]{2}"
    "|[0-9#*]\uFE0F?\u20E3"
    "|(?:" + PICT + "|[\u00A9\u00AE\u203C\u2049\u2122\u2139\u3030\u303D\u3297\u3299]\uFE0F)" + MOD
    + "(?:\u200D" + PICT + MOD + ")*"
)
HASHTAG = re.compile(r"(?<![\w&])#[A-Za-z_]\w*")
NUMBERING = re.compile(r"^\s*\d{1,2}\s*[/.)]\s*\d{0,2}\s*|\s*\(?\d{1,2}\s*/\s*\d{1,2}\)?\s*$")
CONNECTORS = {"and", "but", "because", "so", "or", "which", "that", "the", "a", "an", "to", "of", "with", "for", "when", "if", "then"}
OPENERS = [
    (re.compile(r"^\s*((a|new|quick|short)\s+)?thread\b(\s+(on|about)\b|\s*[:.!-]|\s*$)", re.IGNORECASE), "opens with the word thread"),
    (re.compile("^\\s*\U0001F9F5|\U0001F9F5\\s*$"), "uses the thread emoji as an opener"),
]
PHRASES = [
    (re.compile(r"let['\u2019]?s dive in", re.IGNORECASE), "says \"Let's dive in\""),
    (re.compile(r"follow (me )?for more", re.IGNORECASE), "ends on \"Follow me for more\""),
    (re.compile(r"here['\u2019]?s what i learned\s*[:.]?\s*$", re.IGNORECASE), "sets up \"Here's what I learned\" with nothing after it"),
]


def weight(ch):
    cp = ord(ch)
    if cp <= 4351 or 8192 <= cp <= 8205 or 8208 <= cp <= 8223 or 8242 <= cp <= 8247:
        return 1
    return 2


def trim_url(match):
    """A link does not include the full stop or bracket that follows it."""
    return match.group(0).rstrip(".,;:!?)]}'\"")


def count_x(text):
    text = unicodedata.normalize("NFC", text.strip())
    total = 0
    pos = 0
    for m in URL.finditer(text):
        url = trim_url(m)
        total += count_plain_x(text[pos:m.start()]) + LINK_WEIGHT
        pos = m.start() + len(url)
    return total + count_plain_x(text[pos:])


def count_plain_x(text):
    total = 0
    pos = 0
    for m in EMOJI.finditer(text):
        total += sum(weight(c) for c in text[pos:m.start()]) + 2
        pos = m.end()
    return total + sum(weight(c) for c in text[pos:])


def count_simple(text):
    return len(unicodedata.normalize("NFC", text.strip()))


def split_posts(raw):
    blocks = [b.strip() for b in re.split(r"(?m)^\s*---\s*$", raw.replace("\r\n", "\n").lstrip("\ufeff"))]
    posts, reply = [], None
    for block in blocks:
        if not block:
            continue
        m = re.match(r"(?i)^reply\s*:\s*", block)
        if m:
            reply = block[m.end():].strip()
        else:
            posts.append(block)
    return posts, reply


def preview(text, width=48):
    flat = " ".join(text.split())
    return flat if len(flat) <= width else flat[: width - 3] + "..."


def main():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description="Count X post characters by weight and check a thread.")
    ap.add_argument("file", help="text file with one post, or posts separated by a line of ---")
    ap.add_argument("--platform", choices=sorted(LIMITS), default="x")
    ap.add_argument("--limit", type=int, help="character limit, for accounts with longer posts")
    args = ap.parse_args()

    try:
        with open(args.file, encoding="utf-8") as fh:
            raw = fh.read()
    except OSError as exc:
        print(f"cannot read {args.file}: {exc}")
        return 2
    posts, reply = split_posts(raw)
    if not posts:
        print("no posts found in the file")
        return 2

    limit = args.limit or LIMITS[args.platform]
    count = count_x if args.platform == "x" else count_simple
    problems, notes = [], []
    print(f"platform {args.platform}, limit {limit}, posts {len(posts)}" + (", plus a reply" if reply else ""))
    print(f"{'post':>4}  {'count':>9}  {'':6}  text")
    for n, post in enumerate(posts, 1):
        size = count(post)
        state = "ok" if size <= limit else "OVER"
        print(f"{n:>4}  {size:>4}/{limit:<4}  {state:6}  {preview(post)}")
        if size > limit:
            problems.append(f"post {n} is {size} characters, {size - limit} over the limit of {limit}")
    if reply is not None:
        size = count(reply)
        state = "ok" if size <= limit else "OVER"
        print(f"{'r':>4}  {size:>4}/{limit:<4}  {state:6}  {preview(reply)}")
        if size > limit:
            problems.append(f"the reply is {size} characters, {size - limit} over the limit of {limit}")

    tags = sum(len(HASHTAG.findall(p)) for p in posts)
    if args.platform == "x" and tags > 1:
        problems.append(f"{tags} hashtags found, X posts take one at most")
    for pattern, message in OPENERS:
        if pattern.search(posts[0].split("\n")[0]):
            problems.append(f"post 1 {message}, start with the claim")
            break
    for n, post in enumerate(posts, 1):
        for pattern, message in PHRASES:
            if pattern.search(post) and (message.startswith("says") or n == len(posts) or "nothing after" in message):
                problems.append(f"post {n} {message}")
    if len(posts) > 1:
        if len(posts) < 4 or len(posts) > 7:
            notes.append(f"a thread reads best with 4 to 7 posts, this one has {len(posts)}")
        for n, post in enumerate(posts, 1):
            body = HASHTAG.sub("", NUMBERING.sub("", post)).strip()
            nxt = NUMBERING.sub("", posts[n]).strip() if n < len(posts) else ""
            last = re.findall(r"[A-Za-z']+", body)[-1:] or [""]
            if n < len(posts) and (
                re.search(r"(,|\.\.\.|\u2026)$", body)
                or last[0].lower() in CONNECTORS
                or (nxt[:1].islower() and not re.search(r"[.!?\"'\u201d\u2019)]$", body))
            ):
                problems.append(f"post {n} runs on into post {n + 1}, do not split one sentence over two posts")
            if URL.search(post):
                notes.append(f"post {n} holds a link, the link goes in a reply under the last post")
    elif URL.search(posts[0]) and args.platform == "x":
        notes.append("the post holds a link, a reply under it is the usual place")

    for line in notes:
        print("note    ", line)
    for line in problems:
        print("problem ", line)
    if problems:
        print(f"FAIL with {len(problems)} problem(s)")
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
