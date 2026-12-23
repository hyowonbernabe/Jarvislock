# Haze: abilities

Numbers are from `data/heroes.json` (current patch) unless a line says otherwise. "Spirit" means spirit power. Upgrades cost 1, 2 and 5 ability points and are called T1, T2 and T3.

## In one minute

- **Fixation is the hero.** Every bullet that lands makes the next one hurt more, on that one enemy. Pick a target and stay on them.
- **Sleep Dagger starts kills and stops chases.** It does not stop most running ults.
- **Smoke Bomb is for arriving, leaving, and later for cleaning debuffs off yourself.**
- **Bullet Dance is a channel.** A stun ends it. Silence before it means you never get to press it.
- Points: Fixation first, one point each in Dagger and Smoke, then max Dagger, Fixation, Smoke, ult last. See [Skill order](#skill-order).

## Base body and gun

| Stat | Value | Next to the other heroes |
|---|---|---|
| Health | 695, +35 per boon | 32nd of 44 at the start, 38th late. Fragile |
| Move speed | 8.2m per second | tied for the fastest |
| Sprint, stamina | 1.6m, 3 stamina | normal |
| Bullet | 5.26 damage, +0.143 per boon, 9.52 shots per second | 50 damage per second, 30th before Fixation |
| Magazine | 25 bullets, 2.35s reload | about 2.6 seconds of fire. Very small |
| Range | full damage to 20m, fading to 10% at 46m | short to medium |
| Headshot | 1.65 times damage | normal |
| Spirit per boon | 0.5 | the lowest in the game, so spirit only comes from items |
| Melee | light 50, heavy 116 | normal |

- You move at 75% speed while shooting. Surge of Power, Fury Trance and Fleetfoot remove that for a few seconds.
- A boon is a level: you get one as your total souls grow.
- Each point of spirit also adds 0.5 bullets to the magazine, so Extra Spirit is 5 bullets as well as ability damage.

## Sleep Dagger

| | |
|---|---|
| Cooldown | 30s |
| Damage | 65, +2.2 per spirit (spirit damage) |
| Sleep | 2.75s. They wake 0.1s after someone damages them |
| T1 | when they wake, they lose 10% bullet resist for 6s |
| T2 | +1s sleep (3.75s) and the hit adds 15 Fixation stacks |
| T3 | 17s shorter cooldown (13s). For 3s after waking they move 40% slower and dash 45% shorter |

**In practice**
- Throwing it does not end Smoke Bomb. Throw from invisibility, walk up, then shoot. (source: deadlock.wiki, 2026-12)
- The dagger's own damage does not wake them, and damage over time does not either. A bullet, a melee or a teammate does. (source: deadlock.wiki, 2026-12)
- T2 is the big one for kills. 15 free stacks is worth 5 headshots before you fire.
- T3 turns it from "one per fight" into "two or three per fight", and the slow after waking is what stops a dash away.
- Scales with spirit better than anything else you have. This is why Surge of Power goes on it: +28 spirit is about 62 more damage per dagger.
- It is spirit damage, so it switches on Bullet Resist Shredder (10% bullet resist off for 8s) and Healbane.

**What a sleep stops, and what it does not**

| Sleep ends it | Sleep does not end it |
|---|---|
| Vindicta's Flight, Ivy's Air Drop, Rat King placing the banner, Grey Talon steering the owl, Mirage's Traveler | Seven's Storm Cloud, Bebop's Hyper Beam, Dynamo's Singularity, Lash's Death Slam, McGinnis' Heavy Barrage, Warden's Last Stand, another Haze's Bullet Dance, Apollo's ult |

(source: game files through `knowledge/items/by-problem.md`, and `knowledge/patches/`)
- Two sources disagree on Lash: a guide from 2026-12-11 says a sleep stops his ult, the game files say only a stun does. Do not bet your life on it.
- Sleeping them before they press the ult always works: a sleeping enemy cannot start anything.

**What counters it**
- Reactive Barrier (325 barrier when slept), Indomitable (wakes them at once), Unstoppable if pressed first, Counterspell if timed, Debuff Reducer (25% shorter).
- Dispel Magic cannot be pressed while asleep.

## Smoke Bomb

| | |
|---|---|
| Cooldown | 33s |
| Invisible for | 8s, +0.1s per spirit |
| Fade time | 1.5s, and you are still visible during it |
| T1 | +7m sprint speed while invisible |
| T2 | 2 charges, 7s apart |
| T3 | removes every debuff that is not from an ultimate, and gives 50% bullet lifesteal for 5s |

**In practice**
- Beyond 50m you are fully invisible. Inside 18m enemies start to see an outline. Taking damage shows you for 1.5s. (source: deadlock.wiki, 2026-12)
- Shooting ends it. The dagger and items do not. (source: deadlock.wiki, 2026-12)
- You can press it on a zipline.
- It makes a sound going in and coming out, heard up to about 75m in the open. Go invisible behind walls or a floor above. (source: deadlock.wiki, 2026-12)
- T1 makes it a travel tool: cross to another lane, steal a camp, leave.
- T2 gives one to arrive and one to leave. This is the safest upgrade to rush if you keep dying after kills. (judgment)
- T3 is a fight button. Press it when you are slowed, burning, marked or low (not when silenced: you cannot cast then). Then shoot: 50% bullet lifesteal for 5s is more than Leech gives.
- Rapid Recharge gives 2 more charges and 30% faster time between them, so with T3 that is up to four cleanses.

**What counters it**
- Damage in an area: any hit shows you. Silver's claws and bite now hit you while invisible (2026-11-26).
- Venator's trap and Mirage's mark reveal you. Stalker marks you through walls.

## Fixation (passive)

| | |
|---|---|
| Per stack | +0.2 damage on every bullet against that enemy |
| Stacks per hit | 1 for the body, 3 for the head |
| Most stacks | 40 |
| Lasts | 6s since your last hit |
| T1 | every 20 stacks: 40 spirit damage (+0.8 per spirit) and a 12% slow for 2s |
| T2 | most stacks becomes 80, lasts 11s |
| T3 | +0.11 damage per stack, plus more as your weapon damage grows |

**What that means in numbers** (judgment, simple math from the values above)

| Situation | Extra damage per bullet | Bullet at the start of the game (5.3) becomes |
|---|---|---|
| 20 stacks | +4 | 9, about 1.8 times |
| 40 stacks, no T2 | +8 | 13, about 2.5 times |
| 80 stacks with T2 | +16 | 21, about 4 times |
| 80 stacks with T3 and +100% weapon damage | about +28 | the stacks are now most of your damage |

- 40 stacks takes about 4s of body shots or 1.5s of headshots without items. 80 takes about 8s or 3s. That is without reloading, and the starting magazine is only 25 bullets, so body shots alone need a reload to reach 40.
- So early on, **fire rate and ammo beat plain weapon damage %**: they build stacks faster and use them more often. Rapid Rounds, Swift Striker and Burst Fire are cheap and always right. Big weapon damage only pays well after T3.
- Switching target throws the work away. If you must switch, come back within 6s (11s with T2) and the stacks are still there.
- Reload does not lose stacks. Reload at 40 or 80, not at 25.
- The stack bonus gets weaker with distance like the bullet does. The T1 burst does not. (source: deadlock.wiki, 2026-12)
- Only 20% of the bonus counts against Guardians, Walkers and other objectives. You still melt them, but because of fire rate and ammo.

**What counters it**

| Enemy item | What happens | What you do |
|---|---|---|
| Metal Skin (5s, every 24s) | bullets and the stack bonus do nothing. Stacks still build, T1 burst still hurts | keep stacks alive from cover, or change target, then finish when it ends |
| Return Fire (6.5s, every 23s) | 65% of your bullet damage comes back, stack bonus included since 2026-10-30 | stop shooting. Throw the dagger |
| Plated Armor | 30% of bullets bounce off and half the on-hit effects fail, so stacks build at about half speed | Armor Piercer, or shoot someone else |
| Dispel Magic (every 52s) | wipes your stacks and the slow | bait it with a first burst, then go again |
| Juggernaut | you shoot 40% slower while hitting them | shoot someone else first |
| Breaking line of sight | stacks run out after 6s | T2 makes it 11s |

(source: deadlock.wiki, 2026-12, with values from `data/items.json`)

## Bullet Dance (ultimate)

| | |
|---|---|
| Cooldown | 165s |
| Lasts | 3.5s, +0.03s per spirit |
| Range | 16m, in a 65 degree cone where you aim |
| While active | +25% fire rate, +7 bullet damage, perfect aim, 30% chance to dodge bullets, you move at 4m per second |
| T1 | +7 bullet damage |
| T2 | +10% fire rate, +3m move speed |
| T3 | +40% bullet dodge (70% total), 65s shorter cooldown (100s) |

**In practice**
- It hits one target per shot and only what it can see. It is not a full circle any more: since 2026-04-10 it is a cone, so turn with the camera.
- The +7 bullet damage is added after your weapon damage bonus, so items do not make it bigger (source: game files, December 2026).
- It uses your bullets, so Fixation, Silencer, Lucky Shot, Toxic Bullets and lifesteal all work.
- Best used on someone who already has stacks. Dagger, shoot to 40 or more, then press it.
- You can slide and use items during it, for example Unstoppable or Metal Skin on yourself. (source: deadlock.wiki, 2026-12)
- Disarm does not stop it. (source: deadlock.wiki, 2026-12)
- T3 is the reason to max it late: 100s instead of 165s, and 70% of enemy bullets miss you.

**What stops it**

| Stops it | Does not stop it once running |
|---|---|
| Stuns, knock-ups, lifts, pulls, petrify, curse (Cursed Relic, Grey Talon's trap), Knockdown | Silence, sleep, root, disarm, slows |

- **It uses no ammo**, so you can press it on an empty magazine, and ammo items do nothing for it. It aims at one target at a time, and bullet effects seem to work in it (the files give them a full chance), but how it picks between several enemies is not known. (source: game files, December 2026, read by the `items` notes)
- Before you press it, silence and sleep do stop you, because you cannot press anything. So the danger is the second before the ult.
- One site says silences and sleeps interrupt it. The wiki, the item text on Silence Wave and the game files all say they do not. Go with those.
- **Answer:** Unstoppable (5.5s, longer than the ult) pressed just before. Or wait until the stun you fear has been used on someone else.
- Metal Skin and leaving the 16m are the enemy's other answers. Ult the second person, not the one glowing silver.

## Item effects with your kit

| Item | With your kit |
|---|---|
| Ricochet | the closest thing you have to area damage. Bounces to 2 enemies within 13m for 65% damage and carries bullet effects. No bounce off objectives. It cannot set off Tesla Bullets or Capacitor. Community sources say it works in Bullet Dance; we found no hard test |
| Silencer | needs about 11 landed bullets, about a second of fire. 2.5s silence, 25% less spirit damage from them for 6s, then 10s immune. In the ult it silences one person after another |
| Inhibitor | about 15 landed bullets, a third more than Silencer. The target deals 30% less and heals 40% less for 5s |
| Tesla Bullets | 15% chance per bullet to shock and jump to others. Spirit damage, so bullet resist does not matter. Players buy it against Metal Skin; we found no hard test of that |
| Capacitor | the same shock at 20%, plus a button: 60% slow, no stamina and no movement abilities for 3s |
| Lucky Shot | 25% chance of double bullet damage. Goes through dodge and Plated Armor when it triggers |
| Armor Piercer | 60% of bullets ignore bullet resist, barriers and dodge. Does **not** beat Metal Skin |
| Surge of Power | goes on Sleep Dagger. After a dagger: +20% fire rate, +1.75m speed and no slowdown while shooting for 8s |
| Mercurial Magnum | goes on Sleep Dagger. Dagger refills the gun, +22% fire rate, and bullets deal extra spirit damage until you reload |
| Rapid Recharge | 2 more Smoke charges after T2, faster refill. Most useful with Smoke T3 |
| Fury Trance | silences **you** for 6.5s and blocks stamina, so you cannot start the ult during it. Ult first, then Trance works and does not end the ult (source: deadlock.wiki, 2026-12-24) |
| Healing Tempo | only works off real heals: needs Siphon Bullets (source: Renon's build notes, 2026-12-09, not tested by us) or a healing button. Lifesteal does not count |
| Frenzy | below half health you gain 40% fire rate and speed. Smoke T3 lifesteal in that window is your best comeback |

(source for rules: deadlock.wiki, 2026-12; values: `data/items.json`)

## Skill order

Opening for almost every game: **Fixation, Fixation T1, Sleep Dagger, Smoke Bomb, Fixation T2, Dagger T1, Bullet Dance.** It is the most common start by far. (stats)

Variant: take Dagger T1 before Smoke Bomb if you are winning lane fights and do not need the escape. About one player in five does this, with the same results. (stats)

Then choose what to max:

| Max first | Players | Wins | Take it when |
|---|---|---|---|
| Sleep Dagger | 53% | 55.6% | default. Picks, ganks, squishy or lone targets, melee carries you need asleep |
| Fixation | 37% | 54.5% | long fights against tanks, or you sit still and shoot. Better with weapon damage items |
| Bullet Dance | 8% | 51.8% | only when they stand together and have no stun |
| Smoke Bomb | 2% | 52.5% | they cover you in debuffs and you keep Rapid Recharge |

(stats, `data/stats/skill_orders.json`, 2026-12-01 to 12-21)

- **Fairer test:** same first seven points, same number of points spent, same souls. Finishing Dagger before Fixation T3 is 1.7 points better, 2.3 in high rank. Fixation T3 before Smoke T1 is 2.3 better, 4.1 in high rank. (stats, [best-build.md](best-build.md))
- Do not trust orders that show 59% or more: they include the expensive third upgrade early, which only happens in games that were already going well.
- Ult upgrades before Smoke lost in games where all 16 upgrades were bought: 69.9% to 70.7% wins, against 72.0% to 73.1% for the orders with the ult last. (stats, our own count from the same data source)
- **What the main build does:** Fixation, Dagger, Smoke, ult (one point each), Fixation T1 and T2, Dagger T1 and T2, ult T1, Dagger T3, Smoke T1, Fixation T3, ult T2 and T3, Smoke T2 and T3. It ends up as a Dagger max. Two small changes from the numbers: take Fixation T1 as your second point, like nearly everyone, and leave ult T1 until Dagger T3 is done. Taking it earlier is 2.1 points worse, in high rank not clear. (stats)
- **Full order to follow:** Fixation, Fixation T1, Dagger, Smoke, Fixation T2, Dagger T1, ult, Dagger T2, Dagger T3, Fixation T3, Smoke T1, Smoke T2, Smoke T3, ult T1, T2, T3.
- Only if you really keep getting caught: Smoke T1 between Dagger T2 and Dagger T3. It costs one point and is level with the full order over all Hazes, but 1.8 points worse for those who own Silencer, as you will (high rank 5.1, just over the noise). Do not put it between Dagger T3 and Fixation T3, that is the spot that lost. (stats)

## Sources

- Numbers: `data/heroes.json`, `data/items.json`. Skill orders: `data/stats/skill_orders.json`.
- deadlock.wiki pages for [Haze](https://deadlock.wiki/Haze), [Fixation](https://deadlock.wiki/Fixation), [Sleep Dagger](https://deadlock.wiki/Sleep_Dagger), [Smoke Bomb](https://deadlock.wiki/Smoke_Bomb), [Bullet Dance](https://deadlock.wiki/Bullet_Dance), [Stealth](https://deadlock.wiki/Stealth), read 2026-12-24.
- Interrupt list: game files, December 2026, collected in `knowledge/items/by-problem.md`.
- Lash and Ivy sleep claims: [Paz, every hero counter guide](https://www.youtube.com/watch?v=X5KmzW3tbYI), 2026-12-11.
- Silence claim we did not follow: [deadlockhandbook.com, Haze](https://deadlockhandbook.com/heroes/haze/).
