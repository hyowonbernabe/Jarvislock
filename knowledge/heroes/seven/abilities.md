# Seven: abilities

Numbers are from `data/heroes.json` (current patch) unless a line says otherwise. "Spirit" means spirit power. Upgrades cost 1, 2 and 5 ability points and are called T1, T2 and T3. "Boon" means a level gained from souls.

## In one minute

- **Power Surge is the main weapon.** Press it, then shoot: every burst that hits shocks that enemy and up to four near them.
- **Static Charge sets up your shots.** 3.5 seconds of warning, then a stun of up to 2 seconds.
- **Lightning Ball blocks the way out.** Throw it where they want to run.
- **Storm Cloud is a channel you cannot shoot in.** A stun ends it and a wall blocks it.
- Points: two upgrades in Power Surge, then one cheap upgrade each in Static Charge, Lightning Ball and Storm Cloud, then the last Power Surge upgrade, then max Static Charge, then Storm Cloud, ball last. The order in the build, Power Surge maxed first, is also fine. See [Skill order](#skill-order).

## Three ways to play Seven

This folder is written for the first one. Advice for the other two is marked.

| Style | Main weapon | Max first | You are good at | Good fit when |
|---|---|---|---|---|
| **Power Surge carry** (main) | gun with Power Surge on | Power Surge | long fights, chasing, farming, single targets too | you hit your shots |
| **Ball** | Lightning Ball | Lightning Ball | doorways, tunnels, objectives | they fight in tight places, or your aim is off today |
| **Ult** | Storm Cloud | Power Surge or Storm Cloud | one big fight every three minutes | they have no stun and stand together |

Most Sevens upgrade Power Surge first (60% max it first, stats), but many only use it for waves and camps. This style also points it at heroes.

## Base body and gun

| Stat | Value | Note |
|---|---|---|
| Health | 695, +43 per boon | average |
| Move speed | 6.7m per second, sprint 1.8m, 3 stamina | average, and no escape skill |
| Bullet | 11.23 damage, +0.252 per boon | bursts of 3, almost two bursts a second |
| Magazine | 29 bullets, 2.35s reload | about ten bursts, empty after 5 seconds |
| Range | full damage to 20m, then falling to 10% at 58m | medium |
| Bullet speed | 635m per second | aim almost straight at them |
| Damage per second | 65 while firing, 45 with reloads | 6th best of 44 before levels and items. Sliding keeps you at the 65 (simple math) |
| Headshot | 1.65 times bullet damage | full on 40 of the other 43 heroes. Mo & Krill takes less, Rem and Viscous a bit less |
| Being headshot | you take 55% less extra headshot damage than others | nobody else has this. Good for a gun duel |
| Move speed while shooting | 75% | Fleetfoot removes this, Surge of Power for 8s |
| Spirit per boon | 1.1 | about 35 free spirit late in the game |

## Power Surge

| | |
|---|---|
| Cooldown | 50s |
| Lasts | 10s |
| The enemy you hit | 10 shock damage, +0.14 per spirit |
| Each enemy it jumps to | 10, +0.32 per spirit. Up to 4 jumps, each within 10m |
| How often | once per 3 bullet burst |
| T1 | 18s shorter cooldown (32s) |
| T2 | +8 damage on both, much better scaling (+0.37 and +0.55 per spirit), and +3m move speed |
| T3 | lasts 20s, and every shock lowers their spirit resist by 15% for 10s |

### How a shot turns into shocks

1. You fire a burst of three. **One hit out of three is enough** for the shock. The other two only add bullet damage. (judgment, from "once per burst shot" in the ability text)
2. The enemy you hit takes the small shock. Then it jumps to up to four others and hurts each of them **more** than the first one.
3. Jumps need no aim and no bullet. Troopers, camps, turrets and pets all pass it on.
4. The shock is spirit damage. Bullet resist does nothing against it, spirit resist does. The bullets are the other way round.
5. **The shock gets weaker with range just like the bullets.** (source: deadlock.wiki, 2026-12)
6. Pressing it does not stop a slide. (game files) So slide first, press, shoot.
7. Bullets that bounce from Ricochet do not carry it. (source: deadlock.wiki, 2026-12)

| Distance to target | Damage left (simple math, straight line) |
|---|---|
| up to 20m | 100% |
| 25m | 88% |
| 30m | 76% |
| 40m | 52% |
| 50m | 28% |

### Gun or shock: what does the work

Per burst with all three bullets on target, after T2 (simple math, before resists, for a normal Seven at that time):

| Stage | Spirit | Bullets, body | Bullets, head | Shock on target | Shock on each jump |
|---|---|---|---|---|---|
| 10 minutes | 35 | 54 | 90 | 31 | 37 |
| 20 minutes | 75 | 69 | 114 | 46 | 59 |
| 30 minutes | 130 | 80 | 132 | 66 | 90 |
| 40 minutes | 190 | 87 | 144 | 88 | 122 |

**What this teaches**
- **One enemy alone: your gun is half to two thirds of the damage.** Go for heads. All headshots add about 35 to 40% to the total.
- **Three or more close together: the jumps are the biggest part.** Shoot whoever has the most others within 10m.
- **Head or body?** It depends on how many bursts you lose by aiming high. Heads pay if you still land 7 of the 10 bursts you would land on the body when they are alone, 8 of 10 with one other enemy near, a bit more with two, 9 of 10 with four. (simple math, 20 minutes) So with steady aim go for heads up to about three enemies, and for the body in a big pile or when they dance.
- **The jump does not replace a direct hit.** A jump hurts more than the shock on the target, but the target also takes the bullets. So hit the hero you want dead, and use a neighbour only when you cannot.
- **Missing a whole burst costs everything,** missing one bullet of it costs little. When they dance, aim at the body.
- Spirit helps the shock, the stun, the ball and the ult. Gun items help only the bullets. That is why spirit still wins on Seven even with great aim.

### Slide and shoot: the biggest free upgrade

- **While you slide you have infinite ammo.** (source: deadlock.wiki, 2026-12, and several build authors)
- A magazine lasts 5 seconds and the reload takes 2.35. In a 20 second Power Surge you fire about 30 bursts standing still, and up to 39 if you always slide. That is up to 30% more damage for free. (simple math)
- Slide in the rhythm of the bursts, on every bit of slope and curb. (source: Natan's ZapzapPewpew, 2026-11-10) A slide needs speed (about 8.9m a second) or a ramp. A dash or a landing lets it run longest. (source: deadlock.wiki, 2026-12)
- T2 gives 3m of speed, so with Surge on you reach slide speed much more easily.
- This is also why bigger magazines do little here: the slide already does that job.

### How long it is up

| Setup | Lasts | Cooldown |
|---|---|---|
| T1 | 10s | 32s |
| T3 | 20s | 32s |
| T3 with Duration Extender on it | 24.4s | 32s |
| T3 with Superior Duration | 25.6s | 32s |
| the same and Superior Cooldown | 25.6s | 25.6s |
| the same and Transcendent Cooldown instead | 25.6s | 24s |

(simple math) If the cooldown counts from the button press, the last two rows mean Power Surge never stops. We could not confirm that it does. Test it once in a private lobby: press it and watch the icon.

- **Use the time well:** the first seconds go into heroes if any are near, the last ones into the wave or camp next to you.
- Do not save it for a perfect fight. It is back in half a minute. Save the **stun**.
- Press it just before you step out, not after they see you. It has a 0.2s cast.

### Who to shoot

| Situation | Shoot | Why |
|---|---|---|
| Enemy hero in the open, next to a wave | **the hero** | bullets and shock hit the hero, and the jumps clear the wave for you. In lane that is about 53 damage a burst on the hero, against 15 through a trooper (simple math) |
| Enemy hero behind cover or too far, next to a wave | the trooper closest to the hero | the jump reaches where your bullets do not |
| A group behind a tank | the tank | easy to hit, and everyone near him takes the bigger jump |
| One hero alone | the hero, heads if they stand still | the gun does most of the work |
| Somebody evading bullets (Haze in her ult, Mirage after his tornado, Grey Talon while he glides) | someone next to them | evaded bullets pass through, so they should carry no shock (judgment). A jump needs no bullet |
| Someone behind a corner, a friend of theirs in view | the friend | the shock jumps within 10m. Whether it passes walls is not confirmed |
| Turrets, skulls, rats | the owner if you see them, otherwise the nearest one | it conducts to an owner within 10m |
| Two heroes side by side | the one who is easier to hit | the total is the same either way |

### What multiplies it

At 20 minutes, on paper, with a normal spirit item set (simple math, the item's own effect only). Then what matches say.

| What you add | One enemy | Three together | In matches |
|---|---|---|---|
| Escalating Exposure, full | +26% | +47% | good late, but behind Spirit Burn. About 12s of hits on one person for all 12 stacks |
| Boundless Spirit | +15% | +29% | good late |
| Improved Spirit | +6% | +11% | good, cheap, and a step to Boundless |
| Surge of Power (28 spirit on it, 20% fire rate for the first 8 seconds of every Surge) | +18% | +27% | only early, see [builds.md](builds.md#surge-of-power-fleetfoot-and-the-other-surge-items) |
| Mystic Vulnerability | +3% | +6% | a step to Escalating Exposure |
| 20% fire rate from any item | +20% | +20% | looks great, but fire rate items test badly on every kind of Seven |
| Spiritual Overflow, charged | +40% | +55% | fills after about 8 bullet hits on one enemy, so about three bursts, then lasts 15s (source: deadlock.wiki, read 2026-12-24). Still tests badly |
| Titanic Magazine | +6% | +3% | plus fewer reloads, which sliding already gives you |
| Superior Duration, Duration Extender | more seconds, not more damage per shot | | core |
| Greater Expansion, Mystic Expansion on it | jump reach 13m or 12m instead of 10m | | core for the stun and ball as well |

**Range items do help it.** The jump reach grows with them. (game files)

### What shuts it down

| Problem | Who or what | What to do |
|---|---|---|
| **Out of range** | Vindicta, Violet, Grey Talon's charged shot, anyone past 30m | do not trade. Use cover to get to 20 to 25m, or farm elsewhere |
| **Bullets do not land** | Haze's ult (30%, maxed 70% evasion), Mirage after the tornado (30%, later 60%), Grey Talon's glide (30% maxed) | shoot a neighbour, or wait it out |
| **Bullets are stopped or sent back** | Paradox's wall, Apollo's guard (0.8s), Rat King's armour, Kelvin's dome | change angle, shoot someone else, stop firing at the guard |
| **You cannot shoot** | Mo & Krill's sand, Grey Talon's trap and Silver's wolf tail (disarm), Sinclair's rabbit, any stun or sleep, Disarming Hex, Phantom Strike | Reactive Barrier, later Indomitable, for stuns, sleep and the rabbit. Not for a disarm: keep your distance |
| **You shoot slower** | Suppressor (28%), Juggernaut (40%), Kelvin (20 to 45%), Nurse Harrow (30 to 50%), Pocket (40%), Rem (35%), Lash, Warden and Yamato (30%), Sinclair and Solomon (25%), Bebop | fewer bursts means fewer shocks. Shoot into groups, use the ball |
| **Your spirit damage is cut** | Infernus' burn, Mirage's scarabs, Baba's thread | wait it out or Dispel Magic. Your bullets still hurt |
| **Plated Armor** | 30% of bullets bounce off, 50% lose their effects | about two of three full bursts still shock. (simple math, if any of the three can carry it) Shoot someone else |
| **Spirit resist** | Enchanter's Emblem, Spirit Resilience | T3, Mystic Vulnerability and Escalating Exposure cut it. Bullets ignore it |

**Metal Skin is not a full answer to you.** It blocks bullet damage, but effects that come with a bullet still apply. (source: deadlock.wiki, 2026-12, seen with other heroes' bullet effects, not tested for Power Surge)

**Silence** only stops you from pressing it. If it is already on, keep shooting.

## Static Charge

**Style:** everyone needs it. For the Power Surge style it is the aim helper: a stunned enemy stands still for about two bursts at first and four when maxed, right when heads are easy. (simple math)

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
- Mark someone and start shooting them at once. They must choose: run from their team, or stay and get stunned while you shoot. Throw the ball where they would run.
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
| Reactive Barrier | they get a barrier of 325 or more instead of dying in the stun |
| Indomitable | the stun is removed, one time every 55s |
| Unstoppable pressed before it lands | no stun |
| Ethereal Shift, Cube, Frozen Shelter with T3 | dodges or cleans it |

(source: deadlock.wiki, 2026-12, with values from `data/items.json`)

**So:** throw it early to bait the cleanse, and go in on the second one. Or mark the person who has no answer item.

## Lightning Ball

**Style:** a tool in the Power Surge style, the main weapon in the ball style.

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
- *Ball style:* two balls together before T3 beat one ball after T3 on damage, which is why Rapid Recharge is an option once it is maxed.
- *Power Surge style:* throw it where they want to run, then shoot. It keeps them in your 20m, slowed from T2 on. (judgment)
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

## Storm Cloud (ultimate)

**Style:** the plan of the ult style. In the Power Surge style it is a second weapon for when you cannot shoot, see [playing.md](playing.md#what-the-ult-is-for-in-this-style).

**You cannot shoot while it runs.** The fire button calls the lightning strike instead. So an ult pressed at the start of Power Surge throws the Surge away. Shoot first, then ult as Surge ends: the 15% resist loss from T3 stays on them for 10s. (judgment, from the ability text)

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
- Press Unstoppable or Infuser just before you press the ult. (source: BurgerCat and other build notes, 2026-12) With Superior Duration, Unstoppable lasts about 7s: most of a base ult, which then runs 9s, or the first 40% of a T2 one. (simple math)
- Save the lightning strike to push a diver off you, or to throw someone out of cover. It fires once, so do not waste it on the first person in range. (judgment)
- Escalating Exposure adds a stack about every 0.9s in the ult, up to 12, so it is full after about 10s. That is why T2 (14s) and Escalating Exposure belong together in the ult style. (simple math)
- The strongest use late is on a base push or a Mid Boss fight, when they cannot leave. (source: BasimZB, 2026-12-13)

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
- Enemies whose own kit can stop it: Lash, Dynamo, Mo & Krill, Wraith, Holliday, Grey Talon, Infernus, Viscous, Vyper, Solomon, Violet, Ivy, Abrams, Danny, Venator near a wall, The Doorman's cart into a wall, another Seven. Late also Silver (wolf form, maxed Crushing Leap) and Mirage (maxed marks). Paige from anywhere on the map. See `matchups.md`.
- Unstoppable suppresses all stuns if pressed first. It also holds against Cursed Relic. (source: deadlock.wiki, 2026-12) Grey Talon's trap is the same kind of effect, but we have no source for it. When it runs out mid ult, you are open again.
- Indomitable removes the first stun by itself. We could not confirm whether the channel survives that first stun.

## Items: which part of your kit they help

| Bought item | Power Surge | Stun | Ball | Ult |
|---|---|---|---|---|
| Escalating Exposure | yes, a stack about every second | a little | yes, fastest: a stack every 0.7s | yes, a stack about every 0.9s |
| Boundless Spirit, Improved Spirit, Enchanter's Emblem | yes | yes | yes | yes |
| Superior Duration | yes, 25.6s | no | yes | yes, and Infuser and Unstoppable |
| Duration Extender | put it here | | ball style | ult style |
| Greater Expansion | jump 13m | **15.6m blast, 26m reach** | 7.8m around it | 52m |
| Mystic Expansion | jump 12m | **put it here** | ball style | ult style |
| Superior or Transcendent Cooldown | yes, 25.6s or 24s cooldown | yes | yes | yes |
| Mystic Slow | yes: everyone shocked is 24% slower for 2s, easier to hit | | | |
| Healbane | yes, on everyone shocked | | yes | yes |
| Spirit Burn | yes: the people next to your target reach the 500 damage in 5 seconds first, the target itself only if nearly every burst lands or with the stun on top (simple math) | | almost, maxed | yes |
| Suppressor | yes, everyone shocked shoots 28% slower | | yes | yes |
| Infuser | yes: 7s of 75% spirit healing while you shoot into a group | | | yes, to full health |
| Lightning Scroll | only the slow it keeps from Mystic Slow | no | no | **yes, a stun** |
| Diviner's Kevlar | no | no | no | **yes, 1,000 barrier** |
| Refresher | yes, but far too dear for that | yes | yes | **yes, a second one** |
| Rapid Recharge, Extra Charge | no | no | **yes** | no |
| Cultist Sacrifice | gun damage and jump reach | reach | one more ball | reach |
| Surge of Power | **yes, only here** | | | |

(values: `data/items.json`. What to buy: [builds.md](builds.md))

## Skill order

Unlocks are free and arrive at 0, 500, 1,400 and 3,200 souls **earned**. Every other level gives a point. (game data) The 600 souls you start with do not count, so the scoreboard shows about 600 more: Storm Cloud comes at about 3,800 shown, around minute 6 for a normal Seven.

### Power Surge carry (main style)

**The order to follow:** Power Surge, Power Surge T1, Static Charge, Lightning Ball, Power Surge T2, Static Charge T1, Storm Cloud, Lightning Ball T1, Storm Cloud T1, Power Surge T3, Static Charge T2, T3, Storm Cloud T2, T3, Lightning Ball T2, T3.

**Also fine, the order in BurgerCat's build:** Power Surge T1, T2, T3 straight away, then Static Charge T1 and Lightning Ball T1, then the same as above.

When each one is ready, if you put every point there (simple math from the level table):

| Upgrade | Souls earned, our order | BurgerCat's order |
|---|---|---|
| Power Surge T1 | 200 | 200 |
| Power Surge T2 | 2,000 | 2,000 |
| Static Charge T1 | 2,600 | 6,800 |
| Lightning Ball T1 | 3,900 | 7,600 |
| Storm Cloud T1 | 4,600 | 14,900 |
| Power Surge T3 | 8,400 | 6,000 |
| Static Charge T2 | 10,100 | 9,200 |
| Static Charge T3 | 14,900 | 13,800 |
| Storm Cloud T2 | 17,400 | 17,400 |
| Storm Cloud T3 | 26,900 | 26,900 |
| Lightning Ball T2, T3 | 32,100 and 48,600 | the same |

- **Why the three cheap upgrades first:** they cost one point each, Power Surge T3 costs five. For three points you get the stun twice as often, a second ball and a safer ult.
- **Proof:** compared at the same souls after minute 14, when both orders own Power Surge T3. For all players the two are level (0.4 points ahead, noise 0.3). In high rank ours is 2.7 ahead (noise 1.3). (stats, our own count)
- **When to rush Power Surge T3 instead:** nobody hunts you and you mostly want to farm. It comes 2,400 souls sooner, doubles the time you can shoot with shocks and adds the resist loss. (judgment)
- **Not the middle way.** Stun and ball upgraded first but not the ult tests 2 to 4 points worse than all three. (stats, our own count)
- **Static Charge second, but the ball is just as good on paper.** Stun second tests 0.7 points better for all players (noise 0.4), in high rank 2.2 worse (noise 1.8), and for owners of Superior Duration there it is level. (stats, our own count) We keep the stun: 2 seconds give you four still bursts, and it is your only safety. (judgment)

### Ball style

Power Surge T1 and T2 first for farm, then Lightning Ball all the way, then Static Charge. Openings that max the ball first win about the same (59.5% in our count, against 58.4% for Power Surge first, partly because longer openings mean longer games). (stats)

### Ult style

Power Surge T1 and T2 for farm, one point in the stun, then Storm Cloud T2 by about 15 minutes and T3 after. Only with an answer to their stuns. (judgment)

**What to max first, for all Seven players** (stats, `data/stats/skill_orders.json`)

| Max first | Games | Wins | Take it when |
|---|---|---|---|
| Power Surge | 60% | 57.0% | main style. Farm, waves, resist loss, and your gun fights |
| Lightning Ball | 28% | 56.8% | they stand in chokes, or you play for team fights and have Rapid Recharge |
| Storm Cloud | 10% | 55.9% | they have no stun and like to group up |
| Static Charge | 1% | 53.8% | never first. Second is fine |

- The first two are a tie. Pick by how you like to fight: gun or area.

## Sources

- Numbers: `data/heroes.json`, `data/items.json`, and the game files behind them. Skill orders: `data/stats/skill_orders.json` and the raw match data behind it.
- BurgerCat's | Electricity Storm, build notes in game (build id 267109), version of 2026-12-17. Slide shooting: also Natan's ZapzapPewpew build notes (id 236324, 2026-11-10) and Classic Seven (id 955360, 2026-11-02), read in game data.
- BasimZB, [Seven full gameplay, every decision explained](https://www.youtube.com/watch?v=H2NWuRNVHWQ), 2026-12-13.
- Zero Discernable Skills, [How to win every game as Seven](https://www.youtube.com/watch?v=LnkHtainrM8), 2026-12-13. Xeratricky, [top 9 Seven builds tested](https://www.youtube.com/watch?v=tBcmRI1Go8g), 2026-12-16. Sensu, [ball build](https://www.youtube.com/watch?v=PUxvRxAkd6w), 2026-12-16. KiwiSeal, [Seven](https://www.youtube.com/watch?v=pW0v9ctDE2I), 2026-11-22.
- deadlock.wiki pages for [Seven](https://deadlock.wiki/Seven), [Storm Cloud](https://deadlock.wiki/Storm_Cloud), [Sliding](https://deadlock.wiki/Sliding), [Metal Skin](https://deadlock.wiki/Metal_Skin), [Plated Armor](https://deadlock.wiki/Plated_Armor), [Spiritual Overflow](https://deadlock.wiki/Spiritual_Overflow) and [Bullet Evasion](https://deadlock.wiki/Bullet_Evasion), read 2026-12-24.
- Claim we did not follow (silence cancels the ult): [deadlockhandbook.com, Seven](https://deadlockhandbook.com/heroes/seven/).
