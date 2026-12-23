"""Work out the numbers for a social media audit or a monthly report from a
post by post export. Standard library only.

Usage:
    python social_stats.py audit posts.csv
    python social_stats.py audit posts.csv --platform linkedin
    python social_stats.py month posts.csv --month 2026-11
    python social_stats.py month posts.csv --followers-start 1840 --followers-end 1902
    python social_stats.py compare competitor-posts.csv

posts.csv has one row for each post and a header row. Column names are matched
loosely, so most platform exports work as they are. The columns it looks for:

    date         the day the post went out, as 2026-11-24 or 11/24/2026
                 (add --dayfirst for 24/11/2026)
    impressions  also read from views or reach
    reactions    also read from likes
    comments
    shares       also read from reposts or retweets
    saves, clicks, replies_sent, platform, type, pillar, text    all optional
    account, followers    for compare, the name of each account and its
                 follower count

A column that is missing is reported as not counted. Nothing is estimated.

audit  the account against itself: rhythm, mix, first lines, the median, the
       winners at twice the median and the misses at half of it.
month  one month against the month before and against the median of the three
       months before it, with the three best and three weakest posts.
compare  several accounts side by side from their public numbers, each one
       measured against its own median.
"""
import argparse
import csv
import datetime as dt
import re
import statistics
import sys

ALIASES = {
    "date": ["date", "created date", "post date", "publish date", "publish time", "published", "created", "time", "posted"],
    "impressions": ["impressions", "views", "reach", "post impressions", "organic impressions"],
    "reactions": ["reactions", "likes", "likes and reactions", "favorites", "favourites"],
    "comments": ["comments", "replies", "comment count"],
    "shares": ["shares", "reposts", "retweets", "repost"],
    "saves": ["saves", "bookmarks", "saved"],
    "clicks": ["clicks", "link clicks", "url clicks", "post clicks"],
    "replies_sent": ["replies_sent", "replies sent", "comments answered", "answered"],
    "platform": ["platform", "network", "channel"],
    "type": ["type", "post type", "format", "content type"],
    "pillar": ["pillar", "content pillar", "topic", "theme", "category"],
    "text": ["text", "post text", "post title", "caption", "description", "message", "content", "tweet text"],
    "account": ["account", "competitor", "brand", "page", "handle", "profile"],
    "followers": ["followers", "follower count", "audience"],
}
SELLING = {"offer", "promo", "promotion", "sale", "sales", "launch", "discount", "product"}
URL = re.compile(r"https?://\S+|\b[\w-]+\.(?:com|org|net|io|co|ai|app)\b/?\S*", re.IGNORECASE)


def norm(name):
    return re.sub(r"[^a-z0-9]+", " ", name.lower()).strip()


def to_number(value):
    value = (value or "").strip().replace(",", "").replace("%", "")
    if value in ("", "-", "n/a", "na", "null", "None"):
        return None
    try:
        return float(value)
    except ValueError:
        return None


def to_date(value, dayfirst):
    value = (value or "").strip()
    if not value:
        return None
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


def load(path, dayfirst, platform):
    with open(path, encoding="utf-8-sig", newline="") as fh:
        reader = csv.DictReader(fh)
        header = {norm(h): h for h in (reader.fieldnames or [])}
        cols = {}
        for key, names in ALIASES.items():
            for name in names:
                if norm(name) in header:
                    cols[key] = header[norm(name)]
                    break
        rows, skipped = [], 0
        for raw in reader:
            row = {"text": (raw.get(cols.get("text", ""), "") or "").strip()}
            for key in ("platform", "type", "pillar"):
                row[key] = (raw.get(cols.get(key, ""), "") or "").strip().lower()
            row["account"] = (raw.get(cols.get("account", ""), "") or "").strip()
            row["followers"] = to_number(raw.get(cols["followers"], "")) if "followers" in cols else None
            row["date"] = to_date(raw.get(cols.get("date", ""), ""), dayfirst) if "date" in cols else None
            for key in ("impressions", "reactions", "comments", "shares", "saves", "clicks", "replies_sent"):
                row[key] = to_number(raw.get(cols[key], "")) if key in cols else None
            if "date" in cols and row["date"] is None:
                skipped += 1
                continue
            if platform and row["platform"] and row["platform"] != platform.lower():
                continue
            rows.append(row)
    rows.sort(key=lambda r: r["date"] or dt.date.min)
    return rows, cols, skipped


def engagements(row):
    parts = [row[k] for k in ("reactions", "comments", "shares")]
    if all(p is None for p in parts):
        return None
    return sum(p or 0 for p in parts)


def rate(row):
    eng = engagements(row)
    if eng is None or not row["impressions"]:
        return None
    return eng / row["impressions"]


def pct(value):
    return "not counted" if value is None else f"{value * 100:.1f}%"


def num(value):
    return "not counted" if value is None else f"{value:,.0f}"


def first_line(row, width=60):
    line = next((l.strip() for l in row["text"].split("\n") if l.strip()), "") or "(no text in the export)"
    return line if len(line) <= width else line[: width - 3] + "..."


def median(values):
    values = [v for v in values if v is not None]
    return statistics.median(values) if values else None


def share_table(rows, key, limit, label):
    filled = [r[key] for r in rows if r[key]]
    if not filled:
        print(f"{label}: not counted, no {key} column")
        return
    counts = {}
    for v in filled:
        counts[v] = counts.get(v, 0) + 1
    print(f"{label}:")
    for name, n in sorted(counts.items(), key=lambda kv: -kv[1]):
        share = n / len(filled)
        flag = f"  OVER the {limit:.0%} limit" if share > limit else ""
        print(f"  {name:18} {n:>3}  {share:>5.0%}{flag}")


def audit(rows, cols):
    if not rows:
        print("no posts found")
        return 2
    dated = [r for r in rows if r["date"]]
    print(f"posts {len(rows)}")
    if len(rows) < 20:
        print("fewer than 20 posts, so call any pattern an early sign and not a finding")
    if dated:
        start, end = dated[0]["date"], dated[-1]["date"]
        weeks = max((end - start).days / 7, 1)
        gaps = [(b["date"] - a["date"]).days for a, b in zip(dated, dated[1:])]
        print(f"period {start} to {end}, {len(dated) / weeks:.1f} posts a week")
        if gaps:
            i = gaps.index(max(gaps))
            print(f"longest gap {max(gaps)} days, from {dated[i]['date']} to {dated[i + 1]['date']}")
    else:
        print("rhythm: not counted, no date column")
    share_table(rows, "type", 0.40, "mix by post type")
    share_table(rows, "pillar", 0.50, "mix by pillar")
    run = best = 0
    for r in rows:
        run = run + 1 if r["type"] in SELLING else 0
        best = max(best, run)
    if best >= 2:
        print(f"selling posts in a row: {best}")

    texts = [r for r in rows if r["text"]]
    if texts:
        lines = [next((l.strip() for l in r["text"].split("\n") if l.strip()), "") for r in texts]
        with_number = sum(1 for l in lines if re.search(r"\d", l))
        questions = sum(1 for l in lines if l.endswith("?"))
        long_lines = sum(1 for l in lines if len(l) > 140)
        print(f"first lines: {with_number} of {len(lines)} hold a number, {questions} are questions, {long_lines} run past 140 characters")
        print("first lines: read each one yourself for whether it is specific, a count cannot judge that")
    else:
        print("first lines: not counted, no text column")

    imp_median = median([r["impressions"] for r in rows])
    rate_median = median([rate(r) for r in rows])
    print(f"median impressions {num(imp_median)}, median engagement rate {pct(rate_median)}")
    print("engagement rate is reactions plus comments plus shares, divided by impressions")
    if rate_median:
        scored = [r for r in rows if rate(r) is not None]
        winners = sorted([r for r in scored if rate(r) >= 2 * rate_median], key=rate, reverse=True)
        misses = sorted([r for r in scored if rate(r) <= 0.5 * rate_median], key=rate)
        for label, group in (("winners, twice the median rate or more", winners), ("misses, half the median rate or less", misses)):
            print(f"{label}: {len(group)}")
            for r in group[:5]:
                print(f"  {str(r['date'] or ''):10}  {pct(rate(r)):>6}  {num(r['impressions']):>7} seen  {r['type'] or '-':10}  {first_line(r)}")
    elif median([engagements(r) for r in rows]):
        eng_median = median([engagements(r) for r in rows])
        print(f"impressions are not in the file, so posts are ranked by engagements. Median engagements {num(eng_median)}")
        scored = [r for r in rows if engagements(r) is not None]
        winners = sorted([r for r in scored if engagements(r) >= 2 * eng_median], key=engagements, reverse=True)
        misses = sorted([r for r in scored if engagements(r) <= 0.5 * eng_median], key=engagements)
        for label, group in (("winners, twice the median or more", winners), ("misses, half the median or less", misses)):
            print(f"{label}: {len(group)}")
            for r in group[:5]:
                print(f"  {str(r['date'] or ''):10}  {num(engagements(r)):>6} engagements  {r['type'] or '-':10}  {first_line(r)}")
    if imp_median:
        reach = sorted([r for r in rows if r["impressions"] and r["impressions"] >= 2 * imp_median], key=lambda r: -r["impressions"])
        print(f"widest reach, twice the median impressions or more: {len(reach)}")
        for r in reach[:3]:
            print(f"  {str(r['date'] or ''):10}  {num(r['impressions']):>7} seen  {pct(rate(r)):>6}  {first_line(r)}")

    if "replies_sent" in cols and "comments" in cols:
        got = sum(r["comments"] or 0 for r in rows)
        sent = sum(r["replies_sent"] or 0 for r in rows)
        print(f"conversation: {num(sent)} of {num(got)} comments answered" + (f", {sent / got:.0%}" if got else ""))
    else:
        print("conversation: not counted, no replies_sent column")
    with_link = [r for r in texts if URL.search(r["text"])]
    without = [r for r in texts if not URL.search(r["text"])]
    if len(with_link) >= 3 and len(without) >= 3 and imp_median:
        a, b = median([r["impressions"] for r in with_link]), median([r["impressions"] for r in without])
        print(f"links: median {num(a)} seen for {len(with_link)} posts with a link in the text, {num(b)} for {len(without)} without")
    else:
        print("links: not counted, fewer than 3 posts with a link in the text or fewer than 3 without")
    missing = [k for k in ("impressions", "reactions", "comments", "shares", "saves", "clicks") if k not in cols]
    if missing:
        print("not counted, column missing: " + ", ".join(missing))
    return 0


def compare(rows, cols):
    if "account" not in cols:
        print("compare needs an account column that names each account")
        return 2
    groups = {}
    for r in rows:
        groups.setdefault(r["account"] or "(no name)", []).append(r)
    print(f"accounts {len(groups)}, posts {len(rows)}")
    print("only public numbers are used, so engagements are reactions plus comments plus shares. Reach is not public and is not counted")
    print(f"{'account':22}{'posts':>6}{'a week':>8}{'median':>8}{'per 1,000':>11}  most used type")
    notes = []
    for name, group in groups.items():
        dated = [r for r in group if r["date"]]
        weeks = max((dated[-1]["date"] - dated[0]["date"]).days / 7, 1) if len(dated) > 1 else None
        med = median([engagements(r) for r in group])
        followers = next((r["followers"] for r in group if r["followers"]), None)
        per_k = med / followers * 1000 if med is not None and followers else None
        types = {}
        for r in group:
            if r["type"]:
                types[r["type"]] = types.get(r["type"], 0) + 1
        top = max(types.items(), key=lambda kv: kv[1]) if types else None
        top_text = f"{top[0]} {top[1] / len(group):.0%}" if top else "not counted"
        per_week = f"{len(dated) / weeks:.1f}" if weeks else "-"
        per_k_text = f"{per_k:.1f}" if per_k is not None else "-"
        print(f"{name[:21]:22}{len(group):>6}{per_week:>8}{num(med):>8}{per_k_text:>11}  {top_text}")
        if len(group) < 20:
            notes.append(f"{name} has {len(group)} posts, under 20, so call its patterns early signs")
        if med:
            wins = sorted([r for r in group if (engagements(r) or 0) >= 2 * med], key=engagements, reverse=True)
            notes.append(f"{name}: {len(wins)} post(s) at twice its own median or more")
            for r in wins[:3]:
                notes.append(f"  {str(r['date'] or ''):10}  {num(engagements(r)):>6} engagements  {r['type'] or '-':10}  {first_line(r)}")
    print("median is engagements for a typical post. Per 1,000 is that median for each 1,000 followers, the fair way to compare accounts of different sizes")
    for line in notes:
        print(line)
    all_types = sorted({r["type"] for r in rows if r["type"]})
    if all_types:
        unused = [t for t in all_types if sum(1 for g in groups.values() if any(r["type"] == t for r in g)) == 1]
        if unused:
            print("post types only one account uses: " + ", ".join(unused))
    print("a post that was paid for can look like a winner. Check for a sponsored label before drawing a lesson from it")
    return 0


def totals(rows):
    out = {"posts": len(rows)}
    for key in ("impressions", "reactions", "comments", "shares", "saves", "clicks"):
        values = [r[key] for r in rows if r[key] is not None]
        out[key] = sum(values) if values else None
    eng = [engagements(r) for r in rows if engagements(r) is not None]
    out["engagements"] = sum(eng) if eng else None
    out["engagement rate"] = out["engagements"] / out["impressions"] if out["engagements"] is not None and out["impressions"] else None
    out["click rate"] = out["clicks"] / out["impressions"] if out["clicks"] is not None and out["impressions"] else None
    return out


def month_key(d):
    return f"{d.year:04d}-{d.month:02d}"


def previous(key, steps=1):
    y, m = (int(x) for x in key.split("-"))
    for _ in range(steps):
        y, m = (y - 1, 12) if m == 1 else (y, m - 1)
    return f"{y:04d}-{m:02d}"


def month(rows, cols, args):
    dated = [r for r in rows if r["date"]]
    if not dated:
        print("no dated posts found, a month report needs a date column")
        return 2
    this = args.month or month_key(dated[-1]["date"])
    last = previous(this)
    groups = {}
    for r in dated:
        groups.setdefault(month_key(r["date"]), []).append(r)
    now, before = totals(groups.get(this, [])), totals(groups.get(last, []))
    if not now["posts"]:
        print(f"no posts found in {this}")
        return 2
    small = min(now["posts"], before["posts"]) < 10 or min(now["impressions"] or 0, before["impressions"] or 0) < 1000
    print(f"month {this} against {last}")
    if small:
        print("fewer than 10 posts or under 1,000 impressions in one of the months, so raw counts only and no percentage change")
    print(f"{'':18}{this:>12}{last:>12}{'change':>10}")
    for key in ("posts", "impressions", "reactions", "comments", "shares", "saves", "clicks", "engagement rate", "click rate"):
        a, b = now[key], before[key]
        is_rate = key.endswith("rate")
        show = pct if is_rate else num
        if a is None or b is None or small or not b:
            change = "-"
        elif is_rate:
            change = f"{(a - b) * 100:+.1f} pts"
        else:
            change = f"{(a - b) / b:+.0%}"
        print(f"{key:18}{show(a):>12}{show(b):>12}{change:>10}")
    earlier = [r for k in (previous(this, n) for n in (1, 2, 3)) for r in groups.get(k, [])]
    if earlier:
        print(f"median for one post over the three months before: {num(median([r['impressions'] for r in earlier]))} seen, "
              f"{pct(median([rate(r) for r in earlier]))} engagement rate, from {len(earlier)} posts")
        print(f"median for one post this month: {num(median([r['impressions'] for r in groups[this]]))} seen, "
              f"{pct(median([rate(r) for r in groups[this]]))} engagement rate")
    if args.followers_start and args.followers_end is not None:
        growth = (args.followers_end - args.followers_start) / args.followers_start
        print(f"followers {args.followers_start:,} to {args.followers_end:,}, growth {growth:+.1%}")
    else:
        print("follower growth: not counted, give --followers-start and --followers-end")
    scored = sorted([r for r in groups[this] if rate(r) is not None], key=rate, reverse=True)
    if len(scored) >= 6:
        for label, group in (("three best posts by engagement rate", scored[:3]), ("three weakest posts by engagement rate", scored[-3:][::-1])):
            print(label)
            for r in group:
                print(f"  {r['date']}  {pct(rate(r)):>6}  {num(r['impressions']):>7} seen  {r['type'] or '-':10}  {first_line(r)}")
    elif scored:
        print("fewer than 6 posts with numbers this month, so best and weakest posts are not ranked")
    if "replies_sent" in cols and "comments" in cols:
        parts = []
        for key in (this, last):
            got = sum(r["comments"] or 0 for r in groups.get(key, []))
            sent = sum(r["replies_sent"] or 0 for r in groups.get(key, []))
            parts.append(f"{num(sent)} of {num(got)} comments answered" + (f", {sent / got:.0%}" if got else ""))
        print(f"reply rate: {parts[0]}. The month before, {parts[1]}")
    missing = [k for k in ("impressions", "reactions", "comments", "shares", "saves", "clicks") if k not in cols]
    if missing:
        print("not counted, column missing: " + ", ".join(missing))
    return 0


def main():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description="Numbers for a social media audit or monthly report.")
    ap.add_argument("mode", choices=["audit", "month", "compare"])
    ap.add_argument("file", help="CSV export with one row for each post")
    ap.add_argument("--platform", help="keep only rows for this platform")
    ap.add_argument("--account", help="keep only rows for this account")
    ap.add_argument("--dayfirst", action="store_true", help="dates are written day first, as 24/11/2026")
    ap.add_argument("--month", help="month to report, as 2026-11. Default is the latest month in the file")
    ap.add_argument("--followers-start", type=int)
    ap.add_argument("--followers-end", type=int)
    args = ap.parse_args()
    try:
        rows, cols, skipped = load(args.file, args.dayfirst, args.platform)
    except OSError as exc:
        print(f"cannot read {args.file}: {exc}")
        return 2
    print("columns read: " + (", ".join(f"{k} from \"{v}\"" if norm(v) != norm(k) else k for k, v in cols.items()) or "none"))
    if skipped:
        print(f"{skipped} row(s) skipped, the date could not be read")
    if args.account:
        rows = [r for r in rows if r["account"].lower() == args.account.lower()]
    if args.mode == "compare":
        return compare(rows, cols)
    return audit(rows, cols) if args.mode == "audit" else month(rows, cols, args)


if __name__ == "__main__":
    sys.exit(main())
