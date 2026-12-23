# Matches by numbers

What a normal match looks like, so you can say "you are fine" or "you are behind" and be right.

Everything here is measured from real normal-map matches (standard and ranked, all ranks) in December 2026, after the last balance patch and before the Broker event. Source: deadlock-api.com, pulled 2026-12-23. The whole file is `(stats)`.

## The five numbers worth remembering

- A match lasts about 36 minutes. Four out of five end between 27 and 47.
- Average souls: 3,600 at 6 minutes, 12,000 at 15, 17,500 at 20, 30,500 at 30.
- A team lead under 5% is a coin flip. 10% at 20 minutes wins about 3 in 4. 20% wins 9 in 10.
- The first Walker falls around 15 minutes, the first Mid Boss around 28.
- The team that takes the first Walker wins 66%. Part of that is simply that the team already ahead takes it.

## Am I behind?

Souls for one player, all heroes.

| Minute | Low (bottom 10%) | Behind (bottom 25%) | Normal | Ahead (top 25%) | Fed (top 10%) | Boon level |
|---|---|---|---|---|---|---|
| 3 | 1,500 | 1,600 | 1,750 | 1,950 | 2,150 | 4 |
| 6 | 2,950 | 3,250 | 3,550 | 3,950 | 4,400 | 7 |
| 9 | 4,950 | 5,350 | 5,900 | 6,600 | 7,350 | 11 |
| 12 | 7,350 | 7,950 | 8,750 | 9,750 | 10,850 | 14 |
| 15 | 10,050 | 10,850 | 11,900 | 13,150 | 14,600 | 18 |
| 20 | 14,700 | 15,900 | 17,400 | 19,200 | 21,300 | 23 |
| 25 | 20,100 | 21,700 | 23,700 | 26,200 | 28,950 | 27 |
| 30 | 26,000 | 28,050 | 30,600 | 33,650 | 37,050 | 30 |
| 35 | 32,050 | 34,500 | 37,600 | 41,200 | 45,200 | 32 |
| 40 | 38,450 | 41,450 | 45,050 | 49,250 | 53,950 | 34 |
| 50 | 52,650 | 56,600 | 61,300 | 66,700 | 72,550 | 36 |

Quick rule: about 10% under normal is "a bit behind", 15% under is "really behind", 20% over is "fed".

High rank matches (Oracle and up) run about 10% richer: 9,750 at 12, 13,200 at 15, 19,300 at 20, 33,100 at 30.

### Haze, Wraith and Seven

Normal souls for each hero: the middle player. A hero page that says a little more, such as 25,300 for Wraith at 25 minutes, uses the average, which the richest pull up. The last column is where a fed one sits at that time.

| Minute | Haze | Wraith | Seven | Fed (top 10%, Haze / Wraith / Seven) |
|---|---|---|---|---|
| 6 | 3,600 | 3,550 | 3,600 | 4,500 / 4,350 / 4,450 |
| 9 | 6,050 | 5,850 | 6,000 | 7,500 / 7,250 / 7,600 |
| 12 | 9,000 | 8,750 | 9,000 | 11,200 / 10,800 / 11,350 |
| 15 | 12,350 | 12,050 | 12,350 | 15,400 / 14,900 / 15,600 |
| 20 | 18,400 | 17,950 | 18,300 | 23,150 / 22,400 / 23,200 |
| 25 | 25,500 | 24,850 | 25,200 | 32,200 / 30,850 / 31,800 |
| 30 | 33,150 | 32,050 | 32,450 | 41,600 / 39,650 / 40,650 |
| 35 | 40,750 | 39,400 | 39,800 | 50,700 / 48,450 / 49,250 |
| 40 | 48,650 | 47,050 | 47,600 | 60,050 / 58,000 / 58,300 |

All three are farming heroes, so they should be slightly over the all-hero average from 15 minutes on. A Haze in a won match has about 19,000 at 20 and 34,750 at 30. In a lost match, 17,650 and 31,150.

### Who fades, who grows

Win rate of everyone who is **still playing** at that minute. This is the fair way to ask "am I too late". Win rates sorted by when the match ended look much steeper, because teams that are ahead finish early and drop out of the later rows.

| Still playing at | Haze | Wraith | Seven | All others |
|---|---|---|---|---|
| start | 54.6% | 46.8% | 56.5% | 49.8% |
| 25 min | 54.7% | 46.9% | 56.3% | 49.6% |
| 30 min | 55.1% | 47.6% | 55.6% | 49.6% |
| 35 min | 55.0% | 49.1% | 54.5% | 49.7% |
| 40 min | 54.5% | 50.9% | 53.7% | 49.7% |
| 45 min | 53.5% | 51.2% | 53.0% | 49.7% |

- **Haze:** flat until 40, then slowly down. There is no best minute to wait for.
- **Wraith:** really does grow.
- **Seven:** loses a little after 30 and still wins more than half. In high rank it looks sharper, 49.8% at 35 minutes, but that is only 751 games, so give or take 4 points.

One day of matches, 2026-12-10: 105,000 Haze, 52,000 Wraith and 94,000 Seven games at the start, 14,000, 7,000 and 14,000 left at 45 minutes.

## Can we still win?

Chance that the team with more souls wins. "Lead" is how much richer one team is than the other, all six players added up.

| Minute | Under 5% | 5 to 10% | 10 to 15% | 15 to 20% | 20 to 30% | 30 to 50% |
|---|---|---|---|---|---|---|
| 6 | 52% | 57% | 62% | 67% | 73% | 83% |
| 9 | 53% | 59% | 66% | 72% | 79% | 87% |
| 12 | 54% | 61% | 69% | 76% | 83% | 93% |
| 15 | 54% | 63% | 72% | 79% | 86% | 95% |
| 20 | 55% | 65% | 76% | 83% | 91% | 98% |
| 25 | 56% | 69% | 80% | 89% | 95% | 99% |
| 30 | 56% | 70% | 82% | 91% | 97% | 99%+ |
| 35 | 57% | 71% | 84% | 92% | 97% | 99% |
| 40 | 57% | 71% | 83% | 91% | 96% | 99% |
| 50 | 55% | 64% | 72% | 80% | 89% | |

What that means in souls: a 10 to 15% lead is about 5,600 team souls at 12 minutes, 11,000 at 20, 20,000 at 30 and 29,000 at 40.

- Past 45 minutes leads count for less, because everyone is close to full build. A long game is good for the losing team.
- Down 10% at 20 minutes, you still win about 1 in 4. Down 20 to 30%, about 1 in 11.
- Comebacks are most common while the lead is under 10%. Half of all matches at 20 minutes are still in that range.

## When things fall

Median, and the range that covers the middle 80% of matches. 18,000 matches.

| Event | Usually | Range |
|---|---|---|
| First Guardian of the match | 7:35 | 5:35 to 9:50 |
| Third Guardian | 10:30 | 8:35 to 12:25 |
| All six Guardians | 15:40 | 12:40 to 20:45 |
| First Walker | 14:55 | 12:05 to 19:30 |
| Third Walker | 21:20 | 17:30 to 26:25 |
| Fifth Walker | 27:50 | 22:40 to 34:05 |
| First Base Guardian | 27:00 | 19:25 to 34:25 |
| First Shrine | 31:55 | 23:55 to 40:50 |
| Second Shrine | 33:20 | 25:20 to 42:45 |
| First Mid Boss kill | 28:35 | 22:05 to 36:25 |
| End | 36:30 | 27:15 to 47:20 |

Chance a match is still going: 94% at 25 minutes, 82% at 30, 58% at 35, 32% at 40, 15% at 45, 6% at 50.

Ranked matches end about a minute sooner than standard ones (35:40 against 36:45).

## What an objective lead is worth

Win chance for the team that has destroyed more. Being ahead already is part of the reason, so read this as "how won is this", not "what the building is worth".

| Lead | 15 min | 20 min | 25 min | 30 min |
|---|---|---|---|---|
| 1 more Guardian | 66% | 78% | 88% | |
| 2 more Guardians | 77% | 92% | | |
| 1 more Walker | 68% | 67% | 70% | 76% |
| 2 more Walkers | 86% | 83% | 86% | 91% |
| 3 more Walkers | 97% | 94% | 95% | 98% |

| First team to | Wins |
|---|---|
| kill a Guardian | 61% |
| kill a Walker | 66% |
| kill a Base Guardian | 81% |
| kill a Shrine | 92% |
| kill the Mid Boss | 78% |

## Mid Boss

- 18% of matches never see a Mid Boss kill. 48% see one, 26% see two, 8% see three or more.
- The team that kills it also takes the crystals 92% of the time. So steals happen, but rarely.
- The team that claims it wins 75 to 78% of the time if it happens between 20 and 40 minutes, and 69% after 45.
- About half of all matches that see one are over within 6 minutes of a Mid Boss kill.

## Where an average player's souls come from

Souls earned so far by one average player.

| Source | 9 min | 15 min | 20 min | 30 min | 40 min |
|---|---|---|---|---|---|
| Troopers (ground and air orbs) | 3,500 | 6,000 | 8,100 | 13,300 | 19,500 |
| Hero kills and assists | 1,170 | 2,600 | 4,000 | 7,450 | 11,450 |
| Jungle camps | 300 | 1,130 | 2,000 | 3,850 | 5,500 |
| Crates | 330 | 900 | 1,500 | 2,750 | 3,950 |
| Objectives | 180 | 800 | 1,350 | 2,500 | 3,250 |
| Urn, Rift and other treasure | 0 | 190 | 430 | 1,150 | 2,050 |
| Lost by dying with haunted souls | -45 | -210 | -430 | -870 | -1,240 |

- Troopers are about half of all income at 15 minutes and still over 40% at 30. Missing waves is the main way people fall behind.
- Kills are about a quarter. Jungle is about an eighth.
- An average player has 2.6 deaths at 15 minutes, 3.6 at 20 and 5.4 at 30.
- By 30 minutes an average player has picked up 18 permanent buffs from statues, the urn and similar.

## Is their best player too rich?

Matches where both teams had the same total souls, split by how the richest player on each team compared.

| Their richest player has | 20 min: they win | 30 min: they win |
|---|---|---|
| about the same as ours | 50% | 50% |
| 20% more than ours | 54% | 54% |
| 40% more than ours | 62% | not enough matches |

So one rich enemy in an otherwise even game matters, but less than people feel. The team total matters more. Judge a threat by who is killing you, see [threats.md](threats.md).

## How long you stay dead

Average time dead, per death: about 50 seconds between 20 and 25 minutes, 66 between 25 and 30, 77 between 30 and 35, 83 between 35 and 40, 86 after 40. One death at 30 minutes is long enough for the enemy to take a Walker or the Mid Boss.

## Limits of these numbers

- All ranks are mixed. High rank players farm more and close games faster.
- Leads and wins go together partly because the better team gets both.
- Not measured: how often the urn or Rift is won, and by whom. The public data has no record of it.

## Sources

- [deadlock-api.com](https://deadlock-api.com), public match database. Soul tables: every normal-map match on 2026-12-10. Lead table: one in ten matches from 2026-12-08 to 12-14 (158,000). Objective and Mid Boss times: 18,000 matches spread over 2026-12-03 to 12-20.
