# Patch notes: what changed, and what is true now

Season 2 of Deadlock from start to today, checked line by line against Valve's own posts and the game files. Last checked 2026-12-24, game build 6950.

## The game right now

**The last balance change for normal and ranked matches was on 2026-11-30.** Everything after that is Street Brawl (12-19) or the free Christmas items (12-22).

- **Early fights are quicker.** Everyone has 30 to 50 less health at the start than in October, and gets it back through levels.
- **Haze is strong** (54.6% wins in December) but got none of the gun buffs. Return Fire, Apollo and Silver punish Haze more than before.
- **Wraith is weak** (46.6%): slower, less healing, fewer cards.
- **Seven is one of the best** (56.5%): longer maxed stun, better gun, no nerf.
- **Best of the rest:** Graves, Paige, Rat King. **Worst:** Mina, Pocket, Mirage (stats).
- **Do not shoot, cast at or punch Apollo during Riposte.** It reflects bullets, blocks ability damage and hits back.
- **Damage cuts work on everything now** (Inhibitor, Silencer, Rebuttal, curses), but several of the same kind add less each time.
- **Healing got better, and so did the answers to it:** Toxic Bullets, Decay, Crippling Headshot, and a second Healbane on the team.
- **Shadow Weave** is +50% weapon damage after 6 seconds hidden, not fire rate.
- **Mid-Boss:** half the souls, three crystals, one heavy melee each, drop after 6.5 seconds. The map is warned at 30% health, at 60% if your team is 15% ahead, at 10% if it is 15% behind.
- **Unstable Rift:** the losing team captures faster and gets more troopers, but is no longer tankier.
- **Be there when a building falls:** people nearby share 40% of its souls.
- **No shop item was added, removed or renamed in Season 2.**

## Which file answers what

| Question | File |
|---|---|
| "Is this hero stronger or weaker now?" | [by-hero.md](by-hero.md) |
| "Did this item change?" or "I cannot find this item" | [by-item.md](by-item.md) |
| "A guide told me to..." | [outdated-advice.md](outdated-advice.md) |
| "What did the patch of that day do?" | the dated file below |
| "What came before Season 2?" | [season-1-background.md](season-1-background.md) |

Say the answer, then the date if it matters. For the number an item or ability has today, look in `data/`, not here.

## Timeline

| Date | What | Size |
|---|---|---|
| [2026-10-30](2026-10-30.md) | Halloween update: lifesteal and gun items up, Mid-Boss rebuilt, new heroes toned down | very big |
| [2026-11-04](2026-11-04.md) | Follow-up: Baba, Celeste, Deadman Danny down, Nurse Harrow and Rat King partly restored | small |
| [2026-11-05](2026-11-05.md) | Season 2 of ranked starts, new ranked rules | ranked only |
| [2026-11-26](2026-11-26.md) | Health, guns, damage cuts, Apollo, Baba, Kelvin, Wraith | very big |
| [2026-11-27](2026-11-27.md) | Apollo and Baba | small |
| [2026-11-29](2026-11-29.md) | +25 health, +4% guns, souls for objectives, Kelvin, Warden | medium |
| [2026-11-30](2026-11-30.md) | Mid-Boss drop time, Rift resist removed | tiny |
| [2026-12-10](2026-12-10.md) | Winter event, no balance change | none |
| [2026-12-19](2026-12-19.md) | Street Brawl balance | Brawl only |
| [2026-12-22](2026-12-22.md) | The Broker gives free items | event |

Files are named after the day Valve posted, US Pacific time, which so far is also the date in every title of Season 2. A few were posted after midnight UTC, so other sites may show the next day (11-04, 11-27, 11-29, 12-19).

## Values that changed more than once

Old numbers for these are everywhere. Only the last column is true.

| What | Before 10-30 | On the way | Now |
|---|---|---|---|
| Mid-Boss health | 13,000 + 195/min | 15,600 + 234/min (10-30) | 12,500 + 250/min |
| Mid-Boss warning | 50% | 25% (10-30), 30% (11-26) | 30%, moves between 10% and 60% with the soul lead |
| Crystal drop | 6s | 7.5s (10-30), 6 to 9s by lead (11-29) | 6.5s |
| Base health, for example Haze | 730 | 670 (11-26) | 695 |
| Souls per camp creature (small, medium, large) | 41, 68, 181 | 45, 75, 199 (10-30), 43, 71, 189 (11-26) | 43, 85, 189, growing 1.5% a minute |
| Healing Nova | 6 per boon | 1.1 x spirit power (10-30) | 1.25 x spirit power |
| Healbane, two on one enemy | no stacking | 57.8% (10-30) | 54.7% |
| Apollo's Riposte pommel hit | 0.8s stun | 1.5s immobilize (10-30), plus disarm (11-04) | small knock-up, 50% slow, no stamina, 100 damage or more |
| Baba's Threadsap | 22s | 16s (10-30) | 10s, but far more damage per bullet |
| Rat King's ultimate cooldown | 160s | 180s (10-30) | 180s, T1 takes off 25s |
| Warden's Last Stand lifesteal | 75% | 90% (11-26) | 70%, 90% with T2 |
| Points to unlock a hero in ranked | 15 wins | 35 points (11-05) | 30 points |

## How we know nothing is missing

- **All official posts:** Valve's full list of announcements on Steam was compared with `data/raw/patches.json`. Every Season 2 post is in both.
- **Every line:** the seven patch posts from 10-30 to 12-19 have 654 change lines. Each one has its own row or bullet here, and a script checked that no number was lost.
- **The numbers are real:** the game files before and after each update were compared, so every number was seen changing in the game itself where the files show it.
- **Still true today:** 357 end values were compared with today's `data/`. One contradicts the notes: Celeste's Shining Wonder T2 was announced as +80 on 11-04, but the files still say +90. Every other difference is a later patch, a printing mistake in the notes, or a value the data does not show.
- **Changes Valve did not announce** are listed at the end of the file of that day under "Not in the patch notes".

## What we could not check

- **Replies in the official forum.** The forum blocks automated reading, so small fixes that a developer mentioned only in a reply could be missing. The game files would still show them if they changed a number.
- **The first wording of edited posts.** 11-26 was edited on 12-08. We only see today's text. Its numbers match the game files of 11-26.
- **Changes on Valve's servers** (matchmaking, some timers) leave no trace in the files.
- **Two misprints by Valve:** the notes say 0.35 to 0.25 for Radiant Regeneration (10-30) and 0.7 to 0.5 for Baba's spirit resist (11-04). The files say 0.035 to 0.025 and 0.07 to 0.05.

## Adding a page for a new patch

1. Copy the newest page to `YYYY-MM-DD.md` (the day Valve posted it, US Pacific time) and fill it in your own words. Keep its line `Steam post <number>. Balance change for normal and ranked matches: yes.` in exactly that form, one line per post, with the **new** number and the right `yes` or `no`. The number is the `gid` of the post in Valve's news feed, whose address is in `tools/stamp.py`.
2. Carry the change over: `by-hero.md`, `by-item.md`, `outdated-advice.md`, "The game right now" and the timeline above, then every file in `knowledge/` that says the old thing. After a balance change also move the dates at the top of `tools/refresh.py` and run it with `--fresh`. Then run `python tools/stamp.py`.

## Sources

- [All Deadlock announcements on Steam](https://store.steampowered.com/news/app/1422450)
- [GameTracking-Deadlock, the public record of every game build](https://github.com/SteamDatabase/GameTracking-Deadlock)
- [deadlock-api.com](https://api.deadlock-api.com), hero and item data for each game version
- Win rates: `data/stats/heroes.json`, 2026-12-01 to 2026-12-21
