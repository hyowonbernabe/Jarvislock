# Modes and ranks

Which mode has which rules, and what that changes in your decisions. As of 2026-12-24.

## Quick answers

- **Standard:** no rank at stake, any party size, any skill mix.
- **Ranked:** Beta Season 2, 2026-11-05 to 2027-03-11. Alone or with one friend. Needs 60 Standard wins.
- **Street Brawl:** 4 against 4, one lane, short rounds, no rank. Different items.
- **The map, prices, timers and heroes are the same in Standard and Ranked.** So is the advice in this folder. Street Brawl is its own thing.

## Ranked, Season 2

| Rule | Now |
|---|---|
| To unlock | 60 Standard wins, and heroes with 30 points each (a win gives 2, a loss gives 1). You need at least 3 such heroes |
| Party | alone, or two people at most one rank apart. Eternus: two Eternus players within three subranks |
| Points per match | about 350 up or down |
| Next subrank | 1,000 points |
| Next full rank | 1,500 points for the last step |
| Protection | 3 free losses at the bottom of a full rank, 1 at the bottom of a subrank. **None in Phantom, Ascendant and Eternus** |
| Placement | 8 matches, highest result Ascendant I (up to Ascendant III with a strong last season) |
| Bans | 4 heroes per match |
| Before the match | you may change hero one time and ask for a lane swap. Not after |
| Win streaks | give extra points |
| Leaderboard | 50 ranked matches in 30 days, 15 on one hero for the hero board |
| Someone leaves early | before about 5 minutes the match does not count for the rest |

(sources: Valve patch notes 2026-07-30, 2026-11-05, 2026-11-29. Match data confirms four bans.)

**Simple math:** at 350 a match, three wins more than losses is one subrank, and about 18 wins more than losses is a full rank (judgment, plain arithmetic: five steps of 1,000 and one of 1,500).

## Ranks

Eleven ranks, each with six steps (I to VI). Zero is Obscurus, not placed yet.

| Rank | Share of players | At or above |
|---|---|---|
| Initiate | 1.1% | 100% |
| Seeker | 4.4% | 99% |
| Acolyte | 20.3% | 94% |
| Sentinel | 27.9% | 74% |
| Mystic | 20.8% | 46% |
| Ritualist | 10.7% | 25% |
| Emissary | 6.2% | 15% |
| Oracle | 4.2% | 9% |
| Phantom | 3.1% | 4% |
| Ascendant | 1.1% | 1.3% |
| Eternus | 0.2% | 0.2% |

(stats, December 2026, deadlock-api.com.) The middle player is a Sentinel. "High rank" in our item numbers means Oracle and above.

Old guides use other names (Alchemist, Arcanist, Archon and so on). Those are old names, the list above is current.

## What changes by rank

| | Lower ranks | Oracle and up |
|---|---|---|
| Souls | the normal table | about 10% more at every minute |
| Fights | long, messy, few interrupts | short. Ults get stunned and dodged |
| Buildings | stay up too long | fall right after a won fight |
| Best habit to gain | take a building after each fight, farm waves | trade ultimates one for one, track cooldowns |
| Haze | 54.6% overall | 52.1%. People hear the smoke and stun the ult |
| Wraith | 46.6% overall | 47.2% |
| Seven | 56.5% overall | 54.7% |

Ranked matches are about a minute shorter than Standard ones (stats).

## Decisions that differ in ranked

- Have two or three heroes ready. Haze is banned in 31% of ranked matches (stats).
- Losing by a little costs the same as losing by a lot. So when it is nearly lost, take the risky Mid Boss or the odd fight (judgment).
- With shield losses left at the bottom of a rank, that is the time to try something new. With none left, play your best hero (judgment).
- No surrendering early: 24% of teams 10 to 15% behind at 20 minutes still win (stats).

## Street Brawl

| Rule | Value |
|---|---|
| Teams | 4 against 4, one lane |
| Win | first to 3 rounds |
| Round | 3 minutes, then overtime: respawns get about 25 seconds longer, and 40 longer after 4:30 |
| Buying | none. Before each round you pick from offers: three sets of three items, one from each, one reroll |
| Souls by round | 5,600, 7,400, 9,400, 11,600, 14,600 |
| Ultimates | from round 1 |
| Respawn | 25 to 30 seconds |
| Jungle | no camps |
| Other | ability range slightly shorter, medic healing doubled |
| Legendary items | only here, in rounds 4 and 5 |

(source: game files, build 6950, and the `items` notes. Item picks: [street-brawl.md](../items/street-brawl.md).)

What changes for you:

- No farming, so no soul math. Pick the item that works **now**.
- Everybody is always near each other. Area damage and team healing are worth more, stealth and split pushing less (judgment).
- A round is one or two fights. Use the ultimate in the first good one, it will be back soon enough.
- Seven is comfortable here. Haze lacks lonely targets, and does best second in. Wraith needs a front line (judgment).

**If the player asks a buying question in Street Brawl:** ask which three they see, or read them from the message, and choose. Do not name shop items they cannot get.

## The Broker event (from 2026-12-22)

In Standard and Ranked you get a free pick of one out of three at 7, 14, 21 and 28 minutes. Separate slots, no souls. See [christmas-2026](../events/christmas-2026/README.md). Free picks are not shop advice: always say "take" for a gift and "buy" for the shop.

## Sources

- [Ranked, Beta Season 2, Valve](https://store.steampowered.com/news/app/1422450/view/680766201707627248), and `knowledge/patches/2026-11-05.md`
- Rank names: `data/raw/ranks.json`. Shares and bans: match data from [deadlock-api.com](https://deadlock-api.com), 2026-12
- Street Brawl settings: game files, build 6950, 2026-12-23
