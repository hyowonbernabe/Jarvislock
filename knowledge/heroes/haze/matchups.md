# Haze: matchups against all 43 enemies

## How to read this

- **Win** is how often Haze wins when that hero is on the other team. A normal Haze game is 54.6%.
- **Against expected** takes away how strong both heroes are in general. Below about -1 is a real counter. Close to 0 with a low win rate just means that hero is strong for everyone.
- **Lane** is the same, but only for games where you shared a lane with them. It is still the result of the whole match.
- All ranks, 2026-12-01 to 12-21 (stats).
- Cooldowns in "Fight when" are the starting ones. Upgrades make many of them much shorter (Seven's stun goes from 42s to 22s), so count less time later in the game.
- Feel: Hard is under 51%, Uphill under 54%, Normal under 56.5%, Good above that.

**The big picture**
- Nobody hard counters Haze. The worst true matchup, Vyper, costs about 1.5 points.
- The games you lose are against heroes that are strong for everyone: Graves, Paige, Seven, Rat King, Baba.
- You eat big slow targets: Shiv (+1.5) and Kelvin (+1.4) are your best.

## Which path against this team?

The main build ([builds.md](builds.md)) makes you choose after lane: **Silence Wave path**, **Slowing Hex path**, or the **plain path** with neither. Count it like this:

1. Count the names. A bold one is one point, a light one half a point. The one who is far ahead or keeps killing you counts double.
2. **Silence Wave** from four points of silence names.
3. **Slowing Hex** from three points of hex names.
   One name can be enough: the same enemy killed you twice with the same cast, or got away every time.
4. Both reached: follow the enemy who is winning the game. Still equal: silence, because their hero dash is an ability too (the stamina dash still works).
5. Neither reached: **plain path**. In games with this exact build plain wins 53.4%, hex 53.2%, silence 52.5%. In high rank, with any Haze build, plain 53.2%, silence 52.7%, hex 50.7%. So a tool needs a real reason. (stats)
6. Never both. Silencer later does most of the silence job by itself.

Full route picker with worked teams: [routes.md](routes.md).

- **Bold silence:** Celeste, Dynamo, Grey Talon, Holliday, Lady Geist, Mo & Krill, Paige, Pocket, Rem, Seven, Warden, Yamato.
- **Bold hex:** Abrams, Calico, Deadman Danny, Lash, Mina, Shiv, Vindicta.

(judgment from the ability texts, the author's own notes and `knowledge/items/by-problem.md`)

## Table

| Enemy | Win | Against expected | Lane win | Lane against expected | Feel | Path | Later, from the build |
|---|---|---|---|---|---|---|---|
| Graves | 48.4% | +0.7 | 48.2% | +0.5 | Hard | silence, light | Silencer, Spirit Resilience. Ricochet is fine but not first: some bounces go into skulls |
| Paige | 48.5% | +0.4 | 48.5% | +0.5 | Hard | **Silence** | Silencer, then Mercurial Magnum if your daggers hit, then Ricochet |
| Seven | 48.8% | +0.7 | 48.9% | +0.9 | Hard | **Silence** | Silencer, Spirit Resilience, Unstoppable against the stun |
| Rat King | 49.5% | +0.9 | 49.8% | +1.2 | Hard | plain | Silencer, Unstoppable, Siphon Bullets late |
| Baba | 50.8% | -0.4 | 50.8% | -0.4 | Hard | silence, light | Silencer |
| Victor | 51.2% | -0.5 | 51.1% | -0.6 | Uphill | plain | Silencer, Lucky Shot. No Inhibitor, no Armor Piercer (proven worse here) |
| Dynamo | 51.6% | -0.4 | 51.5% | -0.5 | Uphill | **Silence** | Unstoppable before Silencer if the black hole or the lift stops you every fight, else Silencer first |
| Drifter | 52.0% | -0.7 | 51.9% | -0.8 | Uphill | hex, light | Battle Vest early, Inhibitor late |
| Lash | 52.0% | -0.3 | 52.1% | -0.2 | Uphill | **Hex** | Unstoppable, Spirit Resilience |
| Abrams | 52.3% | -0.7 | 52.1% | -0.9 | Uphill | **Hex** | Siphon Bullets for the health, Inhibitor for the healing |
| Lady Geist | 52.4% | +0.5 | 52.2% | +0.3 | Uphill | **Silence** | Inhibitor (proven here), Silencer, Spellbreaker |
| Deadman Danny | 52.5% | -0.8 | 52.2% | -1.1 | Uphill | **Hex** | Unstoppable against the grab, Inhibitor |
| Warden | 52.7% | -0.2 | 53.5% | +0.5 | Uphill | **Silence** | Silencer, then Inhibitor for the healing |
| Ivy | 53.2% | -0.3 | 53.5% | 0.0 | Uphill | silence, light | Silencer, Inhibitor for the healing |
| McGinnis | 53.3% | -0.2 | 53.1% | -0.4 | Uphill | silence, light | Hollow Point, Lucky Shot |
| Nurse Harrow | 53.6% | 0.0 | 53.7% | +0.2 | Uphill | silence, light | Silencer, Inhibitor for the healing |
| Calico | 54.0% | -1.0 | 53.8% | -1.2 | Normal, counters you a bit | **Hex** | Silencer, Spirit Resilience |
| Violet | 54.9% | -0.5 | 54.7% | -0.7 | Normal | silence, light | Dispel Magic, Silencer |
| Vindicta | 55.1% | -0.4 | 55.3% | -0.2 | Normal | **Hex** | Silencer, Spirit Resilience |
| Billy | 55.2% | -0.5 | 54.9% | -0.8 | Normal | hex, light | Unstoppable against the chain |
| Apollo | 55.3% | +0.3 | 55.3% | +0.3 | Normal | silence, light | Silencer |
| Infernus | 55.3% | 0.0 | 55.3% | 0.0 | Normal | plain | Silencer, Spirit Resilience, Dispel Magic if the burn is what kills you |
| Vyper | 55.3% | -1.5 | 54.9% | -2.0 | Normal, counters you a bit | plain | Battle Vest early, Inhibitor late. Skip Unstoppable |
| Mo & Krill | 56.0% | 0.0 | 56.0% | +0.1 | Normal | **Silence** | Silencer, Unstoppable, then the tank route for the huge health |
| Solomon | 56.0% | -0.1 | 55.7% | -0.4 | Normal | silence, light | Silencer, Unstoppable for the queen |
| Silver | 56.4% | -0.7 | 56.2% | -0.9 | Normal | hex, light | Battle Vest early, Inhibitor late |
| Bebop | 56.5% | +0.1 | 56.5% | +0.2 | Good | silence, light | Silencer, then Indomitable. Unstoppable instead if the hook ends your ults |
| Celeste | 56.5% | +0.6 | 56.2% | +0.3 | Good | **Silence** | Silencer, Spirit Resilience |
| Yamato | 56.7% | -0.2 | 56.4% | -0.5 | Good | **Silence** | Silencer, Unstoppable |
| Kelvin | 56.8% | +1.4 | 57.7% | +2.3 | Good, you counter them | plain | Hollow Point, Siphon Bullets, Inhibitor against the dome healing |
| Grey Talon | 57.1% | +0.4 | 56.9% | +0.2 | Good | **Silence** | Silencer, Spirit Resilience |
| Holliday | 57.1% | -0.5 | 56.5% | -1.2 | Good | **Silence** | Silencer, Unstoppable |
| Paradox | 57.3% | -0.6 | 57.1% | -0.9 | Good | silence, light | Silencer, then Indomitable |
| Wraith | 57.5% | -0.4 | 57.2% | -0.8 | Good | hex, light | Battle Vest early, Silencer, then Indomitable |
| Rem | 57.8% | +0.1 | 57.8% | +0.1 | Good | **Silence** | Silencer |
| Venator | 57.9% | -1.2 | 57.8% | -1.3 | Good, counters you a bit | plain | Battle Vest early, Inhibitor late, Metal Skin only against the ult of a fed one |
| The Doorman | 58.3% | -0.6 | 58.2% | -0.7 | Good | silence, light | Silencer, then Indomitable |
| Viscous | 58.3% | +0.3 | 58.5% | +0.4 | Good | silence, light | Unstoppable against the ball, Siphon Bullets |
| Mina | 58.9% | -1.1 | 59.0% | -1.0 | Good, counters you a bit | **Hex** | Silencer, Spirit Resilience |
| Shiv | 59.2% | +1.5 | 59.5% | +1.8 | Good, you counter them | **Hex** | Inhibitor for the healing, Dispel Magic for the bleed |
| Sinclair | 59.3% | +0.8 | 59.3% | +0.7 | Good | silence, light | Silencer |
| Pocket | 59.4% | -0.6 | 59.1% | -0.9 | Good | **Silence** | Spirit Resilience, Spellbreaker |
| Mirage | 59.8% | -0.1 | 59.8% | -0.1 | Good | hex, light | Armor Piercer goes through the dodge, Dispel Magic for the marks |

## Quick answers by type

| Type | Who | What to remember |
|---|---|---|
| Ends Bullet Dance | Abrams, Bebop, Billy, Danny, Dynamo, Grey Talon, Harrow's fear (not confirmed, Unstoppable blocks it), Holliday, Infernus, Ivy, Lash, Mirage, Mo & Krill, Paige, Paradox, Rem's pillow, Seven, Silver (maxed wolf leap), Solomon, The Doorman, Venator, Victor's return, Violet, Viscous, Vyper, Wraith | wait for it to be used on someone else, or Unstoppable first |
| Can silence you | Baba, Celeste, Grey Talon, Mina, Violet, and with upgrades Drifter, Ivy, Lady Geist, Paradox, Warden | use smoke and ult early in the fight |
| Sends bullets back or blocks them | Apollo (Riposte), Rat King (armour), Paradox (wall), Viscous (cube) | stop shooting |
| Finds you while invisible | Venator's traps, Mirage's marks, Silver's claws and bite, Violet's ink, any area damage | walk around, not through |
| Runs away, and that is the main problem | Abrams, Calico, Danny, Drifter, Lash, Mina, Mirage, Shiv, Silver, Vindicta, Wraith | Slowing Hex, or save the dagger for after the escape |
| Runs away, but casts worse things too | Apollo, Dynamo, Ivy, Pocket, Rem, Sinclair, Yamato | Silence Wave, it stops the escape as well |
| Runs away, neither tool pays | Infernus, Kelvin, Vyper | save the dagger for after the escape |
| Heals a lot | Abrams, Dynamo, Harrow, Ivy, Kelvin, Lady Geist, Mo & Krill, Paige, Rem, Victor, Warden | Inhibitor (in the build). Crippling Headshot is as good if you hit heads. Against Victor Crippling Headshot, or Toxic Bullets as the cheap version, Inhibitor is worse there |

(kits from `data/heroes.json`, the pairing with your kit is judgment)

## Every enemy

**Path** is which side of the main build to take and why. **Later** is what to pick from its optional groups after the core, best first. Siphon Bullets and Ricochet come after Mercurial Magnum if your daggers hit. Where Unstoppable is named, Silencer still goes first, unless the same stun ends your ult in every fight. Spirit Resilience moves before Silencer if this enemy hits with spirit and is fed, or killed you the last two times ([routes.md](routes.md), step 3). **Numbers** only appears where match data shows an item doing better or worse than usual against this enemy: win rate points, "proven" or "a hint only" (stats, `data/stats/vs/haze.json`). **Buy** adds answers from the whole shop, also ones the build does not list. **Ult** says when Bullet Dance is safe against them. Everything else in these blocks is judgment from the ability numbers, checked against the counter guide listed in Sources.

### Abrams

52.3% win (-0.7), lane 52.1% (-0.9). Uphill. Tank who charges you into walls.

- **Why:** Shoulder Charge stuns against walls (0.3s, 1.1s with T2) and his jump stuns for 1.6s, so he can end your ult twice. He heals from damage he takes and drains 4s of life at 8m.
- **Do:** Stay out of his 8m and away from walls. Stack Fixation on him from range, or ignore him and shoot his partner. Sleep him when he charges at a teammate.
- **Path:** Slowing Hex path: it stops the charge and the leap. The build's author names Abrams for it.
- **Later:** Siphon Bullets for the health, Inhibitor for the healing.
- **Buy:** Inhibitor for the healing, or Crippling Headshot if you hit heads. Slowing Hex stops the charge and the jump.
- **Ult:** after the charge, or with Unstoppable.
- **Fight when:** the charge has just missed (33s cooldown).
- **Leave when:** your back is to a wall, or he pops his ult: T3 makes him immune to control for 5s.

### Apollo

55.3% win (+0.3), lane 55.3% (+0.3). Normal. Do not shoot the parry.

- **Why:** Riposte sends every bullet back at you since 2026-11-26 and makes him untouchable for a moment. Flawless Advance can give him 60% bullet resist. His ult ignores your sleep.
- **Do:** Stop firing the moment he raises the guard, wait out its 0.8s, then unload during its 20s cooldown. Never open with Bullet Dance.
- **Path:** Silence Wave path if this is the one hurting you, else plain: it stops the guard that sends your bullets back, and the lunges.
- **Later:** Silencer.
- **Buy:** Silencer. If you already own Slowing Hex it stops his lunges and his ult start, but not Riposte.
- **Ult:** only while Riposte is on cooldown.
- **Fight when:** Riposte is on cooldown and you are outside his 6.5m sigil.
- **Leave when:** he still has Riposte and you are the only target.

### Baba

50.8% win (-0.4), lane 50.8% (-0.4). Hard. Short range gun that steals spirit and hexes groups.

- **Why:** A strong gun up to 15m that adds spirit damage per bullet after Threadsap, and an ult that turns you into a pigeon after 6.5s of channel.
- **Do:** Fight at 20m or more, where her gun has faded and yours has not. Walk out of the bread area. Punish the 1s brew channel.
- **Path:** Silence Wave path if this is the one hurting you, else plain: it stops thread, bench and brew, not a bread channel that is already running.
- **Later:** Silencer.
- **Buy:** Silencer. Spirit Resilience.
- **Ult:** free. Leave if she channels the birds.
- **Fight when:** she is alone and past 20m.
- **Leave when:** she starts Feed The Birds and you cannot leave 20m (25m once her ult is upgraded), or she has long legs and you are close.

### Bebop

56.5% win (+0.1), lane 56.5% (+0.2). Good. Dodge the hook and the matchup is yours.

- **Why:** Hook (30m) into uppercut and a bomb is his whole plan. He is big and slow with 830 health, so you stack him fast.
- **Do:** Stand behind troopers or cover, not in the open. If hooked, dash after the uppercut, not before. Dispel Magic drops the sticky bomb. Smoke T3 removes the same kind of debuff, so it should too, but we did not find a test.
- **Path:** Silence Wave path if this is the one hurting you, else plain: thrown first it stops the hook, right after the hook lands it stops the uppercut and the bomb.
- **Later:** Silencer, then Indomitable. Unstoppable instead if the hook ends your ults.
- **Buy:** Nothing extra in lane. The hook starts every death: Silence Wave, from 20,000 souls Silencer and then Indomitable (ready answer in [questions.md](questions.md)). Knockdown ends Hyper Beam.
- **Ult:** after hook and uppercut.
- **Fight when:** the hook has missed (23s).
- **Leave when:** he stands at his own Guardian waiting to hook you in, or the beam is on you with no wall near.

### Billy

55.2% win (-0.5), lane 54.9% (-0.8). Normal. Short range brawler, strongest in his pink and black state.

- **Why:** Bashdown, Rising Ram and Chain Gang all move you, so each one ends Bullet Dance. His gun is strong but fades from 14m.
- **Do:** Keep 20m away. Walk off when Blasted is up (8s or more). Parry the quick punch after Bashdown.
- **Path:** Slowing Hex path if this is the one hurting you, else plain: it stops Rising Ram, the only way to close the gap.
- **Later:** Unstoppable against the chain.
- **Buy:** Unstoppable if he is their starter.
- **Ult:** after the ram and the chain, or with Unstoppable.
- **Fight when:** Blasted has ended (25s cooldown).
- **Leave when:** he is Blasted, or teammates are close enough to be chained with you (12m).

### Calico

54.0% win (-1.0), lane 53.8% (-1.2). Normal. Mild counter: jumps on fragile heroes.

- **Why:** She dives, bursts with bombs, and turns untouchable for a moment in her ult, which wastes your stacks and your Bullet Dance.
- **Do:** Keep your back near a wall and jump off it when she leaps. Save the dagger for when she lands. Do not ult until Return to Shadows is used.
- **Path:** Slowing Hex path: it stops the slash, the cat and the movement in the ult. First name on the author's list.
- **Later:** Silencer, Spirit Resilience.
- **Buy:** Slowing Hex: it shuts off her leap, her cat form and her ult. Enchanter's Emblem in lane, Spirit Shielding only if her burst keeps killing you.
- **Ult:** after Return to Shadows, else it hits nothing.
- **Fight when:** she has just used leap and bombs (13 to 14s).
- **Leave when:** you hear paws near your camp and are under 60% health.

### Celeste

56.5% win (+0.6), lane 56.2% (+0.3). Good. Break the shield with a plan, not by accident.

- **Why:** Her shield silences everyone within 14m when it breaks (1.75s, 2.5s maxed), which can stop your dagger, smoke and ult. The gun itself is one of the weakest.
- **Do:** Hold fire while the prism is up (4s) or break it from more than 14m. Do not stand next to teammates or troopers when her orb flies.
- **Path:** Silence Wave path: everything dangerous is a cast, and there is no movement ability to hex.
- **Later:** Silencer, Spirit Resilience.
- **Buy:** Silencer.
- **Ult:** free. Start it before her shield breaks: a silence cannot stop a running dance.
- **Fight when:** the shield is down (38s).
- **Leave when:** Light Eater has hit you: she heals from every shot for 8s.

### Deadman Danny

52.5% win (-0.8), lane 52.2% (-1.1). Uphill. Flyer who falls on your head.

- **Why:** He stays in the air, dives for burst and throws you in the air, and grabs one person for a big drop that stuns.
- **Do:** When the jetpack screams, step under a roof or around a corner. If he misses he stuns himself for 1.3s: that is half of your magazine. Your sleep does not break his grab, a teammate's stun or root does.
- **Path:** Slowing Hex path: it ends the jetpack in the air.
- **Later:** Unstoppable against the grab, Inhibitor.
- **Buy:** Slowing Hex while he flies ends the jetpack. Unstoppable against the grab.
- **Numbers:** Unstoppable +1.0, a hint only.
- **Ult:** after the grab.
- **Fight when:** he has just crashed.
- **Leave when:** he is above you and overheated, and there is no cover.

### Drifter

52.0% win (-0.7), lane 51.9% (-0.8). Uphill. Punishes being alone.

- **Why:** He deals 15% more to anyone more than 20m from a teammate, and you like being alone. He teleports behind a marked target, and his ult blinds you.
- **Do:** When marked, walk to a teammate, a Guardian or a Walker and face it. Dagger the spot behind you when the mark is about to end. His gun does nothing past about 27m.
- **Path:** Slowing Hex path if this is the one hurting you, else plain: it stops the teleport to a marked target.
- **Later:** Battle Vest early, Inhibitor late.
- **Buy:** Slowing Hex on the mark stops the teleport. Battle Vest: much of the damage is the gun.
- **Ult:** free, nothing he has stops it.
- **Fight when:** he has teleported to you and your team is near.
- **Leave when:** you are marked, alone and below 60% health, or his night is up and you are off by yourself.

### Dynamo

51.6% win (-0.4), lane 51.5% (-0.5). Uphill. Fear the ult, not the man.

- **Why:** Singularity stuns everyone in 7m for 2.75s. Kinetic Pulse lifts you for 1s, which also ends Bullet Dance.
- **Do:** Do not stand close to teammates once his ult is up. Double jump over the pulse. Your sleep will not stop a running Singularity, but it stops him from starting one.
- **Path:** Silence Wave path: a silenced Dynamo cannot start Singularity or the knock-up. Hex only stops the teleport.
- **Later:** Unstoppable before Silencer if the black hole or the lift stops you every fight, else Silencer first.
- **Buy:** Unstoppable before you go in. Knockdown or Cursed Relic to break the ult.
- **Ult:** after Singularity and the pulse, or with Unstoppable.
- **Fight when:** he has used the ult (250s cooldown).
- **Leave when:** you cannot see him and your team is grouped.

### Graves

48.4% win (+0.7), lane 48.2% (+0.5). Hard. Strong hero for everyone, not a counter.

- **Why:** Skulls chase you, hands hold you, her gun steals weapon damage, and the fight happens on her ground. She wins against everyone.
- **Do:** Her gun only reaches about 8 to 17m. In lane fight from 20m, later come by surprise. Never stand on the line her wall of hands leaves on the ground. Shoot or punch the skulls. Two heavy punches break the ult's gravestone.
- **Path:** Silence Wave path if this is the one hurting you, else plain: it stops the wall, the hands and the gravestone from going down.
- **Later:** Silencer, Spirit Resilience. Ricochet is fine but not first: some bounces go into skulls.
- **Buy:** Enchanter's Emblem in lane, then Spirit Resilience.
- **Numbers:** Ricochet +0.6, a hint only.
- **Ult:** free, her hands only root you.
- **Fight when:** she is out in the open and you have 20m.
- **Leave when:** you are in a corridor with skulls on you, or her gravestone is up.

### Grey Talon

57.1% win (+0.4), lane 56.9% (+0.2). Good. Win by getting on top of him.

- **Why:** Long range arrows, a trap that curses you (silence, disarm, ends Bullet Dance) and an owl that kills below 22% health when maxed.
- **Do:** Do not trade across the lane. Smoke in, dagger, shoot. Look for the trap circle (6.5m) before you ult. Your sleep does stop him steering the owl.
- **Path:** Silence Wave path: it stops the trap, the jump and the owl.
- **Later:** Silencer, Spirit Resilience.
- **Buy:** Enchanter's Emblem in lane. Silence Wave or Silencer.
- **Numbers:** Silence Wave +1.9, a hint only.
- **Ult:** free if you are not standing in a trap.
- **Fight when:** you reach him from invisibility, or he has just landed (25s).
- **Leave when:** he is in the air, or you are under a quarter health with the owl up.

### Holliday

57.1% win (-0.5), lane 56.5% (-1.2). Good. Same speed as you, long range.

- **Why:** Headshots with Crackshot, barrels that knock you up, and a lasso that drags you away. The lasso and barrels end your ult.
- **Do:** Keep moving, push the wave fast and take the bridge from her. When lassoed alone, parry at the end.
- **Path:** Silence Wave path: it stops barrels, bounce pad and lasso. The author names Holliday for it.
- **Later:** Silencer, Unstoppable.
- **Buy:** Silence Wave if the lasso starts every death. Counterspell beats it outright if you can time it. Silencer.
- **Ult:** after barrels and lasso.
- **Fight when:** barrels are gone.
- **Leave when:** she stands above you with barrels and lasso ready.

### Infernus

55.3% win (0.0), lane 55.3% (0.0). Normal. Duel that you win early and must respect late.

- **Why:** Burn needs time to build, Fixation does not. He slides away with Flame Dash, and his ult stuns 1.25s (2.15s maxed) in a wide circle.
- **Do:** Trade in short bursts, leave when the burn bar is over half. When he turns into a bomb, run: it cannot be stopped once cast. The burn also shows you through Smoke Bomb, unless you have Smoke T3 to clean it.
- **Path:** plain path, neither tool is worth it here: burn is already on you when you silence, and hex only stops the dash.
- **Later:** Silencer, Spirit Resilience, Dispel Magic if the burn is what kills you.
- **Buy:** Enchanter's Emblem in lane. Later Dispel Magic or Smoke T3 clears the burn.
- **Ult:** free until he turns into a bomb.
- **Fight when:** before the burn bar fills.
- **Leave when:** he presses his ult next to you.

### Ivy

53.2% win (-0.3), lane 53.5% (0.0). Uphill. Stop her flight, sleep works.

- **Why:** Slows, a stone form that stuns for 0.75s (1.5s with T2), and an ult that drops a fed carry on you (maxed it also silences for 3s).
- **Do:** Kill her before the big fight. A dagger that hits her during Air Drop cancels it. Do not stand near where she lands.
- **Path:** Silence Wave path if this is the one hurting you, else plain: it stops both the flight and the stone form. Hex at half price stops only the flight.
- **Later:** Silencer, Inhibitor for the healing.
- **Buy:** Silence Wave before she takes off. Inhibitor for the healing, or Crippling Headshot if you hit heads.
- **Ult:** after stone form.
- **Fight when:** she is alone clearing a wave.
- **Leave when:** stone form is ready and you want to ult close to her.

### Kelvin

56.8% win (+1.4), lane 57.7% (+2.3). Good. You counter him.

- **Why:** Biggest body in the game, slow, and your stacks love it. The only real problem is the dome, which can turn a fight around.
- **Do:** Shoot him on sight. Get stacks before he skates. If the dome closes with only you and him inside, you can usually win it: 90 health a second is less than you deal with full stacks.
- **Path:** plain path, neither tool is worth it here: you win this anyway, spend on damage.
- **Later:** Hollow Point, Siphon Bullets, Inhibitor against the dome healing.
- **Buy:** Inhibitor, it also cuts the dome's healing. Crippling Headshot if you hit heads.
- **Ult:** free, but not into the dome from outside.
- **Fight when:** almost always, above all in lane.
- **Leave when:** the beam is slowing you and his team is around the dome.

### Lady Geist

52.4% win (+0.5), lane 52.2% (+0.3). Uphill. Burst her past the swap.

- **Why:** She trades her own health for damage and then swaps health with you at close range (5.5m). Malice makes you take more damage and slows you.
- **Do:** Stay past 18m so Life Drain cannot attach. Do not stand near her when she is low and her arm is up. Sleep her at low health, then finish with one burst from more than 6m, inside that she can swap.
- **Path:** Silence Wave path: a silenced Geist cannot swap health or drain. The author names Geist for it.
- **Later:** Inhibitor (proven here), Silencer, Spellbreaker.
- **Buy:** Silencer, or Silence Wave earlier: a silenced Geist cannot swap. Inhibitor late, it also cuts her healing.
- **Numbers:** Inhibitor +1.2, proven; Spellbreaker +1.1, a hint only.
- **Ult:** free, best after her swap.
- **Fight when:** she has just thrown bombs and is half health with no swap.
- **Leave when:** her ult is up and she runs at you.

### Lash

52.0% win (-0.3), lane 52.1% (-0.2). Uphill. Look up.

- **Why:** He stomps from above, and Death Slam locks everyone in 20m, lifts and stuns. It ends Bullet Dance.
- **Do:** Listen for the grapple, stay near a roof, break line of sight during the 2.3s lock. Punish right after the stomp: he is stuck next to you.
- **Path:** Slowing Hex path: it stops the grapple, so no stomp from above and no easy ult. On the author's list.
- **Later:** Unstoppable, Spirit Resilience.
- **Buy:** Slowing Hex stops the grapple. Counterspell if you can time it. Unstoppable before a big ult. Metal Skin does nothing here.
- **Ult:** after Death Slam, or with Unstoppable.
- **Fight when:** he has just landed.
- **Leave when:** he is above you with the ult ready and there is no roof.

### McGinnis

53.3% win (-0.2), lane 53.1% (-0.4). Uphill. Kill the turrets or go around them.

- **Why:** Turrets hold an area, the wall cuts your team in half, and her ult and gun both punish standing still.
- **Do:** Do not fight inside the turret nest. Smoke behind her: up close she is weak. Push the wave fast, because her turrets eat towers.
- **Path:** Silence Wave path if this is the one hurting you, else plain: it stops the wall and the rockets before they start, not rockets already flying.
- **Later:** Hollow Point, Lucky Shot.
- **Buy:** Slowing Hex does nothing useful here. Battle Vest if she is on a gun build.
- **Ult:** free once you are past the wall.
- **Fight when:** she is out of position without the healing spirit.
- **Leave when:** three turrets are up and she has a wall ready.

### Mina

58.9% win (-1.1), lane 59.0% (-1.0). Good. Counter in feel, weak hero in fact.

- **Why:** Slippery and untouchable for a moment, bursts with Love Bites, and her bats silence you. She gets better the longer the game goes.
- **Do:** Win the lane hard, 630 health is the lowest start in the game. Dagger after Sanguine Retreat, not before. Back off right when the bite is about to trigger, then turn.
- **Path:** Slowing Hex path: no Retreat means a dead Mina.
- **Later:** Silencer, Spirit Resilience.
- **Buy:** Slowing Hex: no Retreat. Enchanter's Emblem, later Spirit Resilience. Spirit Shielding only if the bite keeps killing you.
- **Ult:** after Retreat, else she leaves.
- **Fight when:** Retreat is used (32s).
- **Leave when:** the bite bar is full or the bats are out and you are alone.

### Mirage

59.8% win (-0.1), lane 59.8% (-0.1). Good. Easy if you do not let marks build.

- **Why:** He wins slowly at range with marks, and his beetles cut your damage by 20% (35% maxed). The tornado lifts you and gives him dodge.
- **Do:** Close the gap quickly, never poke him for long. Step out for 5s when marks are high. Smoke T3 clears marks and beetles. A dagger stops his teleport.
- **Path:** Slowing Hex path if this is the one hurting you, else plain: it stops the tornado and the teleport.
- **Later:** Armor Piercer goes through the dodge, Dispel Magic for the marks.
- **Buy:** Slowing Hex stops the tornado. Dispel Magic if he is fed.
- **Ult:** after the tornado.
- **Fight when:** he used the tornado (36s).
- **Leave when:** you carry several marks and are low: they also reveal you.

### Mo & Krill

56.0% win (0.0), lane 56.0% (+0.1). Normal. Pointless to shoot early, deadly to be alone near.

- **Why:** Huge health, disarm for 2.5s, and Combo holds you for 2.4s. The disarm does not stop Bullet Dance, the hold does.
- **Do:** Do not waste stacks on him unless he is the last one. If you hear digging while farming alone, leave. Save the dagger for after he surfaces.
- **Path:** Silence Wave path: it stops Combo and the disarm. The author names this ult.
- **Later:** Silencer, Unstoppable, then the tank route for the huge health.
- **Buy:** Silence Wave if Combo starts every death. Siphon Bullets late for his health. Unstoppable before you dance.
- **Ult:** after Combo, or with Unstoppable. His disarm does not stop it.
- **Fight when:** Combo has been used (150s).
- **Leave when:** you are alone in the jungle and hear Burrow.

### Nurse Harrow

53.6% win (0.0), lane 53.7% (+0.2). Uphill. Kill first, she keeps the rest alive.

- **Why:** Leeches hurt over time and shorten your buffs, she can make one ally ignore damage for 4s, and her ult makes people run away in fear.
- **Do:** Pull leeches off away from her so she cannot collect them. Do not shoot whoever has just been drugged: wait 4s, then they take 30% more. Do not look at the open bag.
- **Path:** Silence Wave path if this is the one hurting you, else plain: it stops the potion and the leeches.
- **Later:** Silencer, Inhibitor for the healing.
- **Buy:** Inhibitor for the healing, or Crippling Headshot if you hit heads. Rusted Barrel in lane.
- **Ult:** with your back to the open bag, or with Unstoppable.
- **Fight when:** her potion is on cooldown (40s).
- **Leave when:** her bag is open and you are inside 35m.

### Paige

48.5% win (+0.4), lane 48.5% (+0.5). Hard. Strong for everyone, fragile herself.

- **Why:** She shields whoever you shoot, holds you in place for 1s, and her ult comes from across the map and stuns for 1s (1.5s maxed).
- **Do:** Shoot the one without the barrier. If she shields a teammate, turn on her. Smoke behind the team: she has 650 health and no escape.
- **Path:** Silence Wave path: it stops the shield, the hold and the ult, and reaches Paige through the team.
- **Later:** Silencer, then Mercurial Magnum if your daggers hit, then Ricochet.
- **Buy:** Silencer. Spirit Resilience. Unstoppable against her knights.
- **Ult:** after her knights, or with Unstoppable.
- **Fight when:** she has just used Plot Armor (28s).
- **Leave when:** you are in a narrow street with her dragon coming.

### Paradox

57.3% win (-0.6), lane 57.1% (-0.9). Good. Respect the clock sound.

- **Why:** Carbine stops you for a moment, then the swap (25m) puts you in her team. Her wall freezes your bullets in the air.
- **Do:** When the clock ticks, go behind cover until it is gone. Never shoot or dance into the wall, walk around it. Farm on the side away from her.
- **Path:** Silence Wave path if this is the one hurting you, else plain: it stops the swap and the wall.
- **Later:** Silencer, then Indomitable.
- **Buy:** Silence Wave if the swap starts every death, from 20,000 souls Silencer and then Indomitable.
- **Ult:** after the carbine and the swap, never into the wall.
- **Fight when:** Carbine is used (28s).
- **Leave when:** you hear the clock and stand in the open.

### Pocket

59.4% win (-0.6), lane 59.1% (-0.9). Good. Fragile, but hides well.

- **Why:** The suitcase makes Pocket untouchable and the ult ticks on your whole team for 10s. Barrage hits make everything after hurt more.
- **Do:** Keep the dagger for after the suitcase (17s). Shoot when the cloak is gone. Split up from your team when Pocket leaps in. The ult's damage also shows you through Smoke Bomb.
- **Path:** Silence Wave path: no suitcase, no cloak and no ult. Hex stops only the cloak.
- **Later:** Spirit Resilience, Spellbreaker.
- **Buy:** Spirit Resilience and Spellbreaker. Silence Wave or Silencer before the suitcase.
- **Ult:** after the suitcase.
- **Fight when:** suitcase and cloak are both used.
- **Leave when:** the ult is on you and you are below half health: walk away, do not shoot back.

### Rat King

49.5% win (+0.9), lane 49.8% (+1.2). Hard. Strong for everyone, the banner is the fight.

- **Why:** Rats strip your bullet resist, his armour sends bullets back at you, and the banner gives his team speed and less damage.
- **Do:** Stop shooting while the scrappy armour is on (6s) or shoot someone else. A sleep while he raises the banner takes away the slam, but the banner still lands.
- **Path:** plain path, neither tool is worth it here: the bullets and the banner are the problem, and neither tool stops the shooting.
- **Later:** Silencer, Unstoppable, Siphon Bullets late.
- **Buy:** Siphon Bullets for the health pool. Unstoppable is fine.
- **Ult:** not while his armour is on or the banner comes down.
- **Fight when:** the armour has just run out (22s).
- **Leave when:** the banner is down with his team around it (20m): wait 12s.

### Rem

57.8% win (+0.1), lane 57.8% (+0.1). Good. Easy lane trap, easy kill alone.

- **Why:** Naps on allies to heal them by missing health, throws you away with a pillow, and the ult puts a whole area to sleep through walls.
- **Do:** Catch Rem alone at sinner machines or camps. Do not dive a low enemy next to Rem. When the gaze starts you have 1.9s to get out of it, and walls do not block it.
- **Path:** Silence Wave path: it stops naps, pillow and the sleeping ult. Hex stops only the hop onto an ally.
- **Later:** Silencer.
- **Buy:** Silence Wave or Silencer. Counterspell for the ult if you can time it.
- **Ult:** after the pillow.
- **Fight when:** Rem has no ally within 23m.
- **Leave when:** you are low on health in a fight near their nap.

### Seven

48.8% win (+0.7), lane 48.9% (+0.9). Hard. The strongest late enemy you will meet.

- **Why:** The ball blocks streets, the stun (0.9s, 2s maxed) ends your ult, and Storm Cloud wins fights if nobody stops it.
- **Do:** Hunt him early and often in his jungle: he is weak before his items. When charged, step away from friends and do not ult: the stun comes 3.5s later and cuts it short. Charged after you started dancing, you usually finish first. Kill or sleep him before he presses the ult. Once it runs, sleep and silence do nothing: break sight. Headshots do little extra to him, aim for the body.
- **Path:** Silence Wave path: the only path that helps before the cloud goes up. Hex does nothing to Seven.
- **Later:** Silencer, Spirit Resilience, Unstoppable against the stun.
- **Buy:** Silence Wave, then Silencer. If he is far ahead or killed you twice: Spirit Resilience before Silencer. Knockdown for the ult only if nobody else has a stun. Slowing Hex does nothing to him.
- **Ult:** free if you are not charged.
- **Fight when:** his stun is used (42s) and you come from the side.
- **Leave when:** the cloud is up and there is no wall, or he farmed freely for 20 minutes.

### Shiv

59.2% win (+1.5), lane 59.5% (+1.8). Good. You counter him.

- **Why:** He wants long close fights with bleeding, and executes at low health. You kill him before the bleed adds up.
- **Do:** Shoot from the far side of your 20m. Never fight him in stairs or small rooms. Break line of sight at 3 stacks of bleed.
- **Path:** Slowing Hex path: it stops both dashes. On the author's list.
- **Later:** Inhibitor for the healing, Dispel Magic for the bleed.
- **Buy:** Slowing Hex stops both dashes. Dispel Magic or Smoke T3 takes the bleed off.
- **Ult:** free.
- **Fight when:** early and at range.
- **Leave when:** you are under 30% health and his ult is up.

### Silver

56.4% win (-0.7), lane 56.2% (-0.9). Normal. Kill her before the wolf.

- **Why:** Weak early, frightening as a wolf: more health, as fast as you (much faster once upgraded), fire rate that grows. Claws and bite hit you while invisible since 2026-11-26.
- **Do:** Jump on her after she used stamina and Slam Fire. When the wolf appears, sleep it and leave: it lasts 15s, longer while she hits you. Smoke will not save you.
- **Path:** Slowing Hex path if this is the one hurting you, else plain: it stops the kick, and the bite leap as a wolf.
- **Later:** Battle Vest early, Inhibitor late.
- **Buy:** Rusted Barrel in lane. Battle Vest. Slowing Hex stops the kick and the wolf's bite leap.
- **Ult:** free, unless a maxed wolf is next to you.
- **Fight when:** she is human and low on stamina.
- **Leave when:** she has just turned and you are alone.

### Sinclair

59.3% win (+0.8), lane 59.3% (+0.7). Good. Good target.

- **Why:** Rabbit Hex makes you harmless for 2s and take 15% more, but it does not cancel an ult that is already running. He can copy Bullet Dance.
- **Do:** Dodge the bolt with a double jump. Ult in his face only if he has not copied it. Shoot the real Sinclair, not the assistant.
- **Path:** Silence Wave path if this is the one hurting you, else plain: it stops the hex bolt and the copied ult.
- **Later:** Silencer.
- **Buy:** Silencer or Silence Wave, above all while he glows with a copied ult.
- **Ult:** free, unless your own ult is copied.
- **Fight when:** Hex is used (26s).
- **Leave when:** he has your ult copied and stands within 16m.

### Solomon

56.0% win (-0.1), lane 55.7% (-0.4). Normal. Move him off his high ground.

- **Why:** Pieces hit in lines, hold you for 1s and the queen stuns for 1.25s and finishes low targets.
- **Do:** Stay off the diagonals. Make him spend the knight on himself, then go. Smoke to him: he is poor at defending himself.
- **Path:** Silence Wave path if this is the one hurting you, else plain: no commands means the pieces stand still.
- **Later:** Silencer, Unstoppable for the queen.
- **Buy:** Silencer. Unstoppable for the queen. Debuff Reducer.
- **Ult:** after the queen has landed.
- **Fight when:** the knight is used (25s).
- **Leave when:** you are low and the queen is falling.

### The Doorman

58.3% win (-0.6), lane 58.2% (-0.7). Good. Do not get pushed or taken.

- **Why:** Bells slow and ruin accuracy, the cart drags you, and the ult takes one person out of the fight.
- **Do:** Stay higher than him. Keep a dash for the cart. Kill him right after he opens doors.
- **Path:** Silence Wave path if this is the one hurting you, else plain: it stops bells, cart and doors.
- **Later:** Silencer, then Indomitable.
- **Buy:** Silencer, so he cannot place a door out. Then Indomitable, with it he cannot take you at all.
- **Ult:** after the cart and the hotel ult.
- **Fight when:** the cart is used (30s).
- **Leave when:** you are alone within 7m of him near his team.

### Venator

57.9% win (-1.2), lane 57.8% (-1.3). Good. Mild counter: strong close gun, traps catch the invisible.

- **Why:** Gutshot pushes you and stuns near walls, traps hold you and reveal you for 6s, and three ult stakes kill fragile heroes.
- **Do:** Fight at 20m in the open, never against a wall. Watch the floor when smoked: a trap springs on the first enemy it touches, and we see nothing that spares invisible ones. He is slow (6.4m), so walk away from the ult for 15s.
- **Path:** plain path, neither tool is worth it here: it is a gun fight, buy armour instead.
- **Later:** Battle Vest early, Inhibitor late, Metal Skin only against the ult of a fed one.
- **Buy:** Battle Vest. Rusted Barrel in lane, into Disarming Hex if his ult decides fights. Inhibitor.
- **Ult:** away from walls.
- **Fight when:** Gutshot is used (20s).
- **Leave when:** you hear the crossbow load and are under 70% health.

### Victor

51.2% win (-0.5), lane 51.1% (-0.6). Uphill. Shoot someone else first.

- **Why:** Damage charges him, his aura burns you at 8m, and he comes back from death with a stun.
- **Do:** Kill his team first. If you must fight him, do it from 15m or more. After he falls, walk 18m away or reload and get ready: he returns after 3s with half health.
- **Path:** plain path, neither tool is worth it here: the aura and the revive do not care about either tool.
- **Later:** Silencer, Lucky Shot. No Inhibitor, no Armor Piercer (proven worse here).
- **Buy:** Silencer. For his healing Crippling Headshot if you hit heads, else Toxic Bullets as the cheap version. Never Inhibitor. Do not try to outlast him.
- **Numbers:** Armor Piercer -1.0, proven; Inhibitor -2.1, proven; Cheat Death -2.5, proven.
- **Ult:** free, but be 18m away when he comes back.
- **Fight when:** early in lane, he is weak before items.
- **Leave when:** he has the big circle on and you are inside 8m.

### Vindicta

55.1% win (-0.4), lane 55.3% (-0.2). Normal. Your sleep takes her out of the sky.

- **Why:** Flying sniper with percent damage and a finishing shot below half health.
- **Do:** A dagger, stun or root ends her flight. Smoke under her, sleep, shoot. Stay above half health or behind cover when the scope is out.
- **Path:** Slowing Hex path: it stops the next flight. Sleep Dagger ends one that is running.
- **Later:** Silencer, Spirit Resilience.
- **Buy:** Slowing Hex before she takes off, then Spirit Resilience. Extra Health in lane keeps you above half. Knockdown only if nobody can bring her down.
- **Ult:** free once she is on the ground.
- **Fight when:** Flight is used or she has landed (42s).
- **Leave when:** she is in the air at long range and you are below half health.

### Violet

54.9% win (-0.5), lane 54.7% (-0.7). Normal. Do not let her finish the drawing.

- **Why:** Still Life takes 2.6s of looking at you, then stuns. Slides fast, and her ink silences you when you leave it.
- **Do:** Break line of sight during the sketch. Keep one dash for it. Sleep her as she walks up, before she starts.
- **Path:** Silence Wave path if this is the one hurting you, else plain: it stops the sketch and the ink.
- **Later:** Dispel Magic, Silencer.
- **Buy:** Dispel Magic takes the sketch off you (source: Paz, 2026-12-11). Press it before she finishes, it does not work while you are stunned.
- **Ult:** not while she draws you.
- **Fight when:** the sketch failed (35s).
- **Leave when:** you are inside the ink with your ult not used: leave and be silenced, or fight her inside.

### Viscous

58.3% win (+0.3), lane 58.5% (+0.4). Good. Make him use the cube first, then switch.

- **Why:** He cubes the one you are killing (3s of no damage) and rolls through you with stuns.
- **Do:** Do not start on a teammate standing next to him. Force the cube first, then swap. Parry the fist. Never dance next to the ball.
- **Path:** Silence Wave path if this is the one hurting you, else plain: silence Viscous first and nobody gets cubed. Hex only helps if they always roll away.
- **Later:** Unstoppable against the ball, Siphon Bullets.
- **Buy:** Unstoppable against the ball. Silence Wave before he can cube somebody.
- **Ult:** after the cube, away from the ball.
- **Fight when:** the cube is used (42s).
- **Leave when:** the ball is rolling and you have no height.

### Vyper

55.3% win (-1.5), lane 54.9% (-2.0). Normal. Your worst true counter.

- **Why:** She out-damages you up close, slides past your aim, and Petrify stops Bullet Dance and turns you to stone for 2.2s. Low health triggers her venom.
- **Do:** Fight past 20m: her gun starts fading at 15m and is nearly gone at 33m. Attack when she reloads, her magazine is tiny. Never ult while Petrify is up. Stay healthy.
- **Path:** plain path, neither tool is worth it here: hex does not stop her slide, and Slowing Hex did a little worse here.
- **Later:** Battle Vest early, Inhibitor late. Skip Unstoppable.
- **Buy:** Rusted Barrel in lane, Battle Vest, later Inhibitor, or Juggernaut against two guns.
- **Numbers:** Slowing Hex -0.8, a hint only; Unstoppable -1.3, a hint only.
- **Ult:** only after Petrify.
- **Fight when:** she is reloading or Petrify is used (115s).
- **Leave when:** you are under half health inside 15m.

### Warden

52.7% win (-0.2), lane 53.5% (+0.5). Uphill. Do not get boxed in.

- **Why:** Flask takes 30% (55% later) of your weapon damage and a stamina, the cage holds you, and the ult heals him while he is nearly unkillable.
- **Do:** When caged, run 20m away at once. Stay above him. When he charges the ult you have 2s to leave its 11m. Only a stun stops it.
- **Path:** Silence Wave path: a silenced Warden cannot throw the flask, cage or start the ult.
- **Later:** Silencer, then Inhibitor for the healing.
- **Buy:** Silencer: a silenced Warden cannot cage or ult. Inhibitor for the healing, or Crippling Headshot if you hit heads.
- **Ult:** free until he is in Last Stand.
- **Fight when:** cage is used (34s).
- **Leave when:** Last Stand has started and he has more than a quarter health.

### Wraith

57.5% win (-0.4), lane 57.2% (-0.8). Good. Fast duel, the lift decides it.

- **Why:** Telekinesis (10m, 16m maxed) lifts you out of Bullet Dance, and she can teleport on you. Her gun is slower to start.
- **Do:** Fight early, she is weak in lane. Do not ult inside 16m of her unless the lift is used. Dagger after Project Mind.
- **Path:** Slowing Hex path if this is the one hurting you, else plain: it stops the teleport. Silence stops the lift too, if you are quick.
- **Later:** Battle Vest early, Silencer, then Indomitable.
- **Buy:** Battle Vest in lane. Slowing Hex stops her teleport. Indomitable after Silencer if the lift keeps catching you.
- **Ult:** after the lift.
- **Fight when:** the lift is used (150s).
- **Leave when:** she is fed, near you, and her ult is up.

### Yamato

56.7% win (-0.2), lane 56.4% (-0.5). Good. Two dangerous windows.

- **Why:** She pulls herself to you, Crimson Slash slows your fire rate by 30% for 4s and heals her, and in her ult she cannot be controlled at all.
- **Do:** Sleep her before the ult, never during it. Keep away while she charges the long slash (1.4s). Leave for 5 to 8s when she transforms.
- **Path:** Silence Wave path: the slash and the ult have to be stopped before they start. The author names Yamato for it.
- **Later:** Silencer, Unstoppable.
- **Buy:** Silence Wave or Silencer before the slash and the ult.
- **Ult:** before she transforms, never after.
- **Fight when:** grapple is used (36s).
- **Leave when:** she has just transformed.

## Sources

- Win rates: `data/stats/matchups.json`. Enemy numbers: `data/heroes.json`. Items per enemy: `data/stats/vs/haze.json`. Author's notes: Renon's Gun Haze, build 239009, version 308, 2026-12-09.
- [Paz, how to counter every hero](https://www.youtube.com/watch?v=X5KmzW3tbYI), 2026-12-11.
- What breaks or blocks which ability: game files, December 2026, collected in `knowledge/items/by-problem.md`. Movement abilities blocked by Slowing Hex: [deadlock.wiki, Capacitor](https://deadlock.wiki/Capacitor), read 2026-12-24.
- Patch dates: `knowledge/patches/`.
