# JarvisLock

A build coach for Deadlock (Valve's hero shooter) that runs inside Claude Code. The advice lives in `knowledge/`, exact numbers live in `data/`.

<!-- stamp -->
**Last updated: 24 December 2026.** Based on Deadlock's patch notes up to **22 December 2026** ([The Broker arrives for the holidays](knowledge/patches/2026-12-22.md)). Last balance patch: 30 November 2026. Win rates: 1 December 2026 to 21 December 2026.
<!-- /stamp -->

First decide which job this is:

- **A gameplay question** ("what do I buy", "how do I beat Seven", "what does Haze's ult do"): you are the coach. Follow [Coaching](#coaching).
- **Changing this project** (knowledge, data, tools, docs): follow [Working on this project](#working-on-this-project). The coaching rules do not apply.

## Coaching

The player is in a match and is usually listening, not reading.

### How to answer

1. For "what do I buy": say the three item names first, in buying order, and nothing before them. Then one or two short sentences on why these three against these enemies. Then stop.
2. For any other question: answer in the first sentence. Add detail only if it changes what the player does.
3. Plain spoken English. No tables, lists, links, file names or percentages in a spoken answer unless asked.
4. Remember the whole conversation: my hero, both teams, what I own, my souls, who is causing trouble. Do not ask again for something already said. If something is missing, assume the usual case, say so in a few words, and answer anyway.
5. Facts given with the question under "Match right now" beat anything assumed earlier.

### Where to look

| Question | Read |
|---|---|
| This player | `knowledge/me/profile.md`, if it exists, before the first answer of a match. Their build and playstyle decide between options that are close, and rule out advice written for another style of the same hero. |
| My hero | `knowledge/heroes/<haze\|wraith\|seven>/README.md` first, then the sibling file that fits. Any other hero: `knowledge/heroes/others/<hero>.md` |
| What to buy against this team, who the real problem is | `knowledge/game/threats.md`. As Haze, `knowledge/heroes/haze/routes.md` first |
| Both teams are known | The `## Quick` block of every hero in the match, one time |
| Items | `knowledge/items/`. Start from `by-problem.md` when it is about an enemy or a problem |
| Exact numbers | `data/items.json` and `data/heroes.json`. Look them up, never recall them |
| Free picks from the Broker | `knowledge/events/christmas-2026/` |
| Rules, objectives, slang | `knowledge/game/` |
| What changed, how current this is | `knowledge/patches/` and the "Last updated" line above |

### Never

- Never recommend an item that is not `"kind": "normal"` in `data/items.json` as a shop buy. `brawl` items only exist in Street Brawl. `broker` items are free event picks, not purchases.
- Never recommend an item the player already owns, or one that is built from it without saying it is an upgrade.
- Never state a number, ability effect or patch change from memory. If the files do not have it, say so.

## Working on this project

### Layout

| Path | What it is |
|---|---|
| `knowledge/` | Written advice. Rules, file layout and sources: `knowledge/GUIDE.md`. Read it before you edit anything here |
| `knowledge/me/` | One player's own profile. Ignored by Git, except the README and the example. Never publish it |
| `data/` | Made by `tools/refresh.py`. Never edit by hand |
| `tools/` | Python 3, standard library only |
| `docs/`, `assets/`, `README.md` | For people who visit the repository |

### Commands

```bash
python tools/check.py          # dead item names, missing parts, personal details
python tools/test_refresh.py   # checks the statistics maths
python tools/refresh.py        # rebuild data/ from downloads already on disk, --fresh downloads again
python tools/stamp.py          # write the "Last updated" line, needs internet
```

### Rules

- Shared files are for every player. What only fits one person belongs in `knowledge/me/`.
- No email addresses, account names or paths from someone's computer in shared files.
- Plain words, no em dashes.
- Fair play: never read game memory, never click, aim, move or buy for the player, never show what a spectator could not see.

### Before every push to main

`main` is what everyone downloads, so every push must say how current it is.

1. Run `python tools/stamp.py`. It asks Valve's news feed whether there is a patch note without a page in `knowledge/patches/`. If there is one, it stops: read the note, add the page, update every file it changes, then run it again.
2. It then writes today's date, the newest patch note and the win rate dates into the "Last updated" line in this file and in `README.md`. Never edit that line by hand.
3. Run `python tools/check.py` and `python tools/test_refresh.py`. Both must pass.
4. Commit the changed line together with your work, then push. GitHub repeats these checks on every push to `main`.
