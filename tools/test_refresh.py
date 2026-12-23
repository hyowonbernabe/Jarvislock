"""python tools/test_refresh.py: per-enemy item numbers must ignore enemy strength and game length, but keep a real effect."""
import math
from refresh import lifts

def row(x, minute, n=20000):
    wins = round(n / (1 + math.exp(-x)))
    return {"wins": wins, "losses": n - wins, "matches": n, "avg_buy_time_s": 60 * minute}

buy_at = {f"item{k}": k for k in range(1, 41)}   # item1 is bought at minute 1, item40 at minute 40
base = {i: row(0, t) for i, t in buy_at.items()}
def enemy(k):   # weak to strong; late items react less to strength; e5 wins long games; item7 is really good against e3
    strength = (k - 10) / 25
    return {i: row(-strength * (1 - t / 60) - (t - 20) / 100 * (k == 5) + .3 * (k == 3 and i == "item7"), t) for i, t in buy_at.items()}
out = lifts(base, {f"e{k}": enemy(k) for k in range(20)})
found = [(e, r["item"]) for e, rows in out.items() for r in rows if r["clear"]]
assert found == [("e3", "item7")], found
print("ok")

import stamp  # noqa: E402
page = lambda gid, balance: f"# x: y\n\nSteam post {gid}. Balance change for normal and ranked matches: {balance}.\n"
post = lambda gid, date: {"gid": gid, "date": date, "title": f"post {gid}"}
ours, meta = {"2026-11-30": page(1, "yes"), "2026-12-22": page(2, "no")}, {"last_balance_patch": "2026-11-30"}
feed = [post("2", 1797976474), post("1", 1796052223)]   # 2026-12-22 21:54 and 2026-11-30 15:23 UTC
bad = lambda posts=feed, pages=ours: len(stamp.problems(posts, pages, meta))
assert bad() == 0
assert bad([post("3", 1797980000)] + feed) == 1                        # second post on the same day
assert bad([]) == bad(feed[1:]) == 1                                   # Steam sent nothing, or an old list
assert bad(pages={**ours, "2027-12-22": page(9, "no")}) == 1           # wrong file name
assert bad(pages={**ours, "2026-12-28": page(2, "no")}) == 1           # new page still names the old post
assert bad(pages={"2026-11-30": ours["2026-11-30"], "2026-12-23": page(2, "no")}) == 1   # newest page under a wrong day
assert bad(pages={**ours, "2026-12-22": page(2, "yes")}) == 1          # data/ still rests on the older balance patch
assert bad(pages={**ours, "2026-12-22": "# x: y\n"}) == 2              # page without its line
print("stamp ok")
