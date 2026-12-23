"""Check a social media content calendar against the mix limits.
Standard library only.

Usage:
    python check_calendar.py calendar.csv
    python check_calendar.py calendar.csv --dayfirst

calendar.csv has one row for each slot and a header row with these columns:

    date      as 2026-12-07 or 12/07/2026 (add --dayfirst for 07/12/2026)
    platform  linkedin, x, reddit, facebook or instagram
    pillar    the content pillar
    type      the post type, such as tip, story, proof, offer or question
    topic     the subject of the post, or the word open for a slot kept free
    proof     the fact, number or example behind the post
    sells     yes when the post sells. Optional. Without it the types offer,
              promo, promotion, sale, launch and discount count as selling

It checks the five limits. One pillar takes half the posts at most. One post
type takes 40 percent at most. Posts that sell are one in five at most. The
same topic does not run on two platforms in the same week. Every week keeps
at least one open slot. It also lists every slot with no proof.

Exit code 0 means every limit passed.
"""
import argparse
import csv
import datetime as dt
import re
import sys

SELLING = {"offer", "promo", "promotion", "sale", "launch", "discount"}
OPEN = {"open", "tbd", "news", "reactive", "free", "open slot", ""}


def to_date(value, dayfirst):
    value = (value or "").strip()
    m = re.match(r"^(\d{4})-(\d{1,2})-(\d{1,2})", value)
    if m:
        y, mo, d = (int(x) for x in m.groups())
    else:
        m = re.match(r"^(\d{1,2})[/.](\d{1,2})[/.](\d{2,4})", value)
        if not m:
            return None
        a, b, y = (int(x) for x in m.groups())
        d, mo = (a, b) if dayfirst else (b, a)
        y = y + 2000 if y < 100 else y
    try:
        return dt.date(y, mo, d)
    except ValueError:
        return None


def share_check(rows, key, limit, label, results):
    counts = {}
    for r in rows:
        if r[key]:
            counts[r[key]] = counts.get(r[key], 0) + 1
    total = sum(counts.values())
    if not total:
        results.append((None, f"{label}: not checked, the {key} column is empty"))
        return
    name, n = max(counts.items(), key=lambda kv: kv[1])
    ok = n / total <= limit
    detail = ", ".join(f"{k} {v}" for k, v in sorted(counts.items(), key=lambda kv: -kv[1]))
    results.append((ok, f"{label}: {name} is {n} of {total} posts, {n / total:.0%}, limit {limit:.0%} ({detail})"))


def main():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description="Check a content calendar against the mix limits.")
    ap.add_argument("file")
    ap.add_argument("--dayfirst", action="store_true")
    args = ap.parse_args()
    try:
        with open(args.file, encoding="utf-8-sig", newline="") as fh:
            reader = csv.DictReader(fh)
            names = {(h or "").strip().lower(): h for h in (reader.fieldnames or [])}
            raw_rows = list(reader)
    except OSError as exc:
        print(f"cannot read {args.file}: {exc}")
        return 2
    missing = [c for c in ("date", "platform", "pillar", "type", "topic") if c not in names]
    if missing:
        print("the calendar needs these columns: " + ", ".join(missing))
        return 2

    slots, bad_dates = [], 0
    for raw in raw_rows:
        get = lambda c: (raw.get(names.get(c, ""), "") or "").strip()
        day = to_date(get("date"), args.dayfirst)
        if day is None:
            bad_dates += 1
            continue
        topic = get("topic")
        sells = get("sells").lower()
        slots.append({
            "date": day, "week": day.isocalendar()[:2], "platform": get("platform").lower(),
            "pillar": get("pillar").lower(), "type": get("type").lower(), "topic": topic,
            "proof": get("proof"), "open": topic.lower() in OPEN,
            "sells": sells in ("yes", "y", "true", "1") if "sells" in names and sells else get("type").lower() in SELLING,
        })
    if not slots:
        print("no dated slots found")
        return 2
    slots.sort(key=lambda s: s["date"])
    posts = [s for s in slots if not s["open"]]
    weeks = sorted({s["week"] for s in slots})
    print(f"slots {len(slots)}, posts {len(posts)}, open slots {len(slots) - len(posts)}, weeks {len(weeks)}, "
          f"{slots[0]['date']} to {slots[-1]['date']}")
    per_platform = {}
    for s in posts:
        per_platform[s["platform"]] = per_platform.get(s["platform"], 0) + 1
    print("posts a week: " + ", ".join(f"{k} {v / len(weeks):.1f}" for k, v in sorted(per_platform.items())))
    if bad_dates:
        print(f"{bad_dates} row(s) skipped, the date could not be read")

    results = []
    share_check(posts, "pillar", 0.50, "one pillar", results)
    share_check(posts, "type", 0.40, "one post type", results)
    selling = sum(1 for s in posts if s["sells"])
    results.append((selling / len(posts) <= 0.20 if posts else True,
                    f"posts that sell: {selling} of {len(posts)}, {selling / len(posts):.0%}, limit 20%" if posts else "posts that sell: no posts"))
    clashes = []
    for week in weeks:
        seen = {}
        for s in (p for p in posts if p["week"] == week):
            key = re.sub(r"[^a-z0-9 ]+", "", s["topic"].lower()).strip()
            if key in seen and seen[key] != s["platform"]:
                clashes.append(f"\"{s['topic']}\" on {seen[key]} and {s['platform']} in the week of {s['date'] - dt.timedelta(days=s['date'].weekday())}")
            seen.setdefault(key, s["platform"])
    results.append((not clashes, "same topic on two platforms in one week: " + ("none" if not clashes else "; ".join(clashes))))
    closed = [w for w in weeks if not any(s["open"] for s in slots if s["week"] == w)]
    results.append((not closed, "open slot every week: " + ("yes" if not closed else "none in week " + ", ".join(f"{y}-W{w:02d}" for y, w in closed))))

    failed = 0
    for ok, line in results:
        if ok is None:
            print("not checked  " + line)
        else:
            print(("pass  " if ok else "FAIL  ") + line)
            failed += 0 if ok else 1
    need = [s for s in posts if not s["proof"] or s["proof"].lower() in ("needs proof", "tbd", "?")]
    print(f"needs proof: {len(need)} slot(s)")
    for s in need:
        print(f"  {s['date']}  {s['platform']:10}  {s['topic']}")
    if failed:
        print(f"FAIL with {failed} limit(s) broken")
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
