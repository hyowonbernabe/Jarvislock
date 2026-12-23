"""Check the best-build files and draw docs/best-builds.html from them.

    python tools/best_builds.py             check only, also says when a patch made a build outdated
    python tools/best_builds.py --write     also fill in the "Facts" lines and the tables, and rebuild the page
    python tools/best_builds.py --reviewed  after you went through the builds by hand: "checked today, against the newest patch note"

Edit knowledge/heroes/<hero>/best-build.md and best-build-math.md, never what stands between <!--auto:...--> and <!--/auto-->.
The sums come from build_math.py. Standard library only.
"""
import datetime as dt, html, json, re, sys
from pathlib import Path

from build_math import COLOUR, HERO, ITEMS, JUMP, ROOT, RULES, TABLES, bonus, fill, jumps, minute, shop, spent, unit

REVIEW = ROOT / "tools/best_builds_reviewed.json"               # what the builds were last checked against. Written by --reviewed
sys.stdout.reconfigure(encoding="utf8")
HEROES = ("haze", "wraith", "seven")
STAGES = ("Early", "Mid", "Mid-late", "Late")
SLOTS = {"Early": 9, "Mid": 9, "Mid-late": 11, "Late": 12}      # 9, plus one per enemy Walker down. A normal team has about 11 at minute 28
BUTTONS = 4
# the plain "Does" line of every item, from its own page
DOES = {name.strip(): does for page in ("weapon", "vitality", "spirit")
        for name, does in re.findall(r"^### (.+)\n(?:(?!^###? ).*\n)*?- \*\*Does:\*\* (.+)", (ROOT / f"knowledge/items/{page}.md").read_text("utf8"), re.M)}


class Bag:
    """What the player owns while walking through a build."""

    def __init__(self, other=None):
        self.own = list(other.own) if other else []
        self.total = other.total if other else 0

    def buy(self, name):
        item, used = ITEMS[name], []
        if name in self.own:
            raise ValueError(f"{name} is bought twice")
        for part in item["builds_from"]:
            if part in self.own:
                used.append(part)
                self.own.remove(part)
        price = item["cost"] - sum(ITEMS[p]["cost"] for p in used)
        self.own.append(name)
        self.total += price
        return price, used

    def sell(self, name):
        if name not in self.own:
            raise ValueError(f"sells {name}, which is not owned at that point")
        self.own.remove(name)
        self.total -= ITEMS[name]["cost"] // 2

    def spent(self, slot):
        return spent(self.own, slot)

    def problems(self, stage):
        if len(self.own) > SLOTS[stage]:
            yield f"{len(self.own)} items, but only {SLOTS[stage]} slots in stage {stage}"
        buttons = [n for n in self.own if ITEMS[n]["active"]]
        if len(buttons) > BUTTONS:
            yield f"{len(buttons)} items with a button: {', '.join(buttons)}"


def names(cell):
    """Item names in a table cell or a line, in order. Anything that is not an item is returned as unknown."""
    parts = [re.sub(r"\*|`|\(.*?\)", "", p).strip(" .") for p in cell.split(",")]
    return [p for p in parts if p]


def sections(text, level):
    """[(heading, body)] for one heading level."""
    parts = re.split(rf"^{'#' * level} (.+)$", text, flags=re.M)
    return list(zip(parts[1::2], parts[2::2]))


def table(body):
    rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in body.splitlines() if l.lstrip().startswith("|")]
    return rows[0], rows[2:]


def read(hero):
    """Walk one file. Returns the data for the page, the text with fresh Facts lines, and what is wrong."""
    path = ROOT / f"knowledge/heroes/{hero}/best-build.md"
    text, wrong, bag, steps = path.read_text("utf8"), [], Bag(), []
    top = dict(sections(text, 2))
    order = top.get("Every item in order", "")
    after = {}                                                        # bag after each step, for the branches
    for stage, body in sections(order, 3):
        if stage not in STAGES:
            wrong.append(f"unknown stage: {stage}")
            continue
        for head, block in sections(body, 4):
            number, name = head.split(". ", 1)
            where = f"{number}. {name}"
            if name not in ITEMS:
                wrong.append(f"{where}: not a normal shop item")
                continue
            fields = dict(re.findall(r"^- \*\*(.+?):\*\* (.+)$", block, re.M))
            if int(number) != len(steps) + 1:
                wrong.append(f"{where}: number should be {len(steps) + 1}")
            try:
                sold = [s for s in names(fields.get("Sells", "")) if s in ITEMS]
                for s in sold:
                    bag.sell(s)
                price, used = bag.buy(name)
            except ValueError as e:
                wrong.append(f"{where}: {e}")
                continue
            wrong += [f"{where}: {p}" for p in bag.problems(stage)]
            item = ITEMS[name]
            later = [n for n, i in ITEMS.items() if name in i["builds_from"]]
            facts = [f"{price:,} souls" + (f" more (full price {item['cost']:,}, uses up {' and '.join(used)})" if used else ""),
                     f"total {bag.total:,} at about minute {minute(hero, bag.total)}", COLOUR[item["slot"]],
                     f"{len(bag.own)} slot{'s' * (len(bag.own) > 1)} used",
                     f"{COLOUR[item['slot']]} now {bag.spent(item['slot']):,}: {bonus(item['slot'], bag.spent(item['slot']))}"]
            facts.append("grows into " + " or ".join(later) if later else "does not grow into anything")
            facts = ", ".join(facts[:4]) + ". " + facts[4][0].upper() + facts[4][1:] + ". " + facts[5][0].upper() + facts[5][1:] + "."
            text = re.sub(rf"(^#### {re.escape(head)}\n(?:(?!^#).*\n)*?- \*\*Facts:\*\*).*$", lambda m: f"{m[1]} {facts}", text, count=1, flags=re.M)
            if fields.get("Facts") != facts:
                wrong.append(f"{where}: Facts line is out of date, run with --write")
            for need in ("What", "Why here", "Why now", "Skip when", "Instead", "Sell it"):
                if need not in fields:
                    wrong.append(f"{where}: no '{need}' line")
            steps.append(dict(n=len(steps) + 1, name=name, stage=stage, price=price, total=bag.total, slot=item["slot"],
                              used=used, sold=sold, slots=len(bag.own), button=item["active"], fields=fields,
                              own=list(bag.own), spent={s: bag.spent(s) for s in COLOUR}))
            after[len(steps)] = Bag(bag)

    routes = []
    for head, body in sections(top.get("Routes", ""), 3):
        m = re.search(r"after step (\d+)", head)
        if not m or int(m[1]) not in after:
            continue
        _, rows = table(body)
        branches = []
        for branch, when, buy, then in (r[:4] for r in rows):
            b, chain, pending = Bag(after[int(m[1])]), [], []
            for token in names(buy):
                sell = token.startswith("sell ")
                n = token.removeprefix("sell ")
                if n not in ITEMS:
                    wrong.append(f"route {head} / {branch}: not a normal shop item: {n}")
                    continue
                try:
                    if sell:
                        b.sell(n)
                        pending.append(n)
                    else:
                        price, _ = b.buy(n)
                        chain.append(dict(name=n, price=price, total=b.total, slot=ITEMS[n]["slot"], sold=pending))
                        pending = []
                except ValueError as e:
                    wrong.append(f"route {head} / {branch}: {e}")
            wrong += [f"route {head} / {branch}: {p}" for p in b.problems("Late" if b.total > 40000 else "Mid-late")]
            branches.append(dict(name=branch, when=when, buy=chain, then=then, spent={s: b.spent(s) for s in COLOUR}))
        routes.append(dict(title=re.sub(r"\s*\(after step \d+\)", "", head), after=int(m[1]), stage=steps[int(m[1]) - 1]["stage"], branches=branches))

    for t in ("Optional items",):
        if t in top:
            _, rows = table(top[t])
            wrong += [f"{t}: not a normal shop item: {r[0]}" for r in rows if r[0] not in ITEMS]
    line = re.search(r"`([^`]+)`", top.get("The whole build in one line", ""))
    if line and [p.strip() for p in line[1].split(">")] != [s["name"] for s in steps]:
        wrong.append("the one line build does not match the item list")
    if "Stages" in top:
        _, rows = table(top["Stages"])
        ends = {s: max((x["total"] for x in steps if x["stage"] == s), default=0) for s in STAGES}
        for r in rows:
            nums = [int(n.replace(",", "")) for n in re.findall(r"\d[\d,]*", r[1])]
            if r[0] in ends and nums and nums[-1] != ends[r[0]] and r[0] != "Late":
                wrong.append(f"Stages table: {r[0]} ends at {nums[-1]:,}, but the items end at {ends[r[0]]:,}")
    copied = [r[1] for r in copy_list(top) if r[0][:1].isdigit()]
    if copied != [t["name"] for t in steps]:
        wrong.append(f"Copy into the game: the numbered groups are not the item list, first difference: {next((a or b for a, b in zip([*copied, None], [*(t['name'] for t in steps), None]) if a != b), 'length')}")
    wrong += [f"Copy into the game: not a normal shop item: {r[1]}" for r in copy_list(top) if r[1] not in ITEMS]
    wrong += [f"missing section: {s}" for s in ("Quick", "Stages", "Routes", "Optional items", "Ability order", "Power curve", "Farm plan",
                                                "Game plan", "Heroes that counter you", "Heroes you counter", "Common mistakes", "Colours", "Copy into the game", "What would make this outdated",
                                                "What to change in the main build", "Sources") if s not in top]
    return dict(hero=hero, steps=steps, routes=routes, top=top, text=text, path=path, math=path.with_name("best-build-math.md")), wrong


def copy_list(top):
    """[(group, item, note)] of the list to copy into the game."""
    return table(top["Copy into the game"])[1] if "Copy into the game" in top else []


# ---- is it still up to date? ----

def patches():
    """{date: (title, changes balance, Valve's post)} of every patch page."""
    out = {}
    for f in sorted((ROOT / "knowledge/patches").glob("20*.md")):
        t = f.read_text("utf8")
        out[f.stem] = (re.match(r"# [\d-]+: (.+)", t)[1], "normal and ranked matches: yes" in t, re.search(r"https://store\.steampowered\.com/news/[^)\s]+", t)[0])
    return out


def leans(d):
    """Every price and value a build rests on: {what: value}."""
    names = [t["name"] for t in d["steps"]] + [b["name"] for r in d["routes"] for w in r["branches"] for b in w["buy"]]
    names += [r[0] for r in table(d["top"]["Optional items"])[1] if r[0] in ITEMS]
    closes = re.findall(r"<!--auto:close \d+: (.+?)-->", d["math"].read_text("utf8"))       # what the build was compared with and turned down
    names += [part.split("=")[0].strip() for c in closes for part in c.split("|")]
    out = {f"level souls": str(RULES["levels"]), **{f"shop bonus {COLOUR[k]}": str(v) for k, v in RULES["shop_bonus"].items()}}
    for n in dict.fromkeys(names):
        out |= {f"{n}, price": ITEMS[n]["cost"], f"{n}, made from": ", ".join(ITEMS[n]["builds_from"]), **{f"{n}, {k}": v for k, v in ITEMS[n]["stats"].items()}}
    h = HERO[d["hero"]]
    out |= {f"{h['name']}, {k}": h["gun"][k] for k in ("bullet_damage", "shots_per_second", "clip_size", "reload_duration", "crit_bonus_start", "damage_falloff_start_range", "damage_falloff_end_range")}
    out |= {f"{h['name']}, health": h["base"]["max_health"], **{f"{h['name']}, per level {k}": v for k, v in h["per_level"].items()}}
    for a in h["abilities"]:
        out |= {f"{a['name']}, {k}": v for k, v in a["stats"].items()}
        out |= {f"{a['name']} T{t}": ", ".join(a[f"t{t}"]["changes"]) for t in (1, 2, 3)}
    return out


def outdated(d):
    """What changed since the build was last checked by hand."""
    seen = json.loads(REVIEW.read_text("utf8")) if REVIEW.exists() else {"patch": "", "values": {}}
    old, new = seen["values"].get(d["hero"], {}), leans(d)
    used = {k.split(", ")[0] for k in new}                             # an item that was taken out of the pages is not a change in the game
    out = [f"balance patch {k}, {title}, came after the last check" for k, (title, balance, _) in patches().items() if balance and k > seen["patch"]]
    return out + [f"{k}: was {old.get(k, 'not there')}, now {new.get(k, 'gone')}" for k in {**old, **new} if old.get(k) != new.get(k) and k.split(", ")[0] in used]


def review(data):
    seen = json.loads(REVIEW.read_text("utf8")) if REVIEW.exists() else {"game_build": 0, "big_patch": ""}
    meta = json.loads((ROOT / "data/meta.json").read_text("utf8"))
    seen |= {"checked": dt.date.today().isoformat(), "patch": max(patches()), "balance_patch": max(k for k, v in patches().items() if v[1]),
             "stats": [meta["stats_from"], meta["stats_to"]], "values": {d["hero"]: leans(d) for d in data}}
    REVIEW.write_text(json.dumps(seen, ensure_ascii=False, indent=1) + "\n", "utf8", newline="\n")


def day(iso):
    d = dt.date.fromisoformat(iso)
    return f"{d.day} {d:%B %Y}"


def t_stamp(d, _, *more):
    seen, p = json.loads(REVIEW.read_text("utf8")), patches()
    link = lambda k: f"[{day(k)}, {p[k][0]}](../../patches/{k}.md) ([Valve's post]({p[k][2]}))"
    old = [w for x in (d, *more) for w in outdated(x)]
    return "\n".join([f"- **Checked:** {day(seen['checked'])}, game build {seen['game_build']}" + (f". **OUTDATED since then, {len(old)} things changed:** {'; '.join(old[:5])}" if old else ". No price or value behind it has changed since."),
                      f"- **Newest patch note read:** {link(seen['patch'])}" + ("" if p[seen["patch"]][1] else ". No balance change for normal matches."),
                      f"- **Last balance patch:** {link(seen['balance_patch'])}. **Last big one:** {link(seen['big_patch'])}.",
                      f"- **Win rates and tests:** normal and ranked games, {day(seen['stats'][0])} to {day(seen['stats'][1])}, after all of these balance patches."])


def t_leans(d, _):
    short = lambda stats: ", ".join(f"{k.split(' [')[0]} {str(v).replace(' (conditional)', '').replace(' x spirit power', ' per spirit').replace('scales ', '+')}" for k, v in list(stats.items())[:6])
    h, rows = HERO[d["hero"]], []
    g, up = h["gun"], h["per_level"]
    rows.append([h["name"], "", f"bullet {g['bullet_damage']:g}, {g['shots_per_second']:.2f} shots a second, magazine {g['clip_size']:g}, reload {g['reload_duration']:.2f}s, health {h['base']['max_health']:g}. "
                 f"Every level: +{up['base_bullet_damage_from_level']:g} bullet, +{up['base_health_from_level']:g} health, +{up['tech_power']:g} spirit"])
    rows += [[a["name"], "", short(a["stats"]) + ". " + ". ".join(f"T{t}: {', '.join(a[f't{t}']['changes'][:3])}" for t in (1, 2, 3))] for a in h["abilities"]]
    rows += [[t["name"], f"{ITEMS[t['name']]['cost']:,}", short(ITEMS[t["name"]]["stats"])] for t in d["steps"]]
    return re.sub(r" \[\w+\]|(?<=[a-z])(?=[A-Z])", lambda m: "" if m[0] else " ", "\n".join("| " + " | ".join(r) + " |" for r in [["Rests on", "Price", "Values when it was checked"], ["---"] * 3, *rows]))


TABLES |= {"stamp": t_stamp, "leans": t_leans}


# ---- the page ----

def inline(t):
    t = html.escape(t, quote=False).replace("&amp;#124;", "|")
    t = re.sub(r"\[(.+?)\]\((.+?)\)", lambda m: f'<a href="{m[2]}">{m[1]}</a>' if m[2].startswith("http") else m[1], t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    return re.sub(r"`(.+?)`", r"<code>\1</code>", t)


def markdown(text):
    """The small part of Markdown these files use: headings, lists, tables, paragraphs."""
    out, lines, i = [], re.sub(r"<!--.*?-->\n?", "", text).strip().splitlines(), 0
    while i < len(lines):
        l = lines[i]
        if l.startswith("|"):
            j = i
            while j < len(lines) and lines[j].startswith("|"):
                j += 1
            head, rows = table("\n".join(lines[i:j]))
            cells = lambda tag, r: "<tr>" + "".join(f"<{tag}>{inline(c)}</{tag}>" for c in r) + "</tr>"
            out.append(f'<div class="scroll" tabindex="0"><table><thead>{cells("th", head)}</thead><tbody>{"".join(cells("td", r) for r in rows)}</tbody></table></div>')
            i = j
        elif m := re.match(r"(#+) (.+)", l):
            out.append(f"<h{len(m[1])}>{inline(m[2])}</h{len(m[1])}>")
            i += 1
        elif m := re.match(r"(- |\d+\. )", l):
            tag, mark = ("ul", r"- ") if m[1] == "- " else ("ol", r"\d+\. ")
            out.append(f"<{tag}>")
            while i < len(lines) and re.match(mark, lines[i]):
                out.append(f"<li>{inline(re.sub('^' + mark, '', lines[i]))}</li>")
                i += 1
            out.append(f"</{tag}>")
        else:
            if l.strip():
                out.append(f"<p>{inline(l)}</p>")
            i += 1
    return "\n".join(out)


def draw(d):
    """One hero: map, panel, and the rest of the file folded underneath."""
    h, steps, routes, top = d["hero"], d["steps"], d["routes"], d["top"]
    ways = []
    for r in routes:
        for b in r["branches"]:
            if b["buy"]:
                m = re.search(r"step (\d+)", b["then"])
                ways.append(dict(b, start=r["after"], end=int(m[1]) if m else None, title=r["title"]))
    # columns: every branch must fit between the stop where it leaves and the stop where it returns
    gap = [112] * len(steps)
    for w in ways:
        if w["end"] and w["end"] > w["start"]:
            span, need = range(w["start"], w["end"]), len(w["buy"]) * 108
            lack = need - sum(gap[k] for k in span)
            for k in span:
                gap[k] += max(0, lack) / len(span)
    x = [70]
    for g in gap[1:]:
        x.append(x[-1] + g)
    X = lambda n: x[n - 1]
    rows = []                                                         # rows of branch lines, shortest on top
    for w in sorted(ways, key=lambda w: (len(w["buy"]), w["start"])):
        a, many, n = X(w["start"]), len(w["buy"]), w["start"]
        if n + many <= len(x) and (not w["end"] or n + many <= w["end"]):     # in the middle between two stops, so no line runs through a name
            w["x"] = [(x[n - 1 + k] + x[n + k]) / 2 for k in range(many)]
        else:
            wide = (X(w["end"]) - a) / many if w["end"] else 112
            w["x"] = [a + wide * (k + .5) for k in range(many)]
        w["to"] = X(w["end"]) if w["end"] else w["x"][-1] + 30
        w["row"] = next(k for k in range(99) if all(w["to"] <= X(o["start"]) or a >= o["to"] for o in rows if o["row"] == k))
        rows.append(w)
    y0, step_y = 200, 108
    deep = 1 + max((w["row"] for w in ways), default=-1)
    options = table(top["Optional items"])[1] if "Optional items" in top else []
    y_opt = y0 + 50 + deep * step_y
    y_pow = y_opt + 150
    height, width = y_pow + 110, max([x[-1] + 90] + [w["to"] + 40 for w in ways])

    edges, zones = [0], []
    for s in STAGES:
        mine = [t for t in steps if t["stage"] == s]
        if not mine:
            continue
        last = mine[-1]["n"]
        edges.append(width if last == len(steps) else (X(last) + X(last + 1)) / 2)
        zones.append((s, edges[-2], edges[-1]))
    info = {r[0]: r for r in table(top["Stages"])[1]} if "Stages" in top else {}
    o, panel = [], []

    def article(key, title, facts, fields):
        body = "".join(f"<div><dt>{html.escape(k)}</dt><dd>{inline(v)}</dd></div>" for k, v in fields if v)
        panel.append(f'<article id="{key}" hidden><h3>{html.escape(title)}</h3><p class="facts">{inline(facts)}</p><dl>{body}</dl></article>')

    for s, a, b in zones:
        r = info.get(s, ["", "", ""])
        o.append(f'<div class="zone" style="left:{a:.0f}px;width:{b - a:.0f}px"><b>{s}</b><span>{html.escape(r[1])} souls</span><span>minute {html.escape(r[2])}</span></div>')
    lines = []
    for w in ways:
        a, y, end = X(w["start"]), y0 + 78 + w["row"] * step_y, w["to"]
        back = f"H{end - 16:.0f}L{end:.0f} {y - 16}V{y0}" if w["end"] else f"H{end:.0f}M{end:.0f} {y - 9}V{y + 9}"
        lines.append(f'<path d="M{a:.0f} {y0}V{y - 16}L{a + 16:.0f} {y}{back}"/>')
    o.append(f'<svg width="{width:.0f}" height="{height}" aria-hidden="true" fill="none"><g stroke="var(--branch)" stroke-width="5" stroke-linejoin="round">{"".join(lines)}</g>'
             f'<path stroke="var(--line)" stroke-width="10" d="M{x[0]:.0f} {y0}H{x[-1]:.0f}"/></svg>')
    dot = '<span class="dot"></span>'
    jump = {t["n"]: COLOUR[s] for s, t in jumps(d).items() if t}
    for t in steps:
        key, f = f"{h}-{t['n']}", t["fields"]
        sold = "".join(f'<span class="num">sell {html.escape(n)}</span>' for n in t["sold"])
        o.append(f'<button type="button" class="stop main {t["slot"]}" data-show="{key}" style="left:{X(t["n"]):.0f}px;bottom:{height - y0 - 15}px">'
                 f'{sold}<span class="name">{html.escape(t["name"])}</span><span class="num">{t["price"]:,}</span><span class="num">total {t["total"]:,}</span>{f'<span class="num jump">{jump[t["n"]]} at {JUMP:,}</span>' if t["n"] in jump else ""}{dot}</button>')
        colours = ", ".join(f"{c} {t['spent'][s]:,} (+{shop(s, t['spent'][s]):g}{unit(s)})" for s, c in COLOUR.items())
        article(key, f"{t['n']}. {t['name']}", f.get("Facts", ""), [(k, v) for k, v in f.items() if k != "Facts"] + [("All three colours", colours + (f". **The big jump at 4,800 for {jump[t['n']]}.**" if t["n"] in jump else ""))])
    for k, w in enumerate(ways):
        key, y = f"{h}-way{k}", y0 + 78 + w["row"] * step_y
        o.append(f'<button type="button" class="way" data-show="{key}" style="left:{X(w["start"]) + 14:.0f}px;top:{y - 36}px">{html.escape(w["name"])}</button>')
        article(key, w["name"], w["title"], [("Take it when", w["when"]), ("Buy", ", then ".join("".join(f"sell {q}, " for q in b["sold"]) + f"{b['name']} ({b['total']:,})" for b in w["buy"])), ("Joins again", w["then"])]
                + [(b["name"], DOES.get(b["name"], "")) for b in w["buy"]])
        for b, bx in zip(w["buy"], w["x"]):
            o.append(f'<button type="button" class="stop side {b["slot"]}" data-show="{key}" style="left:{bx:.0f}px;top:{y - 11}px">{dot}'
                     f'<span class="name">{html.escape(b["name"])}</span><span class="num">{b["total"]:,}</span></button>')
    for s, a, b in zones:
        mine = [r for r in options if s in [p.strip() for p in r[1].split(",")] and r[0] in ITEMS]
        if mine:
            o.append(f'<div class="options" style="left:{a:.0f}px;width:{b - a:.0f}px;top:{y_opt}px"><p>If the game asks for it</p>')
            for r in mine:
                key = f"{h}-opt-{re.sub(r'[^a-z]+', '-', (s + ' ' + r[0]).lower())}"
                o.append(f'<button type="button" class="chip {ITEMS[r[0]]["slot"]}" data-show="{key}">{html.escape(r[0])}</button>')
                article(key, r[0], f"Optional, {ITEMS[r[0]]['cost']:,} souls, {COLOUR[ITEMS[r[0]]['slot']]}.", [("What", DOES.get(r[0], "")), ("Take it when", r[2]), ("Instead of", r[3])])
            o.append("</div>")

    def at(souls):                                                    # place on the line for a number of souls
        pts = [(0, 0)] + [(t["total"], X(t["n"])) for t in steps]
        for (s1, x1), (s2, x2) in zip(pts, pts[1:]):
            if souls <= s2:
                return x1 + (x2 - x1) * (souls - s1) / max(1, s2 - s1)
        return width
    if "Power curve" in top:
        rows_ = [r for r in table(top["Power curve"])[1]]
        starts = [int(re.search(r"\d[\d,]*", r[0])[0].replace(",", "")) for r in rows_]
        xs = [at(v) for v in starts] + [width]
        size = {"Weak": 26, "Growing": 42, "Strong": 62, "Peak": 84, "Holding": 62, "Fading": 42}
        o.append(f'<div class="power" style="left:0;top:{y_pow}px;height:100px;width:{width:.0f}px">' + "".join(
            f'<div style="width:{b - a:.0f}px;height:{size.get(r[2], 42)}px"><strong>{html.escape(r[2])}</strong></div>' for r, a, b in zip(rows_, xs, xs[1:])) + "</div>")
    lead = re.search(r"^- \*\*In one breath:\*\* (.+)$", top.get("Quick", ""), re.M)
    skip = ("The whole build in one line", "Every item in order")
    fold = lambda parts: "".join(f"<details{' open' if k == 'Quick' else ''}><summary>{html.escape(k)}</summary><div class=\"text\">{markdown(v)}</div></details>" for k, v in parts if k not in skip)
    rest = fold(top.items()) + "<h3>The math</h3>" + fold(sections(d["math"].read_text("utf8"), 2))
    quick = dict(re.findall(r"\*\*(.+?):\*\* (.+?)(?= \*\*[^*]+:\*\*|$)", top["Quick"], re.M))
    who = lambda k: ", ".join([r[0] for r in table(re.search(r"(?:^\|.*\n?)+", top[k], re.M)[0])[1]][:5])       # its first table
    glance = [("Peak", quick["Peak"]), ("Weak", quick["Weak"]), ("Start farming", quick["Start farming"]), ("Fight with the team", quick.get("Start grouping") or quick["Start fighting with the team"]),
              ("Ability points", quick["Points"]), ("Colours at 4,800", ", ".join(f"{COLOUR[s]} with {t['name']} at {t['total']:,}, minute {minute(h, t['total'])}" if t else f"{COLOUR[s]} never" for s, t in sorted(jumps(d).items(), key=lambda x: x[1]["total"] if x[1] else 9e9))),
              ("Hard for you", who("Heroes that counter you")), ("Good for you", who("Heroes you counter"))]
    glance = "".join(f"<div><dt>{k}</dt><dd>{inline(v[0].upper() + v[1:])}</dd></div>" for k, v in glance)
    return (f'<section class="hero" id="{h}"><h2>{h.title()}</h2><p class="lead">{inline(lead[1]) if lead else ""}</p><dl class="glance">{glance}</dl>'
            f'<p class="hint">The line goes on to the right. Scroll sideways, or press a stop and use the arrow keys.</p>'
            f'<div class="plan"><div class="map" tabindex="0" role="group" aria-label="{h.title()} build, left to right"><div class="board" style="width:{width:.0f}px;height:{height}px">{"".join(o)}</div></div>'
            f'<div class="panel" aria-live="polite">{"".join(panel)}</div></div><div class="more">{rest}</div></section>')


def look(write=False):
    """[(data, what is wrong, what changed since the last check by hand)] per hero. Wrong includes tables or a page that need --write."""
    out = []
    for hero in HEROES:
        d, wrong = read(hero)
        for path, text in ((d["path"], d["text"]), (d["math"], d["math"].read_text("utf8"))):
            text = fill(text, d)
            if text != path.read_text("utf8"):
                if write:
                    path.write_text(text, "utf8", newline="\n")
                else:
                    wrong.append(f"{path.name}: tables are out of date, run python tools/best_builds.py --write")
        if write:
            d, wrong = read(hero)
        out.append((d, wrong, outdated(d)))
    page, target = whole_page([d for d, _, _ in out]), ROOT / "docs/best-builds.html"
    if write:
        target.write_text(page, "utf8", newline="\n")
    elif not target.exists() or target.read_text("utf8") != page:
        out[0][1].append("docs/best-builds.html is out of date, run python tools/best_builds.py --write")
    return out


def whole_page(data):
    seen = json.loads(REVIEW.read_text("utf8"))
    page = (ROOT / "tools/best_builds_page.html").read_text("utf8")
    for mark, text in {"NAV": "".join(f'<a href="#{h}">{h.title()}</a>' for h in HEROES), "HEROES": "\n".join(map(draw, data)),
                       "STAMP": markdown(t_stamp(data[0], "", *data[1:])), "CHECKED": seen["checked"]}.items():
        page = page.replace(f"<!--{mark}-->", text)
    return page


def main():
    if "--reviewed" in sys.argv:
        review([read(h)[0] for h in HEROES])
    result = look("--write" in sys.argv or "--reviewed" in sys.argv)
    for d, wrong, old in result:
        print(f"{d['hero']}: {len(d['steps'])} items, {d['steps'][-1]['total']:,} souls, {len(wrong)} problems" + (f", OUTDATED: {len(old)} changes since the last check" if old else ""))
        print("".join(f"  {w}\n" for w in wrong + old), end="")
    sys.exit(any(wrong for _, wrong, _ in result))


if __name__ == "__main__":
    main()
