# Seven: builds

Costs and effects are from `data/items.json`. "Value" is win chance added compared with other things bought in the same spot, for Seven only, 2026-12-08 to 12-21, all ranks, with high rank in brackets (stats). About +1 is good, +2 is very good, under 0 means there was usually something better to buy. A `~` means the number is not proven, it could be zero.

The main build is **BurgerCat's | Electricity Storm** (id 267109): 58.2% wins over 26,743 games in December, all versions together. Among popular builds that are still up to date, only two do better. (stats)

**Which style this is for.** The buy order below is for the **Power Surge carry**: you shoot people while Power Surge runs. Playing around the ball or the ult? Read [Ball style and ult style](#ball-style-and-ult-style-what-changes) first, the rest still helps. The three styles are explained in [abilities.md](abilities.md#three-ways-to-play-seven).

## The short answer

1. **Lane:** Monster Rounds, Enchanter's Emblem (Battle Vest instead if both are gun heroes), Mystic Expansion on Static Charge, Healbane, Mystic Slow
2. **First jump in power:** Superior Duration (through Duration Extender on Power Surge) and Greater Expansion by about 12,000 souls, then Spirit Lifesteal
3. **First big item:** Spirit Burn at about 20,000 souls
4. **Then stay alive:** Indomitable (Unstoppable only in [three cases](#indomitable-or-unstoppable))
5. **Finish:** Transcendent Cooldown, Boundless Spirit, Escalating Exposure, Infuser. Infuser earlier only if plain damage kills you. Lightning Scroll only if you ult in most big fights

Every step with its reason, the side routes and the power curve: [best-build.md](best-build.md). This page explains the choices behind it.

Power Surge damage comes from spirit, and your gun gets its damage from levels without buying anything. So spirit, duration and range come first even for a great shooter. Gun items help only the bullets. (the math is in [abilities.md](abilities.md#gun-or-shock-what-does-the-work))

**This is a carry build, not an ult build.** The author says so himself. Farming, sliding, Power Surge and the gun do the work. The ult items (Lightning Scroll, Refresher) are an optional group at the end, not the plan. (source: BurgerCat build notes, 2026-12-17)

## Surge of Power, Fleetfoot and the other Surge items

"Value" is an average over **all** Sevens, and many of them play around the ball or the ult. So we checked how much better or worse each item does for people who shoot. (stats)

- **Main build** is `data/stats/style/seven.json`: matches played with BurgerCat's build, 2026-12-01 to 12-21.
- **Other Surge builds** is our own count of eight other builds made for shooting with Power Surge, same dates, about 60,000 games.
- Just upgrading Power Surge first changes almost nothing (60% of all Sevens do it). Only one item is proven better there: Fortitude, which goes from -0.3 to +1.2.
- Both columns are the item's own value plus the difference for that group. A `~` means the difference is not proven, so trust the "All" column more.

| Item | All Sevens | Main build | Other Surge builds | For this style |
|---|---|---|---|---|
| Mystic Expansion | +1.4 | **+3.3** | +2.4~ | even better than usual. Buy it early |
| Greater Expansion | +2.2 | +3.5~ | +3.6~ | keep it before 20 minutes |
| Mystic Slow | +2.7 | +5.4~ | +3.4~ | good: everyone you shock is easier to hit |
| Lightning Scroll | +2.3 | +3.1~ | +3.3~ | fine if you ult in big fights, it only works through the ult |
| Spirit Burn | +1.4 | +1.5~ | +2.1~ | your first big item. How to set it off: [below](#spirit-burn-or-escalating-exposure-first) |
| Transcendent Cooldown | 0.0~ | 0.0~ | **+2.9** | third big item in the build: Power Surge should hardly ever stop |
| Improved Spirit | +0.3~ | +0.3~ | **+1.8** | good filler, and a step to Boundless Spirit |
| Boundless Spirit | 0.0~ | -0.1~ | **+1.3** | good late, after Transcendent Cooldown |
| Infuser | +0.2~ | +0.7~ | +0.9~ | fine: heals you while you shoot into a group |
| Leech | -1.4 | -1.6~ | +0.1~ | average at best. Infuser first |
| Fleetfoot | -2.6 | **0.0** | -2.8~ | **a fair buy if you slide and shoot all the time,** otherwise skip |
| Surge of Power | -2.9 | **-0.9** | **-1.4** | **less bad than for others, still below average.** If you love it, buy it before 10 minutes, never at 15 |
| Enduring Speed | -1.9 | -0.4~ | -0.9~ | skip unless they are full of slows |
| Spiritual Overflow | -1.6 | -1.1~ | -2.6~ | skip. See below |
| Mercurial Magnum | -2.0 | -2.3~ | 0.0~ | not before 24 minutes. Late, for good aim, it does the least harm, see below |
| Titanic Magazine | -1.6 | -5.9~ | -0.6~ | no. Sliding is your big magazine |
| Quicksilver Reload | -2.1 | -4.2~ | -1.4~ | no, for the same reason |
| Refresher | +0.7 | -1.0~ | **-1.9** | skip. It is for the ult style |
| Spirit Resilience | +0.8 | **-2.4** | -0.1~ | only when two spirit heroes keep killing you, not by habit |
| Reactive Barrier | +1.2 | -1.3~ | **-1.6** | only against a stun you can name, not by habit |
| Indomitable | +1.8 | +0.4~ | +0.4~ | still the default anti stun item |
| Unstoppable | -0.9 | +0.6~ | -1.9~ | behind Indomitable in a direct test, except perhaps on the main build |

**What this teaches**

- **Surge of Power looks made for you and still loses.** It gives 28 spirit to Power Surge, 20% fire rate for the first 8 seconds of every Power Surge and full speed while shooting. On paper that is 18 to 27% more Surge damage. But it costs 2,400 on top of Extra Spirit (3,200 without it) at the time when Greater Expansion, Superior Duration and Mystic Vulnerability are waiting, and those help the stun too. (judgment)
- **Fleetfoot** removes the slowdown while shooting (you normally walk at 75%), makes slides 35% longer and gives a short burst of speed. That is worth 1,600 only if you use it every fight. Buy it after Mystic Expansion and Healbane, never before.
- **Spiritual Overflow** is the biggest Surge boost on paper: 25% fire rate and 38 spirit. It fills after about 8 bullet hits on the same enemy, a few more from far away, and lasts 15 seconds. (source: deadlock.wiki, read 2026-12-24; if that table is older than the September change, it is about 12) So filling it is not the problem. Still, in matches it stays under average for every kind of Seven (stats), and we do not know why. Good players like it, the numbers do not.
- **Good aim is no reason to buy gun items.** Heads already give you 65% more bullet damage for free. If you want one anyway, take Mercurial Magnum late, in place of Boundless Spirit. After 24 minutes it is level with Boundless Spirit on its own, but for people who already own Superior Duration, Spirit Burn and Escalating Exposure it is 5.5 points behind. Before 24 minutes it is clearly worse. (stats; source: BurgerCat build notes, 2026-12-17, allows the swap)
- **Fire rate and magazines** do not pay here. The slide gives free ammo, and a spirit item makes the stun and the ball stronger as well.

### Item against item

Both items bought in the same few minutes by players who were equally rich. The number is how many points more often the first one wins. "Not clear" means the difference is smaller than the noise. (stats, our own count from deadlock-api.com, 2026-12-01 to 12-21)

| Test | Minutes | All Sevens | Power Surge upgraded first | Main build |
|---|---|---|---|---|
| Enchanter's Emblem against Opening Rounds | 0 to 10 | +1.3 | +2.8 | +3.1 |
| Superior Duration against Surge of Power | 5 to 24 | +4.6 | +5.2 | not clear |
| Greater Expansion against Surge of Power | 5 to 24 | +4.7 | +5.0 | not clear |
| Healbane against Fleetfoot | 5 to 24 | +1.5 | +1.8 | not clear |
| Indomitable against Unstoppable | 16 to 40 | +2.7 | +2.7 | not clear |
| Indomitable against Infuser | 16 to 40 | +1.8 | +1.4 | not clear |
| Spirit Burn against Infuser | 24 to 40 | +3.4 | +2.5 | not clear |
| Spirit Burn against Indomitable | 24 to 40 | +1.8 | +1.2 | +3.2 |
| Spirit Burn against Escalating Exposure | 16 to 24 | +3.3 | +2.8 | not clear |
| Spirit Burn against Escalating Exposure | 24 to 40 | +4.1 | +3.8 | +5.5 |
| Lightning Scroll against Indomitable | 24 to 40 | +1.1 | +1.8 | +4.1 |
| Lightning Scroll against Boundless Spirit | 24 to 40 | +2.0 | +2.4 | +3.1 |
| Boundless Spirit against Transcendent Cooldown | 24 to 40 | +1.2 | +0.7 | not clear |
| Mercurial Magnum against Boundless Spirit | 24 to 40 | level | +0.8 | too few |

- What this cannot see: what else the two players already owned. It is fairest for the late items, which are all bought at about the same time.
- The buy order below follows it, with exceptions. Indomitable comes before the other big items. Lightning Scroll is left out, because it only works through the ult. Transcendent Cooldown comes before Boundless Spirit, although the table has Boundless slightly ahead: among owners of Spirit Burn, against Escalating Exposure as the next big item, the Cooldown was 4.5 ahead and Boundless 3.4, and it keeps Power Surge going. (stats, judgment)

### Spirit Burn or Escalating Exposure first

Most builds, the main one too, buy Escalating Exposure first. We buy Spirit Burn first. (stats, our own count, 2026-12-01 to 12-21)

- **Same souls, 13,000 to 18,000, first big item:** Spirit Burn wins 4.9 points more often for people who upgrade Power Surge first (noise 1.3).
- **Bought at 16 to 24 minutes:** +2.8 for them, +4.1 in high rank (noise 3.2). At 24 to 40 minutes +5.5 on the main build (noise 2.7).
- **The other measure is much smaller:** in the item values for 10 to 20 minutes Spirit Burn is only about 1 point ahead. So the direction is safe, the size is not. Think of 1 to 4 points.
- **Why it can be true although Exposure looks bigger on paper:** Exposure needs about 12 seconds of hits to fill. With three enemies together Spirit Burn adds more damage for about the first 8 seconds, after that Exposure is ahead, and in a full 20 seconds it adds about four times as much. Most fights at 20 minutes are short, and the burn also cuts healing by 70%. (simple math, judgment)
- **How to set it off:** one enemy must take 500 spirit damage from you in 5 seconds. A jump hurts more than the shock on your target, so **the people next to your target burn first**. With this build at 20,000 souls, 5 seconds of Power Surge do about 590 to the target and 790 to each neighbour if every burst lands. So the neighbours burn when you land 7 of 10 bursts. The target needs 9 of 10, or the stun or the ball on top. (simple math, before resists)
- **Not Escalating Exposure first against tanks either.** Counting only games against that hero, Spirit Burn stays ahead: Dynamo and Kelvin by about 5 points, Abrams, Mo & Krill, Warden and Victor by about 4. Exposure is also behind Lightning Scroll and Boundless Spirit there. (stats, our own count, bought between 13,000 and 30,000 souls) So on paper it fits tanks, in matches it is a late item.
- **A lone tank** hardly ever burns from shocks alone. Put the stun on them first, then four bursts. (simple math)

### If you still have an older version of the build

The author rebuilt the early game on 2026-12-02. The current version is from 2026-12-17. If your page starts with Sprint Boots, Surge of Power and Arcane Surge, it is old: update it in the build browser, or skip Surge of Power, Sprint Boots, Enduring Speed, Toxic Bullets and Spiritual Overflow and follow the order below. The new items simply upgrade better: Duration Extender into Superior Duration, Mystic Vulnerability into Escalating Exposure, Improved Spirit into Boundless Spirit. (source: BurgerCat build notes, 2026-12-17) Item changes by patch: `knowledge/patches/by-item.md`.

## Buy order by souls

For the Power Surge carry. BurgerCat's build with changes that tests support, finished around Power Surge. Not in that build at all: Mystic Slow, so say "that is outside your build" for it. It is worth it, see [below](#worth-leaving-the-build-for). What each step does and when to skip it: [best-build.md](best-build.md).

| Total souls | Buy | Pay now | Why now |
|---|---|---|---|
| 800 | Monster Rounds | 800 | faster camps and waves, and the door to Cultist Sacrifice stays open. +0.9 against Extra Regen. High-Velocity Rounds (outside the build) is level with it for people who upgrade Power Surge first, take it if you want gun damage in lane |
| 2,400 | Enchanter's Emblem, or Battle Vest if both lane enemies shoot | 1,600 | the best lane item you have. 18% spirit resist, and 15 spirit while you are above 65% health. The Vest against two guns is judgment |
| 3,200 | Mystic Expansion on Static Charge | 800 | the best 800 souls on Seven. It becomes Greater Expansion |
| 4,800 | Healbane | 1,600 | every shock applies it. Nobody heals? Duration Extender now |
| 6,400 | Mystic Slow | 1,600 | everyone you shock is slower and easier to hit. It also brings spirit to 4,800 one step sooner |
| 8,000 | Duration Extender on Power Surge | 1,600 | first half of the next item. Have 3,200? Buy that directly |
| 9,600 | Superior Duration | 1,600 more | spirit passes 4,800, a big bonus. Surge runs a quarter longer |
| 12,000 | Greater Expansion | 2,400 more | wider stun, and shocks jump 13m instead of 10m |
| 13,600 | Spirit Lifesteal | 1,600 | brings vitality to 4,800: base health bonus goes from +20% to +38%. Becomes Infuser later |
| 20,000 | Spirit Burn | 6,400 | first big item, see [above](#spirit-burn-or-escalating-exposure-first). About minute 21 for a normal Seven |
| 26,400 | Indomitable | 6,400 | removes the first stun by itself. Nobody can stun you? Transcendent Cooldown, then Boundless Spirit. Pass through Reactive Barrier if you need help sooner |
| 32,800 | Transcendent Cooldown | 6,400 | Power Surge ready after 24s and running for 26. From here on you may need a slot, see [what to sell](#what-to-sell-and-when) |
| 38,800 | Boundless Spirit | 6,400 | 30 spirit and 15% more of all you have. Sell Monster Rounds here |
| 45,200 | Escalating Exposure | 6,400 | through Mystic Vulnerability. Late fights are long enough to fill it |
| 50,000 | Infuser | 4,800 more | replaces Spirit Lifesteal, so it needs no new slot. Plain damage, not stuns, kills you? Buy it earlier |
| any time after Transcendent Cooldown | Lightning Scroll | 4,800 more | only if you ult in most big fights: the ult now stuns too. Replaces Mystic Slow, so no new slot |

- **Cultist Sacrifice** is not in this line. If you want it, buy it out of Monster Rounds before 10 minutes, see [Cultist Sacrifice or not](#cultist-sacrifice-or-not). Every later total is then 2,400 higher.
- **Why Indomitable first,** although Transcendent Cooldown and Lightning Scroll both test ahead of it: it keeps you alive while you carry the most souls, and dying in a stun is how a rich Seven loses the game. (judgment)
- **Why Lightning Scroll is only a route:** it tests level with Transcendent Cooldown or about 1 point better, but it only works through the ult.
- **Mystic Slow this early:** before 10 minutes it is 2.6 points ahead of Duration Extender for people who upgrade Power Surge first, from 10 to 16 minutes the two are level. (stats) In high rank there is a hint the other way, but only 260 people bought it that early (-5.6, noise 6.7). So in high rank Duration Extender first is just as reasonable. (judgment)
- The average Seven ends a match with about 45,000 souls (stats), so most games stop around Escalating Exposure.
- With Transcendent Cooldown or Superior Cooldown next to Superior Duration, Power Surge may never stop. See [how long it is up](abilities.md#how-long-it-is-up).
- Already bought both Emblem and Battle Vest? Then vitality is at 4,800 with Healbane, and Spirit Lifesteal can wait until after Spirit Burn.

### Why 4,800 in each group first

The shop pays a bonus for how much you have spent on each group (weapon, vitality, spirit), and it makes its biggest leap at 4,800:

| Spent on one group | Weapon: gun damage | Vitality: health | Spirit: spirit |
|---|---|---|---|
| 3,200 | +18% | +20% | +19 |
| **4,800** | **+46%** | **+38%** | **+38** |
| 8,000 | +62% | +46% | +52 |
| 11,200 | +74% | +50% | +59 |
| 16,000 | +86% | +54% | +66 |
| 22,400 | +100% | +60% | +75 |
| 28,800 | +115% | +66% | +100 |

- Spirit first, then vitality. Weapon is worth it only with Cultist Sacrifice.
- When you sell an old vitality item, check you do not drop below 4,800 in vitality: that costs 18% health.

## Cultist Sacrifice or not

For all three styles.

You eat a big neutral for 170% souls and a 160 second buff (10% or more weapon damage, health, one more Lightning Ball charge, 12% range, so shocks jump further too).

- **All ranks: -0.9. High rank: +0.9.** Same item, opposite result. It pays only if you use it on time, every time. (stats)
- Bought before 10 minutes it is about even (-0.3~). At 10 to 20 minutes it is -1.3, after that worse. **So: before 10 minutes or never.** (stats)
- Use it on the biggest neutral you can find at about 8 minutes, then every 4 and a half minutes. (source: popular build notes, 2026-12)
- Good trick: press it, push your wave in, then take a big camp on their side with the buff while they clear the wave. (source: BasimZB, 2026-12-13)
- The author sells it at 35,000 to 40,000 souls. The numbers say you can sell it earlier.
- **Most games: skip it.** The buy order above does, and reaches every step 2,400 souls sooner.

## The optional routes: when to take each

These are the author's side groups. The value is for all Sevens. Where it differs for this style, the table above wins.

| Item | Cost | Value | Take it when | Instead of |
|---|---|---|---|---|
| Suppressor | 1,600 | -0.7 (-0.2~) | two fast shooting guns in lane: Haze, Wraith, Infernus, Vyper, Drifter | Mystic Slow waits |
| Battle Vest | 1,600 | +0.5 in lane | gun lane | Enchanter's Emblem |
| Spirit Shielding | 1,600 | +0.1~ (+3.6) | one burst caster in lane: Lash, Pocket, Lady Geist, Mina | Healbane, for now |
| Reactive Barrier | 1,600 | +1.2 (+2.5) | a stun or grab you can name: Abrams, Bebop, Mo & Krill, Haze, Lash. After 10 minutes. Turns into Indomitable | Spirit Lifesteal, for now |
| Debuff Reducer | 1,600 | -0.4~ (-0.8~) | only as a step to Unstoppable or Spellbreaker | nothing: do not buy it alone |
| Rebuttal | 800 | +0.9~ | Billy, Abrams or another puncher in lane and you can parry | Monster Rounds |
| Weapon Shielding | 1,600 | -2.2 (+1.4~) | almost never. Reactive Barrier is better | |
| Spirit Resilience | 3,200 | +0.8 (+0.1~) | two or more spirit damage heroes keep killing you. Clearly worse on the main build (-2.4) | Spirit Burn waits |
| Dispel Magic | 3,200 | -0.2~ (+1.4~) | burns, bleeds, silence, roots. Not for ults, not while stunned | Spirit Burn waits |
| Metal Skin | 3,200 | -4.3 (-3.5) | last answer to a Haze whose ult keeps killing you. Less bad against her, still about -1.7 | Bullet Resilience |
| Bullet Resilience | 3,200 | -0.8 (+1.0~) | guns keep killing you after Reactive Barrier and Indomitable. The better choice of the two gun armours at 3,200 | Metal Skin |
| Counterspell | 3,200 | -2.6 (-3.0~) | one big single cast you can parry: Lash, Sinclair, Lady Geist | |
| Fleetfoot | 1,600 | 0.0 on this build | you slide and shoot in every fight | Spirit Lifesteal waits |
| Arcane Surge | 1,600 | +0.7 in lane | before 10 minutes, for early speed. -1.5 after that | Healbane waits |
| Toxic Bullets | 3,200 | -1.1 (-1.0~) | one enemy with huge health must die and nobody else cuts healing | Spirit Burn waits |
| Warp Stone | 3,200 | -2.5 (-4.7) | you keep dying to melee divers and have no way out | |
| Spellbreaker | 6,400 | -0.7 (+1.8~) | one hero kills you with one spirit hit: Lash, Danny, Warden, Lady Geist | Boundless Spirit waits |
| Plated Armor | 6,400 | -3.9 (-1.9~) | rich, and Infernus' bullets keep you burning. Less bad against him, still about -1.6 | |
| Unstoppable | 6,400 | -0.9 (-1.2) | see [Indomitable or Unstoppable](#indomitable-or-unstoppable) | Indomitable |
| Indomitable | 6,400 | +1.8 (+3.0) | default against stuns | |
| Lightning Scroll | 6,400 | +2.3 (+1.5~) | you use the ult in most big fights. Right after Transcendent Cooldown, out of Mystic Slow | Boundless Spirit waits |
| Refresher | 6,400 | +0.7 (-0.4~) | *ult style only:* very late, ult maxed, one fight decides the game | the weakest thing you own |
| Rapid Recharge | 3,200 | +0.4 (+0.3~) | *ball style only:* you max the ball. +1.3 at 10 to 20 minutes, nothing later | Healbane or Mystic Vulnerability |
| Leech | 6,400 | -1.4 (-1.4~) | Infuser without a button. It also heals from bullets, so a shooter gets more out of it. About average then | Infuser |
| Crippling Headshot | 6,400 | -3.5 | the author's answer to tanks, but it tests badly. Use Spirit Burn and Escalating Exposure on tanks | |
| Siphon Bullets | 6,400 | -4.9 | same as Crippling Headshot: no | |
| Juggernaut | 6,400 | -2.4 (-3.8~) | Warden, or two melee heroes hunting you | Infuser waits |
| Echo Shard | 6,400 | -2.3 | two stuns in a row on Static Charge, only when far ahead | |
| Transcendent Cooldown | 6,400 | 0.0~ (-0.6~) | third big item in the build: Power Surge can then run almost without a break. Superior Cooldown at 3,200 (+0.6) is most of it | nothing |
| Spirit Rend | 3,200 | -2.1 (-1.8) | no. Escalating Exposure and Power Surge T3 already cut spirit resist | |
| Slowing Bullets | 1,600 | -4.9 | never. Mystic Slow does the same job far better | Mystic Slow |
| Quicksilver Reload | 1,600 | -2.1 | no. Same reason as Mercurial Magnum, its upgrade | |
| Mercurial Magnum | 6,400 | -2.0 (-2.9~) | no, except late with good aim, in place of Boundless Spirit. A reload when you press Surge, which sliding gives for free | |
| Silencer | 6,400 | -3.5 | no | |
| Ethereal Shift | 6,400 | -4.5 | no. The author says after 60,000 souls if everyone jumps you | |

Answer items (Unstoppable, Metal Skin, Counterspell, Spellbreaker, Plated Armor) look worse than they are, because people buy them when a game already goes badly. Still, they are the second choice: first the better tested answer (Reactive Barrier into Indomitable), then one of these if one named enemy keeps winning the game. (judgment)

### Worth leaving the build for

Not in BurgerCat's list, but proven on Seven. Say "this is outside your build" when you suggest one.

| Item | Cost | Value | When |
|---|---|---|---|
| Mystic Slow | 1,600 | +2.7 (+2.3~) | good at every stage. Fifth item in the buy order above, then a step to Lightning Scroll |
| Diviner's Kevlar | 6,400 | +2.4 (+2.9~) | *ult style:* after 25 minutes, 1,000 barrier when you press the ult |
| Trophy Collector | 1,600 | +2.3 (-5.0~, almost nobody) | bought in lane, only if your team is getting many kills early |
| Fortitude | 3,200 | -0.3, but +1.2 for players who upgrade Power Surge first. Few people buy it in high rank, and there is a hint that it does badly there | 375 health, and 1.5m of speed above 75% health. For keeping your distance when guns wear you down |
| Bullet Resist Shredder | 1,600 | +1.0 (-0.8~) | 10 to 20 minutes, for a gun heavy team of yours |
| Superior Cooldown | 3,200 | +0.6 (+0.1~) | more Surge, more stuns and balls. A step to Transcendent Cooldown |

## Which big item first: Unstoppable, Infuser or Spiritual Overflow

The author leaves this open. Value for all Sevens when bought at 10 to 20, 20 to 30 and after 30 minutes (stats):

| Item | 10 to 20 | 20 to 30 | After 30 | High rank, all game |
|---|---|---|---|---|
| Indomitable | +2.3 | +2.2 | +1.4 | +3.0 |
| Infuser | +0.5~ | +0.7~ | -0.1~ | +1.1~ |
| Unstoppable | -1.0 | -1.0 | -0.8 | -1.2 |
| Spiritual Overflow | -2.3 | -1.5 | -1.7 | -0.5~ |

- **Default: Spirit Burn, then Indomitable.** Spirit Burn is not in the table because it beats all four. Of these four Infuser is second, but Transcendent Cooldown and Boundless Spirit beat it too, so it is the last buy unless you need the healing earlier.
- **You cannot finish one Power Surge without being stunned:** Indomitable first, then Spirit Burn. Indomitable is good even when rushed.
- **Nobody on their team can stop you:** Transcendent Cooldown, then Boundless Spirit, right after Spirit Burn.
- **Infuser first** when plain damage kills you instead of stuns. Press it with Power Surge on and shoot into a group: every shock heals you. You already own its first step, Spirit Lifesteal.
- **Unstoppable first** only in the three cases in the next section.
- **Not Spiritual Overflow first,** in any style. It does worse than Indomitable and Infuser in every column, and it uses up the Spirit Lifesteal that Infuser is built from. If you want its spirit, Boundless Spirit tests better.
- Do any of these before Spirit Burn? Usually only the cheap first step, Reactive Barrier at 1,600, when stuns are killing you. Against a fed Haze go on to Indomitable at once.

## Indomitable or Unstoppable

Ask: **what stops me from shooting?** In the ult style the question is what stops the ult, the answer is the same.

**Indomitable, however many stuns they have.** Bought at the same time by equally rich players it wins 2.7 points more often, also for people who upgrade Power Surge first. Unstoppable does not get better against teams with many stuns. (stats) To be honest about it: the author calls Unstoppable core and "much better", and on this exact build the numbers cannot tell the two apart.

| | Indomitable | Unstoppable |
|---|---|---|
| Value, all Sevens | +1.8 (+3.0) | -0.9 (-1.2) |
| Value, main build | +0.4~ | +0.6~ |
| How | automatic: removes the next stun, chain, root, sleep, silence or fear, once every 55s | you press it first: 5.5s (about 7s with Superior Duration) of no stuns at all |
| Also gives | a barrier of 325 plus 2 per spirit, so about 475 at 20 minutes and 585 at 30, and 20% off every ability cooldown, both when it removes something. Always 10% of both resists | 125 health, 25% shorter debuffs |
| Fails when | they have two stuns, or it was already used up. It does nothing against Dynamo's hole and Apollo's ult | you press it late, or while stunned or asleep |
| First step | Reactive Barrier 1,600, useful against a stun you can name | Debuff Reducer 1,600, weak alone |

**Unstoppable instead, in three cases** (judgment):
1. You play around the ult.
2. Dynamo's hole is what kills you. Indomitable does nothing there, and Unstoppable must be pressed before he catches you. (Neither saves you from Apollo's ult: Spellbreaker softens the hit.)
3. You own Indomitable and it was already used up in your last two deaths. Then add Unstoppable.

- **A fed Haze and stuns on the same team?** The one who kills you decides. Asleep or caught alone: Indomitable. Dynamo ends every fight: Unstoppable.
- Press Unstoppable as you walk in with Power Surge on, or a moment before the ult.
- We could not confirm that a channel survives the stun Indomitable removes. If your ult keeps getting stopped with Indomitable, switch to Unstoppable.

## The best tested items on Seven

For all Sevens together. For shooters see the table further up.

| Item | Cost | Value | Bought by | Usual minute |
|---|---|---|---|---|
| Mystic Slow | 1,600 | +2.7 (+2.3~) | 15% | 21 |
| Diviner's Kevlar | 6,400 | +2.4 (+2.9~) | 3% | 38 |
| Lightning Scroll | 6,400 | +2.3 (+1.5~) | 15% | 34 |
| Greater Expansion | 3,200 | +2.2 (+3.6) | 49% | 24 |
| Indomitable | 6,400 | +1.8 (+3.0) | 20% | 32 |
| Spirit Burn | 6,400 | +1.4 (+1.2~) | 25% | 34 |
| Mystic Expansion | 800 | +1.4 (+1.5) | 50% | 11 |
| Superior Duration | 3,200 | +1.3 (+1.7) | 61% | 23 |
| Reactive Barrier | 1,600 | +1.2 (+2.5) | 17% | 21 |
| Spirit Resilience | 3,200 | +0.8 (+0.1~) | 17% | 29 |
| Enchanter's Emblem | 1,600 | +0.7 (+0.8~) | 44% | 12 |
| Refresher | 6,400 | +0.7 (-0.4~) | 17% | 37 |
| Healbane | 1,600 | +0.6 (+0.8~) | 56% | 16 |
| Opening Rounds | 1,600 | +0.6 (-0.4~) | 11% | 8 |
| Spirit Lifesteal | 1,600 | +0.5 (+0.7~) | 78% | 17 |
| Escalating Exposure | 6,400 | +0.4 (-0.4~) | 79% | 24 |

- Escalating Exposure looks average partly because almost everyone buys it. Bought before 20 minutes it is +1.0, Spirit Burn +2.0.

### Popular but weak on Seven

Titanic Magazine -1.6 (22% buy it), Extended Magazine -0.8, Intensifying Magazine -2.8, Suppressor -0.7, Leech -1.4, Spiritual Overflow -1.6, Spirit Rend -2.1, Ballistic Enchantment -1.1, Toxic Bullets -1.1, Surge of Power -2.9, Fleetfoot -2.6. (stats) The pattern: magazines, fire rate and gun finishers lose to spirit, range and duration. For shooters Surge of Power and Fleetfoot are less bad, the others are not proven to be.

## By game stage

**Lane (first 8 to 10 minutes).** Weak kill power, strong wave clear. One cheap gun item, one 1,600 defence that fits the lane, then Mystic Expansion. Skip a second defence item unless you are dying.

**Mid (10 to 25 minutes).** You want to be the richest player in the match. Superior Duration and Greater Expansion before any 6,400 item: with their first steps in hand they cost only 4,000 more together, and they test higher at this stage. Buy Reactive Barrier here if anyone is hunting you in the jungle.

**Late (25 minutes on).** One anti stun item, then Transcendent Cooldown and damage, Infuser last. Infuser earlier only when plain damage kills you. Ask "what stopped me last time" and buy that answer.

### When you are ahead

- Superior Duration straight away, Greater Expansion, then Spirit Burn by about minute 18. If nobody heals, skip Healbane for now to get there sooner.
- Then your anti stun item: a fed Seven who dies in a stun hands the game back.
- Late: Transcendent Cooldown, then Boundless Spirit.

### When you are behind

- No Cultist, no big item yet. Buy the cheap steps: Mystic Expansion, Healbane, Duration Extender, Mystic Slow. Every one of them works alone. Reactive Barrier only against a stun you can name.
- Spirit Resilience for 3,200 only if spirit damage is what keeps killing you.
- Stay on waves and boxes under your own towers. Your wave clear is as good behind as ahead.
- Your ult still wins a base defence, in every style. Save it for that. (judgment)

## What to sell, and when

Selling gives half back, or all of it within 12 seconds. You have 9 item slots, plus up to 3 more as your team destroys enemy Walkers (source: deadlock.wiki, 2026-12). Sell in this order when full:

1. Monster Rounds, High-Velocity Rounds, Extra Regen and Sprint Boots, whichever you have.
2. Battle Vest, any time after lane.
3. Opening Rounds and Arcane Surge if you bought them, after 15 to 20 minutes.
4. Cultist Sacrifice, by 35,000 souls at the latest.
5. Enchanter's Emblem, once Indomitable is in and you need the slot. With the buy order above that is for Boundless Spirit at the latest, if no Walker is down.
6. Healbane, once you own Spirit Burn, but not against a healer (all named in the row "Healers" of the swap table below). Spirit Burn can burn each enemy only once every 20s, Healbane works all the time, and the two add up. Sell something else there.
7. Mystic Slow, if you still need room and did not turn it into Lightning Scroll.

Never sell Superior Duration, Greater Expansion or Spirit Burn.

## Buttons to press

- You can hold at most 4 items that need a button (source: deadlock.wiki, 2026-12). BurgerCat's current version reaches 4 (Cultist, Fleetfoot, Unstoppable, Infuser). With the changes here it is 2 or 3, which leaves room for Dispel Magic.
- Order for a Surge fight: Static Charge, Power Surge, step out and shoot, Infuser when you are hurt.
- Order for a big ult: Static Charge, Infuser, Unstoppable, Storm Cloud. Press everything **before** the ult.

## Swap table: if they have this, buy that

| They have | Buy | Instead of | Because |
|---|---|---|---|
| Gun heroes in lane | Battle Vest, then Suppressor | Enchanter's Emblem | 18% bullet resist, then 28% slower shooting on them |
| Spirit heroes in lane | Enchanter's Emblem, then Spirit Shielding | Battle Vest | 18% spirit resist, then a 300 barrier on burst |
| One stun or grab that catches you farming | Reactive Barrier, then Indomitable | Unstoppable | automatic. Good for Sevens in general, about average on this build |
| Two or more stuns or grabs | Reactive Barrier, then Indomitable. Unstoppable if you play for the ult or Dynamo's hole is what kills you | Spirit Burn waits, if you cannot finish one Power Surge | Indomitable takes the first one. Unstoppable gives about 7s of free shooting with Superior Duration, or most of a base ult |
| Knockdown bought for you | Indomitable, or Unstoppable if you ult a lot | nothing, it is in the order | on the ground it hurts little. In the ult you have 2s from the mark to the stun |
| Healers (Abrams, Victor, Lady Geist, Mo & Krill, Kelvin, Nurse Harrow, Ivy, Dynamo, Warden) | Healbane as second 1,600 item, Spirit Burn at 20,000 souls, both kept to the end | nothing, both are in the order | 35% less healing cheap, then 70% |
| Mostly spirit damage | Enchanter's Emblem kept, then Infuser. Spirit Resilience if two of them still kill you | Healbane | 18% and 30% resist. Resilience does clearly worse than usual on this build |
| One huge spirit hit (Lash, Danny, Warden, Lady Geist) | Spellbreaker | Boundless Spirit waits | cuts one big hit by 65% every 9s |
| A fed Haze | Reactive Barrier, then Indomitable, then your next damage item | Unstoppable | they take the sleep that starts her kill. Bullet Resilience only if her gun still kills you after that, Metal Skin last |
| Infernus carrying | Suppressor, Dispel Magic, Indomitable | Spirit Burn waits | takes the burn off, and with it his 35% cut to your damage. Plated Armor only when rich |
| Tanks who walk through your damage | Healbane, Spirit Burn, later Boundless Spirit. Escalating Exposure late, as in the order | Crippling Headshot, Siphon Bullets | the gun versions test badly on every kind of Seven |
| Runners, or people who dodge your shots | Mystic Slow, Greater Expansion | Boundless Spirit | every shock slows by 24%. For the ult style add Lightning Scroll |
| Heroes who shoot further than you (Vindicta, Violet, Grey Talon) | nothing special: play corners | | past 30m a quarter of your damage is gone, and no item fixes that |
| People who evade bullets (Haze, Mirage) | Greater Expansion | gun items | shoot the one next to them, the jump needs no bullet |
| Spirit resist stacked | Escalating Exposure, Power Surge T3, Mystic Vulnerability | Boundless Spirit | cut resist before adding spirit |
| Dispel Magic or Counterspell on your stun target | nothing: mark someone else, or bait it first | | Dispel Magic takes 52s to come back, Counterspell only 23s |
| They split up and farm | Superior Cooldown | Lightning Scroll | more Surge, stuns and balls, fewer big ults |

For problems not in this table see `knowledge/items/by-problem.md`.

Mystic Vulnerability from two players does not add up, so check whether a teammate has it. (source: popular build notes, 2026-12)

## Lots of spirit users, or lots of stuns?

| | Many spirit damage heroes | Many stuns and controls |
|---|---|---|
| How you die | from half health to dead in one combo | held in place, Surge or ult wasted |
| First buy | Enchanter's Emblem, Spirit Shielding | Reactive Barrier |
| Middle | Infuser, or Spirit Resilience if you still die | Indomitable. Unstoppable for ult play or against Dynamo's hole |
| Big item | Spirit Burn, later Spellbreaker against one huge hit | Spirit Burn after the anti stun item |
| Skills | Static Charge T2 and T3 early, to keep them off | Storm Cloud later, Power Surge and stun first |
| How to play | hit first from 20m, heal with Infuser while you shoot | wait until two of their stuns are used, then walk in with Surge |

**Silence or slow items for you?** Neither. Silence Wave (-5.1), Silencer (-3.5), Slowing Hex (-2.2), Cursed Relic (-6.4) and Knockdown (-2.1) all test badly on Seven. (stats) Your stun already does that job. Let a gun hero or a support buy them.

## Ball style and ult style: what changes

Lane, Superior Duration, Greater Expansion and the anti stun item stay the same in every style.

### Ball style

- **When:** they fight in doorways, tunnels and on objectives, or your shots do not land today.
- **Level:** ball maxed first or right after Power Surge T2.
- **Buy instead:** Extra Charge in lane into Rapid Recharge before 20 minutes (+1.3 then, nothing later). Mystic Expansion goes on Lightning Ball. Skip Fleetfoot and Surge of Power.
- **Same:** Healbane, Mystic Vulnerability, Escalating Exposure. Balls stack it faster than bullets.

### Ult style

- **When:** they have no reliable stun and like to group up.
- **Level:** Storm Cloud T2 by about 15 minutes, T3 after.
- **Buy instead:** Mystic Slow into Lightning Scroll (+2.3), Diviner's Kevlar (+2.4), Infuser, and very late Refresher. Unstoppable if they have two stuns.
- **The rule of this style:** no ult without the stuns gone or an answer on you.

### Builds people play

Win rates are of whole builds, so good players picking a build can lift it. (stats, `data/builds/seven.json`, 2026-12)

| Style | Build | Games | Win | What it does |
|---|---|---|---|---|
| **Power Surge carry** (this file) | BurgerCat | 26,743 | 58.2% | |
| Power Surge, gun heavy | Renon's Eternus Seven (id 270816) | 4,904 | 60.6% | Ballistic Enchantment, magazines and Battle Vest, then duration, Escalating Exposure, Leech. Few games, strong players |
| Power Surge all rounder | SHAWBH | 71,944 | 54.4% | still uses Surge of Power and Enduring Speed. Lowest win rate of the big builds |
| Carry or ult finish | Parzelion | 159,740 | 58.9% | same middle, then splits: gun carry finish, or Indomitable, Infuser, Greater Expansion, Lightning Scroll |
| Ball | Ball Out with Seven | 126,783 | 58.4% | Mystic Expansion and Rapid Recharge for the ball, ball maxed first |
| Ball into ult | Spam Balls and Super Ultimate | 212,239 | 57.3% | Extra Charge, Extra Spirit and Mystic Expansion on the ball in lane, big ult late. The most played |
| Tanky all rounder | JonJon | 86,112 | 56.7% | Battle Vest and magazines early, then Unstoppable, Infuser, Leech, Spellbreaker |
| Stun every fight | Sensu | 70,726 | 56.3% | Suppressor, Titanic Magazine and Spirit Shielding early, then cooldown items and Rapid Recharge |
| Ult | Shmuck | 70,628 | 56.2% | everything for one big Storm Cloud |

- **More gun in the Power Surge style?** Renon's build wins a lot in few hands. The single gun items still test below average on Seven, so do not copy the magazines. Aim is what carries that build. (judgment)

## How to choose the next item in a match

1. Is a cheap core step still missing (Mystic Expansion, Healbane, Mystic Slow, Duration Extender)? Buy it.
2. What killed me or stopped me from shooting the last two times? Buy that row of the swap table if I have no answer yet.
3. Under 20 minutes and nobody is killing me: Superior Duration, Greater Expansion, Spirit Lifesteal, Spirit Burn in that order.
4. After that: Indomitable, Transcendent Cooldown, Boundless Spirit, Escalating Exposure, Infuser. Infuser earlier if plain damage kills me, Lightning Scroll after the Cooldown if I ult in most big fights.
5. Check slots, buttons and what they already own before saying it.

## What other good players say

- **Xeratricky graded BurgerCat's older version B-,** from a ball player's view: the ball is maxed last and Surge of Power is weak. The numbers agree on Surge of Power. On the ball they do not: maxing it second or last wins about the same. (source: 2026-12-16)
- **Gamer Guides picks a spirit carry around Power Surge as its main build,** not the gun version: Power Surge maxed first, Mystic Vulnerability, Duration Extender, Escalating Exposure, Spirit Burn. It differs from this page on Cultist Sacrifice, Unstoppable and Spiritual Overflow, which it likes more. (source: Gamer Guides, 2026-11-26, before the balance patch of 2026-11-30)
- **Slide for ammo** is the habit build authors repeat most: BurgerCat, Classic Seven, Natan. Natan adds: slide in the rhythm of the bursts, and take Fleetfoot so shooting does not slow you. (source: build notes, 2026-11 and 2026-12)
- **Greater Expansion is only "decent" for Power Surge,** says BurgerCat. For the jumps alone that is true. The numbers like it because it also makes the stun much bigger. (source: build notes, 2026-12-17)
- **2bStron9er and GVS on order:** a vitality item before the big weapon or spirit one, so you do not drop dead, and no expensive gun item before Escalating Exposure. (source: build notes, 2026-11-20 and 2026-12-21)
- **Escalating Exposure at 14 to 15 minutes** is where Sensu starts to look for fights. Before it he avoids risky ones. (source: Sensu, 2026-12-07 and 12-21)
- **Suppressor** is loved in lane by Sensu and Xeratricky, above all against Infernus and Violet. On average it tests slightly negative, so buy it for a reason and sell it first.
- **Leech or Infuser:** Xeratricky prefers Leech outside ult builds, and BurgerCat allows the swap. The numbers prefer Infuser, by less for shooters than for others.
- **Do not carry a big bag.** 7,000 unspent souls means you fight as a weak hero. (source: Sensu, 2026-12-12)

## Christmas Broker picks

Free picks at 7, 14, 21 and 28 minutes are not in this file. See `knowledge/events/christmas-2026/`.

## Sources

- Item numbers: `data/items.json`. Values: `data/stats/items/seven.json`, high rank and time splits from the raw data behind it. Builds: `data/builds/seven.json`.
- Style values: `data/stats/style/seven.json`, and our own count from deadlock-api.com item statistics for the builds 990781, 312162, 969063, 270816, 955360, 759205, 246349 and 580912, 2026-12-01 to 12-21.
- BurgerCat's | Electricity Storm (id 267109), build and author notes in game, version of 2026-12-17, and 2026-11-26 for the older one.
- Notes inside the other builds listed, read in game data: Renon (2026-11-16), 2bStron9er (id 990781, 2026-11-20), GVS (id 969063, 2026-12-21), SHAWBH (id 418191, 2026-12-23), Classic Seven (id 955360, 2026-11-02), Natan (id 236324, 2026-11-10).
- BasimZB, [Seven full gameplay, every decision explained](https://www.youtube.com/watch?v=H2NWuRNVHWQ), 2026-12-13.
- Sensu, [ball build in Eternus](https://www.youtube.com/watch?v=ob6P3Dszvjw), 2026-12-07, [60% win rate build](https://www.youtube.com/watch?v=ugTDrjTkyq8), 2026-12-12, [Seven's balls](https://www.youtube.com/watch?v=nFHkiFroz-c), 2026-12-21.
- Xeratricky, [top 9 Seven builds tested](https://www.youtube.com/watch?v=tBcmRI1Go8g), 2026-12-16.
- Gamer Guides, [Seven build](https://gamer-guides.com/deadlock/seven-build/), updated 2026-11-26.
- Slots and button limit: [deadlock.wiki](https://deadlock.wiki/Items), read 2026-12-24. Hits to fill Spiritual Overflow: [deadlock.wiki](https://deadlock.wiki/Spiritual_Overflow), read 2026-12-24.
