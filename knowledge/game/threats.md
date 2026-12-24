# Threats: who is the problem, and what to buy

How to pick the enemy that matters most and turn that into three items. Use this for "what do I buy", "who do I focus" and "why am I losing".

**In a hurry?** Read the short version, the enemy's row in step 3 and your hero's table in step 4. The rest is for doubt. For opening buys and "what comes next in my build", the hero folder alone is enough.

**When two pages differ:** facts come from `data/`. What to buy as Haze, Wraith or Seven comes from that hero's own folder first (Haze against a whole team: `routes.md`. Then `builds.md`, then the enemy's block in `matchups.md`), then from this page, then from `items/by-problem.md`. What an enemy can do is in `heroes/others/<hero>.md`, but the order of the items there is not made for your build.

Item details live in [by-problem.md](../items/by-problem.md). One enemy in detail lives in `knowledge/heroes/others/<hero>.md`, or the folder of Haze, Wraith or Seven.

## The short version

1. **Who killed you most, and with what?** That enemy is the threat, whatever the scoreboard says. If the live facts show that this enemy has far fewer kills than you have deaths, someone else kills you too: name both and pick the item that helps against both.
2. **Nobody clear?** Then the richest enemy whose hero carries: gun or spirit damage, not a helper. **Match just started, no kills yet?** The enemy your hero wins least against (step 1, check 5).
3. **Name the way they kill.** Burst spirit, steady spirit, gun, chain of stuns, healing too much, or getting away.
4. **Buy the cheapest item that breaks that one way**, from the player's own build if it has one. Then go back to that build.
5. **One answer for one threat.** Never spend more than about a third of your souls on answers before 20 minutes, unless that one enemy is fed and keeps killing you.

(judgment)

## Step 1: find the threat

Go down the list. Stop at the first one that fits.

| Check | Threat is | Why |
|---|---|---|
| 1. The same enemy was in your last two or more deaths | that enemy | it is personal, and it will happen again |
| 2. One enemy stops your ult or your main plan every fight | that enemy | you are worth nothing until it is solved |
| 3. One enemy cannot be killed because they heal or get away | that enemy | the fight never ends in your favour |
| 4. One enemy has 20% or more souls over the normal for the minute **and** more kills than deaths | that enemy | they will get to big items first |
| 5. The match has just started, nobody has a kill yet | the enemy your hero wins least against: of the six, the one highest up in the big table of your hero's `matchups.md` (sorted by win rate, lowest first). Any other hero: the lowest `win` under `whole_match` in `data/stats/matchups.json` | souls and kills say nothing yet, the matchup does |
| 6. Nobody stands out | their best carry by hero, or the damage type most of them deal | buy for the team, not for a person |

(judgment)

### Do not be fooled by

- **The richest player.** One enemy with 20% more than your best, in an otherwise even game, wins only 54% of the time (stats). Rich and harmless is common: Seven farming, or a split pusher.
- **The most kills.** A helper with a long range ult picks up last hits. Ask who did the damage.
- **Being shut down once.** One death is luck or a mistake. Two to the same thing is a pattern.
- **The scary name.** Look at their souls first. A Haze at 8,000 when 12,350 is normal is not your problem.

### Rich or not: quick marks

An enemy is "fed" at about 20% over normal, in the first 15 minutes at about 25%. **Any minute that is not in the table: normal plus a fifth.** Normal and fed for one player (stats, full table in [matches-by-numbers.md](matches-by-numbers.md)):

| Minute | Normal | Fed |
|---|---|---|
| 9 | 5,900 | 7,350 |
| 12 | 8,750 | 10,850 |
| 15 | 11,900 | 14,600 |
| 17 | 14,100 | 17,300 |
| 20 | 17,400 | 21,300 |
| 22 | 19,900 | 24,350 |
| 25 | 23,700 | 28,950 |
| 27 | 26,450 | 32,200 |
| 30 | 30,600 | 37,050 |
| 35 | 37,600 | 45,200 |

Minutes 17, 22 and 27 are worked out from the rows around them.

### When facts are missing

Do not stop to ask. Assume, say it in a few words, answer.

| Missing | Assume |
|---|---|
| Minute | from my souls: 3,500 is minute 6, 8,750 is 12, 12,000 is 15, 17,500 is 20, 30,500 is 30 |
| My souls | normal for the minute |
| My items | the core of the hero's usual build up to that many souls |
| Who is fed | the carry who gets the most from an even game, see the hero list below |
| Who killed me | the one who fits "I died in one second" (burst) or "I could not move" (stuns) |
| Enemy items | the usual ones in the hero file, under common builds. A list from live data can be short: an item that is missing there is not proof that they lack it |
| Rank | normal, not high rank |

## Step 2: name how they kill

Ask "what did the last death look like?"

| It felt like | Way of killing | Go to in by-problem.md |
|---|---|---|
| dead in one second, from nearly full | spirit burst | [Spirit damage](../items/by-problem.md#spirit-damage), one big hit |
| melting while standing near them | steady spirit | [Spirit damage](../items/by-problem.md#spirit-damage), constant |
| health bar gone from bullets | gun | [Gun damage](../items/by-problem.md#gun-damage) |
| could not press anything | stun or sleep chain | [Crowd control](../items/by-problem.md#crowd-control) |
| could shoot but not cast | silence | [Crowd control](../items/by-problem.md#crowd-control) |
| was dragged into their team | hook, pull, grab | [Crowd control](../items/by-problem.md#crowd-control) |
| I did all my damage and they were still full | healing | [They heal too much](../items/by-problem.md#they-heal-too-much) |
| they were always gone with a sliver of health | escape | [Fast or slippery enemies](../items/by-problem.md#fast-or-slippery-enemies) |
| my bullets did nothing | resist or tank | [Tanky enemies](../items/by-problem.md#tanky-enemies) |
| one button killed three of us | big ult | [Big ultimates](../items/by-problem.md#big-ultimates) |
| never saw them | ambush | not an item first: stay near someone, watch the map |

## Step 3: every enemy in one line

What usually kills you, and the first thing to buy. "First answer" is for someone who owns none of it yet. Pick by your own hero in step 4 if the two differ.

| Enemy | How they kill | First answer | If still a problem |
|---|---|---|---|
| Abrams | charge and stun, melee, heals through it | Reactive Barrier, Haze: Slowing Hex | healing cut, Rebuttal |
| Apollo | spirit burst, freeze | Spirit Resilience | Spellbreaker |
| Baba | spirit on bullets, hex | Spirit Resilience | Reactive Barrier, Dispel Magic |
| Bebop | hook, then bombs | a trooper between you and him, Reactive Barrier, Haze: Silence Wave | Spirit Resilience, Dispel Magic takes the bomb off, Unstoppable |
| Billy | chains the group, melee | Reactive Barrier | Unstoppable, Rebuttal |
| Calico | spirit burst on the lonely one | Spirit Shielding | Spellbreaker |
| Celeste | bouncing spirit on grouped teams | Spirit Resilience | Dispel Magic |
| Deadman Danny | dive from above | Slowing Hex | Knockdown, Spirit Resilience |
| Drifter | shotgun on the lonely one | stay grouped, Battle Vest in lane | gun answer after lane, Reactive Barrier |
| Dynamo | black hole for the whole team | spread out | Unstoppable, Haze: Silence Wave, healing cut |
| Graves | steady spirit from summons | Spirit Resilience | Dispel Magic |
| Grey Talon | long range spirit burst | Spirit Resilience | Spellbreaker, Knockdown |
| Haze | sleep, then gun ult | Reactive Barrier | Metal Skin for the ult, Juggernaut |
| Holliday | lasso and headshots | Reactive Barrier, Haze: Silence Wave | Unstoppable |
| Infernus | burn, stun ult | Spirit Resilience | Dispel Magic, healing cut |
| Ivy | gun, carries a friend onto you | healing cut | Dispel Magic, gun answer after lane |
| Kelvin | slows, heals a carry in the dome | Enduring Speed | healing cut |
| Lady Geist | spirit, heals and swaps health | healing cut | Spirit Resilience |
| Lash | lifts the group, burst from above | Spirit Resilience | Slowing Hex, Unstoppable, Spellbreaker |
| McGinnis | turrets, steady spirit | Spirit Resilience | Warp Stone |
| Mina | silence and burst late | Spirit Resilience | Reactive Barrier, Slowing Hex |
| Mirage | marks that build up | Spirit Resilience | Dispel Magic |
| Mo & Krill | holds one person, heals | Reactive Barrier, Haze: Silence Wave | healing cut, Unstoppable |
| Nurse Harrow | keeps others alive, fear | healing cut | Knockdown |
| Paige | shields a carry, root and stun | Reactive Barrier | Dispel Magic, Unstoppable |
| Paradox | swaps you into her team | Reactive Barrier, Haze: Silence Wave | Warp Stone, Unstoppable |
| Pocket | spirit burst, blocks healing | Spirit Resilience | silence before the combo, Spellbreaker |
| Rat King | tanky team push, bullet damage | Fortitude, and back off from the banner | Toxic Bullets on gun heroes, Juggernaut late |
| Rem | group sleep | Reactive Barrier | Indomitable, Haze: Silence Wave before the cast |
| Seven | storm ult, chain stun | Spirit Resilience, and break his sight | Reactive Barrier, Knockdown, silence before the cast |
| Shiv | bleed, then execute | Dispel Magic | healing cut, Spirit Resilience |
| Silver | gun burst, then wolf | Battle Vest in lane, Rebuttal if you can parry | Reactive Barrier, Unstoppable |
| Sinclair | long bolt, hex, copies ults | Spirit Resilience | Spellbreaker |
| Solomon | roots and stuns on squares | Reactive Barrier | Spirit Resilience, Dispel Magic |
| The Doorman | takes you out of the fight, carts | Reactive Barrier | Unstoppable |
| Venator | gun burst near walls | Battle Vest in lane | gun answer after lane, Dispel Magic for the trap |
| Victor | aura, heals, comes back | healing cut | Spirit Resilience |
| Vindicta | gun from the air, snipe on low health | Slowing Hex | Knockdown, Spellbreaker |
| Violet | gun and spirit, silence | Spirit Resilience | Dispel Magic, Knockdown |
| Viscous | stun ball, will not die | Reactive Barrier | Unstoppable, Spirit Resilience |
| Vyper | close gun, turns you to stone | Battle Vest in lane | Dispel Magic, gun answer after lane |
| Warden | locks you in place, drains the group | Dispel Magic | healing cut, Warp Stone |
| Wraith | gun, lifts one person | Battle Vest in lane | Reactive Barrier, then Indomitable |
| Yamato | spirit melee burst, immune in ult | Spirit Resilience | Spellbreaker, Rebuttal |

(judgment, built from the ability facts in the hero files. Check the hero file before saying a detail out loud.)

"Healing cut" and "gun answer after lane" mean the right one for your hero and the minute, see step 4. **If step 4 says something else for your hero, step 4 wins.** The table above is the same for all heroes. **Haze does not buy Reactive Barrier for any of them:** if one cast starts every death, it is Silence Wave from 6,400 to 20,000 souls, after that Silencer and then Indomitable (rule and numbers: step 3 in [routes.md](../heroes/haze/routes.md)).

**What sets off Reactive Barrier:** every stun, sleep, chain, hold and silence, and also the pulls and lifts of Bebop, Holliday, Lash, Mo & Krill, Paradox and Wraith. The barrier is a shield, it does not stop the pull. Only with the third upgrade: Drifter's bleed, Mirage's mark, Holliday's pad, Ivy's thorns and drop. **Nothing from these heroes sets it off:** Calico, Kelvin, McGinnis, Nurse Harrow, Pocket, Rat King, Shiv, Yamato. Indomitable uses the same list plus fear (Nurse Harrow), but it does not free you from Dynamo's black hole or Apollo's freeze. (source: deadlock.wiki, read 2026-12-24. For Bebop's hook the item text does not say it, a test is planned)

**Battle Vest is a lane item.** It scores well before 10 minutes and badly after, down to -3 on Seven (stats). Later, use the gun answer from step 4. Bullet Resilience and Metal Skin score below zero on all three heroes, so they are only for a match where one gun hero decides everything.

## Step 4: the answers that work on your hero

The same answer is not equally good on everyone, or at every minute. Numbers are win chance added on that hero when bought **in that part of the game**, all ranks (stats, 2026-12-08 to 12-21).

**Answer from the player's build first.** The three hero folders are each written around one build, and most answers already sit in its optional groups. Name the group, so the player finds the item in the shop. If `knowledge/me/profile.md` names another build, use that one.

- `*` means the item is **not on the build page**. Suggest it only when it is clearly better, about one full point more than the item from the build in the same column, and say "that's outside your build".
- A cheap first half counts as part of the build: Reactive Barrier for Indomitable, Mystic Slow for Lightning Scroll, Spirit Shredder for Spirit Rend.

| Hero | Build | They beat you with abilities or stuns | They get away | Guns | Healing |
|---|---|---|---|---|---|
| Haze | [Renon's Gun Haze](../heroes/haze/builds.md) | **Silence Wave path**, then Silencer from the Ricochet route. Anti-Spirit group for damage, Unstoppable from Utility | **Slowing Hex path** | Battle Vest from Anti-Gun, later Inhibitor | Inhibitor from the Ricochet route |
| Wraith | [Wraith's Wrath](../heroes/wraith/builds.md) | Dispel Magic from Early, Indomitable from Green Options, Silencer from Best Late Items | your own lift. Capacitor from Core only for one enemy you can never catch | Battle Vest from 1600 Greens, then Cheat Death. **Leave the Anti Gun group alone** | Toxic Bullets from Core, Crippling Headshot from Best Late Items |
| Seven | [BurgerCat's Electricity Storm](../heroes/seven/builds.md) | Reactive Barrier from Lane Options, Indomitable and Spirit Resilience from Survivability | Mystic Slow, first half of Lightning Scroll from Ult Maxing. Keep it as it is if you play for Power Surge | Battle Vest in lane, then Reactive Barrier and Indomitable | Healbane, then Spirit Burn, both in the main list |

### Haze

| Problem | Before 10 min | 10 to 20 min | After 20 min |
|---|---|---|---|
| Spirit damage | Enchanter's Emblem (+3.5) | Spirit Resilience (+0.9) | Spirit Resilience (+1.0) |
| One big spirit hit | Emblem | Spirit Resilience | Spellbreaker (+0.7, then +0.4) |
| Guns | Battle Vest (+1.9) | Fortitude (+0.6) | Fortitude, Juggernaut* after 30 min (+0.8), Inhibitor in a duel |
| Stuns, hooks, sleep | Extra Health (+1.5), and stand behind a trooper against a hook. No Reactive Barrier (-1.8) | one cast starts every death: Silence Wave (-0.5), even before Burst Fire. 6,400 souls in hand: Silencer. The same stun ends every ult: Unstoppable, after the core | from 20,000 souls: Silencer (+1.8), then Indomitable (+0.5). Unstoppable instead to protect the ult |
| Silence, root, burn | step away, no item | Dispel Magic (+0.2) | Dispel Magic (+0.2, after 30 min +1.3) |
| Healing | shoot someone else | shoot someone else | Inhibitor (+0.1 for all Hazes, about +2 for players of this build, best against Lady Geist). Crippling Headshot* (+1.5) costs the same and is as good if you hit heads. Against Victor never Inhibitor, it is clearly worse there: Crippling Headshot* if you hit heads, else Toxic Bullets* (-0.6) |
| Abilities or many stuns beat you | none | Silence Wave for a name (-0.5), or straight to Silencer if rich (+1.9) | Silencer (+1.8) |
| Tanky | Bullet Resist Shredder (+1.1) | Bullet Resist Shredder (+1.8) | Bullet Resist Shredder (+0.9), Armor Piercer after 30 min (+0.5), or Crippling Headshot* (+1.5) |
| I just die too fast | Extra Health (+1.5) | Fortitude (+0.6) | Fortitude (+0.8), then Cheat Death* (+0.8) |
| They escape | Slowing Hex for a name only (-1.7) | Slowing Hex for a name (-0.4) | sell it for the next big item |

**What goes first on Haze**, the first yes wins: 1. The same thing killed you the last two times: its answer, now. 2. The same stun ends your ult in every fight: Unstoppable. 3. A fed enemy hits with spirit: Spirit Resilience. 4. Else Silencer, also against many spirit heroes, healers or guns. The full ranking is step 3 in [routes.md](../heroes/haze/routes.md).

### Wraith

| Problem | Before 10 min | 10 to 20 min | After 20 min |
|---|---|---|---|
| Spirit damage | Enchanter's Emblem (+3.5) or Spirit Shielding* (+1.5) | Enchanter's Emblem (+1.0), Spirit Resilience (+0.9), or Spirit Shielding* (+1.6) | Spirit Resilience (+1.4) |
| One big spirit hit | Enchanter's Emblem (+3.5), or Spirit Shielding* (+1.5) | Spirit Resilience (+0.9), or Spirit Shielding* (+1.6) from Grit* | Spellbreaker (+1.8, then +0.8) |
| Guns | Battle Vest (+1.6) | Fortitude (+0.8) | Cheat Death (+2.7), Juggernaut (+1.1) |
| Stuns, hooks, sleep | Grit* (+1.7) | Reactive Barrier (0), Indomitable if rich (+3.9) | Cheat Death (+2.7), then Indomitable (+1.5) |
| Silence, root, burn | step away, no item | Dispel Magic (+1.4) | Dispel Magic (0) |
| Healing | shoot someone else | Toxic Bullets (+0.1) | Toxic Bullets (+0.7), Crippling Headshot (+0.9) |
| A caster runs the fight | none | Silencer (+1.1) | Silencer (+2.0) |
| Tanky | Bullet Resist Shredder* (+3.1) | Spirit Shredder (+1.6), or Mystic Vulnerability* (+2.5) | Spirit Rend (+0.8, after 30 min +1.0), or Escalating Exposure* (+1.1, then +1.6) |
| I just die too fast | Enchanter's Emblem (spirit) or Battle Vest (guns). Both kinds: Grit* (+1.7) | Fortitude, Cheat Death if rich (+3.4) | Cheat Death (+2.7, after 30 min +0.9) |
| They escape | your own lift | your own lift | your own lift |

- Extra Regen is in the build and loses (-1.0). If you hit heads, take Headshot Booster* instead (+2.3 before 10 minutes, bad after). Else Grit* (+1.7).
- **Victor on their team? Cheat Death is a bit weaker than usual but still first,** about 2.5 points ahead of Silencer for all Wraiths (noise 1.3, put together from two tests in the [Wraith folder](../heroes/wraith/builds.md), stats). Toxic Bullets after it. No Inhibitor.
- Indomitable or Cheat Death first? Cheat Death, also against many stuns: bought in the same minutes with the same souls after 20 minutes, it wins 6 to 8 points more, though this is not clear at high rank. Indomitable does no better against heroes who stun (stats, tests in the Wraith folder). Indomitable first only if your last two deaths both began with a stun and Reactive Barrier did not save you (judgment).

### Seven

| Problem | Before 10 min | 10 to 20 min | After 20 min |
|---|---|---|---|
| Spirit damage | Enchanter's Emblem (+1.2) | Spirit Resilience (+1.9) | Spirit Resilience (+0.8) |
| One big spirit hit | Emblem | Spirit Resilience (+1.9) | Spellbreaker for a named nuke only (-0.6) |
| Guns | Battle Vest (+0.5) | Reactive Barrier (+0.9) | Indomitable (+2.2), then Bullet Resilience* (-1.0) only for a gun hero who is fed. Metal Skin only if Haze's ult still kills you after that |
| Stuns, hooks, sleep | save for it | Reactive Barrier (+0.9) | Indomitable (+2.2), Reactive Barrier (+1.6) as the cheap step |
| Silence, root, burn | Dispel Magic if it decides lane (+1.9) | Dispel Magic (+0.5) | Dispel Magic (+0.4), not after 30 min |
| Healing | Healbane (+0.6) | Healbane (+0.5), Spirit Burn if rich (+2.0) | Spirit Burn (+1.2), Healbane (+1.1) |
| Tanky | Mystic Vulnerability (+0.3) | Mystic Vulnerability (+0.4), Spirit Burn if rich (+2.0) | Spirit Burn (+1.2), then Boundless Spirit |
| I just die too fast | Emblem or Battle Vest | Reactive Barrier (+0.9) | Indomitable (+2.2) |
| They escape | Mystic Slow (+1.9) | Mystic Slow (+2.4) | Mystic Slow (+3.1). It can become Lightning Scroll if you use the ult a lot |

- **You play for Power Surge and not for the ult?** Almost all items stay the same: among Sevens who upgrade Surge first, spirit, range and duration win and gun items lose, just like for everyone (stats). What changes is the reason. Indomitable beats Unstoppable, because you want to survive the catch and not protect a storm. Big items in order: Spirit Burn (about 20,000 souls), Indomitable, Transcendent Cooldown, Boundless Spirit, Escalating Exposure, Infuser. Stuns are what kills you: Indomitable before Spirit Burn. Nobody can stun you: Transcendent Cooldown and Boundless Spirit instead of Indomitable. You use the ult in most big fights: Lightning Scroll right after Transcendent Cooldown. Plain damage kills you: Infuser right after Spirit Burn. Skip Refresher. (reasons and tests: [builds.md](../heroes/seven/builds.md))
- Healing or huge health: Spirit Burn first, as always. In games against Abrams, Mo & Krill, Warden, Dynamo, Victor or Kelvin it does 3.8 to 5.3 points better than Escalating Exposure (stats, test in the Seven folder).

### Reading the numbers

- "If rich" means few people can afford it that early, so part of the number is that they were already winning.
- Indomitable or Unstoppable? **Wraith and Seven: Indomitable**, however many stuns they have, it works by itself. Unstoppable on Seven only if you play around your ult or Dynamo's black hole is what kills you, on Wraith only to walk through several stuns. **Haze: Unstoppable** if a stun keeps ending Bullet Dance, Indomitable if you get caught alone. Unstoppable has to be pressed first.
- An answer with a minus is still right when that one enemy decides your game. It is wrong as a habit.
- Clearly better than usual against one enemy, for our three: Metal Skin against Haze (Wraith and Seven), Plated Armor against Infernus (Wraith and Seven), Inhibitor against Lady Geist (Haze). The first two start from a very low value: on Wraith they about break even there, on Seven they stay below zero. Nearly everything else is close enough to even that the reason matters more than the item (stats).

## Step 5: when to buy it

| Situation | Do |
|---|---|
| Lane, losing to one enemy | one 800 or 1,600 answer now. It pays for itself in one death avoided |
| Before 12 minutes, not losing | finish the 4,800 in your main colour first |
| 12 to 20 minutes, the same thing keeps killing you | one 1,600 or 3,200 answer now, then back to your build |
| 12 to 20 minutes, an enemy is fed but it is not what kills you | the cheap core first, then the answer before your first 6,400 item |
| After 20, still no defence | the next buy is defence, clear threat or not |
| The answer is the start of a 6,400 item you want anyway | buy the first half early if it is good alone: Reactive Barrier on Seven, Mystic Slow on Seven, Spirit Shredder on Wraith |
| The enemy is behind and only annoying | nothing. Play around them |
| You are far behind | answers over damage, cheap over big |
| You are far ahead | the item that stops you from dying: Indomitable, Spellbreaker, Cheat Death |

(judgment)

### How to turn it into three items

1. **First:** the answer, if there is a real threat and you can pay for it within about two minutes. If not, the next piece of your core.
2. **Second:** the next piece of your core build, best one that also helps against the threat.
3. **Third:** the bigger version of the answer, or the big core item if the threat is solved.

Check before saying it:

- not already owned, and not built from something owned without saying "upgrade"
- a normal shop item in `data/items.json`
- the souls fit: about 1,150 per minute at 15 minutes, 1,250 at 20, 1,400 at 30 (stats)
- there is a slot, or say what to sell
- no more than four items they have to press

## Two threats at once

1. **Same way of killing?** One item answers both. Two spirit carries: Spirit Resilience. Two healers: one healing cut. This is the usual case, so look for it first.
2. **Different ways?** Answer the one who **starts** the kill. If Bebop hooks you and Haze shoots you, solve the hook. No hook, no Haze.
3. **Still tied?** Take the cheaper answer first, then the other.
4. **Three or more?** Buy health and survival that works against everything: Fortitude, Cheat Death, Indomitable. Then change how you play: stand further back, go second.

| They have | Buy |
|---|---|
| 4 or more spirit heroes | Enchanter's Emblem, then Spirit Resilience. Often both. Haze takes Silencer before Spirit Resilience, unless one of them is fed or spells killed you twice |
| 3 or more gun heroes | Battle Vest early, then Fortitude or Juggernaut |
| even split | health first, then the resist against the one who is ahead |
| 3 or more stuns | the answer from your hero's table comes before the second big damage item: Haze Unstoppable, Wraith Reactive Barrier and Cheat Death, Seven Indomitable, if stuns kill you even before Spirit Burn |
| 2 or more healers | Seven: the healing cut comes before your first 6,400 item. Wraith: Toxic Bullets right after the first big item, Spirit Rend waits. Haze: Inhibitor is the cut and costs 6,400, so it comes right after Silencer |

(judgment)

## Read their items

Their items tell you what they fear and what comes next.

| You see | It means | Do |
|---|---|---|
| Metal Skin | they are waiting for your bullets or your ult | bait it. It lasts 5 s with a 24 s cooldown. Then ult |
| Bullet Resilience, Battle Vest, Juggernaut on several | they are buying against guns | shred: Bullet Resist Shredder, late Armor Piercer. Or hit someone else |
| Spirit Resilience, Spellbreaker | they are buying against spirit | many small hits beat Spellbreaker. Mystic Vulnerability or Escalating Exposure |
| Unstoppable | they plan to walk through your stuns or channel | wait it out, 5.5 s with a 60 s cooldown |
| Knockdown | they want to stop an ult or a flyer | cast from behind cover, or bait it |
| Silencer, Silence Wave | they want your abilities off | ult early in the fight. Dispel Magic if it keeps happening |
| Toxic Bullets, Healbane, Spirit Burn | they cut healing | do not buy more lifesteal. Buy health or resist |
| Leech, Infuser, Vampiric Burst | they will heal in the fight | healing cut now |
| Glass Cannon, or no green items after 20 min | soft target | focus them first |
| Refresher | they can use the ult twice | keep one answer for the second one |
| Warp Stone, Magic Carpet, Majestic Leap | they will leave | Slowing Hex, or stun before they press it |
| Cheat Death, Ethereal Shift | they will not die the first time | step back during it, finish after |

(judgment)

## Who to shoot in a fight

The threat to buy against and the target to shoot are not always the same.

1. Someone already low or stuck, in reach. Always first.
2. The softest person who does a lot: gun carries, far casters, healers.
3. The threat, when their escape or shield is used.
4. The tank, only if nothing else is in reach.

If a healer keeps the threat alive, kill the healer. If you cannot get to them, cut the healing. More in [teamfights.md](teamfights.md).

## Worked examples

The bold line is the question, the quoted line is what to say, the last line is why. They assume the three builds from step 4.

### Haze

**"I'm Haze, 14 minutes, 11,000 souls. Bebop keeps hooking me and Lady Geist never dies."**
> Silence Wave, Burst Fire, Surge of Power. Take the silence route: thrown first, it stops both the hook and the health swap. Stand behind a trooper, the hook takes the first body. If he still kills you, buy Fortitude next.

Two threats, one way of beating you: abilities. The build's author names Lady Geist for this route. Reactive Barrier would give a shield on the hook, but at the same souls it does 3.2 points worse here than Silence Wave (stats, test in the Haze folder). Silencer is the first big item after these three.

**"Haze, 25 minutes, their Seven is six and one."**
> Spirit Resilience, Silencer, Unstoppable. Live through the storm first, then keep him from casting. When the storm starts, get behind a wall, silence is too late by then.

One threat, spirit damage plus a stun that ends your ult. All three are on the build page: Anti-Spirit, Ricochet route, Utility.

**"Haze, 20 minutes, I do no damage."**
> Bullet Resist Shredder, Silencer, Armor Piercer. The Shredder is only on the silence page of your build, so check you didn't skip it. And hold your ult until their stuns are gone.

No enemy named, so the usual reasons: bullet resist, or an ult into stuns. If the Shredder is owned: Silencer, one defensive item, then Mercurial Magnum if most of your daggers hit, else Frenzy. Armor Piercer instead if two of them stack bullet resist.

**"Haze, 11 minutes, Calico and Lash dive me and leave."**
> Slowing Hex, Burst Fire, Surge of Power. That's the hex route, the author made it for these two. Use it when they turn to leave, and sell it once Silencer is up.

They get away with movement abilities. If their stuns were the problem it would be the silence route, because hex does not stop a stun.

### Wraith

**"Wraith, 18 minutes, Haze sleeps me and I'm dead."**
> Reactive Barrier, Surge of Power, Cheat Death. You get a shield the moment you fall asleep, and it upgrades into Indomitable later. Stay near a friend, and lift Haze out of the ult.

The sleep starts it, and Haze is the only one who catches you. One answer now, then the core item that is still missing at this minute, then the big one. If Surge is owned: Reactive Barrier, Cheat Death, Indomitable. Indomitable comes before Cheat Death only if the last two deaths both began with a stun and the barrier did not save you. Dispel Magic is the wrong item here, because you cannot press it while asleep. Metal Skin only if the ult is what kills.

**"Wraith, 12 minutes, two spirit heroes in lane."**
> Spirit Shielding, Fortitude, Surge of Power. Shielding isn't on your build page, and it is 800 cheaper if you own Grit. Get Spirit Resilience next if it isn't enough.

Same way of killing, one answer. It costs 1,600, or 800 out of Grit. Fortitude comes before Surge of Power here, because two spirit heroes in lane means you are the one dying. Enchanter's Emblem does the same job in lane, it is in the 1600 Greens group.

**"Wraith, 30 minutes, everyone jumps on me."**
> Cheat Death, Indomitable, Spirit Resilience. Teleport away first and shoot second. Stand further behind your front line.

Three or more threats, so general survival. Swap the third one for Juggernaut if they are mostly guns.

**"Wraith, 20 minutes, the build says Ricochet now."**
> Cheat Death, Spirit Shredder, Spirit Rend. Cheat Death is your best first big item, so save for it, and Rend is the upgrade of Shredder. Get Ricochet only if they always stand together.

No threat named, so the build itself, in the order that wins more. Bought in the same minutes with the same souls, Cheat Death does 5 to 7 points better than Ricochet or Mercurial Magnum (stats, "The fairer test" in the Wraith folder). Magnum comes when the slots are full, because it upgrades Quicksilver Reload and needs no new one. If spirit damage has killed you twice already, Spirit Resilience comes before Cheat Death (judgment).

### Seven

**"Seven, 22 minutes, I get stunned out of my ult every time."**
> Reactive Barrier, Indomitable, Spirit Burn. The barrier upgrades into Indomitable, which takes the first stun off by itself. Ult after you've seen one stun used.

One type of threat. The author prefers Unstoppable, the numbers prefer Indomitable, also against many stuns. Unstoppable instead, pressed first, only if you play around your ult or if it is Dynamo's black hole, which Indomitable does not stop.

**"Seven, 16 minutes, Victor and Abrams are unkillable."**
> Healbane, Spirit Burn, Indomitable. Healbane is cheap and works from any shock. Spirit Burn cuts most of the healing on whoever you keep shocking.

Same way: healing. All three are in the build. Spirit Burn needs 500 spirit damage on one person within 5 seconds, so stay on one target.

**"Seven, 28 minutes, Haze is twelve and two."**
> Reactive Barrier, Indomitable, Spirit Burn. The barrier saves you when the sleep lands and upgrades into Indomitable, then go back to damage. Stop farming alone when Haze is missing.

Static Charge takes 3.5 seconds to go off, so it only stops the ult if it was already on Haze. Metal Skin scores below zero on Seven even against Haze. Spirit Burn is usually in by this minute. Then Transcendent Cooldown takes the third place.

**"Seven, 9 minutes, my build says Fleetfoot."**
> Mystic Expansion, Healbane, Duration Extender. Fleetfoot can wait. It is only worth it after these, if you slide and shoot in every fight.

Mystic Expansion goes on Static Charge, the Extender on Power Surge. Surge of Power is different: skip it, it is the worst popular buy on Seven. The author moved it to a group named "dropped", in the version from 2026-11-26 it was still in the main list. [builds.md](../heroes/seven/builds.md) has both versions.

## Common mistakes

- Buying resist against the hero who scares you, when another one deals the damage.
- Two copies of the same healing cut on one team. The second does nearly nothing, except Healbane. Two different ones do add up.
- Buying Unstoppable for one single stun. Indomitable does it by itself. The exception is Haze, to protect Bullet Dance.
- Metal Skin as a habit. It loses games on all three heroes unless one gun ult is the whole problem.
- Buying an answer and playing the same way. The item gives one second. Use it to leave.
- Answering a hero who is behind.

## Sources

- Hero files in `knowledge/heroes/`, item answers in [by-problem.md](../items/by-problem.md)
- Values: `data/stats/items/{haze,wraith,seven}.json`, 2026-12-08 to 12-21. Item against one enemy: `data/stats/vs/`
- Souls by minute and rich player effect: [matches-by-numbers.md](matches-by-numbers.md)
