# Haze: builds

Costs and effects are from `data/items.json`. "Value" is win chance added compared with other things bought in the same spot, for Haze only, 2026-12-08 to 12-21, all ranks, with high rank in brackets (stats). About +1 is good, +2 is very good, under 0 means there was usually something better to buy. A `~` means it is not proven, it could be zero.

The main build is **Renon's Gun Haze** (id 239009), version 308 of 2026-12-09. Everything here assumes you have it open in the shop.

## The short answer

1. **Start:** Extra Spirit, Rapid Rounds, Swift Striker, Extra Health
2. **Lane slot:** Enchanter's Emblem (spirit lane) or Battle Vest (gun lane), **instead of** Active Reload and Kinetic Dash
3. **Path:** Bullet Resist Shredder, then Silence Wave, or Slowing Hex, or most often neither
4. **Core:** Burst Fire, Surge of Power, Hollow Point. "Core" means these three on every Haze page, Silencer is not part of it
5. **First big item:** Silencer, then Fortitude. You keep dying or are behind: Fortitude before Hollow Point
6. **Then a route:** the answer to what kills you, then Mercurial Magnum if your daggers hit, then Ricochet, Tank or Raw Damage

Whole enemy team known? [routes.md](routes.md) picks the path and the route, with 19 worked teams.

Haze is a gun hero. About 72% of the damage is the gun and 28% is abilities (source: deadlockitembuilder.com, 2026-12).

## How good is this build?

- It won 53.0% of 83,043 games in December, all versions together. An average Haze wins 54.6%. The other popular Haze builds win 52.5% to 57.9%. (stats)
- Part of that is who plays it, so it does not prove the build is bad. But the item numbers point at the same weak spots.
- The skeleton is good: Swift Striker, Bullet Resist Shredder, Surge of Power, Burst Fire, Fortitude, Silencer and the tank route all test well.

**The smallest changes that help**, every one with items from the build's own groups:

| # | Change | Why |
|---|---|---|
| 1 | Enchanter's Emblem or Battle Vest instead of Active Reload | +2.6 (+3.8) or +1.0 (+1.0) against -1.5 (-2.8). Same price |
| 2 | Skip Kinetic Dash, buy Bullet Resist Shredder there, on every path | +1.5 (+1.3) against -3.0 (-3.2). The build has the Shredder only on the silence path. For players of this exact build the gap is smaller but still there from minute 10 on, see below |
| 3 | Silencer as a fixed buy right after the core, the first 6,400 item | +1.5 (+1.6) against 0.0~ (-0.4) for Lucky Shot and -0.2~ (-1.2) for Ricochet. The build keeps it in an optional group |
| 4 | No path at all when nobody asks for it | Silence Wave -0.7 (-1.6), Slowing Hex -0.8 (-1.4). They need a name |

**Tested on this build itself** (our own count, only games played with build 239009, 2026-12-01 to 12-21, deadlock-api.com):

- Bought in the first 10 minutes, at the same price and about the same minute: Battle Vest 56.5% wins, Active Reload 53.8%. Bullet Resist Shredder 58.2%, Kinetic Dash 56.0%. That speaks for changes 1 (with the Vest) and 2.
- At the same souls and in the same minutes the gap holds: the Shredder is 4.3 points ahead of Kinetic Dash in minutes 5 to 10 and 6.9 in minutes 10 to 16 (high rank 7.8 and 7.9). For players of this exact build it is 1.0 (not proven) and 4.2 (proven). Emblem is 4.7 ahead of Active Reload in minutes 5 to 10, Battle Vest 2.6 (high rank 6.9 and 3.6), and in this build the Vest 2.4. (stats)
- **How items do for players of this exact build**, compared with all Hazes. Add it to the item's own value. Only proven rows:

| Better on this build | | Worse on this build | |
|---|---|---|---|
| Quicksilver Reload | +4.4 | Boundless Spirit | -3.3 |
| Vampiric Burst | +3.3 | Lucky Shot | -2.9 |
| Extra Stamina | +3.3 | Bullet Resist Shredder | -1.8 |
| Glass Cannon | +3.1 | Silence Wave | -1.4 |
| Capacitor | +2.8 | | |
| Spirit Shielding | +2.4 | | |
| Kinetic Dash | +2.2 | | |
| Inhibitor | +1.9 | | |
| Bullet Lifesteal | +1.8 | | |

- What to take from it: **Inhibitor or a tank item before Lucky Shot**, and Vampiric Burst is a real option if you have a free button. Kinetic Dash (-3.0 and +2.2) and the Shredder (+1.5 and -1.8) end up only half a point apart by this count, but at the same souls the Shredder is clearly ahead from minute 10 on (see above). The numbers say little about items that nearly everyone buys. (stats, `data/stats/style/haze.json`)
- Direct test of skipping: with Shredder and without Kinetic Dash 55.2% wins (10,122 games), the other way round 52.9% (32,325). Battle Vest without Active Reload 54.6% (1,712), Active Reload without Emblem or Vest 53.0% (60,857), Emblem without Active Reload 58.1% (only 489). The Shredder is usually bought later than Kinetic Dash, so some short lost games land in the group without it and make that gap look bigger than it is.
- Slowing Hex bought in the first 10 minutes won 57.2%. That is no worse than its neighbours, so change 4 rests on the general numbers only.
- Enchanter's Emblem: only about 1,800 players of this build bought it, mostly late, and won 52.0%. Its good number comes from all Haze games in lane.
- First big buys between 20 and 30 minutes: Silencer 66.1%, Lucky Shot 59.2%, Ricochet 58.9%. Part of this gap is that richer players get to Silencer.
- **After lane, at the same souls:** which of the three 3,200 items you buy first hardly matters (within 0.6 points). As the second one, Burst Fire is 1.0 ahead of Surge of Power and 1.9 ahead of Fortitude, in high rank 2.7 and 6.0. As first 6,400 item Silencer is ahead of Ricochet by 2.9 and Lucky Shot by 1.5, in high rank 4.2 and level. (stats, [best-build.md](best-build.md))

What the author's order does better: Active Reload and Kinetic Dash bring you to 4,800 in weapon at about 8 minutes, which is +46% weapon damage much earlier than here. If you win every lane that way and always hit the reload, keep Active Reload and only skip Kinetic Dash. What it misses: with the author's items you never reach 4,800 in vitality, so you stay at +20% health instead of +38%. One Emblem or Vest fixes that. (judgment from the shop bonus table)

## Buy order by souls

The first six buys are the same on every path. "About when" is a normal Haze (stats, `knowledge/game/matches-by-numbers.md`).

| Total souls | About when | Buy | Cost | Why now |
|---|---|---|---|---|
| 800 | start | Extra Spirit | 800 | dagger damage, 5 more bullets, turns into Surge of Power |
| 1,600 | 2 min | Rapid Rounds | 800 | more shots means more Fixation stacks |
| 2,400 | 4 min | Swift Striker | 800 more | 20% fire rate, the best cheap damage you can buy |
| 3,200 | 5 min | Extra Health | 800 | you are fragile. Turns into Fortitude |
| 4,800 | 7 min | Enchanter's Emblem or Battle Vest | 1,600 | Emblem against spirit lanes, Vest against gun lanes. Under 65% health they keep the 18% resist and lose the rest |
| 6,400 | 9 min | Bullet Resist Shredder | 1,600 | dagger and Fixation T1 both switch it on |

Then your path:

| Step | Plain path | Slowing Hex path | Silence Wave path |
|---|---|---|---|
| 1 | Burst Fire (9,600, 13 min) | Slowing Hex (8,000, 11 min) | Silence Wave (9,600, 13 min) |
| 2 | Surge of Power (12,000, 15 min) | Burst Fire (11,200, 14 min) | Burst Fire (12,800, 15 min) |
| 3 | Hollow Point (15,200, 17 min) | Surge of Power (13,600, 16 min) | Surge of Power (15,200, 17 min) |
| 4 | Silencer (21,600, 22 min) | Hollow Point (16,800, 19 min) | Hollow Point (18,400, 20 min) |
| 5 | Fortitude (24,000, 24 min) | Silencer (23,200, 23 min) | Silencer (24,800, 25 min) |
| 6 | first route item (30,400, 28 min) | Fortitude (25,600, 25 min) | Fortitude (27,200, 26 min) |
| 7 | second route item (33,600, 30 min) | first route item (32,000, 29 min) | first route item (33,600, 30 min) |

- Surge of Power always goes on Sleep Dagger.
- **What may go before Silencer:** the answer to whatever killed you the last two times (even before Burst Fire), Unstoppable if every ult gets stopped, Spirit Resilience (3,200) against a fed enemy who hits with spirit. In that order, see [routes.md](routes.md), step 3. Everything after it moves back by about 3 minutes. Four or more spirit heroes without a fed one: Spirit Resilience right after Silencer.
- **Burst Fire comes first of the three.** Bought in the same minutes at the same souls it beats Surge of Power by 0.5 points before minute 16 and 1.6 after, and Fortitude by 0.7 and 1.9. In high rank the gap after minute 16 is 2.8 and 2.5. Among players of this exact build only the lead over Fortitude is proven. The exception: rich enough to buy one of them before minute 10? Then Fortitude, it beats both others by 2.9 there. (stats)
- **After Silencer, when nobody forces you:** Fortitude (24,000 souls, 24 min), Quicksilver Reload into Mercurial Magnum (30,400, 28 min), Spirit Resilience (33,600, 30 min), Crippling Headshot (40,000, 35 min, outside the build), Frenzy. You hit heads better than daggers? Swap Magnum and Crippling Headshot. The full list is in [best-build.md](best-build.md).
- **Hollow Point before Fortitude** is the aggressive order. Owners of Burst Fire and Surge of Power do 3.2 points better with Hollow Point than with Fortitude at the same souls (noise 0.5), on the main build 4.1 (1.2), in high rank 2.9 (2.2). People buy health when they are already losing, so tests flatter skipping it: take it as "costs nothing measurable". Usually shot first or dying? Fortitude first. (stats)
- All three paths have 4,800 in weapon and spirit by 17 minutes. Vitality waits for Fortitude, at 24 to 26 minutes, because this order kills first. Dying a lot? Fortitude before Hollow Point fills vitality early.
- On the silence path you may skip Surge for now and have Silencer sooner, if one caster is winning the game.
- An average Haze ends a match with about 45,000 souls. That is the core, Silencer, Fortitude, and two or three route items (stats).

### Why 4,800 in each group

The shop pays a bonus for how much you have spent on each group (weapon, vitality, spirit), and it makes its biggest leap at 4,800:

| Spent on one group | Weapon: gun damage | Vitality: health | Spirit: spirit |
|---|---|---|---|
| 3,200 | +18% | +20% | +19 |
| **4,800** | **+46%** | **+38%** | **+38** |
| 6,400 | +54% | +42% | +45 |
| 8,000 | +62% | +46% | +52 |
| 11,200 | +74% | +50% | +59 |
| 16,000 | +86% | +54% | +66 |

- Weapon: Swift Striker and Burst Fire. Vitality: Fortitude and Emblem or Vest.
- Spirit, and this is the clever part of the build: Silence Wave with Bullet Resist Shredder is exactly 4,800, and Slowing Hex with Surge of Power is exactly 4,800. So is Shredder with Surge. Each path pays for its own bonus.

## Decision 1: Extra Spirit or Extended Magazine first?

| Item | Cost | Value | Turns into | Take it when |
|---|---|---|---|---|
| Extra Spirit | 800 | +0.8 (+1.1) | Surge of Power | **Default, on every path.** The build says hex path only, but the numbers like it everywhere |
| Extended Magazine | 800 | 0.0~ (-0.6) | Titanic Magazine or Escalating Resilience | you know you go silence, you hit few headshots and always run dry, or two guns in lane and you want Escalating Resilience later |

## Decision 2: silence, hex, or plain?

Decide around 9 minutes, when you have the Shredder. Count points with the "Path" column in [matchups.md](matchups.md): bold 1, light a half, fed counts double. **Silence from 4, hex from 3, else plain.** Below 20,000 souls one enemy who beat you twice in the same way is enough too. Whole teams worked out: [routes.md](routes.md).

| | Silence Wave path | Slowing Hex path | Plain path |
|---|---|---|---|
| Take it when | they beat you **with** abilities: big casts, lots of stuns and other crowd control | they get **away** with abilities: dash, fly, grapple, teleport | neither, or your team already has the tool |
| Names from the author | Yamato, Lady Geist, Holliday, Mo & Krill's ult | Calico, Lash, Abrams, Shiv | |
| More names (judgment) | Seven, Celeste, Dynamo, Grey Talon, Paige, Pocket, Rem, Warden | Mina, Vindicta, Danny | Venator, Vyper, Victor, Kelvin, Infernus, Rat King |
| Costs | 3,200 | 1,600, then Surge | nothing extra |
| Stops | every ability, for 3s, a group, 40m | movement abilities and movement items, 3.5s, one target, 25m | |
| Too late when | the ult is already running | they already left | |
| Later | sell it for Silencer or Cursed Relic | sell it for a big item or Cursed Relic | |

- **"They have lots of crowd control":** silence if the count allows it, never hex. A stun is an ability, and hex does not stop it. Add Unstoppable late.
- **"They have lots of spirit users":** plain or silence, then **Silencer**, and Ricochet after Mercurial Magnum if they stand together. The bounces silence the people next to your target and make their spirit damage 25% softer, which helps your whole team.
- **Both kinds:** the enemy who is winning the game decides. Still equal: silence, because a hero's own dash is an ability too. Their normal stamina dash and items like Warp Stone still work.
- **Never both items.** Together they cost 4,800 for two tools that both score under average.
- **When to press it:** silence before they start, from smoke or right before the dagger wakes them. Hex when they turn to leave, or as they jump at you.

## Decision 3: which late route?

After Silencer, look at how fights go. The full list of questions, the order to ask them in and the test results are in [routes.md](routes.md), step 4.

| The game looks like this | Route | Order |
|---|---|---|
| Two or more stand near your target in most fights | **Ricochet** | Silencer, Mercurial Magnum, Ricochet. Most of your daggers miss: skip Magnum. One fed hero or much healing: Inhibitor right after Silencer |
| Long fights, enemies with 2,500 health or more, you often live at low health | **Tank**, after Mercurial Magnum | Frenzy first. Two or more huge heroes: Siphon Bullets, Healing Tempo, then Frenzy |
| You are ahead, they have little armour, you win by picking people | **Raw Damage** | Lucky Shot |
| You die to spells | **Anti-Spirit** first | Spirit Resilience, then back to a route |
| You die to guns | **Anti-Gun** first | Inhibitor, then back to a route |
| You die while stunned, or your ult keeps getting stopped | **Utility** | Unstoppable, then back to a route |
| They bought lots of bullet armour | **Utility** | Armor Piercer |

Who each group is for, what it replaces and what to sell. Names are the "Later" picks in [matchups.md](matchups.md). (judgment)

| Group | Against | It takes the place of | Sell for it when full | Order inside |
|---|---|---|---|---|
| Ricochet | teams that stand together: Paige, Rem, Celeste, Solomon, Harrow. Inhibitor for Lady Geist, Warden, Shiv, Ivy, Harrow | Raw Damage | Slowing Hex or Silence Wave, then Emblem or Vest | Silencer, Mercurial Magnum, Ricochet. Skip Magnum if most daggers miss. Inhibitor right after Silencer against one fed hero or much healing |
| Tank | big health: Mo & Krill, Warden, Dynamo, Kelvin, Rat King, Abrams. After Mercurial Magnum | Ricochet | the path item, then Emblem or Vest | Frenzy first. Two or more huge heroes: Siphon Bullets, Healing Tempo, then Frenzy |
| Raw Damage | soft or slow targets that cannot reach you: Kelvin, McGinnis | Ricochet | the path item, then Titanic Magazine | Lucky Shot |
| Anti-Spirit | Seven, Infernus, Celeste, Graves, Grey Talon, Mina, Calico, Pocket, Lash, Vindicta | in lane the Vest and Active Reload, later one damage item | lane sustain first, then Emblem once Spirit Resilience is there | Emblem in lane, Spirit Resilience, then Dispel Magic or Spellbreaker |
| Anti-Gun | Venator, Drifter, Silver, Wraith, Vyper | in lane the Emblem and Active Reload, later one damage item | lane sustain first, then Vest once Inhibitor is there | Vest in lane, Inhibitor late (it sits in the Ricochet group). Metal Skin only for Venator's ult |
| Utility | Unstoppable: Dynamo, Lash, Mo & Krill, Bebop, Danny, Holliday, Yamato, Solomon, Billy. Armor Piercer: Mirage, or stacked armour | the second damage item | the path item | one item only, for one named problem |
| Spirit | teams with Metal Skin, or a game where your daggers land | Raw Damage | Titanic Magazine, then the path item | Spiritual Overflow with less than 18,000 souls in total (before about 20 minutes), or Mercurial Magnum after that. Not both |
| Aim Training | nobody in particular. Enduring Speed against many slows | nothing in the core | first things to sell themselves | Enduring Speed only |

- You can mix. A usual full build is Silencer, one defensive answer, and two route items.
- Fortitude right after Silencer is your health before the second big damage item. Something killed you twice: its answer comes before Fortitude.
- They stand together **and** are big: Mercurial Magnum, then Ricochet, then Siphon Bullets. You miss most daggers? Start with Ricochet.
- No free slot for the next route item? Sell the path item. On the silence and hex paths Silencer already takes the ninth slot, so the next new item needs a tenth slot or the path item sold.
- Nothing fits: Mercurial Magnum if more than half of your daggers hit. Else Frenzy if you often live on low health, Crippling Headshot if you hit heads (outside the build), else Lucky Shot.

### Ricochet route

| Item | Cost | Value | Take it when | Skip it when |
|---|---|---|---|---|
| Silencer | 6,400 | +1.5 (+1.6) | almost always, first of the three. +1.9 when bought before 20 minutes | nobody on their team casts anything that matters, which is rare |
| Ricochet | 6,400 | -0.2~ (-1.2) | two or more enemies stand within 13m of your target, and you already carry a bullet effect. 60% of players buy it and the average gain is zero | they split up, or you mostly shoot objectives: no bounce off those |
| Inhibitor | 6,400 | +0.2~ (+1.6) | one or two people decide their fights. They deal 30% less and heal 40% less for 5s | against Victor (proven worse, -2.1). Best against Lady Geist (proven better, +1.2) |

Ricochet only spreads what your bullets already carry. Bought first and alone it is just 18% fire rate. That is why Silencer comes first here, although the build lists Ricochet first. As the first 6,400 item, at the same souls, Silencer does 2.9 points better than Ricochet, 4.2 in high rank ([best-build.md](best-build.md)). Parzelion agrees on the idea: rushing Ricochet only fits a Haze who farms and does not fight. (stats, judgment; source: Parzelion, video of about 2026-12-18)

### Tank route

| Item | Cost | Value | Take it when | Skip it when |
|---|---|---|---|---|
| Frenzy | 6,400 | +1.6 (+1.6) | late, around 30,000 souls. Under half health you get 40% fire rate, speed and shorter stuns for 10s | they kill you from 60% to dead in one combo: it never switches on |
| Siphon Bullets | 6,400 | +0.2~ (+0.9) | enemies have 2,500 health or more, or fights last long. Steals 2.5% of max health per tick | quick fights against fragile heroes |
| Healing Tempo | 6,400 | +1.5 | only after Siphon Bullets: the stolen health should count as a heal and keep its 35% fire rate running (source: Renon, build notes, 2026-12-09, not tested by us) | without Siphon. Lifesteal does not set it off |

Few people play this route, and it tests best after 30 minutes. If you like staying in the fight, make it your normal ending. (stats, judgment)

### Raw Damage

| Item | Cost | Value | Take it when | Skip it when |
|---|---|---|---|---|
| Hollow Point | 3,200 | +0.1~ (-1.0) | you shoot from range and stay healthy: 35% weapon damage and 10% armour shred, only above 65% health | you are usually shot first: then it is off most of the time, take Fortitude first |
| Lucky Shot | 6,400 | 0.0~ (-0.4) | you have all your fire rate already. A quarter of your bullets hit twice as hard, plus 30% ammo | you still miss a defensive item |

The build puts both straight after Burst Fire. Hollow Point is part of the core here, before Silencer: at the same souls, owners of Burst Fire and Surge of Power do better with it than with Fortitude (test under Buy order by souls). People buy health when they are already losing, so read that as "costs nothing measurable". Lucky Shot is mixed evidence: it holds up well in tests at equal souls, but players of this exact build do 2.9 points worse with it than other Hazes. So for Lucky Shot: Silencer first, then Inhibitor or a tank item. (stats)

### Utility options

| Item | Cost | Value | Take it when | Replaces or sells |
|---|---|---|---|---|
| Unstoppable | 6,400 | -0.7 (-0.9) | a stun, lift or curse keeps ending your ult: Dynamo, Lash, Bebop, Danny, Mo & Krill, Holliday, Yamato, Solomon, Billy. Press it right before the ult. Hint: skip it against Vyper | Ricochet or Lucky Shot. Build it from Debuff Reducer |
| Armor Piercer | 6,400 | +0.4~ (+0.5) | two or more of them stack bullet armour or own Plated Armor. Bad before 20 minutes, and against Victor | Siphon Bullets. Start with High-Velocity Rounds |
| Cursed Relic | 6,400 | -2.8 (-1.1) | one fed carry or a Metal Skin user decides every fight and you can get within 20m. Poor for most players, but Parzelion seems to build it in both recent videos (heard in the voice chat captions) to hold one person during a pick | sell Silence Wave or Slowing Hex for it, as the author says |
| Vampiric Burst | 6,400 | +0.1~ (-0.8) | you die in the middle of fights and have a free button. 5s of 75% lifesteal and 34% fire rate. Players of this build do 3.3 points better with it than other Hazes. Built from Bullet Lifesteal | a damage item |
| Titanic Magazine | 1,600 | -0.1~ (-0.2) | you run dry in every fight and hit few heads. Does nothing for the ult, which uses no ammo | Extended Magazine turns into it |
| Capacitor | 6,400 | -0.8 (-0.5) | before 20 minutes only, against one very slippery hero. +1.0 early, about -1.1 after | Slowing Hex |
| Glass Cannon | 6,400 | -0.6 (-0.2) | far ahead before 20 minutes (+1.4), and they cannot reach you | not together with a losing team: a death takes a stack |
| Fury Trance | 3,200 | -1.2 (-2.0) | almost never. It silences you for 6.5s, so press it only after the ult has started | - |

### Anti-Spirit

| Item | Cost | Value | Take it when | Skip it when |
|---|---|---|---|---|
| Enchanter's Emblem | 1,600 | +2.6 (+3.8) | **lane, whenever at least one enemy there hits with spirit.** +3.5 before 10 minutes, counted over all lanes | after 20 minutes: about zero, then negative |
| Spirit Resilience | 3,200 | +1.0 (+1.5) | two or more spirit damage heroes, or one fed. Good at every stage. The best answer here | they are mostly guns |
| Dispel Magic | 3,200 | +0.6~ (+0.6) | burns, bleeds, marks, sketches and roots: Infernus, Shiv, Violet, Mirage | stuns are the problem: you cannot press it while stunned |
| Indomitable | 6,400 | +0.6~ (-1.1) | you get caught out alone. Works by itself, no button | you need the ult safe on demand: that is Unstoppable |
| Spellbreaker | 6,400 | +0.5~ (+0.5) | one hero kills you with one big spirit hit: Lady Geist, Pocket | many small hits: Spirit Resilience |
| Reactive Barrier | 1,600 | -0.7~ (-0.2) | only as the first quarter of Indomitable, when that is your next big item | any other time, in lane too. At the same souls it is 7.0 points behind Emblem and 4.8 behind Battle Vest in minutes 5 to 10, and 3.2 behind Silence Wave in minutes 10 to 16. It does not stop a pull |
| Spirit Shielding | 1,600 | -0.8 (+0.6) | only one big burst in lane keeps killing you and you already have Emblem | otherwise, Emblem is far better |
| Counterspell | 3,200 | -2.1 (-4.9) | one slow, visible cast and you are good at parrying | almost always |

### Anti-Gun

| Item | Cost | Value | Take it when | Skip it when |
|---|---|---|---|---|
| Battle Vest | 1,600 | +1.0 (+1.0) | **both lane enemies shoot,** then instead of Emblem. +1.9 before 10 minutes | after 20 minutes it turns negative |
| Escalating Resilience | 3,200 | -0.5~ (+2.0) | you started with Extended Magazine and two guns are on you. High rank players do well with it | you started with Extra Spirit |
| Bullet Resilience | 3,200 | -1.3 | two gun heroes kill you late and you cannot wait for Inhibitor | one gun hero: Inhibitor does more |
| Plated Armor | 6,400 | -3.1 (+0.6) | late, against bullets that carry effects: an enemy Infernus, Drifter or Silver. Few buyers | as a default |
| Metal Skin | 3,200 | -3.8 (-7.5) | one gun ult kills you every fight and you can press it in time: Venator | everything else. Worst item in the group that people really buy |
| Weapon Shielding | 1,600 | -4.1 | never | always. Battle Vest or Inhibitor instead |

### Spirit Route

| Item | Cost | Value | Take it when | Skip it when |
|---|---|---|---|---|
| Mercurial Magnum | 6,400 | +0.3~ (+1.5) | you max Sleep Dagger, or they use Metal Skin. On Sleep Dagger: it refills the gun and adds spirit damage to bullets. Built from Quicksilver Reload (1,600), which does well on this build | you max Fixation and rarely hit daggers |
| Spiritual Overflow | 6,400 | +0.2~ (+1.8) | you can have it with less than 18,000 souls in total, before about 20 minutes (+2.9). After that zero, and behind Silencer. Built from Spirit Lifesteal | late |
| Rapid Recharge | 3,200 | -0.4~ (+1.2) | Smoke T3 is done and they cover you in debuffs. More smokes, more cleanses | before Smoke T3 |
| Boundless Spirit | 6,400 | -1.6 (-0.9) | no | always: you do not scale with spirit enough |
| Echo Shard | 6,400 | -5.9 | no | always. A second dagger is not worth 6,400 |

The first two are as good as the gun routes on average, and better in high rank (+1.5 and +1.8, Lucky Shot -0.4, Ricochet -1.2). Take one of them if your daggers land, never the last two. (stats)

### Aim Training with move speed

A group for practice games and fun, not for climbing.

| Item | Cost | Value | Note |
|---|---|---|---|
| Enduring Speed | 1,600 | +0.3~ (-1.1) | the one good pick here: +2m speed and 25% slow resist. Against teams full of slows |
| High-Velocity Rounds | 800 | -0.2~ (+1.8) | bullets arrive faster, easier to hit flyers. Better late (+1.4 or more after 20 minutes). Turns into Armor Piercer |
| Leech | 6,400 | -0.6 (-0.5) | lifesteal and health. Slightly under average |
| Fleetfoot | 1,600 | -0.7 (-0.4) | fine in lane, bad later |
| Headhunter | 3,200 | -2.2 | built for one big bullet, you shoot many small ones |
| Radiant Regeneration | 3,200 | -2.9~ | about 2,000 buyers, so nobody knows |
| Blood Tribute | 3,200 | -2.8 | drains 50 health a second on a fragile hero |
| Golden Goose Egg | 800 | -2.9 (-7.3) | you give up 12% damage in lane for souls later. Bad for a hero who wins by lane fights |

### Lane sustain

| Item | Cost | Value | Note |
|---|---|---|---|
| Grit | 800 | -0.5~ (-0.6) | the best of the group. Turns into Reactive Barrier, Spirit Shielding or Weapon Shielding |
| Extra Regen | 800 | -1.2 (-0.6) | only if you are poked out of lane and Extra Health is already bought |
| Restorative Shot | 800 | -1.7 (-1.7) | same |
| Healing Rite | 800 | -3.9 (-0.8) | gets cancelled by any damage. Skip |

Extra Health (+1.3) does the same job better than all four. Buy it before any of them. (stats)

## Worth leaving the build for

Good items the build does not list:

| Item | Cost | Value | When |
|---|---|---|---|
| Crippling Headshot | 6,400 | +1.3 (+1.7) | you hit heads and they heal or stack armour. The best item to leave the build for if your aim is good |
| Weakening Headshot | 1,600 | +0.9 (-0.8) | the first step to it. Good from 10 minutes |
| Cheat Death | 6,400 | +0.7~ (+0.3) | you die first in every late fight. Not against Victor (proven worse, -2.5) |
| Toxic Bullets | 3,200 | -0.8 (-2.1) | only for one hero with huge health and healing, when you do not hit heads |
| Knockdown | 3,200 | -4.0 | nobody on your team can stop Storm Cloud, Heavy Barrage or a flyer |
| Juggernaut | 6,400 | +0.5~ (+0.2) | two or more guns on you late. Built from Enduring Speed |

Answer items (Unstoppable, Metal Skin, Cursed Relic, Counterspell, Knockdown, Dispel Magic) look worse than they are, because people buy them when a game is already going badly. Use them for a named enemy, and do not skip them when that enemy is winning the game. (judgment)

## If your aim is good

**Buy the same build.** Good aim makes all of it stronger, but it hardly changes which items are best. High rank games are the closest proof we have, and none of the aim items gets better there.

**What good means:** a normal Haze lands 57% of the bullets and 13% of those are headshots. High rank: 63% and 14%. The best tenth of single matches: 65% and 19%. (stats, 2026-12)

**What it is worth:** 65% hits with 19% headshots is roughly 27% more damage than normal, with the same items. That is like owning one more big item. A headshot is 1.65 times damage and gives three Fixation stacks, so you reach 40 stacks after about 29 landed bullets instead of 32. (judgment, own simple math)

Value of each item by rank, from low to top. The last column is small, so the ranges there are wide:

| Item | Up to Acolyte | Sentinel, Mystic | Ritualist, Emissary | Phantom and up | With good aim |
|---|---|---|---|---|---|
| Extended Magazine | +0.1 | -0.6 | -0.6 | -0.4 | a crutch. More bullets help people who miss. Extra Spirit instead, it goes +0.8, +1.1, +1.3, +1.8 |
| Titanic Magazine | -0.1 | -0.9 | -0.1 | +1.0 | fine, not needed |
| Active Reload | -1.4 | -1.6 | -2.5 | -1.4 | not about aim but about timing. On paper huge in long fights, in real games under average at every rank |
| Headshot Booster | -3.2 | -4.4 | -1.2 | too few | a crutch. Its bonus is on a timer, one headshot now and then is enough, so more headshots add nothing |
| Headhunter | -2.1 | -1.3 | too few | too few | same |
| Hollow Point | +0.1 | -0.2 | -0.9 | -3.3 | rewards staying above 65% health, not aim. Bought at any time, few matches in the last column. As the third 3,200 item it does fine in high rank too, see the test under Buy order by souls |
| Lucky Shot | +0.1 | -0.6 | -0.3 | 0.0 | works on every hit, the same for everyone |
| High-Velocity Rounds | -0.2 | -0.3 | -0.9 | too few | makes leading a target easier. Only as the first step to Armor Piercer, or against flyers |
| Fleetfoot | -0.8 | -0.3 | +0.9 | +4.2 | rises with rank: full speed while you shoot. A hint, the one pick from Aim Training worth trying in lane |
| Crippling Headshot | +1.3 | +1.2 | +2.1 | too few | the best headshot item, but not the best second big item: at the same souls and minute it is behind Lucky Shot (-1.6, high rank -2.1) and Mercurial Magnum (-1.3, high rank -6.3) from minute 24 on. Outside the build. For people who hit heads but miss daggers |

(stats, own count per rank, 2026-12-08 to 12-21, deadlock-api.com)

So with good aim: skip the magazines, skip the headshot bonus items, and spend on things that let you keep shooting: Silencer, Fortitude, Spirit Resilience. As second big item take Mercurial Magnum on Sleep Dagger: from minute 24 on it beats Lucky Shot by 4.8 points in high rank. Dembek's build for people who hit heads (Titanic Magazine, Hollow Point, Lucky Shot) wins 57.0%, but that is a whole build with its own players, not proof for the items.

## Skill order for this build

The build takes one point in every ability, then Fixation T1 and T2, Dagger T1 and T2, ult T1, Dagger T3. That is a Dagger max, the most common and best scoring choice (55.6% against 54.5% for Fixation first). Two small changes: take Fixation T1 before the third ability, as nearly everyone does, and leave ult T1 until after Dagger T3 (earlier is 2.1 points worse). After Dagger T3: Fixation T3, then Smoke, ult upgrades last. More in [abilities.md](abilities.md). (stats)

## By game stage

**Lane (first 8 to 10 minutes).** Cheap items win lanes. Four 800 items beat one 3,200 item. If you are dying: Extra Health and Enchanter's Emblem (spirit lane) or Battle Vest (gun lane) before any more damage. Rusted Barrel at 800 is a fine answer to one strong gun hero in lane only: it loses value fast after 10 minutes.

**Mid (about 9 to 22 minutes, 6,400 to 21,600 souls).** This is where you get rich and start hunting. Burst Fire, Surge of Power, Hollow Point, then Silencer at 21,600. Fortitude follows it, or comes before Hollow Point if you keep dying. This is also where the path is decided. Do not jump to a 6,400 item before Burst Fire unless you are far ahead.

**Later (from about 22 minutes, once Silencer is in).** Every buy should answer a person on the enemy team: one defensive item for the thing that kills you, then damage. The finer split into mid-late and late is in [best-build.md](best-build.md).

### When you are ahead

- Do not take Fortitude early. Get to Silencer, it is worth more before 20 minutes (+1.9) than later (+1.2). (stats)
- Leaving Fortitude until later, the normal order here, is also what Parzelion, a top ranked Haze player, now does in most games: a hidden hunter picks fights that are already won, so health can wait until you feel you need it. They keep buying as usual and add it when they start to need it. They warn that it is only for confident, experienced players who roam for kills, and that taking the vitality early is safer. High rank numbers agree: Fortitude is +0.9 for everyone, -0.4 in high rank. (stats; source: Parzelion, video of about 2026-12-22)
- Do not buy a second luxury damage item before one defensive one. Being ahead means your death pays them the most.

### When you are behind

- Go cheap: finish Extra Health, Battle Vest or Emblem, Bullet Resist Shredder. Many small buys keep the shop bonuses growing.
- Spirit Resilience for 3,200 early if spirit is killing you. It is good at every stage.
- Smoke T2 and farm. Do not save for a 6,400 item while you are losing fights.
- Skip Ricochet and Lucky Shot. You need to win a duel, not a team fight.

## What to sell, and when

You have 9 item slots, plus 3 more when your team destroys enemy Walkers (`knowledge/game/economy.md`). Selling pays back half. Sell in this order when full:

1. Lane sustain: Grit, Extra Regen, Healing Rite, Restorative Shot.
2. **Active Reload and Kinetic Dash**, if you bought them.
3. **Slowing Hex or Silence Wave**, once Silencer is up or the hero you bought it for stops mattering. The author sells it for Cursed Relic.
4. **Battle Vest and Enchanter's Emblem** after 30 minutes. Under 65% health they keep the resist and lose the rest, and both turn negative late.
5. Extended or Titanic Magazine, Bullet Lifesteal.
6. **Swift Striker**, for a 6,400 item, once you also have Burst Fire and another fire rate item.
7. **Hollow Point**, then Bullet Resist Shredder, only late and if you still need the slot.

Never sell Surge of Power, Burst Fire, Fortitude or Bullet Resist Shredder early: about 1% to 15% of players ever do. (stats)

Watch the bonus table: selling the item that keeps a colour at 4,800 costs you 28% weapon damage, 18% health or 19 spirit. Selling Silence Wave while Surge and the Shredder stay is safe: they are 4,800 together.

## Buttons to press

- You can hold at most 4 items that need a button. During the Christmas Broker event his gifts get 4 extra slots of their own and a 5th key (`knowledge/game/economy.md`). Realistically 1 or 2 on Haze: the path item, then Unstoppable or Cursed Relic. You already have a dagger, two smokes and a channel to manage. (judgment)
- Best pairs: Unstoppable before the ult. Slowing Hex or Capacitor on the runner. Vampiric Burst during the ult. Metal Skin on yourself when a gun hero jumps you.
- Fury Trance and Bullet Dance only work in one order: ult first, then Trance. The other way round you cannot ult for 6.5s. It is still a poor buy on Haze. (source: deadlock.wiki, 2026-12-24)

## Swap table: if they have this, buy that

| They have | Buy | Instead of | Because |
|---|---|---|---|
| Two spirit damage heroes in your lane | Enchanter's Emblem, then Spirit Shielding only if one burst keeps killing you | Battle Vest | 18% spirit resist, 15 spirit, and a 300 barrier on burst |
| A fed spirit hero, or spirit damage killed you twice | Spirit Resilience before Silencer, later Spellbreaker. Four or more spirit heroes with nobody fed: right after Silencer | Ricochet or Lucky Shot | 30% spirit resist, 45% when low. One big hit reduced by 65% every 9s |
| Two gun heroes on you | Battle Vest, later Inhibitor or Juggernaut | Enchanter's Emblem | their fire rate drops 40% on you, or their damage drops 30% |
| One stun that ruins your ult | Unstoppable | Ricochet | 5.5s of immunity covers the whole ult |
| One hook, hold or swap starts every death | Silence Wave, even before Burst Fire. From 20,000 souls Silencer, then Indomitable | Reactive Barrier | silence stops the cast or what follows it, a shield does not. See step 3 in [routes.md](routes.md) |
| Many short stuns, roots and silences | Debuff Reducer, then Indomitable or Unstoppable | Extended or Titanic Magazine | 25% shorter, then the next one is removed |
| Burns, bleeds, marks and slows | Smoke T3 with Rapid Recharge, or Dispel Magic | Lucky Shot | several cleanses per fight |
| Big healers | **Inhibitor**, it is in the build. Crippling Headshot is as good if you hit heads, but outside the build. Against Victor never Inhibitor: Crippling Headshot, or Toxic Bullets as the cheap version | Lucky Shot | 40% less healing for each of the three. Before you can afford one: shoot someone else |
| Metal Skin | nothing at first: change target for 5s. Then Mercurial Magnum or Cursed Relic | Armor Piercer | Armor Piercer does not beat Metal Skin |
| Plated Armor | Armor Piercer | Siphon Bullets | half your bullet effects fail against it |
| Return Fire | nothing: stop shooting for 6.5s | | 65% of your own damage comes back |
| Bullet Resilience, Juggernaut, big armour | Armor Piercer, Crippling Headshot, Bullet Resist Shredder | Lucky Shot | shred first, then ignore |
| Vindicta or Danny in the air | Slowing Hex. Knockdown only if nobody can bring her down | Silence Wave | Hex stops the next take off and ends Danny's jetpack. Your dagger brings Vindicta down |
| Grey Talon or Ivy in the air | Silence Wave | Slowing Hex | silence stops the flight and also the trap, owl or stone form |
| Runners whose dash is the whole problem (Calico, Mina, Lash, Shiv, Abrams) | Slowing Hex | Silence Wave | see the next section |
| Casters who kill with one combo | Silencer first, Silence Wave if you need it before 6,400 | Ricochet | see the next section |
| They always fight as five | Silencer, Mercurial Magnum if your daggers hit, then Ricochet | Armor Piercer | bounces carry the silence build up |
| They split up and farm | faster Smoke, Frenzy | Ricochet | you want picks, not spread |

## Silence, hex, curse or knockdown?

Four different tools. Ask what the enemy does to beat you.

| Tool | Stops | Does not stop | Best against |
|---|---|---|---|
| Silence Wave 3,200 (3s, 40m, a group) | starting any ability | guns, items, an ult already running | casters, before the fight starts |
| Silencer 6,400 (2.5s, automatic) | same, and takes 25% of their spirit damage for 6s | same, and they are immune for 10s after | casters you are shooting anyway |
| Slowing Hex 1,600 (3.5s, one target) | movement abilities and movement items | every other ability, dashes | runners and jumpers |
| Capacitor 6,400 (3s, one target) | the same plus stamina, with a 60% slow | other abilities | the most slippery hero in the game |
| Cursed Relic 6,400 (3.25s, one target, 20m) | everything: abilities, guns, items. Also breaks a running ult and removes buffs | Unstoppable should hold against it, not confirmed. You deal 25% less meanwhile | one fed carry, Metal Skin, a big channel |
| Knockdown 3,200 (stun after 2s, 45m) | a running ult, a flyer | quick things, because of the 2s delay | Seven, McGinnis, Bebop, Vindicta |

- **They kill you with a gun:** none of these. Inhibitor, Juggernaut or Battle Vest.
- **The ult is already running:** only a stun, a lift or Cursed Relic. Silence and hex are too late.
- On average the early versions are slightly bad on Haze (Slowing Hex -0.8, Silence Wave -0.7), while Silencer is +1.5. So buy an early one only for a named hero, and make Silencer the first big item. (stats)

## Lots of spirit users, or lots of stuns?

They feel the same (you die to abilities) but the answer is different.

| | Many spirit damage heroes | Many stuns and controls |
|---|---|---|
| How you die | from half health to dead in one combo | locked in place, ult wasted |
| Path | plain or silence | **silence, not hex**: a stun is an ability, hex does not stop it |
| In lane | Enchanter's Emblem. Spirit Shielding (-0.8 on Haze) only against one big burst | the same Emblem or Vest. Reactive Barrier tests worse than both |
| Middle | Spirit Resilience | Silence Wave |
| Big items | Silencer, Mercurial Magnum if your daggers hit, then Ricochet to spread the silence. One huge hit kills you: Spellbreaker right after Silencer | Silencer, then Unstoppable if you want to ult in, Indomitable if you get caught out |
| Skills | Dagger max, kill the caster first | Smoke T2 and T3 earlier, ult last |
| How to play | come from the side, silence the one who hurts most | wait. Count the stuns used on others, then go |

- Both at once (say Seven, Infernus and Dynamo): Silencer, Spirit Resilience, then Unstoppable. One of them is far ahead: Spirit Resilience first. Silence Wave before them only if the count reaches four. Debuff Reducer turns into either Unstoppable or Spellbreaker, so it never wastes souls.
- Unstoppable before Silencer only if the same stun ends your ult in every fight.
- Indomitable does nothing against Dynamo's black hole and Apollo's freeze. Unstoppable, pressed first, stops both. (source: deadlock.wiki, 2026-12-24)
- Indomitable is worth +0.6 and Unstoppable -0.7 on Haze on average (stats). Pick Unstoppable for diving with the ult, Indomitable for not getting picked.

## Other real styles, in short

Win rates are of whole builds, so good players picking a build can lift it. (stats, `data/builds/haze.json`, 2026-12)

| Style | Build | Win | What to borrow |
|---|---|---|---|
| Emblem hybrid | "420 Jamside" (145,440 games) | 57.9% | Emblem in lane, no Active Reload, Spiritual Overflow before 20 minutes. Not updated since 2026-11-05 |
| Ricochet carry | deadlocklabs.gg (81,604) | 57.0% | short lane, Active Reload only optional |
| Aim gun | Dembek (48,414) | 57.0% | Titanic Magazine, Hollow Point, Lucky Shot, Armor Piercer for people who hit heads |
| Bullet effects | Sniper, "Dance of Death" (163,664) | 56.9% | Silencer, Crippling Headshot, Siphon Bullets, Inhibitor: every bullet carries something |
| Standard gun | Parzelion (273,778) | 55.5% | Weakening Headshot and Spirit Resilience are fixed buys |

There is no popular pure spirit Haze. Sites that list one ("Big Gordo AP") mixed up two builds with the same number.

## How to choose the next item in a match

1. Is there an 800 or 1,600 item left from the first six buys? Buy it.
2. What killed me the last two times? Spirit, gun, or being held. Take the first item of that group if I do not own an answer yet.
3. At about 9 minutes: silence, hex or plain? Count the points.
4. Nobody is killing me: next step of the path, up to Silencer.
5. After Silencer: Fortitude (if not owned), then go down the questions in [routes.md](routes.md).
6. Check slots, buttons and what I already own before saying it.

## Christmas Broker picks

Free picks at 7, 14, 21 and 28 minutes are not in this file. See `knowledge/events/christmas-2026/`.

## Sources

- Item numbers: `data/items.json`. Values: `data/stats/items/haze.json`. Per enemy: `data/stats/vs/haze.json`. Builds: `data/builds/haze.json`. How often items are sold: raw match data behind the same stats.
- Slots, active limit and item rules: `knowledge/game/economy.md`, and [deadlock.wiki](https://deadlock.wiki/Items), read 2026-12-24.
- [Haze build page, deadlockitembuilder.com](https://deadlockitembuilder.com/how-to-play/haze), December 2026.
- Parzelion, Haze videos, spoken parts read from the automatic captions: [delaying the green spike](https://www.youtube.com/watch?v=sec0CEwzKOE), about 2026-12-22, and [target priority](https://www.youtube.com/watch?v=hRm54hB7aWU), about 2026-12-18.
- Build notes read inside the game builds: Renon (version 308, 2026-12-09), Parzelion (12-18), Sniper (12-03), Dembek (12-21), Jamside (11-05).
