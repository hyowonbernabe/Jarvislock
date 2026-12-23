"""Check the best-build files and draw docs/best-builds.html from them.

    python tools/best_builds.py          check only
    python tools/best_builds.py --write  also fill in the "Facts" lines and rebuild the page

knowledge/heroes/<hero>/best-build.md is the only place to edit. Standard library only.
"""
import html, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.stdout.reconfigure(encoding="utf8")
HEROES = ("haze", "wraith", "seven")
STAGES = ("Early", "Mid", "Mid-late", "Late")
COLOUR = {"weapon": "orange", "vitality": "green", "spirit": "purple"}
SLOTS = {"Early": 9, "Mid": 9, "Mid-late": 11, "Late": 12}      # 9, plus one per enemy Walker down. A normal team has about 11 at minute 28
BUTTONS = 4
STEPS = (800, 1600, 2400, 3200, 4800, 6400, 8000, 11200, 16000, 22400, 28800)
BONUS = {"weapon": ("weapon damage", "%", (9, 12, 15, 18, 46, 54, 62, 74, 86, 100, 115)),
         "vitality": ("base health", "%", (9, 12, 15, 20, 38, 42, 46, 50, 54, 60, 66)),
         "spirit": ("spirit power", "", (7, 11, 15, 19, 38, 45, 52, 59, 66, 75, 100))}

# souls of a normal player by minute, from knowledge/game/matches-by-numbers.md
CURVE = {"haze": ((0, 600), (6, 3600), (9, 6050), (12, 9000), (15, 12350), (20, 18400), (25, 25500), (30, 33150), (35, 40750), (40, 48650)),
         "wraith": ((0, 600), (6, 3550), (9, 5850), (12, 8750), (15, 12050), (20, 17950), (25, 24850), (30, 32050), (35, 39400), (40, 47050)),
         "seven": ((0, 600), (6, 3600), (9, 6000), (12, 9000), (15, 12350), (20, 18300), (25, 25200), (30, 32450), (35, 39800), (40, 47600))}

ITEMS = {i["name"]: i for i in json.loads((ROOT / "data/items.json").read_text("utf8")) if i["kind"] == "normal"}
# the plain "Does" line of every item, from its own page
DOES = {name.strip(): does for page in ("weapon", "vitality", "spirit")
        for name, does in re.findall(r"^### (.+)\n(?:(?!^###? ).*\n)*?- \*\*Does:\*\* (.+)", (ROOT / f"knowledge/items/{page}.md").read_text("utf8"), re.M)}


def minute(hero, souls):
    c = CURVE[hero]
    for (a, x), (b, y) in zip(c, c[1:]):
        if souls <= y:
            return round(a + (b - a) * max(0, souls - x) / (y - x))
    return round(b + (souls - y) * (b - a) / (y - x))


def bonus(slot, spent):
    name, unit, values = BONUS[slot]
    n = sum(spent >= s for s in STEPS)
    return f"+{values[n - 1]}{unit} {name}" if n else f"no {name} bonus"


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
        return sum(ITEMS[n]["cost"] for n in self.own if ITEMS[n]["slot"] == slot)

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
                              own=list(bag.own), spent={s: bag.spent(s) for s in BONUS}))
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
            branches.append(dict(name=branch, when=when, buy=chain, then=then))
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
    wrong += [f"missing section: {s}" for s in ("Quick", "Stages", "Routes", "Optional items", "Ability order", "Power curve", "Farm plan",
                                                "Game plan", "Heroes that counter you", "Heroes you counter", "Common mistakes",
                                                "What to change in the main build", "Sources") if s not in top]
    return dict(hero=hero, steps=steps, routes=routes, top=top, text=text, path=path), wrong


# ---- the page ----

def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"\[(.+?)\]\((.+?)\)", lambda m: f'<a href="{m[2]}">{m[1]}</a>' if m[2].startswith("http") else m[1], t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    return re.sub(r"`(.+?)`", r"<code>\1</code>", t)


def markdown(text):
    """The small part of Markdown these files use: headings, lists, tables, paragraphs."""
    out, lines, i = [], text.strip().splitlines(), 0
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
    for t in steps:
        key, f = f"{h}-{t['n']}", t["fields"]
        sold = "".join(f'<span class="num">sell {html.escape(n)}</span>' for n in t["sold"])
        o.append(f'<button type="button" class="stop main {t["slot"]}" data-show="{key}" style="left:{X(t["n"]):.0f}px;bottom:{height - y0 - 15}px">'
                 f'{sold}<span class="name">{html.escape(t["name"])}</span><span class="num">{t["price"]:,}</span><span class="num">total {t["total"]:,}</span>{dot}</button>')
        article(key, f"{t['n']}. {t['name']}", f.get("Facts", ""), [(k, v) for k, v in f.items() if k != "Facts"])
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
    rest = "".join(f"<details{' open' if k == 'Quick' else ''}><summary>{html.escape(k)}</summary><div class=\"text\">{markdown(v)}</div></details>" for k, v in top.items() if k not in skip)
    return (f'<section class="hero" id="{h}"><h2>{h.title()}</h2><p class="lead">{inline(lead[1]) if lead else ""}</p>'
            f'<div class="plan"><div class="map" tabindex="0" role="group" aria-label="{h.title()} build, left to right"><div class="board" style="width:{width:.0f}px;height:{height}px">{"".join(o)}</div></div>'
            f'<div class="panel" aria-live="polite">{"".join(panel)}</div></div><div class="more">{rest}</div></section>')


def main():
    bad, pages = 0, []
    for hero in HEROES:
        if not (ROOT / f"knowledge/heroes/{hero}/best-build.md").exists():
            print(f"{hero}: no best-build.md yet")
            continue
        data, wrong = read(hero)
        if "--write" in sys.argv and data["text"] != data["path"].read_text("utf8"):
            data["path"].write_text(data["text"], "utf8", newline="\n")
            data, wrong = read(hero)
        print(f"{hero}: {len(data['steps'])} items, {data['steps'][-1]['total'] if data['steps'] else 0:,} souls, {len(wrong)} problems")
        print("".join(f"  {w}\n" for w in wrong), end="")
        bad += len(wrong)
        pages.append(draw(data) if "--write" in sys.argv else "")
    if "--write" in sys.argv and not bad:
        page = (ROOT / "tools/best_builds_page.html").read_text("utf8")
        page = page.replace("<!--NAV-->", "".join(f'<a href="#{h}">{h.title()}</a>' for h in HEROES)).replace("<!--HEROES-->", "\n".join(pages))
        (ROOT / "docs/best-builds.html").write_text(page, "utf8", newline="\n")
    sys.exit(bool(bad))


if __name__ == "__main__":
    main()
