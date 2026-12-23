"""Check knowledge files. Usage: python tools/check.py [folder or file ...]   (default: knowledge)"""
import json, re, sys
from pathlib import Path

import best_builds

ROOT = Path(__file__).resolve().parent.parent
sys.stdout.reconfigure(encoding="utf8")
items = {i["name"]: i["kind"] for i in json.loads((ROOT / "data/items.json").read_text("utf8"))}
removed = json.loads((ROOT / "data/removed_items.json").read_text("utf8"))
heroes = json.loads((ROOT / "data/heroes.json").read_text("utf8"))
QUICK = ["What they do", "Damage", "Crowd control", "Healing", "Escape", "Dangerous when", "Weak to", "Buy against them", "Do not"]
SECTIONS = ["Quick", "Abilities", "How they win", "How to beat them", "Common builds", "Sources"]
PRIVATE = re.compile(r"[\w.+-]+@[\w-]+\.\w+|C:[\\/]+Users[\\/]|/home/\w+", re.I)


def check(f):
    text, rel = f.read_text("utf8"), f.relative_to(ROOT).as_posix()
    history = "/patches/" in rel
    event = "/events/" in rel
    first_item_col = False
    for n, line in enumerate(text.splitlines(), 1):
        where = f"{rel}:{n}"
        if "\u2014" in line:
            yield f"{where}: long dash"
        if PRIVATE.search(line):
            yield f"{where}: email or personal path"
        cells = [c.strip() for c in line.strip().strip("|").split("|")] if line.lstrip().startswith("|") else None
        if not cells:
            first_item_col = False
        elif cells[0] == "Item":
            first_item_col = True
        elif first_item_col and not re.fullmatch(r":?-+:?", cells[0]):
            name = re.sub(r"[*`]|\[([^\]]+)\]\([^)]*\)", lambda m: m[1] or "", cells[0]).strip()
            if name not in items and not history:
                yield f"{where}: not a current item: {name}"
            elif "/heroes/" in rel and items.get(name) != "normal":
                yield f"{where}: {items.get(name)} item in a hero file: {name}"
        if not history and not event:
            for old in removed:
                if re.search(rf"(?<![\w-]){re.escape(old)}(?![\w-])", line) and not re.search(r"removed|renamed|formerly|no longer|old name", line, re.I):
                    yield f"{where}: removed item mentioned: {old}"
    if "/heroes/" in rel and (f.parent.name == "others" or f.name == "README.md" and f.parent.name != "heroes"):
        for s in SECTIONS + ["If you play this hero"] * (f.parent.name == "others"):
            if not re.search(rf"^## {s}", text, re.M):
                yield f"{rel}: missing section: {s}"
        for q in QUICK:
            if f"**{q}:**" not in text:
                yield f"{rel}: Quick block is missing: {q}"


def main():
    paths = [Path(a).resolve() for a in sys.argv[1:]] or [ROOT / "knowledge"]
    files = [f for p in paths for f in (sorted(p.rglob("*.md")) if p.is_dir() else [p]) if f.name != "GUIDE.md"]
    problems, warnings = [p for f in files for p in check(f)], []
    if not sys.argv[1:]:
        others = ROOT / "knowledge/heroes/others"
        problems += [f"missing hero file: others/{h['slug']}.md" for h in heroes
                     if h["slug"] not in ("haze", "wraith", "seven") and not (others / f"{h['slug']}.md").exists()]
        for d, wrong, old in best_builds.look():
            problems += [f"best build, {d['hero']}: {w}" for w in wrong]
            warnings += [f"  {d['hero']}: {w}" for w in old]
        read = json.loads(best_builds.REVIEW.read_text("utf8"))["patch"]
        warnings += [f"  patch note {k} is newer than the last check" for k in best_builds.patches() if k > read]
    if warnings:
        print("WARNING, best builds may be outdated. Go through them, then python tools/best_builds.py --reviewed", *warnings, sep="\n")
    print("\n".join(problems) or "All good.", f"\n{len(files)} files, {len(problems)} problems")
    sys.exit(bool(problems))


if __name__ == "__main__":
    main()
