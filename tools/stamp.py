"""Write "last updated" and the patch note it rests on into README.md and CLAUDE.md. Run before every push to main.

python tools/stamp.py           ask Valve's news feed for newer posts, then write today's stamp
python tools/stamp.py --check   change nothing, fail if the stamp is missing, wrong or behind Valve
"""
import json, re, sys, urllib.request
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import refresh

ROOT = Path(__file__).resolve().parent.parent
NEWS = "https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=1422450&count=50&maxlength=1&feeds=steam_community_announcements"
BLOCK = re.compile(r"(<!-- stamp -->\n).*?(<!-- /stamp -->)", re.S)
sys.stdout.reconfigure(encoding="utf8")


def nice(iso):
    d = date.fromisoformat(iso)
    return f"{d.day} {d:%B %Y}"


def newest_page():
    page = max((ROOT / "knowledge/patches").glob("20??-??-??.md"))
    return page.stem, page.read_text("utf8").splitlines()[0].split(":", 1)[1].strip()


def stamp(today):
    day, title = newest_page()
    return (f"**Last updated: {nice(today)}.** Based on Deadlock's patch notes up to **{nice(day)}** "
            f"([{title}](knowledge/patches/{day}.md)). Last balance patch: {nice(refresh.LAST_BALANCE_PATCH)}. "
            f"Win rates: {nice(refresh.STATS_FROM)} to {nice(refresh.STATS_TO)}.")


def missing(posts, newest):
    """Valve posts newer than our newest patch page. Valve dates its notes in US Pacific time."""
    local = lambda p: datetime.fromtimestamp(p["date"], timezone.utc) - timedelta(hours=8)
    return [f"{local(p):%Y-%m-%d} {p['title']}" for p in posts if f"{local(p):%Y-%m-%d}" > newest]


def main():
    check = "--check" in sys.argv
    with urllib.request.urlopen(NEWS, timeout=20) as r:
        behind = missing(json.load(r)["appnews"]["newsitems"], newest_page()[0])
    if behind:
        sys.exit("Valve posted something newer than knowledge/patches/. Read it, add a page, update what it changes:\n" + "\n".join(behind))
    for name in ("README.md", "CLAUDE.md"):
        f = ROOT / name
        text = f.read_text("utf8")
        old = BLOCK.search(text)
        if not old:
            sys.exit(f"{name} has no <!-- stamp --> block")
        if check:
            written = re.search(r"Last updated: (\d+ \w+ \d{4})", old[0])
            day = datetime.strptime(written[1], "%d %B %Y").date().isoformat() if written else "2000-01-01"
            if stamp(day) not in old[0] or date.today() - date.fromisoformat(day) > timedelta(days=1):
                sys.exit(f"{name}: the stamp is old. Run: python tools/stamp.py")
        else:
            f.write_text(BLOCK.sub(lambda m: m[1] + stamp(date.today().isoformat()) + "\n" + m[2], text), "utf8", newline="\n")
    print("Stamp is right." if check else stamp(date.today().isoformat()))


if __name__ == "__main__":
    main()
