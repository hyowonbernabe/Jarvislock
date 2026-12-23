"""Match facts any spectator can see, from Valve's public broadcast through deadlock-api.com.

Finds the running match in Deadlock's own log (needs the launch option -condebug), never in the game's memory.
Try it: python live.py <match id>
Log patterns follow DeadlockScout (BSD-3-Clause, https://github.com/sputhuffup-debug/DeadlockScout).
"""
import functools, json, re, sys, time, urllib.error, urllib.parse, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
API = "https://api.deadlock-api.com/v1/matches"
STARTED = re.compile(r"Lobby\s+\d+\s+for\s+Match\s+(\d+)\s+created|datagram ticket for server\b.*\bmatch_id=(\d+)", re.I)
ENDED = re.compile(r"Lobby\s+\d+\s+for\s+Match\s+\d+\s+destroyed|Loading map\s+\"dl_hideout\"", re.I)
P = "m_PlayerDataGlobal__m_"
PLAYERS = (f'SELECT tick, entity_index AS slot, "m_iTeamNum" AS team, "m_steamID" AS steam, "{P}nHeroID" AS hero, '
           f'"{P}iGold" AS unspent, "{P}iGoldNetWorth" AS souls, "{P}iLevel" AS level, "{P}iPlayerKills" AS kills, '
           f'"{P}iDeaths" AS deaths, "{P}vecUpgrades" AS items FROM CCitadelPlayerController WHERE "{P}nHeroID" > 0')
RULES = ('SELECT tick, "m_pGameRules__m_flGameStartTime" AS start, "m_pGameRules__m_nTotalPausedTicks" AS paused, '
         '"m_pGameRules__m_eGameMode" AS mode '
         "FROM CCitadelGameRulesProxy")


def load(name):
    return json.loads((ROOT / "data" / name).read_text("utf8"))


HEROES = {h["id"]: h["name"] for h in load("heroes.json")}
ITEMS = {i["id"]: i["name"] for i in load("items.json")}


def get(url, timeout=15):
    return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "JarvisLock"}), timeout=timeout)


def running_match(log_text):
    """The match id of the last match that started and has not ended, or None."""
    match = None
    for line in log_text.splitlines():
        if m := STARTED.search(line):
            match = int(m[1] or m[2])
        elif ENDED.search(line):
            match = None
    return match


def rows(broadcast, sql, enough, seconds=20):
    """Newest row per slot. Stops as soon as enough(rows) is true, so the volunteer server is not kept busy."""
    found, end = {}, time.time() + seconds
    url = f"{API}/demo/live/query?" + urllib.parse.urlencode({"query": sql, "broadcast_url": broadcast})
    with get(url) as stream:
        for line in stream:
            if line.startswith(b"data:"):
                try:
                    row = json.loads(line[5:])
                except ValueError:
                    continue
                if "tick" in row:
                    found[row.get("slot", 0)] = row
            if enough(found) or time.time() > end:
                break
    return found


def item_name(code):
    return ITEMS.get(int.from_bytes(bytes.fromhex(code)[:4], "little"))


def describe(players, clock, my_steam, brawl=False):
    """Only what the scoreboard shows. Unspent souls are private, so they are given for the player alone."""
    empty = {"souls": 0, "unspent": 0, "level": 0, "kills": 0, "deaths": 0, "items": []}      # early on, some are not sent yet
    players = [p | {k: p.get(k) or v for k, v in empty.items()} for p in players]
    me = next((p for p in players if p["steam"] == my_steam), None)

    def line(p):
        items = ", ".join(filter(None, map(item_name, p["items"]))) or "nothing yet"
        purse = f", {p['unspent']:,} unspent" if p is me and not brawl else ""
        return (f"{HEROES.get(p['hero'], 'unknown hero')}: {p['souls']:,} souls{purse}, level {p['level']}, "
                f"{p['kills']} kills, {p['deaths']} deaths. Items: {items}")

    minute = "unknown" if clock is None else f"{int(clock // 60)}:{int(clock % 60):02d}" if clock > 0 else "not started"
    out = [f"Match right now, from the public broadcast, about half a minute old. Game clock {minute}."]
    if brawl:
        out.append("This is Street Brawl, 4 against 4: nobody buys in the shop, everyone picks from offers before each round.")
    if me:
        mine, theirs = (sum(p["souls"] for p in players if (p["team"] == me["team"]) == same) for same in (True, False))
        out += [f"Team souls: mine {mine:,}, theirs {theirs:,}.", "Me: " + line(me)]
        out += ["My team: " + line(p) for p in players if p["team"] == me["team"] and p is not me]
        out += ["Enemy: " + line(p) for p in players if p["team"] != me["team"]]
    else:
        out += ["The player is not in this list, so ask which team is theirs if it matters."]
        out += [f"Team {p['team'] - 1}: " + line(p) for p in sorted(players, key=lambda p: p["team"])]
    return "\n".join(out)


@functools.lru_cache(1)     # asked again every ten minutes, that is enough for pauses and spares the server
def rules(broadcast, _ten_minutes):
    """When the match started, and whether it is Street Brawl."""
    row = rows(broadcast, RULES, lambda r: r.get(0, {}).get("start") is not None, 10).get(0)
    if not row or not row.get("start"):
        raise LookupError("no clock yet")       # not kept, so the next try asks again
    return row["start"] + (row["paused"] or 0) / 64, (row.get("mode") or "").startswith("04")


def snapshot(broadcast, my_steam=None):
    try:
        start, brawl = rules(broadcast, int(time.time() // 600))
    except (LookupError, OSError):
        start, brawl = None, False
    found = rows(broadcast, PLAYERS, lambda r: len(r) >= (8 if brawl else 12), 12)
    players = [p for p in found.values() if p["team"] in (2, 3)]
    if not players:
        return None
    return describe(players, None if start is None else max(p["tick"] for p in players) / 64 - start, my_steam, brawl)


def broadcast_url(match):
    """One call per match: the server allows six an hour."""
    with get(f"{API}/{match}/live/url") as r:
        return json.load(r)["broadcast_url"]


def is_live(broadcast):
    try:
        with get(broadcast + "/sync", 8) as r:
            now = json.load(r)
            return "tick" in now and now.get("rcvage", 0) < 60      # seconds since the last data: a stalled one is not live
    except (urllib.error.HTTPError, ValueError):
        return False


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf8")
    url = broadcast_url(int(sys.argv[1]))
    print(snapshot(url) if is_live(url) else "The broadcast has not started or is over.")
