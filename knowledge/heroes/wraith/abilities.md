# Wraith: abilities

Numbers are from `data/heroes.json` (current patch) unless a line says otherwise. "Spirit" means spirit power. Upgrades cost 1, 2 and 5 ability points and are called T1, T2 and T3.

## In one minute

- **Card Trick is the hero.** Shooting makes cards, cards do the burst. Walk into a fight with a full hand, never an empty one.
- **Project Mind is the way out.** It takes a full second to go off, so press it before you are in trouble.
- **Full Auto is for one target or one objective.** It turns the gun into real damage for a few seconds.
- **Telekinesis is short range.** 10m. It lifts one enemy, throws them where you want, and stops them from leaving.
- Points: one in Card Trick, then Full Auto up to T3, then **Card Trick T3 straight after**, then Project Mind. Take the ult the moment it unlocks and upgrade it last. See [Skill order](#skill-order).

## Base body and gun

| Stat | Value | What it means |
|---|---|---|
| Health | 695, +37 per boon | low |
| Health regen | 1 | was 2 until 2026-11-26 |
| Move speed, sprint | 6.8m, 1.2m | was 7.2m and 1.6m. You do not outrun people any more. Sprint grows 0.05m per spirit |
| Stamina | 3 | normal |
| Bullet | 5.64 damage, +0.14 per boon, 10.6 shots per second | 60 damage per second, 37 with reloads |
| Magazine | 52 bullets, 2.82s reload | about 5 seconds of fire |
| Range | full damage to 18m, fading to 10% at 52m | shoot from 15 to 18m if you can |
| Headshot | 1.65 times damage | and 1.5 times the card charge |
| Spirit per boon | 1.1 | |
| Melee | light 50, heavy 116 | heavy melee charges cards the fastest |

- A boon is a level: you get one as your total souls grow.
- You move at 75% speed while shooting. Surge of Power removes that for 8 seconds.

## Card Trick

| | |
|---|---|
| Damage | 45, +0.55 per spirit (spirit damage), 4m radius |
| Time between throws | 0.5s |
| Cards you can hold | 2 |
| T1 | 2 more cards (4) |
| T2 | +40 damage and +0.4 per spirit, so 85 +0.95 per spirit |
| T3 | every suit gets stronger, more jokers, cards build 8 points faster |

### The suits

| Suit | Effect | With T3 | Use it for |
|---|---|---|---|
| Spade | 60% more damage | 100% more | finishing someone |
| Diamond | target loses 7% bullet and spirit resist for 5s | 11% | throw it first, before the rest of the hand |
| Club | 24% slow for 3s | 36% | stopping a runner, or a chaser |
| Heart | heals you 45, +0.5 per spirit. Half on troopers and camps | 120, +1.0 per spirit | keep one for when you are hurt |
| Joker | all four at once | same, stronger | save it for a kill, do not waste it on troopers |

What a card hits for:

| Your spirit | T0 | After T2 | Spade after T2 | Spade after T3 |
|---|---|---|---|---|
| 20 | 56 | 104 | 166 | 208 |
| 60 | 78 | 142 | 227 | 284 |
| 100 | 100 | 180 | 288 | 360 |
| 150 | 128 | 228 | 364 | 455 |

### How you get cards

Every card needs 100 charge, and your hits are multiplied by the card summon rate, 68% (76% with T3). Cooldown reduction improves the rate.

| Hit on a hero | Charge | Hits for one card |
|---|---|---|
| body shot | 4 | about 37 |
| headshot | 6 | about 25 |
| light melee | 10 | about 15 |
| heavy melee | 25 | about 6 |

Against anything that is not a hero you get only 35% of that, so about 105 body shots per card. (worked out from the numbers in `data/heroes.json`)

- **It counts hits, not damage.** Fire rate, ammo and extra targets make cards. Weapon damage does not. That is why this build stacks fire rate, and why the author wants Ricochet.
- From an empty hand, one card takes about 3.5 seconds of perfect body shots on a hero. A full hand takes a long time, so **fill it on a wave or camp before the fight**.
- Card making was cut 20% on 2026-11-26. Two strong Wraith players call it the worst part of the nerf (source: Parzelion, 2026-12-05).
- Recharging Rush gives one card back after 200 weapon damage in 3.5s, every 25s.

### In practice

- Throw order for a kill: Diamond first, then Club, then Spade or Joker. (judgment)
- Your normal throw uses the newest card. **Alt cast throws the oldest.** Learn it, so you can pick between the two ends of your hand.
- With a full hand, throw away bad cards on troopers to roll better ones. Clubs are the usual ones to dump. Keep Jokers and Spades. (source: Akaraien, 2026-11-26)
- Cards fly to the enemy or spot under your crosshair and burst in 4m, so they can hit someone behind a corner if you aim at the floor or wall next to them. (judgment)
- Every charged Quicksilver Reload or Mercurial Magnum card reloads the gun. Throw a card when you are about to run dry.
- A hand is a shuffled deck, not pure chance: about two of each suit per eight cards, and roughly one joker in nine, one in five with T3 (source: guides-factory.com, October 2026, from before the last patches, not confirmed since).

### What counters it

- Spirit resist, Spirit Resilience and Spellbreaker.
- Rusted Barrel and anything that slows your fire rate: fewer shots, fewer cards.
- Silence. You can still shoot while silenced, just not throw.
- Apollo's Riposte blocks cards, and also sends every bullet back.

## Project Mind

| | |
|---|---|
| Cooldown | 50s |
| Range | 25m |
| Cast time | 1s. You can walk at 5.1m per second meanwhile |
| T1 | +15m range (40m) |
| T2 | 300 barrier, +1.7 per spirit, for 5s |
| T3 | 32s shorter cooldown (18s) |

### In practice

- It goes where you look, so rooftops and ledges work. High ground is the best target: most enemies cannot follow.
- **Start it from behind cover.** The 1 second cast is the moment you die.
- Use it to leave, not to arrive, until T3. With one teleport every 50 seconds, jumping in means no way out. (judgment)
- T2 is a real shield: at 60 spirit it is a 400 barrier, at 100 spirit 470. After T2 you can teleport into a fight you are winning.
- With T3 you get one almost every fight. That is the moment you can split push alone more freely.

### What stops it

| Stops it | How |
|---|---|
| **Slowing Hex, Vortex Web, Capacitor** | they switch off movement abilities. Hex is the classic answer to Wraith, 1,600 souls |
| Stuns, sleeps and silences | you cannot press it |
| Knock ups, pulls and other shoves during the cast | cut the cast. Billy's Bashdown, Holliday's barrels and Kelvin's Arctic Beam are named (source: MrSupplyDrops, 2026-11-26). The beam was weakened on 2026-11-29, not confirmed since |
| Paradox's swap during the cast | cuts it since 2026-11-27 (source: game files, see `knowledge/patches/`) |
| Bola and chain effects that ban movement abilities | Silver, Billy, Rem's ult, another Wraith's lift |

**Dispel Magic removes a Hex**, after which you can teleport. That is the main reason to own it.

## Full Auto

| | |
|---|---|
| Cooldown | 45s |
| Lasts | 5s |
| Fire rate | +20% |
| Extra damage | 2 spirit damage on every bullet, +0.045 per spirit |
| T1 | 20s shorter cooldown (25s) |
| T2 | +10% fire rate and +3s (30%, 8s) |
| T3 | no ammo used, and +0.03 more per spirit on each bullet |

### In practice

- Extra damage per bullet with T3: 3.5 at 20 spirit, 6.5 at 60, 9.5 at 100, 13.3 at 150. A plain bullet is 5.64, so late in the game Full Auto roughly doubles a body shot before weapon items. (worked out)
- It also makes cards: more bullets, more charge. Full Auto then cards is one plan, not two.
- T1 is the best single point in the kit after Card Trick T1: it nearly halves the wait.
- T3 removes the reload. This is when you start killing Guardians and Walkers fast.
- The extra damage is spirit damage. It sets off Mystic Vulnerability, Healbane, Escalating Exposure and Bullet Resist Shredder with every bullet.

### What counters it

- Metal Skin blocks the bullets. Wait 5 seconds or switch target. Cards still work.
- Return Fire and Apollo's Riposte: stop shooting.
- Bullet resist, plus breaking line of sight for 8 seconds.
- It is not a channel. A stun wastes the time, it does not cancel it. (judgment, from the ability text)

## Telekinesis (ult)

| | |
|---|---|
| Cooldown | 150s |
| Cast range | 10m |
| Cast time | 0.45s |
| Throw distance | 13m |
| Damage | 100, +1.0 per spirit |
| After landing | 2.25s: 32% slow, no stamina, no movement abilities, no movement items |
| T1 | +100 damage |
| T2 | 45s shorter cooldown (105s) |
| T3 | +1.5s on the after effect (3.75s), +6m cast range (16m) and +6m throw (19m) |

- The lift holds them helpless in the air first. It is a channel of 1.25s (another number in the files says 2s), after a 0.45s cast. Count on not being able to shoot or throw cards yourself until it ends, and on being an easy target for those two seconds.
- It stops a running ult that a stun can stop: Seven, Haze, Bebop, McGinnis, Dynamo, Warden (while he charges, or right after it once his ult is maxed), and more. The list is in `knowledge/items/by-problem.md`. It will not work through Unstoppable.

### Who to lift

1. Someone channelling a big ult.
2. A squishy carry standing alone: Haze, Seven, Vindicta, Grey Talon, Celeste.
3. Anyone near your Guardian, Walker or team. Throw them **into** your side, not away.
4. Not a full health tank. 100 damage and a throw will not kill Abrams or Victor. If one jumps you, throwing them away is still a fine escape.

(judgment)

- You throw toward your crosshair. The throw flies in an arc, so aiming a little up goes further (source: guides-factory.com, October 2026).
- The slow after landing is the real payoff: over two seconds where they cannot dash, jump away or use a movement item. Have cards in hand for it.

### What counters it

- Reactive Barrier (325 shield when lifted), Indomitable (drops them out at once), Unstoppable, Counterspell with good timing.
- Distance. Most people who respect 10m never get lifted.

## Combos

| Name | Buttons | When |
|---|---|---|
| **Pick** | full hand, Diamond, Telekinesis, throw them behind you, Full Auto, rest of the hand | one target, no help nearby. Every step and the numbers: [playing.md](playing.md#the-pick-lift-one-person-and-kill-them) |
| **Quick burst** | Diamond, Spade, Joker, walk off | lane, or someone at half health |
| **Reload trick** | shoot the magazine, throw a charged card, keep shooting | every fight once Quicksilver Reload is up |
| **Interrupt** | Telekinesis on the channel, then shoot | Seven, Haze, McGinnis, Bebop |
| **Walker** | cards on the wave, Full Auto on the Walker, Project Mind to leave | enemies seen on the other side |
| **Leave** | Club on the chaser, corner, Project Mind to a roof | always keep this one possible |

## Skill order

The build's own order: Card, Card T1, Full Auto, Project Mind, then Card T2, Full Auto T1, T2 and T3, **Project Mind T1**, Card T3, Project Mind T2 and T3, Telekinesis. The ult is unlocked when the game gives it, at 3,200 earned souls. This is also the most common order in the game.

**A small swap that fits picks.** Take Card Trick T3 right after Full Auto T3, and Project Mind T1 after that.

| Point | Take | Why |
|---|---|---|
| 1 | Card Trick | your damage |
| 2 | Card Trick T1 | 4 cards instead of 2 |
| 3 | Full Auto | farm and trades |
| 4 | Project Mind | a way out. Before Full Auto if the lane is dangerous |
| 5 | Card Trick T2 | nearly doubles each card |
| 6 | Full Auto T1 | 25s instead of 45s |
| 7 | Telekinesis | one point, then leave it |
| 8, 9 | Full Auto T2, then T3 | no reload |
| 10 | **Card Trick T3** | better suits, more jokers, faster cards |
| 11 to 13 | Project Mind T1, T2, T3 | escape every 18s with a shield |
| 14 to 16 | Telekinesis T1, T2, T3 | |

### What the numbers say (stats, 2026-12-01 to 12-21)

- Full Auto finished first: 52% of players, 47.4% won. Card Trick finished first: 46%, 46.2% won. In matches of the same length Full Auto still leads by about 1 point.
- After Full Auto T3, Card T3 or Project Mind T1 next is **close to even**. Counted only between players who ended with the same number of points and owned both, Card T3 first wins 1.2 points more for all Wraiths (noise 0.5). In matches of 35 to 45 minutes it is 0.7 (noise 0.7), and with all 16 points spent it is 66.6% to 66.3%. At high rank and on this exact build it is not clear. So cards first is mostly judgment: bigger cards sooner make better picks.
- A Card first order (Card T3 before Full Auto T2) does as well as Full Auto first, and is the best one in matches under 35 minutes. Pick it if you hit cards well and the lane is a brawl.
- Early extra points in Telekinesis do badly: 45% to 47%.

### When to change it

| Situation | Change |
|---|---|
| Two or more divers on you | Project Mind T2 right after Full Auto T3, for the barrier |
| They have a channel ult that wins fights | keep the plan. One point in Telekinesis is enough to stop it |
| You are farming alone all game | keep Full Auto first |
| Short, bloody game and you are ahead | Card Trick T3 before Full Auto T2 |

(judgment)

## Sources

- Numbers: `data/heroes.json`, `data/items.json`. Skill orders: `data/stats/skill_orders.json`, and match length splits from [deadlock-api.com](https://deadlock-api.com), read 2026-12-24.
- What changed and when: `knowledge/patches/by-hero.md`.
- What interrupts ults and which abilities a Hex turns off: `knowledge/items/by-problem.md`.
- [Parzelion, "Making Wraith work after the nerfs"](https://www.youtube.com/watch?v=uUK1uuplgDg), 2026-12-05.
- [Akaraien, "How to carry as Wraith"](https://www.youtube.com/watch?v=hqpV26emdFE), 2026-11-26, played before that day's patch.
- [MrSupplyDrops, "Did Deadlock just kill Wraith?"](https://www.youtube.com/watch?v=cuZEvjZdSD4), 2026-11-26.
- [guides-factory.com](https://guides-factory.com), Wraith guide, October 2026: older than the last big patches, used only for details that did not change.
