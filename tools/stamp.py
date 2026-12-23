"""Write "last updated" and the patch note it rests on into README.md and CLAUDE.md. Run before every push to main.

python tools/stamp.py           ask Valve's news feed for posts without a page, then write today's stamp
python tools/stamp.py --check   change nothing, fail if the stamp is missing, wrong or behind Valve
"""
import json, re, sys, urllib.request
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEWS = "https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=1422450&count=50&maxlength=1&feeds=steam_community_announcements"
BLOCK = re.compile(r"(<!-- stamp -->\n).*?(<!-- /stamp -->)", re.S)
LINE = re.compile(r"^Steam post (\d+)\. Balance change for normal and ranked matches: (yes|no)\.$", re.M)   # every patch page has it
FIRST = "2026-10-30"   # older posts are summed up in season-1-background.md


def nice(iso):
    d = date.fromisoformat(iso)
    return f"{d.day} {d:%B %Y}"


def pages():
    """{day: text}, oldest first."""
    return {p.stem: p.read_text("utf8") for p in sorted((ROOT / "knowledge/patches").glob("20??-??-??.md"))}


def problems(posts, pages, meta):
    """Every reason why we may not call ourselves up to date."""
    out = [f"knowledge/patches/{d}.md has no line 'Steam post <number>. Balance change for normal and ranked matches: yes/no.'"
           for d, text in pages.items() if not LINE.search(text)]
    known = {gid: d for d, text in pages.items() for gid, _ in LINE.findall(text)}
    # Valve dates its notes in US Pacific time
    day = lambda p: f"{datetime.fromtimestamp(p['date'], timezone.utc) - timedelta(hours=8):%Y-%m-%d}"
    out += [f"No page for Valve's post of {day(p)}: {p['title'].strip()} (Steam post {p['gid']})"
            for p in posts if day(p) >= FIRST and p["gid"] not in known]
    days = {p["gid"]: day(p) for p in posts}
    out += [f"knowledge/patches/{d}.md names Steam post {gid}, but Valve posted that on {days[gid]}"
            for d, text in pages.items() for gid, _ in LINE.findall(text) if days.get(gid, d) != d]
    newest = max(posts, key=lambda p: p["date"], default={"gid": "none"})["gid"]
    if not out and known.get(newest) != max(pages):
        out.append(f"The newest post on Steam ({newest}) does not belong to our newest page ({max(pages)}). Wrong file name, or Steam sent an old list")
    balance = max(d for d, text in pages.items() if any(b == "yes" for _, b in LINE.findall(text)))
    if balance != meta["last_balance_patch"]:
        out.append(f"Last balance patch is {balance} in knowledge/patches/, but {meta['last_balance_patch']} in data/. Change it in tools/refresh.py and run that")
    return out


def stamp(today, pages, meta):
    day = max(pages)
    title = pages[day].splitlines()[0].split(":", 1)[1].strip()
    old = "" if meta["stats_from"] > meta["last_balance_patch"] else ", from before that patch"
    return (f"**Last updated: {nice(today)}.** Based on Deadlock's patch notes up to **{nice(day)}** "
            f"([{title}](knowledge/patches/{day}.md)). Last balance patch: {nice(meta['last_balance_patch'])}. "
            f"Win rates: {nice(meta['stats_from'])} to {nice(meta['stats_to'])}{old}.")


def main():
    check = "--check" in sys.argv
    with urllib.request.urlopen(NEWS, timeout=20) as r:
        posts = json.load(r)["appnews"]["newsitems"]
    ours, meta = pages(), json.loads((ROOT / "data/meta.json").read_text("utf8"))
    if bad := problems(posts, ours, meta):
        sys.exit("Not up to date. Read the post, add a page, update what it changes (how: knowledge/patches/README.md):\n" + "\n".join(bad))
    for name in ("README.md", "CLAUDE.md"):
        f = ROOT / name
        text = f.read_text("utf8")
        old = BLOCK.search(text)
        if not old:
            sys.exit(f"{name} has no <!-- stamp --> block")
        if check:
            written = re.search(r"Last updated: (\d+ \w+ \d{4})", old[0])
            day = datetime.strptime(written[1], "%d %B %Y").date().isoformat() if written else "2000-01-01"
            if stamp(day, ours, meta) not in old[0] or abs(date.today() - date.fromisoformat(day)) > timedelta(days=1):
                sys.exit(f"{name}: the stamp is old. Run: python tools/stamp.py")
        else:
            f.write_text(BLOCK.sub(lambda m: m[1] + stamp(date.today().isoformat(), ours, meta) + "\n" + m[2], text), "utf8", newline="\n")
    print("Stamp is right." if check else stamp(date.today().isoformat(), ours, meta))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf8")
    main()
