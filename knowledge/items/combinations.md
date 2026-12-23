# Items that help each other, and items that get in each other's way

## How numbers stack

| What | Same kind from different items | Example |
|---|---|---|
| Bullet or spirit resist | multiplies, never reaches 100% | 40% and 20% make 52% |
| Resist cuts on the enemy | multiply with each other, then come off the resist | |
| Healing cuts | multiply | 40% and 40% make 64% |
| Cooldown reduction | multiplies | 20% and 5% make 24% |
| Lifesteal | multiplies | 22% and 30% make 45.4% |
| Fire rate you gain | adds | 20% and 32% make 52% |
| Fire rate slows on you | multiply, never below half speed | |
| Move speed slows | multiply | |
| Slow resist | adds | 25% and 50% make 75% |
| Extra healing you give | adds | |
| Damage bonuses such as "+30% damage" | each extra one gives less, since 2026-11-26 | |
| Damage cuts on an enemy | each extra one gives less, since 2026-11-26 | |

Source for the table: deadlock.wiki, late 2026 pages, and the 2026-11-26 patch notes. How several debuff resist items add up is not confirmed.

- Two of the same always-on item on one hero does not happen. Two teammates with the same item mostly do not stack on one enemy. Healbane does, with less each time.
- Gun damage and fire rate multiply each other. So buy some of both, not all of one.
- Spirit power and range or duration also multiply each other for area abilities.

## Pairs that work

### Gun

| Pair | Why |
|---|---|
| Bullet Resist Shredder + any gun damage | your ability opens the target, your gun and your team's guns do the rest |
| Weakening Headshot, later Crippling Headshot + Lucky Shot | the shred makes every lucky bullet bigger |
| Ricochet + Silencer, Inhibitor or Toxic Bullets | bounced bullets carry your bullet effects, so a whole group gets them. When and in what order: [main-builds.md](main-builds.md) |
| Split Shot + Tesla Bullets or Toxic Bullets | more bullets, more chances to trigger |
| Siphon Bullets + Healing Tempo | the health you steal is said to count as a heal, so Tempo's 35% fire rate stays on (source: Renon's Haze build notes, 2026-12; not tested by us) |
| Frenzy + Vampiric Burst | under half health you shoot faster, and Burst heals you back up |
| Fleetfoot or Surge of Power + close range guns | no slowdown while shooting, so you stay on the target |
| Glass Cannon + Cheat Death | keeps your stacks by not dying |
| Point Blank or Hunter's Aura + Phantom Strike | the jump puts you in range at once |

### Spirit

| Pair | Why |
|---|---|
| Mystic Vulnerability, later Escalating Exposure + damage that ticks | every tick makes the next bigger |
| Mystic Slow + area ults | people cannot walk out of the area |
| Lightning Scroll + Greater Expansion | a wider ult marks more people for the stun |
| Greater Expansion + Superior Duration | bigger and longer area abilities |
| Enchanter's Emblem + Improved Spirit, then Boundless Spirit | Boundless adds 15% of all the spirit you already have |
| Spirit Burn + Escalating Exposure | one hurts in short fights, the other in long ones. Whether Exposure also fills the 500 damage trigger faster is not confirmed |
| Spirit Burn + Superior Duration | more time to collect the 500 damage, about 6.4s instead of 5s, and a longer burn (game file) |
| Refresher + Diviner's Kevlar | two ults, and the shield again if its 40s have passed |
| Echo Shard + Mystic Reverb on the same big ability | the ability twice, though Reverb itself has a 6.25s wait |
| Magic Carpet or Majestic Leap + area ults | gets you above the fight |

### Defence

| Pair | Why |
|---|---|
| Spirit Resilience + Spellbreaker | one for steady damage, one for the big hit |
| Enduring Speed, later Juggernaut + Dispel Magic | nothing slow lasts |
| Reactive Barrier, later Indomitable + Unstoppable | one works by itself, one covers the second stun |
| Cheat Death + Warp Stone or Magic Carpet | 4.5s to leave |
| Fortitude + Battle Vest or Enchanter's Emblem | Fortitude heals you back above 65%, which switches the other one on |
| Hollow Point + Fortitude | same trick |

### With teammates

| Pair | Why |
|---|---|
| Vortex Web + a teammate's area ult | everyone is pulled into one spot |
| Heroic Aura + two or more gun heroes | fire rate and resist for all of them |
| Divine Barrier or Rescue Beam + a carry who gets caught | the save they cannot do themselves |
| Spirit Shredder or Mystic Vulnerability + several casters | your cut helps their damage too |
| Cursed Relic + anyone with burst | you hit softer during it, they do not |
| Scourge + a diving tank | the aura goes where the enemies are |

## Pairs that waste souls

| Pair | Why |
|---|---|
| Titanic Magazine + Quicksilver Reload or Mercurial Magnum | the reload already gives you a full magazine |
| Silencer + Focus Lens + Silence Wave | one silence is enough. Silencer's target is also immune to the build up for 10s |
| Fury Trance + ability builds | you cannot cast while it runs. On Haze it does work if she starts Bullet Dance first, but the item still does worse than its price on her (-1.2) |
| Slowing Bullets with Mystic Slow or Point Blank | slows multiply, so the second one adds little |
| Three anti-heal items | after two, the third adds little |
| Metal Skin + Plated Armor | both only stop bullets |
| Counterspell + Rebuttal | both need the same parry, so you get one use of it |
| Bullet Lifesteal builds + Blood Tribute into anti-heal | you drain yourself and cannot heal it back |
| Hollow Point, Battle Vest + Frenzy or Berserker | the first two need you healthy, the others need you hurt |
| Inhibitor + Silencer for the damage cut | damage cuts give less when stacked. The silence and the anti-heal still help |
| Unstoppable + Dispel Magic + Indomitable | three answers to one problem. Take one or two |
| Compress Cooldown + Superior Cooldown bought separately | one builds into the other. Cooldown items multiply, so each gives less |
| Extra Charge or Rapid Recharge on a hero without charged abilities | does nothing |
| Healing Tempo without a heal that triggers it | lifesteal and normal regen do not count |
| Diviner's Kevlar on a hero who ults from far away | the shield is wasted |

## Things people get wrong

- **Bullet Resist Shredder** needs spirit damage, not bullets.
- **Spirit Shredder** needs bullets, not spirit damage.
- **Juggernaut** slows the enemy's fire rate. It does not raise yours.
- **Capacitor's** slow hits one target. Vortex Web is the one for groups.
- **Slowing Hex** does not stop dashing. It stops movement abilities and movement items.
- **Silence** does not stop an ult that is already running.
- **Sprint speed** only works out of combat. **Move speed** always works.
- **Debuff Reducer** shortens effects. It does not make them weaker.

Everything without a source on this page is judgment, built on the item texts in `data/items.json`.

## Sources

- deadlock.wiki pages [Damage Resistance](https://deadlock.wiki/Damage_Resistance), [Fire Rate](https://deadlock.wiki/Fire_Rate), [Lifesteal](https://deadlock.wiki/Lifesteal), [Movement Slow](https://deadlock.wiki/Movement_Slow), [Healing](https://deadlock.wiki/Healing), [Ability Cooldown](https://deadlock.wiki/Ability_Cooldown), read 2026-12-24.
- Fury Trance after Bullet Dance: deadlock.wiki page [Fury Trance](https://deadlock.wiki/Fury_Trance), read through search 2026-12-24. Game files agree: silence does not end the ult, and the item can be pressed during it.
- [2026-11-26 patch](../patches/2026-11-26.md).
