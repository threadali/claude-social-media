"""Test that each skill description is picked for the phrases it should be
picked for, and left alone for the ones it should not. Standard library only.

Every skill keeps its phrases in skills/<name>/evals/triggers.json, with five
phrases that should trigger it and three that should not.

    python scripts/trigger_test.py prompt > tmp/trigger-prompt.txt
        Writes one prompt that lists every phrase with a number.

    claude -p "$(cat tmp/trigger-prompt.txt)" --plugin-dir . > tmp/trigger-answers.txt
        Ask Claude Code, with this plugin loaded, which skill it would load
        for each phrase. Any model that can see the skill list will do.

    python scripts/trigger_test.py score tmp/trigger-answers.txt
        Compares the answers with what the files expect and lists every miss.

Exit code 0 from score means every phrase went where it should.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load():
    cases = []
    for path in sorted((ROOT / "skills").glob("*/evals/triggers.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        name = data["skill_name"]
        for phrase in data["should_trigger"]:
            cases.append((phrase, name, name))
        for item in data["should_not_trigger"]:
            cases.append((item["phrase"], item["use_instead"], "not " + name))
    # a fixed order that mixes the skills, so the answer cannot be read off the position
    cases.sort(key=lambda c: (sum(ord(ch) for ch in c[0]) % 97, c[0]))
    return cases


def prompt(cases):
    names = sorted({p.parent.name for p in (ROOT / "skills").glob("*/SKILL.md")})
    lines = [
        "This is a routing test. Do not load a skill, do not use any tool and do not do the tasks.",
        "For each numbered request below, name the one skill from the feed-worthy-social plugin that you would load first to handle it,",
        "judging only by the skill descriptions you can see. Answer none when no skill of that plugin fits, even if another plugin has one.",
        "The skills of the plugin are: " + ", ".join(names) + ".",
        "Reply with one line for each request and nothing else, in the form number, a space, then the skill name or none.",
        "",
    ]
    lines += [f"{n}. {phrase}" for n, (phrase, _, _) in enumerate(cases, 1)]
    return "\n".join(lines)


def score(cases, text):
    names = {p.parent.name for p in (ROOT / "skills").glob("*/SKILL.md")} | {"none"}
    answers = {}
    for line in text.splitlines():
        m = re.match(r"^\W*(\d{1,3})\W+(?:[\w-]+:)?([a-z0-9-]+)", line.strip().lower().replace("`", "").replace("*", ""))
        if m and m.group(2) in names:
            answers[int(m.group(1))] = m.group(2)
    misses, missing = [], 0
    for n, (phrase, want, kind) in enumerate(cases, 1):
        got = answers.get(n)
        if got is None:
            missing += 1
        elif got != want:
            misses.append((n, phrase, want, got, kind))
    print(f"phrases {len(cases)}, answered {len(cases) - missing}, correct {len(cases) - missing - len(misses)}")
    for n, phrase, want, got, kind in misses:
        print(f"  miss {n:>3}  wanted {want:30} got {got:30} [{kind}]  {phrase}")
    if missing:
        print(f"  {missing} phrase(s) had no readable answer")
    return 0 if not misses and not missing else 1


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    cases = load()
    if len(sys.argv) == 2 and sys.argv[1] == "prompt":
        print(prompt(cases))
        return 0
    if len(sys.argv) == 3 and sys.argv[1] == "score":
        return score(cases, Path(sys.argv[2]).read_text(encoding="utf-8", errors="replace"))
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main())
