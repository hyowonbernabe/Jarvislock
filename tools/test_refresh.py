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
posts = [{"date": 1797976474, "title": "same day in Seattle"}, {"date": 1798200000, "title": "newer"}]  # 2026-12-22 21:54 and 2026-12-25 12:00 UTC
assert [p.split(" ", 1)[1] for p in stamp.missing(posts, "2026-12-22")] == ["newer"]
print("stamp ok")
