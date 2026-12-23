"""Self check for the live match facts: which match is running, and nothing private about other players.  python tools/test_live.py"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / ".claude/skills/jarvislock"))
import live  # noqa: E402

start, end = "Lobby 5 for Match 77 created", "Lobby 5 for Match 77 destroyed"
assert live.running_match("") is None
assert live.running_match(start) == 77
assert live.running_match(f"{start}\n{end}") is None
assert live.running_match(f"{start}\n{end}\ndatagram ticket for server x match_id=78 y") == 78

item = next(iter(live.ITEMS))
player = lambda steam, team, souls: {"steam": steam, "team": team, "hero": next(iter(live.HEROES)), "souls": souls, "unspent": 1234, "level": 9,
                                     "kills": 1, "deaths": 2, "items": [item.to_bytes(4, "little").hex()]}
everyone = [player(1, 2, 5000), player(2, 2, 4000), player(3, 3, 7000)]
text = live.describe(everyone, 605.0, 1)
assert "Game clock 10:05" in text and "mine 9,000, theirs 7,000" in text and live.ITEMS[item] in text
assert text.count("unspent") == 1 and next(l for l in text.splitlines() if "unspent" in l).startswith("Me: ")
assert "unspent" not in live.describe(everyone, None, None)
assert "Street Brawl" in live.describe(everyone, 1.0, 1, True) and "unspent" not in live.describe(everyone, 1.0, 1, True) and "Brawl" not in text
early = live.describe([player(1, 2, None) | {"level": None, "items": None}, player(3, 3, None)], None, 1)
assert "Me: " in early and "0 souls" in early and "nothing yet" in early
print("live ok")
