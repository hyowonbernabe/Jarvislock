"""Check the best-build files and draw docs/best-builds.html from them.

    python tools/best_builds.py             check only, also says when a patch made a build outdated
    python tools/best_builds.py --write     also fill in the "Facts" lines and the tables, and rebuild the page
    python tools/best_builds.py --reviewed  after you went through the builds by hand: "checked today, against the newest patch note"

Edit knowledge/heroes/<hero>/best-build.md and best-build-math.md, never what stands between <!--auto:...--> and <!--/auto-->.
The sums come from build_math.py. Standard library only.
"""
import base64, datetime as dt, html, json, re, sys
from pathlib import Path

from build_math import GROUP, HERO, ITEMS, JUMP, ROOT, RULES, TABLES, bonus, fill, jumps, minute, shop, spent, unit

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
                     f"total {bag.total:,} at about minute {minute(hero, bag.total)}", item["slot"],
                     f"{len(bag.own)} slot{'s' * (len(bag.own) > 1)} used",
                     f"{item['slot']} now {bag.spent(item['slot']):,}: {bonus(item['slot'], bag.spent(item['slot']))}"]
            facts.append("grows into " + " or ".join(later) if later else "does not grow into anything")
            facts = ", ".join(facts[:4]) + ". " + facts[4][0].upper() + facts[4][1:] + ". " + facts[5][0].upper() + facts[5][1:] + "."
            text = re.sub(rf"(^#### {re.escape(head)}\n(?:(?!^#).*\n)*?- \*\*Facts:\*\*).*$", lambda m: f"{m[1]} {facts}", text, count=1, flags=re.M)
            if fields.get("Facts") != facts:
                wrong.append(f"{where}: Facts line is out of date, run with --write")
            for need in ("Logic", "What", "Why here", "Why now", "Skip when", "Instead", "Sell it"):
                if need not in fields:
                    wrong.append(f"{where}: no '{need}' line")
            steps.append(dict(n=len(steps) + 1, name=name, stage=stage, price=price, total=bag.total, slot=item["slot"],
                              used=used, sold=sold, slots=len(bag.own), button=item["active"], fields=fields,
                              own=list(bag.own), spent={s: bag.spent(s) for s in GROUP}))
            after[len(steps)] = Bag(bag)

    routes = []
    for head, body in sections(top.get("Routes", ""), 3):
        m = re.search(r"after step (\d+)", head)
        if not m or int(m[1]) not in after:
            continue
        _, rows = table(body)
        branches = []
        for branch, when, buy, then, short, also, why in rows:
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
            branches.append(dict(name=branch, when=when, buy=chain, then=then, short=short, also=also, why=why, spent={s: b.spent(s) for s in GROUP}))
            if chain:
                w = swap(steps, int(m[1]), branches[-1])
                if w["go"] and w["go"]["name"] in b.own:
                    wrong.append(f"route {head} / {branch}: goes on with {w['go']['name']}, which is already bought")
                if w["changed"] and not also:
                    wrong.append(f"route {head} / {branch}: changes step {', '.join(map(str, w['changed']))}, so 'Also' must say how")
                if not why:
                    wrong.append(f"route {head} / {branch}: no 'Why'")
        if branches[0]["buy"] or not branches[0]["short"]:
            wrong.append(f"route {head}: the first row must be the normal answer, with an empty Buy cell")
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
                                                "Game plan", "Heroes that counter you", "Heroes you counter", "Common mistakes", "Thresholds", "Copy into the game", "What would make this outdated",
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
    out = {f"level souls": str(RULES["levels"]), **{f"shop bonus {k}": str(v) for k, v in RULES["shop_bonus"].items()}}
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


def swap(steps, after, b):
    """What a branch does to the main line: which later steps it changes, and the step where you go on (None: the end)."""
    bought = [x["name"] for x in b["buy"]]
    m = re.search(r"step (\d+)", b["then"])
    end = int(m[1]) if m else len(steps) + 1
    left_out = [t for t in steps[after:end - 1] if t["name"] not in bought]
    # later steps that no longer fit: already bought, or they upgrade or sell something this branch leaves out
    changed = [t["n"] for t in steps[end - 1:] if t["name"] in bought or {x["name"] for x in left_out} & {*t["used"], *t["sold"]}]
    return dict(changed=changed, go=steps[end - 1] if end <= len(steps) else None)


def slug(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def icon(kind, name, label=""):
    """A picture from assets/game/. icons() puts each one on the page once."""
    said = f'role="img" aria-label="{html.escape(label)}" title="{html.escape(label)}"' if label else 'aria-hidden="true"'
    return f'<i class="{kind} {kind}-{slug(name)}" {said}></i>'


def icons(page):
    css, gone = [], []
    for kind, key in sorted(set(re.findall(r'<i class="(\w+) (\w+-[\w-]+)"', page))):
        file = next((ROOT / "assets/game").glob(f"{key}.*"), None)
        if not file:
            gone.append(f"no picture assets/game/{key}.webp. data/raw/items.json and heroes.json say where to download it")
            continue
        data = f"url(data:image/{'svg+xml' if file.suffix == '.svg' else 'webp'};base64,{base64.b64encode(file.read_bytes()).decode()})"
        css.append(f".{key}{{--i:{data}}}")
    return "\n".join(css), gone


def heads(cell):
    """Hero names, separated by commas, as pictures. "not Victor" says so in words. Numbers in brackets are dropped."""
    out = []
    for n in names(cell):
        who = n.removeprefix("not ")
        out.append(icon("hero", who, n) if who == n else f'<span class="not">not against {icon("hero", who, who)}</span>')
    return f'<span class="heads">{"".join(out)}</span>' if out else ""


def draw(d):
    """One hero: one line of numbered steps, each with its reason. A question stands in the line where the build can split."""
    h, steps, top = d["hero"], d["steps"], d["top"]
    main, cards = {t["name"]: t for t in steps}, {}
    esc = html.escape
    full = {t["n"]: s for s, t in jumps(d).items() if t}

    def named(text):
        """Never a bare number: "step 6" gets the name of the item."""
        text = re.sub(r"\b[Ss]tep (\d+)\b", lambda m: f"{m[0]} ({steps[int(m[1]) - 1]['name']})" if int(m[1]) <= len(steps) else m[0], text)
        return inline(text[:1].upper() + text[1:])

    def card(name):
        """The sheet that opens when you press an item. Returns its id."""
        key, f = f"{h}-{slug(name)}-more", main[name]["fields"] if name in main else {"What": DOES.get(name, "")}
        rows = lambda *keys: "".join(f"<dt>{word}</dt><dd>{named(f[k])}</dd>" for k, word in keys if f.get(k))
        numbers = rows(("Why here", "Why this item"), ("Why now", "Why now"), ("Facts", "Souls"))
        cards[key] = (f'<div popover id="{key}" role="dialog" aria-label="{esc(name)}" class="{ITEMS[name]["slot"]}"><button type="button" class="close" popovertarget="{key}">Close</button>{icon("item", name)}<h3>{esc(name)}</h3>'
                      f'<dl>{rows(("What", "What it does"), ("Button", "Button"), ("Skip when", "Skip it when"), ("Instead", "Buy instead"), ("Sell it", "Sell it"))}</dl>'
                      + (f"<details><summary>Numbers and tests</summary><dl>{numbers}</dl></details>" if numbers else "") + "</div>")
        return key

    def mini(name, step=""):
        n = f"<b>{step}</b>" if step else ""
        return f'<button type="button" class="mini {ITEMS[name]["slot"]}" popovertarget="{card(name)}">{icon("item", name)}{n}<span>{esc(name)}</span></button>'

    def answer(short, buys, why="", also=""):
        said, _, who = short.partition(": ")
        return (f'<li><p class="said">{esc(said)}{"" if why else " <small>(usual answer)</small>"}{heads(who)}</p><div class="buys">{" <span>then</span> ".join(buys)}</div>'
                + (f'<p class="why">{named(why)}.{f" <strong>{named(also)}.</strong>" if also else ""}</p>' if why else "") + "</li>")

    asks = {}
    for r in d["routes"]:
        rows = []
        for b in r["branches"]:
            if not b["buy"]:
                rows.append(answer(b["short"], [mini(steps[r["after"]]["name"], r["after"] + 1)]))
                continue
            go = swap(steps, r["after"], b)["go"]
            buys = [(f'<span class="sell">sell {esc(", ".join(x["sold"]))}, buy</span> ' if x["sold"] else "") + mini(x["name"], main[x["name"]]["n"] if x["name"] in main else "") for x in b["buy"]]
            rows.append(answer(b["short"], buys + [mini(go["name"], go["n"]) if go else '<span class="end">you are done</span>'], b["why"], b["also"]))
        asks[r["after"] + 1] = (f'<li class="ask"><b aria-hidden="true">?</b><div><h4>Before you buy {esc(steps[r["after"]]["name"])}: {esc(r["title"][:1].lower() + r["title"][1:])}</h4>'
                                f'<div class="cols"><span>Your answer</span><span>Buy, in this order</span></div><ul>{"".join(rows)}</ul></div></li>')

    info, line = {r[0]: r for r in table(top["Stages"])[1]}, []
    for stage in STAGES:
        rows = []
        for t in (t for t in steps if t["stage"] == stage):
            n, s = t["n"], t["slot"]
            tags = [f'<span>Made from {icon("item", x)} {esc(x)}</span>' for x in t["used"]] + [f'<span>Sell {icon("item", x)} {esc(x)} for it</span>' for x in t["sold"]]
            if n in full:
                g = full[n]
                tags.append(f'<span class="full {g}">{icon("sym", g)} {g.title()} threshold reached, free bonus is now {gift(g, t["spent"][g])}</span>')
            rows.append(asks.get(n, "") + f'<li id="{h}-{n}" class="step {s}"><b>{n}</b><button type="button" popovertarget="{card(t["name"])}" aria-label="{esc(t["name"])}, what it does">{icon("item", t["name"])}</button>'
                        f'<div class="what"><h4>{esc(t["name"])} <span class="price">{icon("sym", "souls")}{t["price"]:,}</span></h4><p>{named(t["fields"]["Logic"])}</p>{f"""<p class="tags">{"".join(tags)}</p>""" if tags else ""}</div>'
                        f'<p class="total"><small>Total souls</small>{t["total"]:,}</p></li>')
        line.append(f'<h3>{stage} <span>{esc(re.sub(r"( and up)?$", r" souls\1", info[stage][1], count=1))}, minute {esc(info[stage][2])}</span></h3><p class="goal">Goal: {inline(info[stage][5])}.</p><ol class="line">{"".join(rows)}</ol>')

    # an option that a question already offers is not shown twice
    drawn = {x["name"] for r in d["routes"] for b in r["branches"] for x in b["buy"]}
    rare = [r for r in table(top["Optional items"])[1] if r[0] in ITEMS and r[0] not in drawn]
    many = len(rare)
    rare = "".join(f'<li>{icon("item", n)}<div><strong>{esc(n)}</strong> <span>{esc(stage)}</span><p>{named(when)}</p><p class="cost">{named(instead if re.search("^nothing|later|^see", instead) else "Instead of " + instead)}</p></div></li>' for n, stage, when, instead in (r[:4] for r in rare))

    points = re.search(r"Points: `(.+?)`", top["Ability order"])[1].split(", ")
    points = "".join(f'<li>{icon("ability", re.sub(r" T\d$", "", p), p.replace(" T", ", upgrade "))}<span aria-hidden="true">{"I" * int(p[-1]) if re.search(r" T\d$", p) else "new"}</span></li>' for p in points)
    who = lambda k: heads(", ".join(r[0] for r in table(re.search(r"(?:^\|.*\n?)+", top[k], re.M)[0])[1]))     # its first table
    power, size = [], {"Weak": 1, "Growing": 2, "Strong": 3, "Peak": 4, "Holding": 3, "Fading": 2}
    for r in table(top["Power curve"])[1]:
        at = int(re.match(r"\d+", r[1])[0])
        if not power or power[-1][1] != r[2]:
            power.append((at, r[2]))
    power = "".join(f'<li style="flex-grow:{b - a};--h:{size.get(word, 2)}"><strong>{word}</strong> <span>{a} min</span></li>' for (a, word), (b, _) in zip(power, power[1:] + [(50, "")]))

    plan = re.search(r"\*\*In one breath:\*\* (.+)", top["Quick"])[1]
    skip = ("The whole build in one line", "Every item in order", "Optional items")
    fold = lambda parts: "".join(f'<details><summary>{esc(k)}</summary><div class="text">{markdown(v)}</div></details>' for k, v in parts if k not in skip)
    strip = "".join(f'<li><a href="#{h}-{t["n"]}" class="{t["slot"]}">{icon("item", t["name"], t["name"])}<b>{t["n"]}</b></a></li>' for t in steps)
    return (f'<section class="hero-build" id="{h}"><header>{icon("card", h)}<div><h2>{h.title()}</h2><p class="plan">{inline(plan)}</p><h4>Buy in this order</h4><ol class="strip">{strip}</ol>'
            f'<h4>Ability points, in this order</h4><ol class="points">{points}</ol>'
            f'<div class="side"><div><h4>How strong you are</h4><ol class="power">{power}</ol></div><div><h4>Hard for you</h4>{who("Heroes that counter you")}</div><div><h4>Easy for you</h4>{who("Heroes you counter")}</div></div></div></header>'
            f'{"".join(line)}'
            f'<details class="more"><summary>{many} more items, rarely needed</summary><ul class="rare">{rare}</ul></details>'
            f'<details class="more"><summary>All details and the math</summary><div>{fold(top.items())}<h3>The math</h3>{fold(sections(d["math"].read_text("utf8"), 2))}</div></details>{"".join(cards.values())}</section>')


def gift(group, spent):
    """What the shop gives for free, in plain words."""
    return f"+{shop(group, spent):g}" + {"weapon": "% gun damage", "vitality": "% health", "spirit": " spirit"}[group]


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
    (page, gone), target = whole_page([d for d, _, _ in out]), ROOT / "docs/best-builds.html"
    out[0][1].extend(gone)
    if write:
        target.write_text(page, "utf8", newline="\n")
    elif not target.exists() or target.read_text("utf8") != page:
        out[0][1].append("docs/best-builds.html is out of date, run python tools/best_builds.py --write")
    return out


def whole_page(data):
    seen = json.loads(REVIEW.read_text("utf8"))
    old = sum(len(outdated(d)) for d in data)
    stamp = f"Checked {day(seen['checked'])}, against Valve's patch note of {day(seen['patch'])}." + (f" <strong>Outdated since then: {old} things changed.</strong>" if old else "")
    page = (ROOT / "tools/best_builds_page.html").read_text("utf8")
    for mark, text in {"NAV": "".join(f'<a href="#{h}">{icon("hero", h)}{h.title()}</a>' for h in HEROES), "HEROES": "\n".join(map(draw, data)),
                       "STAMP": f"<summary>{stamp}</summary>{markdown(t_stamp(data[0], '', *data[1:]))}", "CHECKED": seen["checked"],
                       "THRESHOLDS": "".join(f'<li class="{g}">{icon("sym", g)} {g.title()}: {gift(g, JUMP)}</li>' for g in GROUP)}.items():
        page = page.replace(f"<!--{mark}-->", text)
    css, gone = icons(page)
    return page.replace("/*ICONS*/", css), gone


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
