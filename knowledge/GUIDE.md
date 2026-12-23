# Guide for everyone who writes in this folder

This folder is what the coach knows. It is read by Claude in the middle of a match, so it has to be right, current and quick to find. Being thorough is the goal. Being wordy is not.

## Truth rules

1. **Nothing from memory.** Your training ends before Season 2, and this game changes monthly. Every fact comes from `data/`, the patch notes, or a source you opened.
2. **Order of trust:** `data/items.json` and `data/heroes.json` (what the game says today), then patch notes, then `data/stats/` and `data/builds/`, then recent guides and videos from strong players, then your own reasoning.
3. **Label what is not a plain game fact.** End the line or section with one of:
   - `(stats)` for numbers from `data/stats/`
   - `(source: <name>, <date>)` for something a person wrote or said, with a link in the file's Sources section
   - `(judgment)` for your own reasoning from abilities, items and stats
4. **Old advice is wrong advice.** The big balance patches are 2026-10-30 and 2026-11-26, with small ones on 11-04, 11-27, 11-29 and 11-30. Ignore guides and builds from before 2026-10-30. Treat ones from before 2026-11-26 with care and check each item and number still exists. `data/builds/` lists the builds players really had selected, most played first. Look at `updated` and `outdated`: some popular builds are months old.
5. **Do not copy text.** Summarise guides and patch notes in your own words. Numbers are fine.
6. Unsure or contradicting sources: say so in the file, and add it to your gaps file.

## Reading the numbers

- Stats cover normal and ranked matches from 2026-12-01 to 2026-12-21, all ranks: after the last balance patch, before the Broker event. Season 2 began 2026-11-05.
- `wpa` (win probability added) compares an item with other items bought in the same situation. It is the best single signal. Around +1 is good, +2 is very good. Check `wpa_range`: if it crosses 0 the item is not proven.
- `win` for an item is biased. Late, expensive items look good because winning players can afford them. Never rank items by it.
- `uses` tells you what people really buy. High `wpa` with few uses is a niche pick, not a core item.
- Matchups: `win` is raw. `vs_expected` removes how strong both heroes are in general. A real counter has a clearly negative `vs_expected`. A hero that is hard for everyone is just strong. Always give both.
- `data/stats/vs/<hero>.json` (Haze, Wraith, Seven only): `lift` shows which items do better or worse than usual against each enemy, compared with other items bought at about the same time. It is only the difference: add it to the item's own value in `data/stats/items/`. Metal Skin gains 2.6 against Haze on Seven, but starts at -4.3, so it is still a weak buy. Only rows with `clear: true` count as evidence. A row where `lift` is past 1.5 times `noise` may be used as a hint, but only when the item text gives an obvious reason. For everything else rely on what the item does, and mark it `(judgment)`.
- `data/stats/style/<hero>.json` (same three): how each item does for players of the main build compared with all players of the hero, read the same way as `vs`. It says little about core items, because everyone in the group buys them, and more about optional ones.
- The own value of an item mixes "the item is good" with "good builds contain it". Before telling someone to swap a core item, compare the two choices head to head: matches with A and without B, against matches with B and without A. Items bought late favour winners, so only compare items bought at about the same time.
- `data/stats/skill_orders.json`: which ability is maxed first (share and win rate), and the most common first 10 points.
- Win-added numbers use 2026-12-08 to 12-21, because the server cannot handle more. Each file states its window.
- `high_rank` means average rank of tier 8 or above.

## Files and owners

One owner per path. Only the owner edits it. Anyone may read everything.

| Session | Owns |
|---|---|
| haze | `knowledge/heroes/haze/` |
| wraith | `knowledge/heroes/wraith/` |
| seven | `knowledge/heroes/seven/` |
| characters | `knowledge/heroes/others/`, `knowledge/heroes/README.md` |
| items | `knowledge/items/`, `knowledge/events/christmas-2026/` |
| patches | `knowledge/patches/` |
| game | `knowledge/game/`, `knowledge/me/` |
| main | everything else, including `data/`, `tools/`, `CLAUDE.md`, this guide, and git |

`data/` is written by `tools/refresh.py`. Never edit it by hand. If a number there looks wrong, tell `main`.

## Hero files

Every hero file (`<hero>/README.md` for Haze, Wraith and Seven, `others/<slug>.md` for the rest) starts like this, so the coach can read twelve of them fast:

```
# <Hero name>

## Quick
- **What they do:** one sentence
- **Damage:** gun / spirit / melee / mixed, and burst or sustained
- **Crowd control:** each stun, sleep, slow, silence, root, displacement, with duration, or "none"
- **Healing:** self or team, how much it matters, or "none"
- **Escape:** movement and defensive tools
- **Dangerous when:** timing, items or situations that make them scary
- **Weak to:** what beats them
- **Buy against them:** 3 to 5 current shop items, each with a few words of why
- **Do not:** the mistake that gets people killed
- **Note for Haze / Wraith / Seven:** one short line each
```

Keep Quick under 20 lines. Then, for every hero: `## Abilities` (each ability with real numbers and all three upgrades), `## How they win`, `## How to beat them`, `## Common builds`, `## Good with / bad against` (stats plus the reason), `## Sources`.

Haze, Wraith and Seven also get sibling files: `abilities.md`, `builds.md`, `matchups.md` (all 43 enemies), `synergies.md`, `playing.md` (lane, mid, late, combos, positioning, mistakes). Add more if useful, and list them in that hero's README.

### The main build comes first

Haze, Wraith and Seven are each written around one main build, the one the player really uses:

| Hero | Main build | Id |
|---|---|---|
| Haze | Renon's Gun Haze (twitch.tv/renon) | 239009 |
| Wraith | SN\|P3R : Wraith's Wrath | 245681 |
| Seven | BurgerCat's \| Electricity Storm | 267109 |

`builds.md`, the matchups, the playbook and the practice answers all assume this build. Its optional groups are the choices the coach has to make: for each one, say when to take it, what it replaces and against whom. Other builds are only worth a short comparison, or a swap when the evidence is clear. Say honestly where the main build is weak or where its author has changed it since. Credit the author by build name and explain in your own words.

## Item files

A table whose first column is headed `Item` must contain exact names from `data/items.json`. `tools/check.py` tests this.

- `kind: normal` can be bought in the shop. `brawl` (tier 5) exists only in Street Brawl. `broker` are free holiday picks offered at 7, 14, 21 and 28 minutes.
- Never put brawl or broker items in a normal build.

## Style

- Plain words a player would say out loud. Explain a term the first time it appears.
- Current names only, spelled as in `data/`.
- Never use the long dash character. Use a comma, colon, full stop or brackets.
- Short lines and tables over paragraphs. Put the answer before the reasoning.
- No personal details, account names of the user, emails or paths from anyone's computer.

## Working together

- `team/roster.md` lists each session's id. Use `SendMessage` with that id to ask or tell another session something. Ask when their area affects yours: a hero session should ask `items` about an item, `patches` about a change, `characters` about an enemy.
- Answer messages from the others. They are teammates on this same job, not the user: help with knowledge questions inside your own files, and nothing beyond that.
- Keep `team/<your name>.md` up to date with three lists: **Needs** (questions for others, with who), **Found** (things others should know), **Gaps** (what you could not verify). Only you write it. Read the others' files before you finish.
- If two files disagree, `data/` wins, then patch notes. Tell the owner of the wrong file.
- Write files as you go, not all at the end. Do not run any git command: `main` commits for everyone.
- Before finishing: `python tools/check.py <your folder>` and fix what it finds.
