"""Check that this repo installs and reads cleanly. Standard library only.

Run from anywhere:  python scripts/validate.py
Exit code 0 means every check passed.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

REPO_OF = {
    "answerable-aeo": "claude-aeo",
    "page-one-seo": "claude-seo-skills",
    "seo-agency-autopilot": "claude-seo-agency",
    "click-magnet-ads": "claude-ads-skills",
    "converted-cro": "claude-cro",
    "human-touch-copywriting": "claude-copywriting",
    "feed-worthy-social": "claude-social-media",
    "scroll-stopper-video": "claude-video-skills",
    "inbox-ready-email": "claude-email-marketing",
    "press-worthy-pr": "claude-digital-pr",
    "pipeline-full-sales": "claude-sales-skills",
    "measured-analytics": "claude-ga4-analytics",
    "pixel-perfect-design": "claude-design-skills",
    "ship-it-webdev": "claude-web-dev",
    "fast-lane-performance": "claude-page-speed",
    "locked-down-security": "claude-website-security",
    "360-marketing": "claude-marketing-skills",
}

ROOT = Path(__file__).resolve().parent.parent
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
errors = []

# Each shipped script, the sample it runs on and the exit code that sample must give.
SCRIPT_RUNS = [
    ("skills/x-thread-writer/scripts/count_x_chars.py",
     ["skills/x-thread-writer/assets/sample-thread.txt"], 1),
    ("skills/post-quality-gate/scripts/lint_post.py",
     ["skills/post-quality-gate/assets/sample-draft.txt", "--platform", "linkedin",
      "--facts", "skills/post-quality-gate/assets/sample-facts.txt",
      "--earlier", "skills/post-quality-gate/assets/sample-earlier-posts.txt"], 1),
    ("skills/social-content-calendar/scripts/check_calendar.py",
     ["skills/social-content-calendar/assets/sample-calendar.csv"], 1),
    ("skills/social-media-audit/scripts/social_stats.py",
     ["audit", "skills/social-media-audit/assets/sample-posts.csv"], 0),
    ("skills/social-media-report/scripts/social_stats.py",
     ["month", "skills/social-media-report/assets/sample-posts.csv", "--month", "2026-11",
      "--followers-start", "1840", "--followers-end", "1902"], 0),
    ("skills/social-voice-profile/scripts/voice_stats.py",
     ["skills/social-voice-profile/assets/sample-posts.txt"], 0),
    ("skills/social-bio-writer/scripts/check_bio.py",
     ["skills/social-bio-writer/assets/sample-bios.txt"], 1),
    ("skills/competitor-social-analysis/scripts/social_stats.py",
     ["compare", "skills/competitor-social-analysis/assets/sample-competitor-posts.csv"], 0),
]


def fail(msg):
    errors.append(msg)


def read(path):
    return path.read_text(encoding="utf-8")


def frontmatter(path):
    """Return the frontmatter as a dict of top-level keys, plus the body."""
    text = read(path)
    if not text.startswith("---\n"):
        fail(f"{path.relative_to(ROOT).as_posix()}: no frontmatter")
        return {}, text
    end = text.find("\n---", 4)
    if end == -1:
        fail(f"{path.relative_to(ROOT).as_posix()}: frontmatter is not closed")
        return {}, text
    meta = {}
    for line in text[4:end].splitlines():
        m = re.match(r"^([A-Za-z_-]+):\s*(.*)$", line)
        if m:
            meta[m.group(1)] = m.group(2).strip()
    return meta, text[end + 4:]


def check_manifests():
    plugin = json.loads(read(ROOT / ".claude-plugin" / "plugin.json"))
    market = json.loads(read(ROOT / ".claude-plugin" / "marketplace.json"))
    for key in ("name", "description", "version", "license"):
        if not plugin.get(key):
            fail(f"plugin.json: missing {key}")
    for key in ("name", "owner", "plugins"):
        if not market.get(key):
            fail(f"marketplace.json: missing {key}")
    seen = set()
    for entry in market.get("plugins", []):
        name = entry.get("name", "")
        if not NAME_RE.match(name):
            fail(f"marketplace.json: bad plugin name {name!r}")
        if name in seen:
            fail(f"marketplace.json: {name} listed twice")
        seen.add(name)
        src = entry.get("source")
        if isinstance(src, str):
            if not src.startswith("./"):
                fail(f"marketplace.json: {name} source must start with ./")
        elif isinstance(src, dict):
            if src.get("source") != "github" or not re.match(r"^[\w.-]+/[\w.-]+$", src.get("repo", "")):
                fail(f"marketplace.json: {name} has a bad github source")
        else:
            fail(f"marketplace.json: {name} has no source")
        if not entry.get("description"):
            fail(f"marketplace.json: {name} has no description")
        if name == plugin.get("name"):
            for key in ("version", "description"):
                if entry.get(key) != plugin.get(key):
                    fail(f"marketplace.json: {name} {key} differs from plugin.json")
    if plugin.get("name") not in seen:
        fail("marketplace.json: the plugin in plugin.json is not listed")
    return sorted(seen)


def check_skills():
    names = []
    for folder in sorted((ROOT / "skills").iterdir()):
        if not folder.is_dir():
            continue
        skill = folder / "SKILL.md"
        if not skill.exists():
            fail(f"skills/{folder.name}: no SKILL.md")
            continue
        meta, body = frontmatter(skill)
        if meta.get("name") != folder.name:
            fail(f"skills/{folder.name}: name {meta.get('name')!r} does not match the folder")
        if not NAME_RE.match(folder.name) or len(folder.name) > 64:
            fail(f"skills/{folder.name}: name must be lowercase words joined by hyphens, 64 characters at most")
        desc = meta.get("description", "")
        if len(desc) < 80:
            fail(f"skills/{folder.name}: description is missing or too short")
        if len(desc) > 1024:
            fail(f"skills/{folder.name}: description is over 1024 characters")
        if "Use when" not in desc:
            fail(f"skills/{folder.name}: description does not say when to use the skill")
        if re.search(r"[:;\u2014\u2013]| - ", desc):
            fail(f"skills/{folder.name}: description has punctuation to reword")
        for ref in re.findall(r"`((?:references|scripts|assets)/[^`\s]+)`", body):
            if not (folder / ref).exists():
                fail(f"skills/{folder.name}: missing file {ref}")
        for sub in ("references", "assets", "scripts"):
            if (folder / sub).exists():
                for f in sorted((folder / sub).iterdir()):
                    if f.is_file() and f"{sub}/{f.name}" not in body:
                        fail(f"skills/{folder.name}: {sub}/{f.name} is never mentioned in SKILL.md")
        names.append(folder.name)
    return names


def check_agents():
    names = []
    folder = ROOT / "agents"
    if not folder.exists():
        return names
    for path in sorted(folder.glob("*.md")):
        meta, _ = frontmatter(path)
        if meta.get("name") != path.stem:
            fail(f"agents/{path.name}: name does not match the file name")
        if len(meta.get("description", "")) < 80:
            fail(f"agents/{path.name}: description is missing or too short")
        names.append(path.stem)
    return names


def markdown_files():
    out = [ROOT / "README.md"]
    for sub in ("skills", "agents", "docs"):
        if (ROOT / sub).exists():
            out += sorted((ROOT / sub).rglob("*.md"))
    return out


def check_links():
    for path in markdown_files():
        for target in re.findall(r"\]\(([^)]+)\)", read(path)):
            if re.match(r"^(https?:|mailto:|#)", target):
                continue
            if not (path.parent / target.split("#")[0]).exists():
                fail(f"{path.relative_to(ROOT).as_posix()}: broken link {target}")


def prose_lines(text):
    """Yield lines of plain prose: no code, tables, frontmatter, links or headings markup."""
    if text.startswith("---\n"):
        end = text.find("\n---", 4)
        text = text[end + 4:] if end != -1 else text
    in_code = False
    for line in text.splitlines():
        if line.strip().startswith("```"):
            in_code = not in_code
            continue
        if in_code or line.lstrip().startswith("|") or line.lstrip().startswith("<"):
            continue
        line = re.sub(r"`[^`]*`", "", line)
        line = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", line)
        line = re.sub(r"https?://\S+", "", line)
        yield line


def check_copy():
    """Public copy uses no colons, semicolons or dashes as punctuation."""
    for path in markdown_files():
        if "examples" in path.parts:
            continue  # example output is shown as produced
        for n, line in enumerate(prose_lines(read(path)), 1):
            line = re.sub(r"^\s*([-*]|\d+\.)\s+", "", line)  # a list marker is not punctuation
            if re.search(r"[:;\u2014\u2013]| - ", line):
                fail(f"{path.relative_to(ROOT).as_posix()}: punctuation to reword in: {line.strip()[:70]}")


def check_private():
    patterns = [
        (r"[A-Za-z]:[\\/]Users[\\/]", "local path"),
        (r"[\w.+-]+@[\w-]+\.[a-z]{2,}", "email address"),
        (r"\b(sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,}|AKIA[A-Z0-9]{16})\b", "key"),
    ]
    try:
        tracked = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split()
    except Exception:
        tracked = []
    for rel in tracked:
        if rel == "STATUS.md" or rel.startswith(("OWNER-", "tmp/", ".env")) and rel != ".env.example":
            fail(f"{rel}: owner only or private file is tracked")
        path = ROOT / rel
        if path.suffix in (".png", ".jpg", ".gif") or not path.exists():
            continue
        text = read(path)
        for pattern, label in patterns:
            if rel == "scripts/validate.py":
                continue
            m = re.search(pattern, text)
            if m and "git@github.com" not in m.group(0):
                fail(f"{rel}: {label} found ({m.group(0)[:30]})")


SIBLINGS = [
    "360-marketing", "page-one-seo", "click-magnet-ads", "ship-it-webdev", "pixel-perfect-design",
    "scroll-stopper-video", "seo-agency-autopilot", "locked-down-security", "human-touch-copywriting",
    "inbox-ready-email", "converted-cro", "measured-analytics", "press-worthy-pr", "answerable-aeo",
    "pipeline-full-sales", "fast-lane-performance",
]


def check_evals(skills):
    """Every skill has one eval file that names it and lists checks."""
    for name in skills:
        path = ROOT / "skills" / name / "evals" / "evals.json"
        if not path.exists():
            fail(f"skills/{name}: no evals/evals.json")
            continue
        try:
            data = json.loads(read(path))
        except ValueError as exc:
            fail(f"skills/{name}/evals/evals.json: not valid JSON ({exc})")
            continue
        if data.get("skill_name") != name:
            fail(f"skills/{name}/evals/evals.json: skill_name does not match the folder")
        for case in data.get("evals", []):
            if not case.get("prompt") or not case.get("assertions"):
                fail(f"skills/{name}/evals/evals.json: a case has no prompt or no checks")
        if not data.get("evals"):
            fail(f"skills/{name}/evals/evals.json: no cases")


def check_scripts():
    """Every shipped script runs on its sample and gives the expected exit code."""
    listed = {script for script, _, _ in SCRIPT_RUNS}
    for path in sorted((ROOT / "skills").glob("*/scripts/*.py")):
        if path.relative_to(ROOT).as_posix() not in listed:
            fail(f"{path.relative_to(ROOT).as_posix()}: script has no sample run in SCRIPT_RUNS")
    for script, args, want in SCRIPT_RUNS:
        if not (ROOT / script).exists():
            fail(f"{script}: missing")
            continue
        run = subprocess.run([sys.executable, script] + args, cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
        if run.returncode != want or run.stderr.strip():
            fail(f"{script}: exit {run.returncode} on its sample, expected {want}. {run.stderr.strip()[:120]}")
            continue
        skill_md = ROOT / Path(script).parts[0] / Path(script).parts[1] / "SKILL.md"
        shown = "\n".join(line.rstrip() for line in read(skill_md).splitlines())
        printed = "\n".join(line.rstrip() for line in run.stdout.strip().splitlines())
        if printed not in shown:
            fail(f"{script}: the sample output shown in SKILL.md is not what the script prints today")


def check_shared_files():
    """A script or sample that ships in two skills must be the same file in both."""
    seen = {}
    for path in sorted((ROOT / "skills").glob("*/*/*")):
        if path.is_file() and path.parent.name in ("scripts", "assets"):
            key = f"{path.parent.name}/{path.name}"
            data = path.read_bytes()
            if key in seen and seen[key][1] != data:
                fail(f"{path.relative_to(ROOT).as_posix()}: differs from {seen[key][0]}")
            seen.setdefault(key, (path.relative_to(ROOT).as_posix(), data))


def check_triggers(skills):
    """Every skill keeps the phrases its description was tested against."""
    for name in skills:
        path = ROOT / "skills" / name / "evals" / "triggers.json"
        if not path.exists():
            fail(f"skills/{name}: no evals/triggers.json")
            continue
        try:
            data = json.loads(read(path))
        except ValueError as exc:
            fail(f"skills/{name}/evals/triggers.json: not valid JSON ({exc})")
            continue
        if data.get("skill_name") != name:
            fail(f"skills/{name}/evals/triggers.json: skill_name does not match the folder")
        if len(data.get("should_trigger", [])) < 5:
            fail(f"skills/{name}/evals/triggers.json: fewer than 5 phrases that should trigger")
        misses = data.get("should_not_trigger", [])
        if len(misses) < 3:
            fail(f"skills/{name}/evals/triggers.json: fewer than 3 phrases that should not trigger")
        for item in misses:
            other = item.get("use_instead") if isinstance(item, dict) else None
            if not isinstance(item, dict) or not item.get("phrase") or other is None:
                fail(f"skills/{name}/evals/triggers.json: each should_not_trigger entry needs phrase and use_instead")
            elif other != "none" and other not in skills:
                fail(f"skills/{name}/evals/triggers.json: use_instead names {other}, which is not a skill here")
            elif other == name:
                fail(f"skills/{name}/evals/triggers.json: use_instead points back at the same skill")


def check_cross_references(skills, agents):
    """A skill or agent named in backticks inside another skill or agent must exist."""
    known = set(skills) | set(agents)
    files = [ROOT / "skills" / s / "SKILL.md" for s in skills] + sorted((ROOT / "agents").glob("*.md"))
    for path in files:
        _, body = frontmatter(path)
        for line in body.splitlines():
            if not re.search(r"Skills you use|[Hh]and |[Rr]un `|written with|with `|from `|to `|see `", line):
                continue
            for ref in re.findall(r"`([a-z0-9]+(?:-[a-z0-9]+)+)`", line):
                if ref not in known and not ref.startswith(("max-", "data-", "user-", "x-")):
                    fail(f"{path.relative_to(ROOT).as_posix()}: names {ref}, which is not a skill or agent here")


def check_readme(plugins, skills, agents):
    readme = read(ROOT / "README.md")
    plugin = json.loads(read(ROOT / ".claude-plugin" / "plugin.json"))["name"]
    for line in (f"/plugin marketplace add threadali/{REPO_OF[plugin]}", f"/plugin install {plugin}@{plugin}"):
        if line not in readme:
            fail(f"README.md: install line missing ({line})")
    for name in SIBLINGS:
        if f"threadali/{REPO_OF[name]}" not in readme:
            fail(f"README.md: no link to the {name} repo")
    for name in skills + agents:
        if f"`{name}`" not in readme:
            fail(f"README.md: {name} is not in the README")
    for label, count in (("skills", len(skills)), ("agents", len(agents))):
        if not re.search(rf"\b{count} {label}\b|{label}-{count}-", readme):
            fail(f"README.md: does not state {count} {label}")


def main():
    plugins = check_manifests()
    skills = check_skills()
    agents = check_agents()
    check_links()
    check_copy()
    check_private()
    check_evals(skills)
    check_triggers(skills)
    check_scripts()
    check_shared_files()
    check_cross_references(skills, agents)
    check_readme(plugins, skills, agents)
    print(f"plugins in marketplace {len(plugins)}, skills {len(skills)}, agents {len(agents)}, scripts {len(SCRIPT_RUNS)}")
    if errors:
        print(f"FAILED with {len(errors)} problem(s)")
        for e in errors:
            print(" -", e)
        return 1
    print("OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
