"""The sums behind the best builds: shop bonuses, levels, gun and ability damage, health, kill times, souls.

best_builds.py calls this and writes the tables into knowledge/heroes/<hero>/best-build-math.md.
Prices, item values and hero values come from data/, so a patch refresh changes the results.
What the sums assume is written on every math page. Test: python tools/build_math.py
"""
import json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
load = lambda f: json.loads((ROOT / "data" / f).read_text("utf8"))
ITEMS = {i["name"]: i for i in load("items.json") if i["kind"] == "normal"}
HERO = {h["slug"]: h for h in load("heroes.json")}
RULES = load("rules.json")
COLOUR = {"weapon": "orange", "vitality": "green", "spirit": "purple"}
START = 600                 # souls everybody begins with. They do not count for levels
JUMP = 4800                 # the big step in all three colours

# ---- measured in real games, not in data/. Look at them again after a big patch. ----
# souls of a normal player by minute, from knowledge/game/matches-by-numbers.md
CURVE = {"haze": ((0, 600), (6, 3600), (9, 6050), (12, 9000), (15, 12350), (20, 18400), (25, 25500), (30, 33150), (35, 40750), (40, 48650)),
         "wraith": ((0, 600), (6, 3550), (9, 5850), (12, 8750), (15, 12050), (20, 17950), (25, 24850), (30, 32050), (35, 39400), (40, 47050)),
         "seven": ((0, 600), (6, 3600), (9, 6000), (12, 9000), (15, 12350), (20, 18300), (25, 25200), (30, 32450), (35, 39800), (40, 47600))}
# the enemy in all sums: minute: (median health, average bullet resist, average spirit resist). 300 normal games of December 2026,
# all 12 players, worked out from the items they owned at that minute and their level
ENEMY = {6: (1067, 1, 0), 9: (1314, 2, 1), 12: (1527, 4, 3), 15: (1871, 5, 4), 20: (2367, 7, 8), 22: (2553, 8, 10), 25: (2749, 9, 12),
         28: (2935, 10, 15), 30: (3051, 11, 17), 35: (3292, 12, 21), 40: (3513, 14, 25)}
# share of bullets that hit, share of hits that are headshots. Measured for Haze in fights against heroes: average player, best tenth
AIM = {"normal": (.57, .13), "good": (.65, .19)}
# souls earned so far, all heroes: minute: (scoreboard, kills, assists, troopers and their orbs, camps, crates and machines, buildings, urn, team bonus and rest)
INCOME = {9: (6011, 933, 249, 3503, 293, 301, 171, 0, 205), 15: (12054, 2054, 576, 5974, 1078, 852, 818, 193, 576), 20: (17603, 3148, 932, 8040, 1900, 1418, 1366, 433, 946),
          25: (24001, 4381, 1353, 10585, 2824, 2042, 1943, 640, 1398), 30: (30887, 5723, 1833, 13223, 3739, 2653, 2474, 1151, 1901), 35: (37950, 7150, 2358, 15918, 4647, 3267, 2890, 1794, 2424)}
DEAD = {0: 8, 5: 13, 10: 26, 15: 36, 20: 50, 25: 66, 30: 75, 35: 83}      # median seconds until you are back, by the minute you die in


# ---- shop, levels, points ----

def num(v):
    m = re.match(r"-?[\d.]+", str(v))
    return float(m[0]) if m else 0.0


def scale(v):
    """(base, per spirit) of a value like '45 (scales 0.55 x spirit power)'."""
    m = re.search(r"scales ([\d.]+) x spirit", str(v))
    return num(v), float(m[1]) if m else 0.0


def value(item, key):
    return num(ITEMS[item]["stats"][key])


def minute(hero, souls, exact=False):
    c = CURVE[hero]
    a, x, b, y = next(((a, x, b, y) for (a, x), (b, y) in zip(c, c[1:]) if souls <= y), (*c[-2], *c[-1]))
    m = a + (b - a) * max(0, souls - x) / (y - x)
    return m if exact else round(m)


def income(hero, souls):
    """Souls per minute of a normal player at this total."""
    c = CURVE[hero]
    a, x, b, y = next(((a, x, b, y) for (a, x), (b, y) in zip(c, c[1:]) if souls < y), (*c[-2], *c[-1]))
    return (y - x) / (b - a)


def level(souls):
    return sum(souls - START >= need for need in RULES["levels"])


def shop(slot, spent):
    return max((b for need, b in RULES["shop_bonus"][slot] if spent >= need), default=0)


def bonus(slot, spent):
    name, unit = {"weapon": ("weapon damage", "%"), "vitality": ("base health", "%"), "spirit": ("spirit power", "")}[slot]
    b = shop(slot, spent)
    return f"+{b:g}{unit} {name}" if b else f"no {name} bonus"


def spent(own, slot):
    return sum(ITEMS[n]["cost"] for n in own if ITEMS[n]["slot"] == slot)


def points(order, souls):
    """{ability: upgrades} after spending all points of this many souls in this order. Not unlocked = missing."""
    lv = level(souls)
    unlocks, have = sum(lv >= n for n in (1, 3, 5, 8)), {}
    spare = lv - unlocks
    for token in order:
        m = re.fullmatch(r"(.+?)(?: T(\d))?", token)
        price = (1, 2, 5)[int(m[2]) - 1] if m[2] else 0
        if spare < price or not m[2] and not unlocks:
            break
        spare -= price
        unlocks -= not m[2]
        have[m[1]] = int(m[2] or 0)
    return have


# ---- the hero ----

def cut(*parts):
    """Resists, resist cuts and cooldown cuts of several sources multiply. In and out in percent."""
    left = 1
    for p in parts:
        left *= 1 - p / 100
    return 100 * (1 - left)


ON_USE = ("Quicksilver Reload", "Mercurial Magnum", "Spellslinger")       # their fire rate only runs after a cast. The data does not mark that


def stats(hero, own, souls, extra={}):
    """What the hero is worth with these items. 'high' is what comes on top while an own effect runs.
    extra: add this to a value to see what it is worth, for example {"spirit": 10}."""
    h, lv = HERO[hero], level(souls)
    up, boons = h["per_level"], lv - 1
    s = dict(level=lv, weapon=shop("weapon", spent(own, "weapon")), green=shop("vitality", spent(own, "vitality")),
             spirit=shop("spirit", spent(own, "spirit")) + boons * up["tech_power"], rate=0, ammo=0, health=0, duration=0,
             gunheal=0, spiritheal=0, high_weapon=0, high_spirit=0)
    s["base_spirit"], more, br, sr = s["spirit"], 0, [], []
    for n in own:
        for key, v in ITEMS[n]["stats"].items():
            name, x, sometimes = key.split(" [")[0], num(v), "conditional" in v
            if n == "Enchanter's Emblem" and name == "Spirit Power":
                s["high_spirit"] += x                                    # only above 65% health
            elif "TechPowerPercent" in key:
                more += x
            elif name == "Weapon Damage":
                s["high_weapon" if sometimes else "weapon"] += x
            elif name == "Fire Rate" and not sometimes and n not in ON_USE:
                s["rate"] += x
            elif name in ("Spirit Power", "Bonus Health", "Max Ammo", "Ability Duration") and not sometimes:
                s[{"Spirit Power": "spirit", "Bonus Health": "health", "Max Ammo": "ammo", "Ability Duration": "duration"}[name]] += x
            elif name in ("Bullet Lifesteal", "Spirit Lifesteal"):
                s["gunheal" if name[0] == "B" else "spiritheal"] += x
            elif name in ("Bullet Resist", "Spirit Resist") and x > 0 and not sometimes:
                (br if name[0] == "B" else sr).append(x)
    for k, x in extra.items():
        s[k] += x
    s["spirit"], s["high_spirit"] = s["spirit"] * (1 + more / 100), s["high_spirit"] * (1 + more / 100)
    s["plain"] = h["gun"]["bullet_damage"] + boons * up["base_bullet_damage_from_level"]
    s["bullet"] = s["plain"] * (1 + s["weapon"] / 100)
    s["shots"] = h["gun"]["shots_per_second"] * (1 + s["rate"] / 100)
    s["clip"] = h["gun"]["clip_size"] * (1 + s["ammo"] / 100) + s["spirit"] * scale_of(hero, "ammo")
    s["base_hp"] = h["base"]["max_health"] + boons * up["base_health_from_level"]
    s["hp"] = s["base_hp"] * (1 + s["green"] / 100) + s["health"]
    s["br"], s["sr"] = cut(*br), cut(*sr)
    s["vs_gun"], s["vs_spirit"] = s["hp"] / (1 - s["br"] / 100), s["hp"] / (1 - s["sr"] / 100)
    return s


def scale_of(hero, what):
    return .5 if (hero, what) == ("haze", "ammo") else 0                 # Haze: half a bullet more per point of spirit


def falloff(hero, metres):
    g = HERO[hero]["gun"]
    a, b = g["damage_falloff_start_range"] / 39.37, g["damage_falloff_end_range"] / 39.37       # the files count in inches
    return max(.1, 1 - .9 * max(0, metres - a) / (b - a))


def ability(hero, name, upgrades, key):
    """(base, per spirit) of one ability number with its upgrades counted in."""
    a = next(x for x in HERO[hero]["abilities"] if x["name"] == name)
    base, per = scale(a["stats"].get(key, 0))
    for t in range(1, upgrades + 1):
        for c in a[f"t{t}"]["changes"]:
            if m := re.fullmatch(rf"{re.escape(key)} (-?[\d.]+)\S*(?: \[(\w+)\])?", c):
                base, per = (base, per + float(m[1])) if m[2] == "EAddToScale" else (base + float(m[1]), per)
    return base, per


# ---- a fight ----

GUN = ("Bullets", "Fixation")                                            # everything else is spirit damage


def burst(p):
    """Share of Seven's bursts that shock. The three bullets leave together, so they are neither fully linked (p) nor independent. Taken: the middle."""
    return (p + 1 - (1 - p) ** 3) / 2


class Fight:
    """One hero against one typical enemy, trigger pull by trigger pull, with average luck.

    Haze:   Sleep Dagger lands, then shooting. ult: Bullet Dance 3 seconds later, or instead of the first reload.
    Wraith: four cards in hand, Full Auto pressed. ult: Telekinesis first, the clock starts when they land.
    Seven:  Power Surge pressed, Static Charge hits after 3.5 seconds. friends: other enemies within reach of the jumps."""

    def __init__(self, hero, own, souls, order, aim="normal", ult=False, friends=0, seconds=60, extra={}):
        self.hero, self.own, self.s = hero, own, stats(hero, own, souls, extra)
        self.have = points(order, souls)
        self.hp, self.br, self.sr = enemy(minute(hero, souls, True))
        self.cuts = {"gun": {}, "spirit": {}}                            # {source: (percent, until second)}
        self.amp, self.total, self.log, self.part, self.t = 0, 0, [], {}, 0.0
        self.power = self.s["spirit"] + self.s["high_spirit"]
        self.hit, self.head = AIM[aim]
        self.run(aim, ult, friends, seconds)

    def up(self, name):
        return self.have.get(name, -1)                                   # -1: not learned yet

    def left(self, kind):
        """Share of the damage that gets through. Cuts multiply with each other, then come off the resist in points, so it can go below zero."""
        off = cut(*(p for p, end in self.cuts[kind].values() if self.t <= end))
        return (1 - ((self.br if kind == "gun" else self.sr) - off) / 100) * (1 + (self.amp / 100 if kind == "spirit" else 0))

    def deal(self, source, amount, kind="spirit"):
        amount *= self.left(kind)
        self.part[source] = self.part.get(source, 0) + amount
        self.total += amount
        if kind == "spirit":
            if "Bullet Resist Shredder" in self.own:
                self.cuts["gun"]["Shredder"] = (-value("Bullet Resist Shredder", "Bullet Resist"), self.t + 8)
            if "Mystic Vulnerability" in self.own:
                self.cuts["spirit"]["Vulnerability"] = (-value("Mystic Vulnerability", "Spirit Resist"), self.t + 7)
            if "Escalating Exposure" in self.own:
                self.cuts["spirit"]["Vulnerability"] = (-value("Escalating Exposure", "Spirit Resist On Spirit Damage"), self.t + 12)
        return amount

    def damage(self, name, key="Damage", power=None, upgrades=None):
        base, per = ability(self.hero, name, max(0, self.up(name) if upgrades is None else upgrades), key)
        return base + per * (self.power if power is None else power)

    def base(self, name, key):
        return ability(self.hero, name, self.up(name), key)[0]

    def run(self, aim, ult, friends, seconds):
        hero, own, s, g, up = self.hero, self.own, self.s, HERO[self.hero]["gun"], self.up
        surge = "Surge of Power" in own and hero != "seven"
        imbued = self.power + (value("Surge of Power", "Imbued Ability Spirit Power") if surge else 0)       # spirit of the ability the items sit on
        magnum = next((n for n in ("Mercurial Magnum", "Quicksilver Reload") if n in own), None)
        extra = 0
        if magnum:
            base, per = scale(ITEMS[magnum]["stats"]["Damage"])
            extra = base + per * imbued
        buffs = [(value("Surge of Power", "Fire Rate Bonus"), 8)] * surge + ([(value(magnum, "Fire Rate"), 12)] if magnum else [])
        cards, dance, free, casts, stacks, charge, marked, until = [], None, 0, 0, 0, 0, 0, -1
        shocks, burn, exposed, loaded, clip = [], None, -9, magnum == "Mercurial Magnum", s["clip"]
        burns, burned = value("Spirit Burn", "Debuff Duration") * (1 + value("Superior Duration", "Ability Duration") / 100 * ("Superior Duration" in own)), 0
        size = 3 if hero == "seven" else 1                               # bullets per trigger pull
        stun = hero == "seven" and up("Static Charge") >= 0

        if hero == "haze" and up("Sleep Dagger") >= 0:
            self.deal("Sleep Dagger", self.damage("Sleep Dagger", power=imbued, upgrades=0) + extra)
            stacks = self.base("Sleep Dagger", "FixationStacks")
            self.cuts["gun"]["Dagger"] = (-self.base("Sleep Dagger", "Bullet Resist"), self.base("Sleep Dagger", "BulletResistReductionDuration"))
            if ult and up("Bullet Dance") >= 0:
                dance = (3, 99)                                          # pressed at second 3, or before the first reload if that is sooner
        if hero == "wraith":
            card = self.damage("Card Trick", power=imbued)
            cards = [(k * .5, card * (1 + self.base("Card Trick", "Bonus Damage") / 100 if k == 1 else 1) + extra * (k == 0)) for k in range(round(self.base("Card Trick", "Charges")))]
            if ult and up("Telekinesis") >= 0:
                self.deal("Telekinesis", self.damage("Telekinesis"))
                casts += 1
            if up("Full Auto") >= 0:
                until, casts = self.base("Full Auto", "Duration"), casts + 1
                buffs.append((self.base("Full Auto", "Fire Rate"), until))
                free = until if up("Full Auto") >= 3 else 0
        lasts = self.base("Power Surge", "Duration") * (1 + s["duration"] / 100) if hero == "seven" else 0

        while self.t < seconds:
            t = self.t
            while cards and cards[0][0] <= t:
                self.deal("Cards", cards.pop(0)[1])
                casts += 1
                self.cuts["gun"]["Diamond"] = self.cuts["spirit"]["Diamond"] = (-self.base("Card Trick", "Bullet and Spirit Resist Reduction"), 5)
            if stun and t >= 3.5:
                shocks.append((t, self.deal("Static Charge", self.damage("Static Charge"))))
                if friends:
                    self.deal("On the others", friends * self.damage("Static Charge"))
                stun = False
            if dance and dance[1] == 99 and (t >= 3 or clip <= size):
                t = self.t = t + self.base("Bullet Dance", "Cast Delay")
                dance = (t, t + self.damage("Bullet Dance", "Duration"))
            dancing = dance and dance[0] <= t < dance[1]
            if burn is not None:                                         # goes on while you reload
                base, per = scale(ITEMS["Spirit Burn"]["stats"]["Damage Per Second"])
                self.deal("Spirit Burn", (base + per * self.power) * max(0, min(t, burn + burns) - burned))
                burned = max(burned, t)
            rate = s["rate"] + sum(r for r, end in buffs if t < end)
            if "Burst Fire" in own and t % value("Burst Fire", "Cooldown") < value("Burst Fire", "Duration"):
                rate += value("Burst Fire", "Fire Rate [ActivatedFireRate]")
            if "Spellslinger" in own:
                rate += value("Spellslinger", "Fire Rate") * min(6, casts)
            p, h = (1, 0) if dancing else (self.hit, self.head)
            bullet = s["plain"] * (1 + (s["weapon"] + s["high_weapon"]) / 100)
            if dancing:
                rate += self.base("Bullet Dance", "Fire Rate")
                bullet += self.base("Bullet Dance", "Bullet Damage")
            speed = g["shots_per_second"] * (1 + rate / 100)
            self.deal("Bullets", size * p * bullet * (1 - h + h * g["crit_bonus_start"]), "gun")
            if hero == "haze" and up("Fixation") >= 0:
                each = self.damage("Fixation", "Weapon Damage", power=s["weapon"])       # grows with weapon damage, not with spirit
                self.deal("Fixation", p * stacks * each, "gun")
                before, stacks = stacks, min(self.base("Fixation", "Max Stacks"), stacks + p * (1 + 2 * h))
                if up("Fixation") >= 1 and stacks // 20 > before // 20:
                    self.deal("Fixation bursts", self.damage("Fixation", "Spirit Damage"))
            marked = 1 - (1 - marked) * (1 - p * h) ** size              # chance that a headshot has landed by now
            if "Crippling Headshot" in own:
                self.cuts["gun"]["Crippling"] = self.cuts["spirit"]["Crippling"] = (-value("Crippling Headshot", "Bullet Resist") * marked, 99)
            if "Spirit Rend" in own:
                # headshots stack, one every 2 seconds, each for 8 seconds. Average number of stacks at this moment
                every = value("Spirit Rend", "Max Frequency") + 1 / (p * h * speed) if p * h else 99
                deep = min(value("Spirit Rend", "Max Stacks"), min(t, value("Spirit Rend", "Debuff Duration")) / every)
                self.cuts["spirit"]["Rend"] = (cut(-value("Spirit Rend", "Spirit Resist"), 100 * (1 - (1 + value("Spirit Rend", "Spirit Resist on Headshot") / 100) ** deep)), 99)
            elif "Spirit Shredder" in own:
                self.cuts["spirit"]["Rend"] = (-value("Spirit Shredder", "Spirit Resist"), 99)
            if hero == "wraith" and t < until:
                self.deal("Full Auto", p * self.damage("Full Auto", "Spirit Damage Per Bullet"))
            if "Tesla Bullets" in own:
                base, per = scale(ITEMS["Tesla Bullets"]["stats"]["Shock Damage"])
                often = p * value("Tesla Bullets", "Proc Chance") / 100
                often /= 1 + often * value("Tesla Bullets", "Max Frequency") * speed     # a short pause after every shock
                self.deal("Tesla Bullets", often * (base + per * self.power))
            if loaded:
                base, per = scale(ITEMS["Mercurial Magnum"]["stats"]["Base Bullet Damage"])
                self.deal("Magnum bullets", p * s["plain"] * (base + per * self.power) / 100)
            if hero == "wraith":
                charge += p * (4 * (1 - h) + 6 * h) * self.base("Card Trick", "Card Summon Rate") / 100
                if charge >= 100:
                    charge -= 100
                    cards.append((max(t, cards[-1][0] + .5 if cards else 0), card))
            if hero == "seven" and up("Power Surge") >= 0 and t < lasts:
                lands = burst(p)                                         # one hit of the three is enough
                if up("Power Surge") >= 3:
                    self.cuts["spirit"]["Surge"] = (-self.base("Power Surge", "TechResistDebuff"), t + 10)
                shocks.append((t, self.deal("Shocks", lands * self.damage("Power Surge", "Shock Damage"))))
                if friends:
                    self.deal("On the others", lands * min(4, friends) * self.damage("Power Surge", "Damage on Jump"))
                if "Escalating Exposure" in own and t - exposed >= value("Escalating Exposure", "Max Frequency Per Target"):
                    self.amp, exposed = min(54, self.amp + value("Escalating Exposure", "Spirit Amp per Stack")), t
            wait = size / speed
            if "Spirit Burn" in own and hero == "seven":
                if burn is None and sum(a for x, a in shocks if x > t - 5) >= value("Spirit Burn", "Damage Threshold"):
                    burn = burned = t
                    self.deal("Spirit Burn", value("Spirit Burn", "Explosion Damage"))
            self.log.append((t, self.total))
            self.t += wait
            if not (dancing or self.t < free):
                clip -= size
            if clip <= 0:
                self.t += g["reload_duration"] * (1 - (.1 * min(6, casts) if "Spellslinger" in own else 0))
                clip, loaded = s["clip"], False

    def at(self, second):
        return max((d for t, d in self.log if t <= second), default=0)

    def about10(self):
        """Damage in a fight of about 10 seconds, averaged over 6 to 14 seconds. One second alone jumps with every reload."""
        return sum(self.at(x / 2) for x in range(12, 29)) / 17

    def kill(self):
        """Seconds until the typical enemy is dead. The damage on the others does not count."""
        return next((t for t, d in self.log if d >= self.hp), None)

    def share(self, *sources):
        return sum(v for k, v in self.part.items() if k in sources) / self.total


def enemy(minute_):
    """(health, bullet resist, spirit resist) of a typical enemy, straight line between the measured minutes."""
    ks = sorted(ENEMY)
    m = min(max(minute_, ks[0]), ks[-1])
    a = max(k for k in ks if k <= m)
    b = min(k for k in ks if k >= m)
    return tuple(x + (y - x) * (m - a) / ((b - a) or 1) for x, y in zip(ENEMY[a], ENEMY[b]))


# ---- tables for the pages. d is what best_builds.read() returns ----

def md(head, rows):
    return "\n".join("| " + " | ".join(str(c) for c in r) + " |" for r in [head, ["---"] * len(head), *rows])


def sec(x):
    return f"{x:.1f} s" if x else "over a minute"


def order_of(d):
    return re.search(r"^Points: `(.+?)`", d["top"]["Ability order"], re.M)[1].split(", ")


def fight(d, step, **how):
    return Fight(d["hero"], step["own"], step["total"], order_of(d), **how)


def stage_ends(d):
    """Last step of every stage."""
    return list({t["stage"]: t for t in d["steps"]}.values())


def jumps(d):
    """{colour: the step at which it reaches the big jump}"""
    return {s: next((t for t in d["steps"] if t["spent"][s] >= JUMP), None) for s in COLOUR}


def unit(slot):
    return "" if slot == "spirit" else "%"


def t_colours(d, _):
    rows, last = [], dict.fromkeys(COLOUR, 0)
    for t in d["steps"]:
        news = []
        for s, c in COLOUR.items():
            a, b = shop(s, last[s]), shop(s, t["spent"][s])
            if a != b:
                big = last[s] < JUMP <= t["spent"][s]
                news.append(("**" if big else "") + f"{c} +{a:g} to +{b:g}{unit(s)}" + (", the big jump**" if big else ""))
        rows.append([t["n"], t["name"], f"{t['total']:,}", minute(d["hero"], t["total"]),
                     *(f"{t['spent'][s]:,} (+{shop(s, t['spent'][s]):g}{unit(s)})" for s in COLOUR), ", ".join(news) or "nothing"])
        last = t["spent"]
    return md(["Step", "Item", "Souls", "Minute", "Orange, gun damage", "Green, base health", "Purple, spirit", "What changes"], rows)


def t_jumps(d, _):
    rows = []
    for s, t in sorted(jumps(d).items(), key=lambda x: x[1]["total"] if x[1] else 9e9):
        if not t:
            rows.append([COLOUR[s], "never", "", "", "", ""])
            continue
        before = d["steps"][t["n"] - 2]["spent"][s] if t["n"] > 1 else 0
        gain = shop(s, t["spent"][s]) - shop(s, before)
        if s == "vitality":
            now = stats(d["hero"], t["own"], t["total"])
            worth = f"{now['base_hp'] * gain / 100:.0f} more health, {100 * now['base_hp'] * gain / 100 / (now['hp'] - now['base_hp'] * gain / 100):.0f}% more than without it"
        else:
            a, b = fight(d, t, extra={"weapon" if s == "weapon" else "spirit": -gain}).about10(), fight(d, t).about10()
            worth = f"{100 * (b / a - 1):.0f}% more damage in a 10 second fight"
        rows.append([COLOUR[s], f"{t['n']}. {t['name']}", f"{t['total']:,}", minute(d["hero"], t["total"]), f"+{shop(s, before):g} to +{shop(s, t['spent'][s]):g}{unit(s)}", worth])
    return md(["Colour", "Item that does it", "Souls", "Minute", "Bonus", "What the jump alone gives you at that moment"], rows)


def walk(names):
    """[(total souls, {colour: spent})] after every buy of this list, or None if the order is not possible."""
    own, total, out = [], 0, []
    for n in names:
        used = [p for p in ITEMS[n]["builds_from"] if p in own]
        if n in own:
            return None
        own = [x for x in own if x not in used] + [n]
        total += ITEMS[n]["cost"] - sum(ITEMS[p]["cost"] for p in used)
        out.append((total, {s: spent(own, s) for s in COLOUR}))
    return out


def reach(way):
    return {s: next((total for total, sp in way if sp[s] >= JUMP), None) for s in COLOUR}


def t_swaps(d, _):
    """Would swapping two neighbours bring a jump sooner? Only the steps before the first sale, later ones change nothing."""
    names = []
    for t in d["steps"]:
        if t["sold"]:
            break
        names.append(t["name"])
    base, rows = reach(walk(names)), []
    for i in range(len(names) - 1):
        a, b = names[i], names[i + 1]
        if a in ITEMS[b]["builds_from"]:
            continue
        new = reach(walk(names[:i] + [b, a] + names[i + 2:]))
        ch = {s: new[s] - base[s] for s in COLOUR if new[s] and base[s] and new[s] != base[s]}
        if any(v < 0 for v in ch.values()):
            rows.append([f"{b} before {a}", ", ".join(f"{COLOUR[s]} at {new[s]:,} instead of {base[s]:,}" for s, v in ch.items() if v < 0),
                         ", ".join(f"{COLOUR[s]} at {new[s]:,} instead of {base[s]:,}" for s, v in ch.items() if v > 0) or "nothing"])
    return md(["Swap", "Comes sooner", "Comes later"], rows) if rows else "No swap of two neighbours brings any of the three jumps sooner."


def t_selling(d, _):
    t = d["steps"][-1]
    rows = []
    for n in sorted(t["own"], key=lambda n: ITEMS[n]["cost"]):
        s, now = ITEMS[n]["slot"], t["spent"][ITEMS[n]["slot"]]
        a, b = shop(s, now), shop(s, now - ITEMS[n]["cost"])
        if ITEMS[n]["cost"] <= 3200:
            rows.append([n, f"{ITEMS[n]['cost'] // 2:,}", COLOUR[s], f"{now:,} to {now - ITEMS[n]['cost']:,}",
                         f"+{a:g} to +{b:g}{unit(s)}" if a != b else "nothing"])
    return md(["Sell", "You get back", "Colour", "Souls in that colour", "Bonus you lose"], rows)


def t_routes(d, _):
    rows = []
    for r in d["routes"]:
        for b in r["branches"]:
            if b["buy"]:
                sp = b["spent"]
                under = [COLOUR[s] for s in COLOUR if sp[s] < JUMP]
                rows.append([b["name"], r["after"], " then ".join(x["name"] for x in b["buy"]), f"{b['buy'][-1]['total']:,}", *(f"{sp[s]:,} (+{shop(s, sp[s]):g}{unit(s)})" for s in COLOUR),
                             " and ".join(under) if under else "none"])
    return md(["Branch", "After step", "Buys", "Souls", "Orange", "Green", "Purple", "Still under 4,800"], rows)


def t_damage(d, _):
    rows = []
    for t in d["steps"]:
        n, g, u = fight(d, t), fight(d, t, aim="good"), fight(d, t, ult=True)
        s = n.s
        row = [t["n"], t["name"], f"{t['total']:,}", f"{n.s['bullet']:.1f}", f"{s['shots']:.1f}", f"{s['spirit']:.0f}", f"{n.at(5):,.0f}", f"{n.at(10):,.0f}", f"{n.hp:,.0f}", sec(n.kill()), sec(g.kill())]
        rows.append(row + ([f"{fight(d, t, friends=2, seconds=10).at(10):,.0f}"] if d["hero"] == "seven" else [sec(u.kill())]))
    last = {"haze": "Same, with Bullet Dance", "wraith": "Same, lift first", "seven": "Damage in 10 s, two more enemies close by"}[d["hero"]]
    return md(["Step", "Item", "Souls", "One bullet", "Shots a second", "Spirit", "Damage in 5 s", "in 10 s", "Typical enemy health", "Dead after", "Dead after, good aim", last], rows)


def t_shares(d, _):
    rows, ends = [], [fight(d, t, seconds=10) for t in stage_ends(d)]
    for name in sorted({k for f in ends for k in f.part}, key=lambda k: -ends[-1].part.get(k, 0)):
        rows.append([name] + [f"{100 * f.share(name):.0f}%" if name in f.part else "" for f in ends])
    rows.append(["**All gun damage**"] + [f"**{100 * f.share(*GUN):.0f}%**" for f in ends])
    return md(["Where the damage comes from"] + [f"{t['stage']}, {t['total']:,} souls" for t in stage_ends(d)], rows)


def t_worth(d, _):
    rows, ways = [], [("10% more weapon damage", {"weapon": 10}), ("10% more fire rate", {"rate": 10}), ("10 more spirit", {"spirit": 10}), ("20% more bullets in the magazine", {"ammo": 20})]
    groups = [("", {})] + ([(", two more enemies close by", {"friends": 2})] if d["hero"] == "seven" else [])
    for text, how in groups:
        base = [fight(d, t, seconds=15, **how).about10() for t in stage_ends(d)]
        for name, extra in ways:
            rows.append([name + text] + [f"+{100 * (fight(d, t, seconds=15, extra=extra, **how).about10() / b - 1):.1f}%" for t, b in zip(stage_ends(d), base)])
    return md(["What you add"] + [f"{t['stage']}, {t['total']:,} souls" for t in stage_ends(d)], rows)


def t_health(d, _):
    rows = []
    for t in d["steps"]:
        f = fight(d, t, seconds=10)
        s, gun = f.s, f.share(*GUN) * f.total / 10
        heal = gun * s["gunheal"] / 100 + (f.total / 10 - gun) * s["spiritheal"] / 100
        rows.append([t["n"], t["name"], f"{t['total']:,}", f"{s['base_hp']:,.0f}", f"+{s['green']:g}%", f"{s['health']:,.0f}", f"**{s['hp']:,.0f}**", f"{s['br']:.0f}% / {s['sr']:.0f}%",
                     f"{s['vs_gun']:,.0f}", f"{s['vs_spirit']:,.0f}", f"{heal:.0f}" if heal else ""])
    return md(["Step", "Item", "Souls", "Base health", "Green bonus", "From items", "Health", "Resist, bullet / spirit", "Lasts as long against guns as", "against spirit as", "Healed a second while you shoot"], rows)


def t_close(d, args):
    """args: '<step>: Item = note | Item = note'. Every item is bought at that step in place of the one in the build."""
    step, rest = args.split(":", 1)
    before = d["steps"][int(step) - 2]
    order, rows = order_of(d), []
    for part in rest.split("|"):
        name, note = (x.strip() for x in part.split("="))
        way = walk_from(before["own"], name)
        price, own = way
        souls = before["total"] + price
        same = [Fight(d["hero"], x, souls, order, seconds=15, friends=2 * (d["hero"] == "seven")) for x in (before["own"], own)]
        a, b = same
        more = b.about10() - a.about10()
        gun, spi = b.s["vs_gun"] - a.s["vs_gun"], b.s["vs_spirit"] - a.s["vs_spirit"]
        k = price / 1000
        rows.append([name, f"{price:,}", f"+{more:,.0f} ({100 * more / a.about10():.0f}%)", f"{more / k:,.0f}", f"+{gun:,.0f} / +{spi:,.0f}", f"{(gun + spi) / 2 / k:,.0f}", note])
    return md(["Item", "Costs", "More damage in about 10 s", "per 1,000 souls", "More health against guns / spirit", "per 1,000 souls", "What the matches say"], rows)


def walk_from(own, name):
    used = [p for p in ITEMS[name]["builds_from"] if p in own]
    return ITEMS[name]["cost"] - sum(ITEMS[p]["cost"] for p in used), [x for x in own if x not in used] + [name]


def t_range(d, _):
    metres = (10, 15, 20, 25, 30, 40, 50)
    return md(["Distance"] + [f"{m} m" for m in metres], [["Gun damage left"] + [f"{100 * falloff(d['hero'], m):.0f}%" for m in metres]])


def t_income(d, _):
    names = ("kills", "assists", "troopers", "camps", "crates and machines", "buildings", "urn", "team bonus and rest")
    ms, rows, per = sorted(INCOME), [], []
    for a, b in zip(ms, ms[1:]):
        net, raw = INCOME[b][0] - INCOME[a][0], [y - x for x, y in zip(INCOME[a][1:], INCOME[b][1:])]
        per.append([net / (b - a) * x / sum(raw) for x in raw])
    for i, n in sorted(enumerate(names), key=lambda x: -per[-1][x[0]]):
        rows.append([n] + [f"{p[i]:,.0f} ({100 * p[i] / sum(p):.0f}%)" for p in per])
    rows.append(["**all together**"] + [f"**{sum(p):,.0f}**" for p in per])
    return md(["Souls a minute from"] + [f"minute {a} to {b}" for a, b in zip(ms, ms[1:])], rows)


def t_wait(d, _):
    rows, was = [], START
    for t in d["steps"]:
        back = sum(ITEMS[n]["cost"] // 2 for n in t["sold"])
        a, b = minute(d["hero"], max(was, START), True), minute(d["hero"], max(t["total"], START), True)
        rows.append([t["n"], t["name"], f"{t['price']:,}" + (f", minus {back:,} from selling" if back else ""), f"{income(d['hero'], (was + t['total']) / 2):,.0f}", f"{b - a:.1f}", f"{b:.0f}"])
        was = t["total"]
    return md(["Step", "Item", "You pay", "Souls a minute then", "Minutes of saving", "Done at minute"], rows)


def t_death(d, _):
    rows = []
    for m in (10, 15, 20, 25, 30, 35):
        souls = next(x + (y - x) * (m - a) / (b - a) for (a, x), (b, y) in zip(CURVE[d["hero"]], CURVE[d["hero"]][1:]) if a <= m < b)
        gone, prize = DEAD[m] / 60 * income(d["hero"], souls), 200 + 2000 * min(m, 40) / 40
        rows.append([m, f"{DEAD[m]} s", f"{income(d['hero'], souls):,.0f}", f"{gone:,.0f}", f"about {round(prize, -1):,.0f}", f"about {round(gone + prize, -2):,.0f}"])
    return md(["You die at minute", "Dead for", "Your souls a minute", "You do not earn", "They get", "Gap between you and them"], rows)


def t_example(d, args):
    """The sum for one bullet and one ability, spelled out, for the step in args."""
    t = d["steps"][int(args.strip(": ")) - 1]
    h, s = HERO[d["hero"]], stats(d["hero"], t["own"], t["total"])
    g, up, boons = h["gun"], h["per_level"], s["level"] - 1
    f = fight(d, t)
    crit, (hit, head) = g["crit_bonus_start"], AIM["normal"]
    share = shop("weapon", t["spent"]["weapon"])
    out = [f"After step {t['n']}, {t['name']}: {t['total']:,} souls on the scoreboard. Minus the {START} you start with that is level {s['level']}, so {boons} boons.", "",
           f"- **One bullet:** ({g['bullet_damage']:g} + {boons} boons x {up['base_bullet_damage_from_level']:g}) x (1 + {share:g}% shop + {s['weapon'] - share:g}% items) = {s['plain']:.2f} x {1 + s['weapon'] / 100:.2f} = **{s['bullet']:.1f}**. A headshot does {crit:g} times that, {s['bullet'] * crit:.1f}.",
           f"- **Shots a second:** {g['shots_per_second']:.2f} x (1 + {s['rate']:g}% fire rate from items) = **{s['shots']:.2f}**.",
           f"- **Spirit:** {shop('spirit', t['spent']['spirit']):g} shop + {boons} boons x {up['tech_power']:g} + {s['spirit'] - s['base_spirit']:.0f} items = **{s['spirit']:.0f}**" + (f", and {s['high_spirit']:.0f} more above 65% health." if s["high_spirit"] else "."),
           f"- **Health:** ({h['base']['max_health']:g} + {boons} boons x {up['base_health_from_level']:g}) x (1 + {s['green']:g}% shop) + {s['health']:g} items = **{s['hp']:,.0f}**.",
           f"- **What lands:** {100 * hit:.0f} of 100 bullets hit, {100 * head:.0f} of 100 hits are heads. So an average shot is worth {s['bullet']:.1f} x {hit:g} x (1 + {head:g} x {crit - 1:.2f}) = **{s['bullet'] * hit * (1 + head * (crit - 1)):.1f}** before resists."]
    if d["hero"] == "haze":
        up3 = f.up("Fixation") >= 3
        each, most = .2 + (.11 + .00035 * s["weapon"] if up3 else 0), 80 if f.up("Fixation") >= 2 else 40
        out.append(f"- **Fixation:** 0.2" + (f" + 0.11 + 0.00035 x {s['weapon']:g} weapon damage" if up3 else "") + f" = {each:.3f} for every stack. {most} stacks make **+{most * each:.1f} on every bullet that hits**, against a bullet of {s['bullet']:.1f}. "
                   f"With normal aim one shot brings {hit * (1 + 2 * head):.2f} stacks, so {most} stacks take {most / (hit * (1 + 2 * head)):.0f} shots, or {(most - 15) / (hit * (1 + 2 * head)):.0f} after a dagger with its second upgrade.")
    if d["hero"] == "wraith":
        power = s["spirit"] + s["high_spirit"] + value("Surge of Power", "Imbued Ability Spirit Power") * ("Surge of Power" in t["own"])
        base, per = ability("wraith", "Card Trick", f.up("Card Trick"), "Damage")
        out.append(f"- **One card:** {base:g} + {per:g} x {power:.0f} spirit" + (" (28 of it from Surge of Power, only for the cards)" if "Surge of Power" in t["own"] else "") + f" = **{base + per * power:.0f}**. A Spade does {'2 times' if f.up('Card Trick') >= 3 else '1.6 times'} that. One card is worth {(base + per * power) / (s['bullet'] * hit * (1 + head * (crit - 1))):.0f} average shots.")
        base, per = ability("wraith", "Full Auto", f.up("Full Auto"), "Spirit Damage Per Bullet")
        out.append(f"- **Full Auto:** {base:g} + {per:g} x {s['spirit'] + s['high_spirit']:.0f} spirit = **{base + per * (s['spirit'] + s['high_spirit']):.1f}** on top of every bullet that hits.")
    if d["hero"] == "seven":
        for text, key in (("One shock", "Shock Damage"), ("Every jump to somebody else", "Damage on Jump")):
            base, per = ability("seven", "Power Surge", f.up("Power Surge"), key)
            out.append(f"- **{text}:** {base:g} + {per:g} x {s['spirit'] + s['high_spirit']:.0f} spirit = **{base + per * (s['spirit'] + s['high_spirit']):.0f}**. " + (f"Once for every burst of three, if at least one bullet lands. That is between {100 * hit:.0f}% of bursts (all three hit or miss together) and {100 * (1 - (1 - hit) ** 3):.0f}% (each on its own), the sums take the middle, **{100 * burst(hit):.0f}%** (judgment). So a shock is worth {burst(hit) * (base + per * (s['spirit'] + s['high_spirit'])):.0f} for every burst you fire, the three bullets together {3 * s['bullet'] * hit * (1 + head * (crit - 1)):.0f}." if key == "Shock Damage" else "Up to four of them for every burst."))
    base = f"- **What gets through:** the typical enemy at this moment has {f.hp:,.0f} health, {f.br:.0f}% bullet resist and {f.sr:.0f}% spirit resist. Your resist cuts come off that in points, below zero they add damage."
    return "\n".join(out + [base])


def t_assume(d, _):
    (hit, head), (hit2, head2) = AIM["normal"], AIM["good"]
    return "\n".join([
        f"- **Aim:** {100 * hit:.0f} of 100 bullets hit and {100 * head:.0f} of 100 hits are heads. That is what an average Haze does against heroes. Good aim is her best tenth: {100 * hit2:.0f} and {100 * head2:.0f}. (stats)" + ("" if d["hero"] == "haze" else f" We have no such count for {d['hero'].title()} yet, so the same numbers are used here."),
        "- **The enemy** is a middle one: half of all players have more health, half less. Resists are the average. Counted from the items of 3,600 players in 300 normal games of December 2026. Shields and resists that only work sometimes are left out, so real enemies last longer.",
        "- **Nobody hides, heals, dodges or helps.** You stand in full gun range and never stop shooting. Real kills take much longer: the middle one lasts about 13 seconds, with all breaks and helpers in it. (stats) Use the seconds here to compare your own items and stages, not as a promise.",
        "- **Luck is averaged.** One reload at a bad moment moves a kill time by two to five seconds, that is why some times go up after a good item. Comparisons of items use the average of 6 to 14 seconds.",
        "- **How bonuses add up:** weapon damage from shop and items is one sum, fire rate is one sum. Resists of different items multiply. Cuts to enemy resist multiply with each other, then come off in points, and can go below zero.",
        "- **What is switched on:** effects that start with an ability run from second 0. Burst Fire runs half of the time. Enchanter's Emblem counts, you are above 65% health. Below-half-health effects do not count.",
        "- **What the sums cannot see:** stuns, silences, slows, less healing for the enemy, speed, barriers, and dying before you shoot. An item with a small number here can still be the best one. When sums and matches disagree, the matches decide the order.",
        "- **Money:** all totals are scoreboard souls. Real players carry 500 to 1,500 unspent, so add about a minute.",
        "- None of this was tried out in a match."])


def t_enemy(d, _):
    return md(["Minute"] + list(ENEMY), [["Health"] + [f"{h:,}" for h, _, _ in ENEMY.values()], ["Bullet resist"] + [f"{b}%" for _, b, _ in ENEMY.values()], ["Spirit resist"] + [f"{c}%" for _, _, c in ENEMY.values()]])


def t_bonus(d, _):
    b = RULES["shop_bonus"]
    rows = [[f"{o[0]:,}", f"+{o[1]:g}%", f"+{g[1]:g}%", f"+{p[1]:g}"] for o, g, p in zip(b["weapon"], b["vitality"], b["spirit"], strict=True)]
    return md(["Souls in one colour", "Orange, gun damage", "Green, base health", "Purple, spirit"], [[f"**{c}**" for c in r] if r[0] == f"{JUMP:,}" else r for r in rows])


TABLES = {k[2:]: v for k, v in dict(globals()).items() if k.startswith("t_")}


def fill(text, d):
    """Fill every <!--auto:name arguments--> ... <!--/auto--> block of a page."""
    return re.sub(r"(<!--auto:(\w+)(.*?)-->\n).*?(<!--/auto-->)", lambda m: f"{m[1]}{TABLES[m[2]](d, m[3])}\n{m[4]}", text, flags=re.S)


if __name__ == "__main__":
    near = lambda a, b, off: abs(a - b) <= off * b
    assert [level(s) for s in (600, 3799, 3800, 49199, 49200)] == [1, 7, 8, 35, 36]
    assert shop("weapon", 4799) == 18 and shop("weapon", 4800) == 46
    assert near(cut(10, 10), 19, 1e-9) and near(falloff("haze", 20), 1, .01) and falloff("haze", 99) == .1
    for spirit_, shock, jump in ((35, 31, 37), (75, 46, 59), (130, 66, 90), (190, 88, 122)):       # the table in seven/abilities.md
        for key, want in (("Shock Damage", shock), ("Damage on Jump", jump)):
            base_, per_ = ability("seven", "Power Surge", 2, key)
            assert abs(base_ + per_ * spirit_ - want) < 1, (key, spirit_)
    assert near(80 * (.2 + .11 + .00035 * 100), 27.6, .001)                                       # haze/abilities.md
    import best_builds
    data = {h: best_builds.read(h)[0] for h in CURVE}
    lift = {t["total"]: fight(data["wraith"], t, ult=True).at(2.25) for t in data["wraith"]["steps"]}
    for souls_, want in ((12800, 1330), (16800, 1620), (38800, 2410)):                            # wraith/playing.md, against a bit more resist
        assert near(lift[souls_], want, .25), (souls_, lift[souls_])
    assert all(fight(data[h], data[h]["steps"][-1]).at(10) > fight(data[h], data[h]["steps"][5]).at(10) for h in data)
    print("ok")
