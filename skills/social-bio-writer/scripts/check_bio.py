"""Count social media bios against each platform's character limit.
Standard library only.

Usage:
    python check_bio.py bios.txt

bios.txt holds one or more blocks separated by a line that holds only three
hyphens. The first line of a block names the field, the rest is the text:

    instagram
    Bike repairs in Leeds since 2011.
    Same week turnaround.
    ---
    x
    We fix bikes in Leeds.

Fields it knows: instagram, instagram-name, x, x-name, tiktok, facebook,
threads, bluesky, youtube, linkedin-headline, linkedin-about,
linkedin-tagline, linkedin-company-about.

A line break counts 1. An emoji counts 2, which is the safe side, because
platforms count emoji differently. Letters drawn from maths or fancy symbol
sets are reported, because screen readers and search cannot read them.

Exit code 0 means every bio fits its limit.
"""
import re
import sys
import unicodedata

LIMITS = {
    "instagram": 150, "instagram-name": 64, "x": 160, "x-name": 50, "tiktok": 80,
    "facebook": 101, "threads": 150, "bluesky": 256, "youtube": 1000,
    "linkedin-headline": 220, "linkedin-about": 2600, "linkedin-tagline": 120,
    "linkedin-company-about": 2000,
}
ALIASES = {"twitter": "x", "ig": "instagram", "fb": "facebook", "linkedin": "linkedin-headline", "tik tok": "tiktok"}
EMOJI = re.compile("[\U0001F1E6-\U0001F1FF]{2}|[\U0001F000-\U0001FAFF\u2600-\u27BF\u2B00-\u2BFF\u2300-\u23FF](?:\uFE0F|[\U0001F3FB-\U0001F3FF])?(?:\u200D[\U0001F000-\U0001FAFF\u2600-\u27BF]\uFE0F?)*")
FANCY = re.compile("[\U0001D400-\U0001D7FF\u24B6-\u24E9\uFF21-\uFF5A]")
HASHTAG = re.compile(r"(?<![\w&])#[A-Za-z_]\w*")


def count(text):
    text = unicodedata.normalize("NFC", text)
    total, pos = 0, 0
    for m in EMOJI.finditer(text):
        total += len(text[pos:m.start()]) + 2
        pos = m.end()
    return total + len(text[pos:])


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
    blocks = [b.strip("\n") for b in re.split(r"(?m)^\s*---\s*$", raw) if b.strip()]
    problems = 0
    seen = False
    for n, block in enumerate(blocks, 1):
        head, _, text = block.strip().partition("\n")
        field = head.strip().lower().rstrip(":")
        field = ALIASES.get(field, field)
        text = text.strip()
        if field not in LIMITS:
            print(f"block {n}: \"{head.strip()}\" is not a field this script knows. Use one of {', '.join(sorted(LIMITS))}")
            problems += 1
            continue
        if not text:
            print(f"block {n}: {field} has no text")
            problems += 1
            continue
        seen = True
        size, limit = count(text), LIMITS[field]
        state = "ok" if size <= limit else f"OVER by {size - limit}"
        flat = " / ".join(l.strip() for l in text.split("\n") if l.strip())
        print(f"{field:22} {size:>4}/{limit:<4}  {state:10}  {flat[:60]}{'...' if len(flat) > 60 else ''}")
        if size > limit:
            problems += 1
        if FANCY.search(text):
            print(f"{'':22} fancy letters found, screen readers and search cannot read them")
            problems += 1
        tags = HASHTAG.findall(text)
        if len(tags) > 1:
            print(f"{'':22} {len(tags)} hashtags, a bio reads better with one branded tag or none")
    if not seen and not problems:
        print("no bios found")
        return 2
    if problems:
        print(f"FAIL with {problems} problem(s)")
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
