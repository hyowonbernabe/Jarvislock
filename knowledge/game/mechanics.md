# Mechanics

How damage, resist, healing, crowd control, melee and movement work. What to buy for each problem is in [by-problem.md](../items/by-problem.md).

Numbers are from the game's own files (build 6950, 2026-12-23) and Valve's patch notes, unless a line says otherwise.

## Quick answers

- **Two kinds of damage:** weapon (stopped by bullet resist) and spirit (stopped by spirit resist). Melee is its own kind, with melee resist, and grows with weapon damage.
- **Resist stacks by multiplying.** 20% and 30% make 44%, not 50%. So the first resist item is the best one, and you never reach 100%.
- **Two different healing cuts multiply too:** 40% and 40% make 64%.
- **Parry:** 0.75 seconds long, 4.5 second cooldown. It stuns them for 2.75 seconds and they take 25% more damage.
- **Ultimate:** your fourth ability unlock, at 3,200 earned souls, about 6 minutes in.

## Damage types

| Type | Comes from | Grows with | Stopped by |
|---|---|---|---|
| Weapon | bullets | weapon damage, fire rate, boons | bullet resist, Metal Skin, disarm |
| Spirit | nearly all abilities, many item effects, some "bullet" items like Mystic Shot | spirit power | spirit resist, Spellbreaker, silence |
| Melee | punches, some abilities | melee damage, and half of your weapon damage bonus | melee resist, parry |

- Some gun heroes still deal a lot of spirit damage and the other way round. Look at what killed you on the death screen before buying resist.
- **Which resist to buy:** the type that did most of the damage in your last two deaths, not the type of the scariest hero (judgment).

## Resist and shred

- Your own resists multiply together. Example: 18%, 30% and 15% leave you taking 0.82 x 0.70 x 0.85 = 49% of the damage, so 51% resist.
- Shred (lowering an enemy's resist) is taken off after that sum. That means shred hurts tanky people just as much as squishy ones, in points (source: deadlock.wiki, through the `items` notes).
- Resist can go below zero. Then the target takes extra damage.
- Damage boosts of the same kind, and damage reductions, stack with less and less effect. That covers weapon, melee and spirit since 2026-11-26.
- Health and resist help each other. If you have lots of one and none of the other, buy the other (judgment).

| You have | Extra health is worth | Resist is worth |
|---|---|---|
| lots of health, no resist | less | **more** |
| lots of resist, little health | **more** | less |
| enemy has a lot of shred | **more** | less |
| you heal a lot | less | **more**, each heal goes further |

(judgment)

## Healing and lifesteal

- Bullet lifesteal heals from gun damage, spirit lifesteal from spirit damage.
- Against troopers and camps lifesteal is weaker: 60% for bullets, 40% for abilities. Tooltip numbers on items may already show the lower one.
- Healing reduction cuts all healing on the target, regen too for the bigger items.
- The same healing cut from two teammates mostly does not stack. Healbane does, with less each time.
- Barriers (temporary shields) are not healing. Healing reduction does nothing to them.

**Buy a healing cut when** one enemy heals in fights more than you can burst through, or two or more enemies have lifesteal. One person on the team with it is needed, two is good, four is a waste (judgment).

## Crowd control

Anything that takes control away from you.

| Effect | You cannot | You still can | Usual way out |
|---|---|---|---|
| Stun | do anything | | Reactive Barrier (shield), Indomitable (removes it), Unstoppable (before) |
| Knock up, pull, throw | control where you go | sometimes shoot | same as stun |
| Sleep | do anything | wakes shortly after damage | Indomitable, Unstoppable pressed first, Divine Barrier from a teammate. Teammates cannot wake you themselves |
| Silence | use abilities | shoot, move, use items | Dispel Magic |
| Movement silence (Slowing Hex) | use movement abilities and items | dash, shoot, other abilities | Dispel Magic, Unstoppable |
| Immobilize (root) | move | shoot, cast | Dispel Magic, Indomitable |
| Chain, tether | leave an area or a person | shoot, cast | Reactive Barrier, Indomitable |
| Disarm | shoot | cast, move | Dispel Magic, Unstoppable |
| Curse (Cursed Relic) | cast, shoot, use items | move | Unstoppable before it lands, or Divine Barrier from a teammate |
| Slow | move at full speed | everything | Enduring Speed, Juggernaut |
| Fear (Nurse Harrow) | control where you walk | | turn away before it lands. Unstoppable and Indomitable should help, not tested |

- **Debuff resist** makes all of these shorter, also knock ups. Debuff Reducer gives 25%.
- Two stuns in a row: the second one is a bit shorter if it lands within 8 seconds (10%, then 30%). This rule is from the 2026-03-06 patch. Valve last mentioned it on 2026-04-30 and no later patch note removes it, so it most likely still holds, but today's files do not show it.
- Since 2026-09-16 slows are about 20% weaker, but they also slow you in the air.
- **Interrupting:** most long ultimates stop only for a stun. The full list is in [by-problem.md](../items/by-problem.md).
- "Unstoppable" on a hero or item means none of this works on them until it ends. Wait it out.

## Melee and parry

| Move | Numbers |
|---|---|
| Light melee | 50 damage to start |
| Heavy melee | 116 damage to start, lunges forward, costs no stamina |
| Parry | lasts 0.75 s, 4.5 s cooldown, you walk at half speed during it |
| Successful parry | attacker stunned 2.75 s and takes 25% more damage, your parry is ready again |

- Heavy melee is needed for tough crates, bridge buffs, Rejuvenator crystals and dropped soul bags.
- Parry blocks melee only. Item Counterspell lets you parry an ability, Rebuttal heals you and hits back.
- Parrying pauses your reload. Parrying during a dash stops the dash on the spot.
- Parrying a trooper stuns it but does not reset your cooldown.
- **When to parry:** the enemy is out of ammo or walking straight at you in lane. **When to heavy melee:** right after they wasted a parry, or when they are stunned or slept (judgment).
- If someone always parries you, start a heavy melee and dash out of it, then hit them in the second after the parry ends (judgment).

## Bullets

- **Drop-off:** full damage up close, then less, down to 10% far away. For Haze and Seven it starts at 20 m, for Wraith at 18 m. It ends at 46 m for Haze, 57 for Seven and 52 for Wraith.
- The dots on an enemy's health bar show it: none, yellow, orange, red. Red means almost no damage, so stop shooting and walk closer (source: deadlockmeta.dev, 2026-10-30).
- **Headshots** do 65% extra on these three heroes. A few heroes do less and a few cannot headshot at all.
- Fire rate can never be slowed below half.
- Shooting shows you on the enemy map for a moment: about 1 second if you hit a hero, 2 if you hit troopers or camps.
- One bullet is enough to take a soul orb. Do not spray it.

## Spirit scaling, range, duration

- Every ability has a base number and a number per spirit power. More spirit power is worth most on abilities with a big second number. See the hero files.
- Boons also give a little spirit power.
- **Ability range** items make range and circle size bigger. Good on Seven's Storm Cloud and Haze's Bullet Dance.
- **Ability duration** items make effects last longer. Check the hero file for which abilities use it.
- **Imbue** means the item works on one ability you pick when you buy it. Pick the one you press most, unless the hero file says otherwise.

## Cooldowns

- Ability cooldown reduction stacks by multiplying, like resist: 20% and 10% make 28% (source: deadlock.wiki, through the `items` notes).
- Item cooldowns are separate. Only Transcendent Cooldown shortens both.
- Cooldowns of ultimates were raised by 15% on 2026-06-30, so older guides are too short.
- Charged abilities have a small wait between charges as well. Rapid Recharge shortens it.

## Stamina and movement

| Move | Cost | Notes |
|---|---|---|
| Ground dash | 1 | about 10 m |
| Air dash | 1 | about 8 m |
| Air jump | 1 | |
| Dash jump | 2 | press jump 0.3 to 0.55 seconds after the dash. About 19 m. Best way to run or chase |
| Dash down in the air | 0.5 | double tap crouch |
| Wall jump | first is free, then 0.5 | in a fight it slows stamina refill by 25% for 5 s |
| Slide | 0 | needs a slope or speed. You can shoot and jump out of it |

- Most heroes have 3 bars and get one back every 4.5 seconds. Haze, Wraith and Seven all have 3.
- Arctic Blast and Capacitor stop your stamina. After those you are stuck, so keep one bar for the escape, not for the chase (judgment).
- Sprint starts by itself a few seconds after a fight.
- Move speed bonuses give less once you pass about 12 m/s.
- Heavy melee and slide jumps move you without stamina. Use them to get to lane.

## Death

| Time | Average time dead |
|---|---|
| 5 min | about 8 s |
| 20 min | about 40 s |
| 25 min | about 60 s |
| 30 min | about 75 s |
| 40 min | about 85 s |

- Richer players wait longer. Longest possible is about 90 seconds plus that.
- Dying to a tower or troopers with no enemy involved adds 10 seconds.
- Dying loses your haunted souls and drops a bag of souls. Enemies must heavy melee it to take it. It stays for 3 minutes and shows on the map.

## Seeing and hiding

- Invisible heroes show up when you are close: 18 m for Haze's Smoke Bomb, 15 m for Drifter, 20 m for Shadow Weave (from the `items` notes).
- Damage shows them for a moment.
- Steam vents hide anyone standing inside.
- Carrying the urn does not show you on the map, but it talks out loud.

## Not certain

- The repeat stun rule, see above.
- Whether the extra 25% after a parry counts for all damage or only for melee. The game's text says melee, fan sites say all. So punch first.
- There is a general headshot number of 1.25 in the settings file and 1.65 in each hero's gun data. We go with the hero data, which fan sites also show.

## Sources

- Game files, build 6950, 2026-12-23, through [deadlock-api.com](https://api.deadlock-api.com) and [GameTracking-Deadlock](https://github.com/SteamDatabase/GameTracking-Deadlock)
- Valve patch notes 2026-03-06, 05-22, 06-30, 09-16, 11-26 (see `knowledge/patches/` for the recent ones)
- [Little-known Deadlock tips](https://www.deadlockmeta.dev/en/guides/little-known-tips), 2026-10-30
- Match data for time dead: [matches-by-numbers.md](matches-by-numbers.md)
