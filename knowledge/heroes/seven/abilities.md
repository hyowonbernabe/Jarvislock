# Seven: abilities

Numbers are from `data/heroes.json` (current patch) unless a line says otherwise. "Spirit" means spirit power. Upgrades cost 1, 2 and 5 ability points and are called T1, T2 and T3.

## In one minute

- **Power Surge is the farm and the poke.** Max it first. Everything you hit, and everyone near them, gets shocked.
- **Static Charge is the fight starter and the escape.** It takes 3.5 seconds to go off, then stuns for up to 2 seconds. It is a threat, not a quick stun.
- **Lightning Ball is damage that walks.** It hurts most when enemies cannot leave: throw it into a doorway or at people who are slowed or stunned.
- **Storm Cloud is a channel.** A stun ends it and a wall blocks it. Silence and sleep do not end it once it is running.
- Points: Power Surge, then Static Charge, then Storm Cloud, Lightning Ball last. See [Skill order](#skill-order).

## Base body and gun

| Stat | Value | Note |
|---|---|---|
| Health | 695, +43 per boon | a boon is a level, gained as your total souls grow |
| Move speed | 6.7m per second, sprint 1.8m, 3 stamina | average, and no escape skill |
| Bullet | 11.23 damage, +0.252 per boon | fires bursts of 3, about 65 damage per second before reloads |
| Magazine | 29 bullets, 2.35s reload | sliding does not use ammo, so slide while shooting (source: BurgerCat build notes, 2026-12-17) |
| Range | full damage to 20m, down to 10% at 58m | medium |
| Headshot | 1.65 times damage | normal |
| Spirit per boon | 1.1 | about 35 free spirit late in the game |
| Melee | light 50, heavy 116 | normal |

## Lightning Ball

| | |
|---|---|
| Cooldown | 26s (6s between charges once you have two) |
| Damage | 75 per second, +0.5 per spirit |
| Size | 4.25m around the ball |
| Lasts | 5s, flies straight, stops when it hits a wall or the floor |
| T1 | +1 charge |
| T2 | hit enemies move 28% slower, and it lasts 1s longer (6s) |
| T3 | +58.5 damage per second (133.5) and +1.75m size (6m) |

**In practice**
- It slows down while it is hurting someone, so it sticks to groups and to whoever runs in the same direction.
- It damages every 0.1s and keeps renewing its slow, so Debuff Reducer barely helps against the slow. (source: deadlock.wiki, 2026-12)
- Throw it a little behind a runner's path, or at the ground in a choke, so it parks there. Aim it slightly down when they stand still. (judgment)
- Watch their stamina. Throw it along the path they must take to leave. (source: Xeratricky, 2026-12-16) People avoid walking into it, so it also closes a door. (source: Zero Discernable Skills, 2026-12-13)
- You can fight standing inside your own ball. (source: Sensu, 2026-12-16)
- Two balls together before T3 beat one ball after T3 on damage, which is why Rapid Recharge is an option once it is maxed.
- Works on buildings, unlike the stun. (source: BasimZB, 2026-12-13)
- It switches on every "deal spirit damage" item many times: Mystic Slow, Healbane, Mystic Vulnerability, Escalating Exposure.

**Damage per second by spirit** (simple math)

| Spirit | Before T3 | After T3 |
|---|---|---|
| 30 | 90 | 149 |
| 60 | 105 | 164 |
| 100 | 125 | 184 |
| 150 | 150 | 209 |
| 200 | 175 | 234 |

**What counters it:** walking sideways, a dash, any wall. It does nothing to a fast enemy in the open unless they are already slowed or stunned.

## Static Charge

| | |
|---|---|
| Cooldown | 42s |
| Reach | 15m to put it on someone, 5m blast |
| Delay | 3.5s |
| Stun | 0.9s |
| Damage | 35, +0.79 per spirit |
| T1 | 20s shorter cooldown (22s) |
| T2 | +7m blast (12m) and +5m reach (20m) |
| T3 | +1.1s stun (2.0s) and +160 damage (195) |

**In practice**
- The charge rides on the enemy you mark. The blast hits that enemy and everyone near them, so the best target is the one who will stand in the middle of their team: a tank diving, or whoever is defending the tower.
- **T1 for one point nearly doubles how often you have it.** It is the best single point after Power Surge T2. (judgment)
- T2 is where it becomes a team stun. With Greater Expansion the blast is about 15.6m and the reach 26m. (simple math)
- T3 went from 1.8s to 2.0s on 2026-10-30. Older guides undersell it.
- Mark someone, then keep your own team away from where you want the fight and hit them as the stun lands. Count to three, throw the ball, shoot.
- **It is slow.** Haze's whole ult lasts 3.5s, Dynamo's 2.75s. To stop a channel like that, the charge must already be ticking before they start.
- As an escape: mark the person chasing you at once. They have to back off or get stunned next to you. (source: BasimZB, 2026-12-13)
- It does nothing to towers and troopers. (source: BasimZB, 2026-12-13)
- Against someone who pressed Unstoppable: mark them when about 3 seconds of it are left, so the stun lands as it ends. (source: Zero Discernable Skills, 2026-12-13)
- Good target at a Mid Boss: whoever comes in to steal it. (source: Xeratricky, 2026-12-16)
- Echo Shard on it gives two stuns in a row, but Echo Shard tests badly on Seven (-2.3, stats). Only when far ahead.
- BurgerCat uses Arcane Surge before every ability except this one. (source: BurgerCat build notes, 2026-11-26)

**What counters it**

| Enemy answer | What happens |
|---|---|
| Dispel Magic, Counterspell, any cleanse during the 3.5s | the charge comes off, no stun |
| Walking away from their friends | only one person is stunned |
| Reactive Barrier | they get a 325 barrier instead of dying in the stun |
| Indomitable | the stun is removed, one time every 55s |
| Unstoppable pressed before it lands | no stun |
| Ethereal Shift, Cube, Frozen Shelter with T3 | dodges or cleans it |

(source: deadlock.wiki, 2026-12, with values from `data/items.json`)

**So:** throw it early to bait the cleanse, and ult on the second one. Or mark the person who has no answer item.

## Power Surge

| | |
|---|---|
| Cooldown | 50s |
| Lasts | 10s |
| First target | 10 shock damage, +0.14 per spirit |
| Jump targets | 10, +0.32 per spirit, up to 4 jumps within 10m |
| How often | once per 3-shot burst |
| T1 | 18s shorter cooldown (32s) |
| T2 | +8 damage on both, much better scaling (+0.37 and +0.55 per spirit), and +3m move speed |
| T3 | lasts 20s, and every shock lowers their spirit resist by 15% for 10s |

**In practice**
- Jump targets take more than the target you shoot. **Shoot the trooper or the tank, not the squishy hero behind them,** when they are bunched up.
- With T3 and a duration item it is up most of the time: 20s becomes about 25.6s with Superior Duration, against a 32s cooldown. (simple math)
- The 15% resist loss makes your ball, stun and ult hit harder too. Shoot first, then use the rest.
- Press it before a wave arrives, clear the wave in a few bursts, then run to boxes or a camp while it is still on.
- T2 gives 3m of speed: it is your best way to leave a fight or reach one.
- It only triggers on the bullet that was fired. Bullets that bounce from Ricochet do not carry it, and Plated Armor can block it. The shock is weaker at long range. (source: deadlock.wiki, 2026-12)
- One shock per burst, so fire rate gives more shocks, but bullet damage does nothing for the shock itself. This is why gun items test badly on Seven. (judgment)

**Damage per burst by spirit, after T2** (simple math, before falloff and resist)

| Spirit | Target you shoot | Each jump target | All four jumps |
|---|---|---|---|
| 30 | 29 | 35 | 138 |
| 60 | 40 | 51 | 204 |
| 100 | 55 | 73 | 292 |
| 150 | 74 | 101 | 402 |

## Storm Cloud (ultimate)

| | |
|---|---|
| Cooldown | 205s |
| Lasts | 7s channel |
| Reach | starts at 10m around you, grows to 30m over 3.5s |
| Damage | 95 per second, +0.6 per spirit, to everyone you can see |
| Movement | you float, 1.5m per second |
| Lightning strike | one per cast: press fire while channelling. 75 damage (+0.5 per spirit) in 7m, throws people away |
| T1 | 55% bullet resist while channelling |
| T2 | lasts 14s, reaches 40m, starts at 15m |
| T3 | +65 damage per second (160) and you fly at 5.5m per second |

**In practice**
- **They must be in your line of sight.** Any wall, pillar or roof makes them safe. Rise above cover, or start it where they have none: the middle of the street, around the Mid-Boss, their base after a tower falls.
- You need open space above you: under a bridge it may not start. (source: KiwiSeal, 2026-11-22, one player's game)
- The cloud reaches up and down without limit, so floating high costs you no range. (source: deadlock.wiki, 2026-12) Height helps you see over walls, but also makes Knockdown stun longer.
- It hits every 0.3s and does half damage to towers and the Patron. (source: deadlock.wiki, 2026-12)
- You cannot use your other abilities while channelling. **Static Charge first, then the ult:** the 3.5s delay on the stun ends as the cloud reaches full size, so the stun holds them inside. (judgment)
- Press Unstoppable or Infuser just before you press the ult. (source: BurgerCat and other build notes, 2026-12) With Superior Duration, Unstoppable lasts about 7s: the whole base ult, or the first half of a T2 one. (simple math)
- Save the lightning strike to push a diver off you, or to throw someone out of cover. It fires once, so do not waste it on the first person in range. (judgment)
- Escalating Exposure adds a stack every 0.7s, up to 12, so it is full after about 8.4s. That is why T2 (14s) and Escalating Exposure belong together. (simple math)
- The strongest use late is on the base push or a Mid-Boss fight, when they cannot leave. (source: BasimZB, 2026-12-13)

**Total damage to one person who stays in it** (simple math, before resists, no Escalating Exposure)

| Spirit | Base (7s) | T2 (14s) | T3 (14s) |
|---|---|---|---|
| 60 | 917 | 1,834 | 2,744 |
| 100 | 1,085 | 2,170 | 3,080 |
| 150 | 1,295 | 2,590 | 3,500 |
| 200 | 1,505 | 3,010 | 3,920 |

**What stops it**

| Stops it | Does not stop it once running |
|---|---|
| Any stun, and Vyper's petrify. Knockdown. Cursed Relic and Grey Talon's trap say they interrupt | Silence, sleep, Silence Wave, Sinclair's rabbit, Slowing Hex, slows, roots, disarm |

- (source: game files, December 2026, through `knowledge/items/by-problem.md`) Lifts and grabs that hold you (Lash, Wraith, Mo & Krill, Danny) count as stuns here. We could not confirm small knock-ups and pulls, so treat a Bebop hook as a danger.
- **Before** you press it, silence, sleep and curse do stop you, because you cannot press anything. So the danger is the second before the ult.
- Some websites say silence cancels it. The game text says it does not. Go with the game text.
- Knockdown is the item enemies buy for you: 2s warning, then a stun that is longer the higher you are, from 45m away. When you see its mark, land behind a wall or press Unstoppable in time.
- Enemies whose own kit can stop it: Lash, Dynamo, Mo & Krill, Wraith, Holliday, Grey Talon, Infernus, Viscous, Vyper, Solomon, Violet, Ivy, Abrams, Danny, Venator near a wall, The Doorman's cart into a wall, another Seven. Paige from anywhere on the map. See `matchups.md`.
- Unstoppable suppresses all stuns if pressed first. Against curse (Cursed Relic, Grey Talon's trap) it probably works too, but that is not confirmed. When it runs out mid ult, you are open again.
- Indomitable removes the first stun by itself. We could not confirm whether the channel survives that first stun.

## Item effects with your kit

| Item | With your kit |
|---|---|
| Escalating Exposure | every ability stacks it. Power Surge and the ult stack fastest. BurgerCat calls it the biggest jump in power |
| Greater Expansion | ball 6m becomes 7.8m, stun blast 12m becomes 15.6m, ult 40m becomes 52m. The best proven 3,200 for Seven |
| Mystic Expansion | the 800 soul first step. Put it on Static Charge |
| Superior Duration | longer Surge, ball, ult, Unstoppable and Infuser. Its first step, Duration Extender, goes on Power Surge |
| Mystic Slow | everything you touch moves 24% slower for 2s, so they stay in the ball and the cloud |
| Lightning Scroll | people hit by the ult get a 0.75s stun and 150 damage after 3s, with a 64% slow. Built from Mystic Slow |
| Spirit Burn | needs 500 spirit damage in 5s on one person. The cloud does that, a T3 ball nearly does. Cuts 70% of their healing |
| Healbane | any shock, ball tick or ult tick applies it |
| Infuser | 75% spirit lifesteal for 7s. Pressed before the ult with 3 or more people inside, it heals you to full |
| Diviner's Kevlar | a 1,000 barrier and 40 spirit when you press the ult |
| Refresher | a second Storm Cloud. Late luxury |
| Rapid Recharge | 2 more balls and 14 spirit on it. Good at 10 to 20 minutes, zero after |
| Cultist Sacrifice | the buff gives +1 ball and 12% range for 160s |
| Surge of Power | goes on Power Surge. 28 spirit and full speed while shooting, but the worst tested popular item on Seven (-2.9) |

(values: `data/items.json`, tests: `data/stats/items/seven.json`)

## Skill order

Unlocks are free and arrive at 0, 500, 1,400 and 3,200 souls **earned**. Every other level gives a point. (game data) The 600 souls you start with do not count, so the scoreboard shows about 600 more: Storm Cloud comes at about 3,800 shown, around minute 6 for a normal Seven.

**BurgerCat's order, the one to follow:** unlock Power Surge, Lightning Ball, Static Charge, Storm Cloud. Then Power Surge T1, T2, T3, Static Charge T1, Lightning Ball T1, Static Charge T2, T3, Storm Cloud T1, T2, T3, Lightning Ball T2, T3.

When each one is ready, if you put every point there (simple math from the level table):

| Upgrade | Souls earned |
|---|---|
| Power Surge T1 | 200 |
| Power Surge T2 | 2,000 |
| Power Surge T3 | 6,000 |
| Static Charge T1 | 6,800 |
| Lightning Ball T1 | 7,600 |
| Static Charge T2 | 9,200 |
| Static Charge T3 | 13,800 |
| Storm Cloud T1 | 14,900 |
| Storm Cloud T2 | 17,400 |
| Storm Cloud T3 | 26,900 |
| Lightning Ball T2, T3 | 32,100 and 48,600 |

- **The order holds up.** In games where all upgrades were bought, "Power Surge, Static Charge, ult, ball" won 70.5% and "Power Surge, ult, stun, ball" 70.8%, against 69.0% for the most common "Power Surge, ball, ult, stun". (stats, our own count, fewer games on the first two)
- **One change worth making:** take Static Charge T1 and Lightning Ball T1 before Power Surge T3. Two cheap points give a stun every 22s and a second ball, and only push Power Surge T3 from 6,000 to 7,600 souls. The most played opening does the same: Power Surge, T1, stun, ball, Power Surge T2, stun T1, ult, ball T1, ult T1, Power Surge T3 (59.5% wins, stats). (judgment)

**What to max first, for all Seven players** (stats, `data/stats/skill_orders.json`)

| Max first | Games | Wins | Take it when |
|---|---|---|---|
| Power Surge | 60% | 57.0% | default. Fast waves, farm and resist loss |
| Lightning Ball | 28% | 56.8% | they stand in chokes, or you play for team fights and have Rapid Recharge |
| Storm Cloud | 10% | 55.9% | they have no stun and like to group up |
| Static Charge | 1% | 53.8% | never first. Second is fine |

- The first two are a tie. Pick by the enemy team, not by the number.

## Sources

- Numbers: `data/heroes.json`, `data/items.json`. Skill orders: `data/stats/skill_orders.json` and the raw match data behind it.
- BurgerCat's | Electricity Storm, build notes in game (build id 267109), versions of 2026-11-26 and 2026-12-17.
- BasimZB, [Seven full gameplay, every decision explained](https://www.youtube.com/watch?v=H2NWuRNVHWQ), 2026-12-13.
- Zero Discernable Skills, [How to win every game as Seven](https://www.youtube.com/watch?v=LnkHtainrM8), 2026-12-13. Xeratricky, [top 9 Seven builds tested](https://www.youtube.com/watch?v=tBcmRI1Go8g), 2026-12-16. Sensu, [ball build](https://www.youtube.com/watch?v=PUxvRxAkd6w), 2026-12-16. KiwiSeal, [Seven](https://www.youtube.com/watch?v=pW0v9ctDE2I), 2026-11-22.
- deadlock.wiki pages for [Seven](https://deadlock.wiki/Seven) and [Storm Cloud](https://deadlock.wiki/Storm_Cloud), read 2026-12-24.
- Claim we did not follow (silence cancels the ult): [deadlockhandbook.com, Seven](https://deadlockhandbook.com/heroes/seven/).
