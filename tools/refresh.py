"""Rebuild data/ from deadlock-api.com and, if Deadlock is installed, the game's own text files.

    python tools/refresh.py            use cached downloads where present
    python tools/refresh.py --fresh    download everything again

Standard library only. Nothing here touches the running game.
After a balance patch: move STATS_FROM to the day after it, then run with --fresh.
"""
import datetime as dt, html, json, math, os, re, sys, time, urllib.error, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA, RAW = ROOT / "data", ROOT / "data" / "raw"
API = "https://api.deadlock-api.com"
GAME = Path(os.environ.get("DEADLOCK_DIR", r"C:\Program Files (x86)\Steam\steamapps\common\Deadlock"))

LAST_BALANCE_PATCH = "2026-11-30"
LAST_BIG_PATCH = "2026-11-26"                       # builds not updated since this day are marked outdated
STATS_FROM, STATS_TO = "2026-12-01", "2026-12-21"   # shop stats: after the last balance patch, before the Broker event
WPA_FROM = "2026-12-08"                             # win-added numbers: shorter window, the server times out on more
BROKER_FROM = "2026-12-22"                          # holiday items only exist from this day
MAIN = {"Haze": 239009, "Wraith": 245681, "Seven": 267109}   # heroes that get the detailed numbers, and their main build
HIGH_RANK = 81                                      # average badge: tier 8, subtier 1 and up
MIN_USES = 300                                      # drop hero/item rows with fewer purchases than this

FRESH = "--fresh" in sys.argv
FAILED = []


def ts(day, end=False):
    t = dt.datetime.fromisoformat(day).replace(tzinfo=dt.timezone.utc)
    return int(t.timestamp()) + (86399 if end else 0)


def get(name, path, **q):
    """Download once into data/raw/<name>.json, then reuse it."""
    f = RAW / f"{name}.json"
    if f.exists() and not FRESH:
        return json.loads(f.read_text("utf8"))
    url = f"{API}{path}" + ("?" + urllib.parse.urlencode(q) if q else "")
    for attempt in range(8):   # heavy queries often time out once or twice, then come back cached
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "JarvisLock-refresh"})
            body = urllib.request.urlopen(req, timeout=120).read()
            data = json.loads(body)
            f.write_bytes(body)
            return data
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as e:
            if attempt == 7:
                print(f"gave up on {name}: {e}  ({url})", flush=True)
                FAILED.append(name)
                return []
            time.sleep(10)


def save(path, data):
    f = DATA / path
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(data, ensure_ascii=False, indent=1), "utf8")


def slug(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower().replace("&", "and")).strip("-")


def game_text(name):
    """Read one of Deadlock's own English text files. Empty when the game is not installed."""
    f = GAME / "game/citadel/resource/localization" / name / f"{name}_english.txt"
    if not f.exists():
        return {}
    b = f.read_bytes()
    t = b.decode("utf-16" if b[:2] in (b"\xff\xfe", b"\xfe\xff") else "utf-8-sig", errors="replace")
    return {k: v.replace('\\"', '"') for k, v in re.findall(r'^\s*"([^"]+)"\s+"((?:[^"\\]|\\.)*)"', t, re.M)}


def clean(s, values=None):
    s = re.sub(r"<svg.*?</svg>", "", s or "", flags=re.S)
    s = re.sub(r"\{g:citadel_\w+:'(\w+)'\}", lambda m: re.sub(r"(?<=[a-z])(?=[A-Z])", " ", m[1]), s)
    s = s.replace("{s:ability_status}", "")
    s = re.sub(r"\{[a-z]:(\w+)\}", lambda m: str((values or {}).get(m[1], m[0])), s)
    s = re.sub(r"<br\s*/?>|</li>", " ", s)
    s = html.unescape(re.sub(r"<[^>]+>", "", s))
    return re.sub(r"\s+", " ", s.replace("\\n", " ")).strip()


def num(v):
    m = re.fullmatch(r"\s*(-?\d+(?:\.\d+)?)m?\s*", str(v))
    if not m:
        return v
    x = float(m[1])
    return int(x) if x == int(x) else x


# What a value grows with. When the type is missing, the class name says it (checked against patch notes).
SCALES_WITH = {"ETechPower": "spirit power", "ELevelUpBoons": "boons (levels)", "ETechDuration": "ability duration",
               "ETechRange": "ability range", "ETechCooldown": "cooldown reduction",
               "scale_function_tech_damage": "spirit power", "scale_function_healing_spirit_scale": "spirit power",
               "scale_function_healing_boon_scale": "boons (levels)", "scale_function_tech_duration": "ability duration",
               "scale_function_tech_range": "ability range", "scale_function_base_weapon_damage": "base weapon damage"}
OTHER_FORM = {"Silver": ["maulingleap", "cripplingslash", "onthehunt", "frenzy", "leap"]}   # ability_werewolf_*

SKIP = {"AbilityUnitTargetLimit", "AbilityCooldownBetweenCharge", "AbilityCharges", "ChannelMoveSpeed"}


def label_of(key, p, labels=None):
    """The game labels a 40% fire rate slow just 'Fire Rate', which reads like a bonus. Say it is a slow."""
    label = p.get("label") or (labels or {}).get(f"{key}_label") or key
    if "Slow" in key and "slow" not in label.lower() and not re.search("Resist|Duration|Time", key):
        label += " Slow"
    return label


def sign_of(label, p):
    """The game keeps the minus of 'Parry Cooldown -1.25s' in a separate field. A 'Slow' already says which way it goes."""
    return "-" if p.get("prefix") == "-" and "slow" not in label.lower() else ""


def stats_of(thing, labels=None):
    """Every property that is actually switched on, as 'Label: value' (plus what it scales with)."""
    out = {}
    for key, p in (thing.get("properties") or {}).items():
        val = p.get("value")
        if val in (None, "") or str(num(val)) == str(num(p.get("disable_value", ""))):
            continue
        if num(val) == 0 or (key in SKIP and num(val) in (-1, 1)):
            continue
        label = label_of(key, p, labels)
        text = f"{sign_of(label, p)}{num(val)}{(p.get('postfix') or '').strip()}"
        if p.get("conditional") or "ConditionallyApplied" in (p.get("usage_flags") or []):
            text += " (conditional)"
        sf = p.get("scale_function") or {}
        if sf.get("stat_scale"):
            kind = sf.get("specific_stat_scale_type") or sf.get("class_name") or ""
            kind = SCALES_WITH.get(kind) or re.sub(r"(?<=[a-z])(?=[A-Z])", " ", kind[1:]).lower() or "unknown stat"
            text += f" (scales {round(sf['stat_scale'], 4)} x {kind})"
        out[label if label not in out else f"{label} [{key}]"] = text
    return out


def build_items(raw, xmas, names):
    byclass = {i["class_name"]: i for i in raw}
    items = []
    for i in raw:
        if i.get("type") != "upgrade" or not i.get("shopable") or i.get("disabled"):
            continue
        cls, tier = i["class_name"], i["item_tier"]
        values = {k: num(p.get("value")) for k, p in (i.get("properties") or {}).items()}
        kind = "broker" if cls in xmas or i["name"] == cls else "brawl" if tier == 5 else "normal"
        d = i.get("description") or {}
        desc = " ".join(clean(v, values) for k, v in d.items() if isinstance(v, str))
        if not desc:   # some items only describe themselves inside the tooltip
            desc = " ".join(clean(a["loc_string"], values) for t in i.get("tooltip_sections") or []
                            for a in t.get("section_attributes") or [] if a.get("loc_string"))
        if kind == "broker":
            desc = clean(xmas.get(f"{cls}_desc", ""), values) or desc
        name = xmas.get(cls) or names.get(cls) or i["name"]
        alias = (xmas.get(f"{cls}_search") or names.get(f"{cls}_search") or "").replace(name, "").strip()
        items.append({
            "name": name, "kind": kind, "slot": i["item_slot_type"], "tier": tier,
            "cost": i.get("cost") if kind == "normal" else None,
            "active": bool(i.get("is_active_item")), "imbue": i.get("imbue"),
            "builds_from": [names.get(c) or byclass.get(c, {}).get("name", c) for c in i.get("component_items") or []],
            "text": desc, "stats": stats_of(i, xmas), "aliases": alias, "id": i["id"], "class": cls,
        })
    return sorted(items, key=lambda x: (x["kind"] != "normal", x["kind"], x["slot"], x["tier"], x["name"]))


def build_ability(a, slot, h, herotext):
    d, props = a.get("description") or {}, a.get("properties") or {}
    tiers = {}
    for t, up in enumerate(a.get("upgrades") or [], 1):
        changes = []
        for u in up.get("property_upgrades") or []:
            p = props.get(u.get("name"), {})
            label = label_of(u.get("name") or "", p)
            c = f"{label} {sign_of(label, p)}{num(u.get('bonus'))}{(p.get('postfix') or '').strip()}"
            changes.append(c + (f" [{u['upgrade_type']}]" if u.get("upgrade_type") else ""))
        tiers[f"t{t}"] = {"text": clean(d.get(f"t{t}_desc")), "changes": changes}
    text = clean(d.get("desc")) or clean(" ".join(   # some abilities split their text into active and passive parts
        v for k, v in herotext.items() if k.startswith(a["class_name"]) and "_desc" in k
        and not re.search(r"_t\d_desc", k)), {k: num(p.get("value")) for k, p in props.items()} | {"hero_name": h["name"]})
    return {"slot": slot, "name": a["name"], "text": text, "stats": stats_of(a), **tiers, "id": a["id"], "class": a["class_name"]}


def build_heroes(raw_heroes, raw_items, herotext):
    byclass = {i["class_name"]: i for i in raw_items}
    out = []
    for h in raw_heroes:
        if not h.get("player_selectable") or h.get("disabled"):
            continue
        abilities = [build_ability(byclass[c], n, h, herotext) for n in range(1, 5)
                     if (c := h["items"].get(f"signature{n}")) in byclass]
        other = [build_ability(byclass[c], None, h, herotext) for x in OTHER_FORM.get(h["name"], [])
                 if (c := f"ability_werewolf_{x}") in byclass]
        gun = byclass.get(h["items"].get("weapon_primary"), {})
        wi = gun.get("weapon_info") or {}
        desc = h.get("description") or {}
        out.append({
            "name": h["name"], "slug": slug(h["name"]), "id": h["id"], "type": h.get("hero_type"),
            "tags": h.get("tags"), "gun_tag": h.get("gun_tag"), "complexity": h.get("complexity"),
            "role": clean(desc.get("role")), "playstyle": clean(desc.get("playstyle")),
            "base": {k: v.get("value") for k, v in (h.get("starting_stats") or {}).items()},
            "per_level": {k.replace("MODIFIER_VALUE_", "").lower(): v
                          for k, v in (h.get("standard_level_up_upgrades") or {}).items() if v},
            "spirit_scaling": h.get("scaling_stats"),
            "gun": {k: v for k, v in wi.items() if isinstance(v, (int, float)) and not isinstance(v, bool)},
            "abilities": abilities, **({"other_form_abilities": other} if other else {}),
        })
    return sorted(out, key=lambda x: x["name"])


def leftover(pts):
    """Weighted straight line through (x, y, weight, key); returns {key: how far y is off that line}."""
    total = sum(m for _, _, m, _ in pts)
    mx, my = sum(x * m for x, _, m, _ in pts) / total, sum(y * m for _, y, m, _ in pts) / total
    slope = sum(m * (x - mx) * (y - my) for x, y, m, _ in pts) / (sum(m * (x - mx) ** 2 for x, _, m, _ in pts) or 1)
    return {k: y - my - slope * (x - mx) for x, y, _, k in pts}


def logit(r):
    return math.log(r["wins"] / r["losses"])


def compare(base, rows, gap):
    """gap = {item: log-odds difference from base}. Something else changes too: against a hero who wins long games,
    or in a group that does, everything bought late looks different. So compare each item with others bought about then."""
    out = []
    for i, left in leftover([(base[i]["avg_buy_time_s"], d, rows[i]["matches"], i) for i, d in gap.items()]).items():
        m = rows[i]["matches"]
        w = rows[i]["wins"] / m
        lift, noise = 100 * w * (1 - w) * left, 200 * math.sqrt(w * (1 - w) / m)
        out.append({"item": i, "lift": round(lift, 1), "noise": round(noise, 1),
                    "clear": abs(lift) > 2 * noise and abs(lift) >= 1,   # strict: thousands of rows, so weak ones include luck
                    "win": round(100 * w, 1), "uses": m})
    return sorted(out, key=lambda r: -r["lift"])


def lifts(base, vs):
    """Late items react less to who the enemy is, so a plain difference makes them look good against strong heroes.
    Work in log-odds and first remove each item's own reaction to enemy strength."""
    diff = {e: {i: (logit(r) - logit(base[i]), r["matches"]) for i, r in rows.items() if i in base}
            for e, rows in vs.items()}
    shift = {e: sum(d * m for d, m in rows.values()) / sum(m for _, m in rows.values()) for e, rows in diff.items() if rows}
    off = {}
    for i in base:
        pts = [(shift[e], *diff[e][i], e) for e in shift if i in diff[e]]
        if len(pts) >= 10:
            off[i] = leftover(pts)
    return {e: compare(base, vs[e], {i: off[i][e] for i in off if e in off[i]}) for e in shift}


def main():
    for d in (RAW, DATA):
        d.mkdir(parents=True, exist_ok=True)
    window = dict(min_unix_timestamp=ts(STATS_FROM), max_unix_timestamp=ts(STATS_TO, True))
    wpa_window = {**window, "min_unix_timestamp": ts(WPA_FROM), "min_purchases": MIN_USES}
    raw_items, raw_heroes = get("items", "/v1/assets/items"), get("heroes", "/v1/assets/heroes")
    xmas, names = game_text("citadel_christmas_items"), game_text("citadel_gc_mod_names")

    old = DATA / "items.json"
    items = build_items(raw_items, xmas, names)
    if not xmas and old.exists():   # no game on this machine: keep the holiday texts and short names we already have
        keep = {i["class"]: i for i in json.loads(old.read_text("utf8"))}
        items = [keep.get(i["class"], i) if i["kind"] == "broker" or i["class"] in keep and
                 keep[i["class"]]["kind"] == "broker" else i for i in items]
        for i in items:
            i["aliases"] = i["aliases"] or keep.get(i["class"], i)["aliases"]
    herotext, old = game_text("citadel_heroes"), DATA / "heroes.json"
    heroes = build_heroes(raw_heroes, raw_items, herotext)
    if not herotext and old.exists():       # the same for a few abilities described only in the game's files
        keep = {a["id"]: a["text"] for h in json.loads(old.read_text("utf8")) for a in h["abilities"]}
        for a in (a for h in heroes for a in h["abilities"] if not a["text"]):
            a["text"] = keep.get(a["id"], "")
    save("items.json", items)
    current = {i["name"] for i in items}
    save("removed_items.json", sorted({i["name"] for i in raw_items if i.get("type") == "upgrade" and i.get("disabled")
                                       and i["name"] != i["class_name"] and i["name"] not in current}))
    save("heroes.json", heroes)
    rules = [{"levels": [int(l["required_gold"]) for l in h["level_info"].values()],
              "shop_bonus": {c: [[b["gold_threshold"], b["bonus"]] for b in rows] for c, rows in h["cost_bonuses"].items()}}
             for h in raw_heroes if h.get("player_selectable") and not h.get("disabled")]
    assert all(r == rules[0] for r in rules), "levels or shop bonuses now differ between heroes"
    save("rules.json", rules[0])

    iname = {i["id"]: i["name"] for i in items}
    kind = {i["id"]: i["kind"] for i in items}
    hname = {h["id"]: h["name"] for h in heroes}
    hid = {v: k for k, v in hname.items()}

    phases = {"0-10min": (0, 600), "10-20min": (600, 1200), "20-30min": (1200, 1800), "30min+": (1800, 7200)}
    jobs = {
        "hero_stats": ("/v1/analytics/hero-stats", window),
        "hero_stats_high": ("/v1/analytics/hero-stats", {**window, "min_average_badge": HIGH_RANK}),
        "counters": ("/v1/analytics/hero-counter-stats", {**window, "same_lane_filter": "false"}),
        "counters_lane": ("/v1/analytics/hero-counter-stats", {**window, "same_lane_filter": "true"}),
        "synergies": ("/v1/analytics/hero-synergy-stats", {**window, "same_lane_filter": "false"}),
        "item_all": ("/v1/analytics/item-stats", window),
        "item_brawl": ("/v1/analytics/item-stats", {**window, "game_mode": "street_brawl"}),
        "wpa_all": ("/v1/analytics/item-wpa-stats", {**wpa_window, "min_unix_timestamp": ts(STATS_TO) - 3 * 86400}),
        "broker_wpa": ("/v1/analytics/item-wpa-stats", {"min_unix_timestamp": ts(BROKER_FROM)}),
        "broker_wpa_hero": ("/v1/analytics/item-wpa-stats",
                            {"min_unix_timestamp": ts(BROKER_FROM), "bucket": "hero", "min_purchases": 100}),
        "build_use": ("/v1/analytics/hero-build-stats", {**window, "min_matches": 500}),
        "patches": ("/v2/patches", {}),
        "seasons": ("/v1/assets/ranked-seasons", {}),
        "ranks": ("/v1/assets/ranks", {}),
    }
    for h in heroes:
        jobs[f"item_{h['slug']}"] = ("/v1/analytics/item-stats", {**window, "hero_ids": h["id"], "min_matches": MIN_USES})
        jobs[f"wpa_{h['slug']}"] = ("/v1/analytics/item-wpa-stats", {**wpa_window, "hero_ids": h["id"]})
        jobs[f"order_{h['slug']}"] = ("/v1/analytics/ability-order-stats",
                                      {**window, "hero_id": h["id"], "min_matches": 100})
        jobs[f"maxfirst_{h['slug']}"] = ("/v1/analytics/ability-max-first-stats",
                                         {**window, "hero_id": h["id"], "min_matches": 300})
    surge = next(a["id"] for h in heroes for a in h["abilities"] if a["name"] == "Power Surge")
    jobs["style_seven_surge_first"] = ("/v1/analytics/item-stats", {**window, "hero_ids": hid["Seven"], "min_matches": MIN_USES,
                                                                   "ability_order_prefix": f"{surge},{surge}"})
    for n in MAIN:
        jobs[f"style_{slug(n)}_main_build"] = ("/v1/analytics/item-stats",
                                               {**window, "hero_ids": hid[n], "min_matches": MIN_USES, "hero_build_id": MAIN[n]})
        one = {**wpa_window, "hero_ids": hid[n]}
        jobs[f"wpa_{slug(n)}_high_rank"] = ("/v1/analytics/item-wpa-stats", {**one, "min_average_badge": HIGH_RANK})
        for p, (a, b) in phases.items():
            jobs[f"wpa_{slug(n)}_{p}"] = ("/v1/analytics/item-wpa-stats", {**one, "min_bought_at_s": a, "max_bought_at_s": b})
        for e in hname:   # one enemy per request: asking for all of them at once times out
            if e != hid[n]:
                jobs[f"vs_{slug(n)}_{e}"] = ("/v1/analytics/item-stats",
                                             {**window, "hero_ids": hid[n], "enemy_hero_ids": e, "min_matches": MIN_USES})
    with ThreadPoolExecutor(3) as pool:   # community-run server: keep this low
        fetch = lambda jobs: dict(zip(jobs, pool.map(lambda j: get(j[0], j[1][0], **j[1][1]), jobs.items())))
        R = fetch(jobs)
        used = {}   # the builds people really had selected in their matches, most played first
        for b in sorted(R["build_use"], key=lambda b: -b["matches"]):
            mine = used.setdefault(b["hero_id"], [])
            if b["hero_id"] in hname and len(mine) < (15 if hname[b["hero_id"]] in MAIN else 6):
                mine.append(b)
        B = fetch({f"build_{h}_{b['hero_build_id']}": ("/v1/builds", {"hero_id": h, "build_id": b["hero_build_id"],
                                                                      "only_latest": "true"})
                   for h, rows in used.items() for b in rows})

    # hero win rates
    def rates(rows):
        total = sum(r["matches"] for r in rows) / 12 or 1
        return {hname[r["hero_id"]]: {
            "win": round(100 * r["wins"] / r["matches"], 1), "pick": round(100 * r["matches"] / total, 1),
            "matches": r["matches"], "kda": [round(r[f"total_{k}"] / r["matches"], 1) for k in ("kills", "deaths", "assists")
                                             if f"total_{k}" in r]}
            for r in rows if r["hero_id"] in hname}
    wr, wr_high = rates(R["hero_stats"]), rates(R["hero_stats_high"])
    save("stats/heroes.json", {"window": [STATS_FROM, STATS_TO], "all_ranks": wr, "high_rank": wr_high})

    # matchups: raw win rate, and how far it is from what the two heroes' overall win rates predict
    def expected(a, b):
        a, b = wr[a]["win"] / 100, wr[b]["win"] / 100
        return 100 * a * (1 - b) / (a * (1 - b) + b * (1 - a))
    def matchups(rows):
        out = {n: {} for n in hname.values()}
        for r in rows:
            a, b = hname.get(r["hero_id"]), hname.get(r["enemy_hero_id"])
            if a and b and a != b and r["matches_played"] >= 500:
                w = 100 * r["wins"] / r["matches_played"]
                out[a][b] = {"win": round(w, 1), "vs_expected": round(w - expected(a, b), 1), "matches": r["matches_played"]}
        return {a: dict(sorted(v.items(), key=lambda x: x[1]["win"])) for a, v in out.items()}
    save("stats/matchups.json", {"window": [STATS_FROM, STATS_TO], "whole_match": matchups(R["counters"]),
                                 "same_lane": matchups(R["counters_lane"])})
    syn = {n: {} for n in hname.values()}
    for r in R["synergies"]:
        a, b = hname.get(r["hero_id1"]), hname.get(r["hero_id2"])
        if a and b and a != b and r["matches_played"] >= 500:
            w = 100 * r["wins"] / r["matches_played"]
            e = 50 + (wr[a]["win"] - 50) + (wr[b]["win"] - 50)
            row = {"win": round(w, 1), "vs_expected": round(w - e, 1), "matches": r["matches_played"]}
            syn[a][b] = syn[b][a] = row
    save("stats/synergies.json", {"window": [STATS_FROM, STATS_TO],
                                  "with": {a: dict(sorted(v.items(), key=lambda x: -x[1]["vs_expected"])) for a, v in syn.items()}})

    # items, overall and per hero
    def itemrows(stats, wpa, extra=None):
        w = {r["item_id"]: r for r in wpa}
        rows = []
        for s in stats:
            i = s["item_id"]
            if kind.get(i) != "normal":
                continue
            p = w.get(i, {})
            row = {"item": iname[i], "wpa": p and round(p["wpa"], 2), "wpa_range": p and [round(p["wpa_low"], 2), round(p["wpa_high"], 2)],
                   "grade": p.get("grade"), "win": round(100 * s["wins"] / s["matches"], 1), "uses": s["matches"],
                   "avg_buy_min": round(s["avg_buy_time_s"] / 60, 1)}
            for label, m in (extra or {}).items():
                if i in m:
                    row[label] = round(m[i]["wpa"], 2)
            rows.append({k: v for k, v in row.items() if v not in ({}, None)})
        return sorted(rows, key=lambda r: -r.get("wpa", -99))
    save("stats/items_overall.json", {"window": [STATS_FROM, STATS_TO], "wpa_window": "last 4 days of the window", "items": itemrows(R["item_all"], R["wpa_all"])})
    by = lambda rows, h: [r for r in rows if r["bucket"] == h]
    for h in heroes:
        extra = {f"wpa_{p}": {r["item_id"]: r for r in R.get(f"wpa_{h['slug']}_{p}", [])} for p in ("high_rank", *phases)}
        save(f"stats/items/{h['slug']}.json", {"hero": h["name"], "window": [STATS_FROM, STATS_TO], "wpa_window": [WPA_FROM, STATS_TO], "matches": wr[h["name"]]["matches"],
             "items": itemrows(R[f"item_{h['slug']}"], R[f"wpa_{h['slug']}"], extra)})

    save("stats/broker.json", {"window": [BROKER_FROM, "download day"], "overall": sorted(
        ({"item": iname[r["item_id"]], "wpa": round(r["wpa"], 2), "wpa_range": [round(r["wpa_low"], 2), round(r["wpa_high"], 2)],
          "grade": r["grade"], "uses": r["purchases"]} for r in R["broker_wpa"] if kind.get(r["item_id"]) == "broker"),
        key=lambda r: -r["wpa"]), "by_hero": {h["name"]: sorted(
            ({"item": iname[r["item_id"]], "wpa": round(r["wpa"], 2), "uses": r["purchases"]}
             for r in by(R["broker_wpa_hero"], h["id"]) if kind.get(r["item_id"]) == "broker"), key=lambda r: -r["wpa"]) for h in heroes}})

    # main heroes: which items do better or worse than usual against each enemy, and for players of the main build
    normal = lambda rows: {iname[r["item_id"]]: r for r in rows if kind.get(r["item_id"]) == "normal"}
    for n in MAIN:
        base, groups = normal(R[f"item_{slug(n)}"]), {}
        for g in ("main_build", "surge_first"):
            rows = {i: r for i, r in normal(R.get(f"style_{slug(n)}_{g}", [])).items() if i in base}
            if rows:
                groups[g] = compare(base, rows, {i: logit(r) - logit(base[i]) for i, r in rows.items()})
        save(f"stats/style/{slug(n)}.json", {"hero": n, "window": [STATS_FROM, STATS_TO], "main_build_id": MAIN[n],
             "note": "main_build = matches played with that exact build selected. surge_first = Seven players who upgrade Power Surge "
                     "before anything else. lift = win rate points an item does better or worse in this group than for all players of "
                     "the hero, compared with other items bought at about the same time. It is only the difference: add it to the "
                     "item's own value in stats/items. Items nearly everyone in the group buys drift to the group's average, so lift says "
                     "little about core items and more about optional ones. noise = about two standard errors. Only clear = true is evidence.",
             "groups": groups})
        save(f"stats/vs/{slug(n)}.json", {"hero": n, "window": [STATS_FROM, STATS_TO],
             "note": "lift = win rate points this item gains or loses against this enemy compared with other items bought at about "
                     "the same time, after removing how strong the enemy is. noise = about two standard errors. "
                     "Only rows with clear = true are safe to use as evidence.",
             "vs": lifts(base, {hname[e]: normal(R[f"vs_{slug(n)}_{e}"]) for e in hname if e != hid[n]})})

    # skill orders and community builds
    ab = {a["id"]: a["name"] for h in heroes for a in h["abilities"]}
    orders, points = {}, 10   # compare only the first points: longer orders just mean longer matches
    for h in heroes:
        first = {}
        for r in R[f"order_{h['slug']}"]:
            w = first.setdefault(tuple(r["abilities"][:points]), [0, 0])
            w[0] += r["wins"]
            w[1] += r["wins"] + r["losses"]
        top = sorted((x for x in first.items() if len(x[0]) == points), key=lambda x: -x[1][1])[:10]
        players = sum(r["matches"] for r in R[f"maxfirst_{h['slug']}"]) or 1
        orders[h["name"]] = {
            "maxed_first": [{"ability": ab.get(r["ability_id"], "none maxed"), "share": round(100 * r["matches"] / players, 1),
                             "win": round(100 * r["wins"] / r["matches"], 1), "matches": r["matches"]}
                            for r in sorted(R[f"maxfirst_{h['slug']}"], key=lambda r: -r["matches"])],
            f"first_{points}_points": [{"order": [ab.get(a, str(a)) for a in o], "matches": m, "win": round(100 * w / m, 1)}
                                       for o, (w, m) in top]}
        builds = []
        for use in used.get(h["id"], []):
            found = [b["hero_build"] for b in B[f"build_{h['id']}_{use['hero_build_id']}"] if b["hero_build"]["hero_id"] == h["id"]]
            if not found:
                continue
            hb = found[0]
            day = dt.datetime.fromtimestamp(hb["last_updated_timestamp"], dt.timezone.utc).date().isoformat()
            builds.append({"name": hb["name"], "id": hb["hero_build_id"], "updated": day, "outdated": day < LAST_BIG_PATCH,
                           "matches": use["matches"], "win": round(100 * use["wins"] / use["matches"], 1),
                           "groups": [{"title": c["name"], "optional": bool(c.get("optional")),
                                       "items": [iname.get(m["ability_id"], f"removed item {m['ability_id']}") for m in c["mods"]],
                                       "imbue": {iname.get(m["ability_id"], "?"): ab.get(m["imbue_target_ability_id"], "?")
                                                 for m in c["mods"] if m.get("imbue_target_ability_id")}}
                                      for c in hb["details"]["mod_categories"]]})
        save(f"builds/{h['slug']}.json", sorted(builds, key=lambda b: b["outdated"]))       # most played first, old ones last
    save("stats/skill_orders.json", {"window": [STATS_FROM, STATS_TO], "heroes": orders})
    if FAILED:
        raise SystemExit(f"Missing downloads, run again to fill: {', '.join(FAILED)}")
    save("meta.json", {"refreshed": dt.datetime.now(dt.timezone.utc).date().isoformat(), "last_balance_patch": LAST_BALANCE_PATCH,
                       "stats_from": STATS_FROM, "stats_to": STATS_TO, "wpa_from": WPA_FROM, "broker_from": BROKER_FROM, "high_rank_badge": HIGH_RANK,
                       "source": "deadlock-api.com (community run, not Valve) and the installed game's English text files"})
    print(f"{len(items)} items, {len(heroes)} heroes written to {DATA}")


if __name__ == "__main__":
    main()
