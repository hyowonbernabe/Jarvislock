# Wraith: the math behind the best build

Every sum behind [best-build.md](best-build.md), so you can check it. For questions about "why" and numbers, not for a fight. The tables are worked out from `data/` by `tools/build_math.py` and filled in by `python tools/best_builds.py --write`: never change them by hand. The words around them were written for the patch below.

<!--auto:stamp-->
- **Checked:** 24 December 2026, game build 6950. No price or value behind it has changed since.
- **Newest patch note read:** [22 December 2026, The Broker arrives for the holidays](../../patches/2026-12-22.md) ([Valve's post](https://store.steampowered.com/news/app/1422450/view/675140507765047883)). No balance change for normal matches.
- **Last balance patch:** [30 November 2026, Mid-Boss and Rift fix](../../patches/2026-11-30.md) ([Valve's post](https://store.steampowered.com/news/app/1422450/view/680768104678034212)). **Last big one:** [26 November 2026, Thanksgiving balance update](../../patches/2026-11-26.md) ([Valve's post](https://store.steampowered.com/news/app/1422450/view/680768104678032838)).
- **Win rates and tests:** normal and ranked games, 1 December 2026 to 21 December 2026, after all of these balance patches.
<!--/auto-->

## What the sums say

- **With four cards in hand you kill fast, on paper.** One middle enemy, every card hits, normal aim: 6 seconds at 9,600 souls, 3 to 5 for the rest of the game, about 2.5 with the whole build. That is the first kill. Without a full hand you are much slower: at 12,800 souls the cards are more than half of what the lift does.
- **So damage is not her problem, living is.** That is why Fortitude and Cheat Death add nothing to these numbers and are still the two clearest results in the matches.
- **More than half of your damage is spirit,** at every stage. Cards alone are half of it early and a quarter late.
- **One card needs about 60 shots,** or 54 after the last Card Trick upgrade, with normal aim. That is 4 to 5 seconds of shooting for every card, 3.5 with Full Auto, reloads not counted. A full hand from nothing takes about 30 seconds of shooting at a hero with reloads, and 45 to 60 on a wave, because troopers and monsters give only 35% of it. So never start a fight right after you threw everything.
- **The best damage steps:** Surge of Power and Tesla Bullets (each about a third more in ten seconds, bonus included), then Spellslinger and Mercurial Magnum. Cheat Death and Fortitude: none.
- **Good aim is worth about 14%,** less than on Haze, because cards do not care where you hit.

## Threshold totals

Every step the shop pays for. Only items you own now count, a sold item takes its souls with it.

<!--auto:bonus-->
| Souls in one group | Weapon, gun damage | Vitality, base health | Spirit, spirit power |
| --- | --- | --- | --- |
| 800 | +9% | +9% | +7 |
| 1,600 | +12% | +12% | +11 |
| 2,400 | +15% | +15% | +15 |
| 3,200 | +18% | +20% | +19 |
| **4,800** | **+46%** | **+38%** | **+38** |
| 6,400 | +54% | +42% | +45 |
| 8,000 | +62% | +46% | +52 |
| 11,200 | +74% | +50% | +59 |
| 16,000 | +86% | +54% | +66 |
| 22,400 | +100% | +60% | +75 |
| 28,800 | +115% | +66% | +100 |
<!--/auto-->

When this build crosses 4,800:

<!--auto:jumps-->
| Group | Item that does it | Souls | Minute | Bonus | What the jump alone gives you at that moment |
| --- | --- | --- | --- | --- | --- |
| spirit | 7. Surge of Power | 9,600 | 13 | +19 to +45 | 13% more damage in a 10 second fight |
| weapon | 9. Tesla Bullets | 15,200 | 18 | +15 to +46% | 8% more damage in a 10 second fight |
| vitality | 11. Cheat Death | 22,400 | 23 | +20 to +46% | 421 more health, 17% more than without it |
<!--/auto-->

- **Why spirit first:** it comes with Surge of Power, and spirit is more than half of your damage. As first 3,200 item it is 1 point behind Fortitude for all Wraiths and level on the main build. The aggressive build takes that.
- **Vitality comes last,** with Cheat Death. Fortitude alone brings it to 4,000. Spirit Shielding would fill it earlier for 1,600 souls, see the routes.
- **Tesla Bullets before Surge of Power** brings weapon sooner and spirit later. Sums put Surge a little ahead, matches 1.6 points.
- **You reach all three at 22,400 souls.** An order with Spirit Shielding gets there by 16,000, but then you buy safety where this build buys kills.

### After every single buy

<!--auto:thresholds-->
| Step | Item | Souls | Minute | Weapon, gun damage | Vitality, base health | Spirit, spirit power | What changes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Monster Rounds | 800 | 0 | 800 (+9%) | 0 (+0%) | 0 (+0) | weapon +0 to +9% |
| 2 | Quicksilver Reload | 2,400 | 4 | 800 (+9%) | 0 (+0%) | 1,600 (+11) | spirit +0 to +11 |
| 3 | Headshot Booster | 3,200 | 5 | 1,600 (+12%) | 0 (+0%) | 1,600 (+11) | weapon +9 to +12% |
| 4 | Rapid Rounds | 4,000 | 7 | 2,400 (+15%) | 0 (+0%) | 1,600 (+11) | weapon +12 to +15% |
| 5 | Extra Health | 4,800 | 8 | 2,400 (+15%) | 800 (+9%) | 1,600 (+11) | vitality +0 to +9% |
| 6 | Bullet Resist Shredder | 6,400 | 10 | 2,400 (+15%) | 800 (+9%) | 3,200 (+19) | spirit +11 to +19 |
| 7 | Surge of Power | 9,600 | 13 | 2,400 (+15%) | 800 (+9%) | 6,400 (+45) | **spirit +19 to +45, the big jump** |
| 8 | Fortitude | 12,000 | 15 | 2,400 (+15%) | 3,200 (+20%) | 6,400 (+45) | vitality +9 to +20% |
| 9 | Tesla Bullets | 15,200 | 18 | 5,600 (+46%) | 3,200 (+20%) | 6,400 (+45) | **weapon +15 to +46%, the big jump** |
| 10 | Swift Striker | 16,000 | 18 | 6,400 (+54%) | 3,200 (+20%) | 6,400 (+45) | weapon +46 to +54% |
| 11 | Cheat Death | 22,400 | 23 | 6,400 (+54%) | 9,600 (+46%) | 6,400 (+45) | **vitality +20 to +46%, the big jump** |
| 12 | Spirit Shredder | 24,000 | 24 | 8,000 (+62%) | 9,600 (+46%) | 6,400 (+45) | weapon +54 to +62% |
| 13 | Spirit Rend | 25,600 | 26 | 9,600 (+62%) | 9,600 (+46%) | 6,400 (+45) | nothing |
| 14 | Spellslinger | 32,000 | 30 | 16,000 (+86%) | 9,600 (+46%) | 6,400 (+45) | weapon +62 to +86% |
| 15 | Boundless Spirit | 38,000 | 34 | 15,200 (+74%) | 9,600 (+46%) | 12,800 (+59) | weapon +86 to +74%, spirit +45 to +59 |
| 16 | Mercurial Magnum | 42,800 | 37 | 15,200 (+74%) | 9,600 (+46%) | 17,600 (+66) | spirit +59 to +66 |
<!--/auto-->

### Would another order bring a jump sooner?

Two neighbours swapped, everything else the same.

<!--auto:swaps-->
| Swap | Comes sooner | Comes later |
| --- | --- | --- |
| Surge of Power before Bullet Resist Shredder | spirit at 8,000 instead of 9,600 | nothing |
| Tesla Bullets before Fortitude | weapon at 12,800 instead of 15,200 | nothing |
| Cheat Death before Swift Striker | vitality at 21,600 instead of 22,400 | nothing |
<!--/auto-->

### On the branches

The totals when the branch is bought, before you go back to the main line.

<!--auto:routes-->
| Branch | After step | Buys | Souls | Weapon | Vitality | Spirit | Still under 4,800 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Jumped | 1 | Quicksilver Reload then Grit | 3,200 | 800 (+9%) | 800 (+9%) | 1,600 (+11) | weapon and vitality and spirit |
| Guns hurt | 1 | Battle Vest then Quicksilver Reload | 4,000 | 800 (+9%) | 1,600 (+12%) | 1,600 (+11) | weapon and vitality and spirit |
| Spirit hurts | 1 | Enchanter's Emblem then Quicksilver Reload | 4,000 | 800 (+9%) | 1,600 (+12%) | 1,600 (+11) | weapon and vitality and spirit |
| Dying | 6 | Fortitude | 8,800 | 2,400 (+15%) | 3,200 (+20%) | 3,200 (+19) | weapon and vitality and spirit |
| Poor | 6 | Fortitude then Tesla Bullets | 12,000 | 5,600 (+46%) | 3,200 (+20%) | 3,200 (+19) | vitality and spirit |
| Held | 8 | Dispel Magic | 15,200 | 2,400 (+15%) | 6,400 (+42%) | 6,400 (+45) | weapon |
| Burst | 8 | Spirit Shielding | 13,600 | 2,400 (+15%) | 4,800 (+38%) | 6,400 (+45) | weapon |
| Spirit damage | 10 | Spirit Resilience | 19,200 | 6,400 (+54%) | 6,400 (+42%) | 6,400 (+45) | none |
| Stuns | 10 | Reactive Barrier | 17,600 | 6,400 (+54%) | 4,800 (+38%) | 6,400 (+45) | none |
| Picks | 13 | Boundless Spirit | 32,000 | 9,600 (+62%) | 9,600 (+46%) | 12,800 (+59) | none |
| Team fights | 13 | Silencer | 32,000 | 16,000 (+86%) | 9,600 (+46%) | 6,400 (+45) | none |
| Long fights | 13 | Spiritual Overflow | 32,000 | 16,000 (+86%) | 9,600 (+46%) | 6,400 (+45) | none |
| Headshots | 13 | Crippling Headshot | 32,000 | 16,000 (+86%) | 9,600 (+46%) | 6,400 (+45) | none |
| They stand together | 13 | Ricochet | 32,000 | 16,000 (+86%) | 9,600 (+46%) | 6,400 (+45) | none |
| Spirit stacker | 15 | Escalating Exposure | 44,400 | 15,200 (+74%) | 9,600 (+46%) | 19,200 (+66) | none |
| Stunned every fight | 15 | Indomitable | 44,400 | 15,200 (+74%) | 16,000 (+54%) | 12,800 (+59) | none |
<!--/auto-->

### What selling costs

With the whole build, after the last step. Only cheap items, nobody sells the others.

<!--auto:selling-->
| Sell | You get back | Group | Souls in that group | Bonus you lose |
| --- | --- | --- | --- | --- |
| Headshot Booster | 400 | weapon | 15,200 to 14,400 | nothing |
| Bullet Resist Shredder | 800 | spirit | 17,600 to 16,000 | nothing |
| Swift Striker | 800 | weapon | 15,200 to 13,600 | nothing |
| Surge of Power | 1,600 | spirit | 17,600 to 14,400 | +66 to +59 |
| Fortitude | 1,600 | vitality | 9,600 to 6,400 | +46 to +42% |
| Tesla Bullets | 1,600 | weapon | 15,200 to 12,000 | nothing |
| Spirit Rend | 1,600 | weapon | 15,200 to 12,000 | nothing |
<!--/auto-->

## Damage

Against one middle enemy, with everything pressed. How it is worked out: [What the sums assume](#what-the-sums-assume).

<!--auto:damage-->
| Step | Item | Souls | One bullet | Shots a second | Spirit | Damage in 5 s | in 10 s | Typical enemy health | Dead after | Dead after, good aim | Same, lift first |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Monster Rounds | 800 | 6.3 | 10.6 | 1 | 436 | 574 | 1,067 | 25.7 s | 20.3 s | 25.7 s |
| 2 | Quicksilver Reload | 2,400 | 6.8 | 10.6 | 15 | 622 | 840 | 1,067 | 16.6 s | 14.5 s | 16.6 s |
| 3 | Headshot Booster | 3,200 | 7.3 | 10.6 | 18 | 876 | 1,156 | 1,067 | 8.3 s | 7.1 s | 8.3 s |
| 4 | Rapid Rounds | 4,000 | 7.6 | 11.5 | 19 | 893 | 1,210 | 1,115 | 8.3 s | 7.1 s | 7.1 s |
| 5 | Extra Health | 4,800 | 7.8 | 11.5 | 20 | 903 | 1,224 | 1,201 | 9.6 s | 8.3 s | 7.6 s |
| 6 | Bullet Resist Shredder | 6,400 | 8.7 | 11.5 | 30 | 1,016 | 1,487 | 1,354 | 8.0 s | 7.2 s | 6.9 s |
| 7 | Surge of Power | 9,600 | 9.4 | 11.5 | 60 | 1,961 | 2,806 | 1,616 | 3.4 s | 2.9 s | 3.2 s |
| 8 | Fortitude | 12,000 | 9.9 | 11.5 | 64 | 2,011 | 2,887 | 1,866 | 4.2 s | 3.6 s | 3.5 s |
| 9 | Tesla Bullets | 15,200 | 13.1 | 11.5 | 67 | 2,628 | 4,051 | 2,136 | 3.4 s | 2.9 s | 3.1 s |
| 10 | Swift Striker | 16,000 | 14.0 | 12.7 | 68 | 2,784 | 4,331 | 2,203 | 3.3 s | 2.8 s | 2.9 s |
| 11 | Cheat Death | 22,400 | 14.9 | 12.7 | 72 | 2,802 | 4,369 | 2,633 | 4.5 s | 3.9 s | 4.0 s |
| 12 | Spirit Shredder | 24,000 | 15.9 | 12.7 | 74 | 2,975 | 4,659 | 2,709 | 4.3 s | 3.7 s | 3.8 s |
| 13 | Spirit Rend | 25,600 | 16.1 | 12.7 | 75 | 3,044 | 4,865 | 2,781 | 4.3 s | 3.7 s | 3.9 s |
| 14 | Spellslinger | 32,000 | 18.9 | 12.7 | 77 | 3,911 | 6,439 | 3,049 | 3.8 s | 3.3 s | 3.2 s |
| 15 | Boundless Spirit | 38,000 | 18.3 | 12.7 | 142 | 4,653 | 7,532 | 3,246 | 3.1 s | 2.7 s | 2.6 s |
| 16 | Mercurial Magnum | 42,800 | 18.8 | 12.7 | 160 | 5,650 | 9,364 | 3,390 | 2.5 s | 2.2 s | 2.1 s |
<!--/auto-->

### Where it comes from

In the first 10 seconds, at the end of each stage.

<!--auto:shares-->
| Where the damage comes from | Early, 6,400 souls | Mid, 22,400 souls | Mid-late, 32,000 souls | Late, 42,800 souls |
| --- | --- | --- | --- | --- |
| Bullets | 42% | 41% | 46% | 33% |
| Cards | 47% | 33% | 27% | 25% |
| Full Auto | 11% | 14% | 15% | 18% |
| Magnum bullets |  |  |  | 13% |
| Tesla Bullets |  | 12% | 12% | 10% |
| **All gun damage** | **42%** | **41%** | **46%** | **33%** |
<!--/auto-->

### What a bit more is worth

How much more damage in about 10 seconds you get from the same small step in each value. The best answer to "gun or spirit".

<!--auto:worth-->
| What you add | Early, 6,400 souls | Mid, 22,400 souls | Mid-late, 32,000 souls | Late, 42,800 souls |
| --- | --- | --- | --- | --- |
| 10% more weapon damage | +3.2% | +2.5% | +2.4% | +1.8% |
| 10% more fire rate | +3.7% | +3.5% | +3.6% | +3.4% |
| 10 more spirit | +5.4% | +3.6% | +3.3% | +3.2% |
| 20% more bullets in the magazine | +8.3% | +0.8% | +0.4% | +0.5% |
<!--/auto-->

### At which distance

<!--auto:range-->
| Distance | 10 m | 15 m | 20 m | 25 m | 30 m | 40 m | 50 m |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Gun damage left | 100% | 100% | 95% | 81% | 68% | 42% | 15% |
<!--/auto-->

Cards and the lift do the same at every distance.

## One shot, worked out

<!--auto:example 9-->
After step 9, Tesla Bullets: 15,200 souls on the scoreboard. Minus the 600 you start with that is level 21, so 20 boons.

- **One bullet:** (5.64 + 20 boons x 0.14) x (1 + 46% shop + 9% items) = 8.44 x 1.55 = **13.1**. A headshot does 1.65 times that, 21.6.
- **Shots a second:** 10.58 x (1 + 9% fire rate from items) = **11.53**.
- **Spirit:** 45 shop + 20 boons x 1.1 + 0 items = **67**.
- **Health:** (695 + 20 boons x 37) x (1 + 20% shop) + 405 items = **2,127**.
- **What lands:** 57 of 100 bullets hit, 13 of 100 hits are heads. So an average shot is worth 13.1 x 0.57 x (1 + 0.13 x 0.65) = **8.1** before resists.
- **One card:** 85 + 0.95 x 95 spirit (28 of it from Surge of Power, only for the cards) = **175**. A Spade does 2 times that. One card is worth 22 average shots.
- **Full Auto:** 2 + 0.075 x 67 spirit = **7.0** on top of every bullet that hits.
- **What gets through:** the typical enemy at this moment has 2,136 health, 6% bullet resist and 6% spirit resist. Your resist cuts come off that in points, below zero they add damage.
<!--/auto-->

## Health

<!--auto:health-->
| Step | Item | Souls | Base health | Threshold bonus | From items | Health | Resist, bullet / spirit | Lasts as long against guns as | against spirit as | Healed a second while you shoot |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Monster Rounds | 800 | 732 | +0% | 0 | **732** | 0% / 0% | 732 | 732 |  |
| 2 | Quicksilver Reload | 2,400 | 843 | +0% | 0 | **843** | 0% / 0% | 843 | 843 |  |
| 3 | Headshot Booster | 3,200 | 917 | +0% | 30 | **947** | 0% / 0% | 947 | 947 |  |
| 4 | Rapid Rounds | 4,000 | 954 | +0% | 30 | **984** | 0% / 0% | 984 | 984 |  |
| 5 | Extra Health | 4,800 | 991 | +9% | 240 | **1,320** | 0% / 0% | 1,320 | 1,320 |  |
| 6 | Bullet Resist Shredder | 6,400 | 1,065 | +9% | 240 | **1,401** | 9% / 0% | 1,539 | 1,401 |  |
| 7 | Surge of Power | 9,600 | 1,213 | +9% | 240 | **1,562** | 9% / 0% | 1,717 | 1,562 |  |
| 8 | Fortitude | 12,000 | 1,324 | +20% | 405 | **1,994** | 9% / 0% | 2,191 | 1,994 |  |
| 9 | Tesla Bullets | 15,200 | 1,435 | +20% | 405 | **2,127** | 9% / 0% | 2,337 | 2,127 |  |
| 10 | Swift Striker | 16,000 | 1,472 | +20% | 405 | **2,171** | 9% / 0% | 2,386 | 2,171 |  |
| 11 | Cheat Death | 22,400 | 1,620 | +46% | 605 | **2,970** | 23% / 0% | 3,840 | 2,970 |  |
| 12 | Spirit Shredder | 24,000 | 1,657 | +46% | 605 | **3,024** | 23% / 0% | 3,910 | 3,024 | 28 |
| 13 | Spirit Rend | 25,600 | 1,694 | +46% | 680 | **3,153** | 23% / 0% | 4,077 | 3,153 | 30 |
| 14 | Spellslinger | 32,000 | 1,768 | +46% | 680 | **3,261** | 23% / 0% | 4,216 | 3,261 | 35 |
| 15 | Boundless Spirit | 38,000 | 1,842 | +46% | 755 | **3,444** | 23% / 0% | 4,453 | 3,444 | 47 |
| 16 | Mercurial Magnum | 42,800 | 1,916 | +46% | 755 | **3,552** | 23% / 0% | 4,593 | 3,552 | 63 |
<!--/auto-->

- **You own no lasting spirit resist in this build.** Against one fed spirit hero, that is the hole to close: Spirit Resilience before Cheat Death, see [Routes](best-build.md#routes).
- If you buy Spirit Shielding: it switches on after a big hit from abilities, at most every 45 seconds, and gives a barrier of 300 and 5 more for every level (about 400 at minute 20) with 15% spirit resist. Cheat Death itself is not in it either.
- **Cheat Death is the biggest single jump:** a third more against guns.

## Close choices: sums against matches

Each item bought at that step instead of the one in the build. "What the matches say" comes from the tests in [best-build.md](best-build.md#how-this-was-decided) and `data/stats/items/wraith.json`, in points of win rate.

### The first 3,200 item, step 7

<!--auto:close 7: Surge of Power = 1 point behind Fortitude for all Wraiths, level on the main build | Fortitude = safest, 3.3 to 5.5 points ahead of Tesla Bullets | Tesla Bullets = first only when far behind | Burst Fire = below average on Wraith (-0.2)-->
| Item | Costs | More damage in about 10 s | per 1,000 souls | More health against guns / spirit | per 1,000 souls | What the matches say |
| --- | --- | --- | --- | --- | --- | --- |
| Surge of Power | 3,200 | +722 (35%) | 226 | +0 / +0 | 0 | 1 point behind Fortitude for all Wraiths, level on the main build |
| Fortitude | 2,400 | +0 (0%) | 0 | +323 / +294 | 129 | safest, 3.3 to 5.5 points ahead of Tesla Bullets |
| Tesla Bullets | 3,200 | +632 (31%) | 198 | +0 / +0 | 0 | first only when far behind |
| Burst Fire | 2,400 | +248 (17%) | 103 | +0 / +0 | 0 | below average on Wraith (-0.2) |
<!--/auto-->

Fortitude adds no damage at all and is still 1 point ahead for all Wraiths. On the main build Surge of Power is level with it, and it lets you start killing. So the aggressive build takes Surge of Power first and Fortitude right after, and people who keep dying turn the two around.

### The first 6,400 item, step 11

<!--auto:close 11: Cheat Death = best, 7 points ahead of Magnum, 14 in high rank | Mercurial Magnum = weak as first big item | Silencer = second best | Boundless Spirit = average (0.0) | Spellslinger = good after minute 28 | Crippling Headshot = good (+1.1), few buyers-->
| Item | Costs | More damage in about 10 s | per 1,000 souls | More health against guns / spirit | per 1,000 souls | What the matches say |
| --- | --- | --- | --- | --- | --- | --- |
| Cheat Death | 6,400 | +0 (0%) | 0 | +1,259 / +621 | 147 | best, 7 points ahead of Magnum, 14 in high rank |
| Mercurial Magnum | 4,800 | +1,126 (27%) | 235 | +0 / +0 | 0 | weak as first big item |
| Silencer | 6,400 | +210 (5%) | 33 | +0 / +320 | 25 | second best |
| Boundless Spirit | 6,400 | +938 (22%) | 147 | +82 / +75 | 12 | average (0.0) |
| Spellslinger | 6,400 | +1,373 (33%) | 214 | +0 / +0 | 0 | good after minute 28 |
| Crippling Headshot | 6,400 | +738 (18%) | 115 | +137 / +125 | 20 | good (+1.1), few buyers |
<!--/auto-->

The same again, and stronger. Cheat Death adds nothing to your damage, over 1,000 health against guns and, not in the table, 4.5 seconds in which you cannot die.

### The second 6,400 item, step 14

<!--auto:close 14: Spellslinger = best from minute 28, 3.5 ahead of Boundless | Boundless Spirit = better for people who live from picks | Mercurial Magnum = cheap because you own Quicksilver, late | Silencer = 1.7 behind Spellslinger-->
| Item | Costs | More damage in about 10 s | per 1,000 souls | More health against guns / spirit | per 1,000 souls | What the matches say |
| --- | --- | --- | --- | --- | --- | --- |
| Spellslinger | 6,400 | +1,586 (34%) | 248 | +0 / +0 | 0 | best from minute 28, 3.5 ahead of Boundless |
| Boundless Spirit | 6,400 | +1,024 (22%) | 160 | +97 / +75 | 13 | better for people who live from picks |
| Mercurial Magnum | 4,800 | +1,327 (29%) | 276 | +0 / +0 | 0 | cheap because you own Quicksilver, late |
| Silencer | 6,400 | +261 (6%) | 41 | +0 / +445 | 35 | 1.7 behind Spellslinger |
<!--/auto-->

Here both agree on Spellslinger. If not every card counts as a cast for it, it is weaker than this. (not tested) For a pick that is over in three seconds Boundless Spirit does more, it works from the first card.

## Souls

### Where they come from

What an average player gets, all heroes. (stats, 6 million players, December 2026) The data counts 4 to 8% of the souls twice, so the parts are scaled down to the scoreboard total.

<!--auto:income-->
| Souls a minute from | minute 9 to 15 | minute 15 to 20 | minute 20 to 25 | minute 25 to 30 | minute 30 to 35 |
| --- | --- | --- | --- | --- | --- |
| troopers | 385 (38%) | 378 (34%) | 466 (36%) | 482 (35%) | 491 (35%) |
| kills | 175 (17%) | 200 (18%) | 226 (18%) | 245 (18%) | 260 (18%) |
| camps | 122 (12%) | 150 (14%) | 169 (13%) | 167 (12%) | 165 (12%) |
| urn | 30 (3%) | 44 (4%) | 38 (3%) | 93 (7%) | 117 (8%) |
| crates and machines | 86 (9%) | 104 (9%) | 114 (9%) | 112 (8%) | 112 (8%) |
| assists | 51 (5%) | 65 (6%) | 77 (6%) | 88 (6%) | 96 (7%) |
| team bonus and rest | 58 (6%) | 68 (6%) | 83 (6%) | 92 (7%) | 95 (7%) |
| buildings | 101 (10%) | 100 (9%) | 106 (8%) | 97 (7%) | 76 (5%) |
| **all together** | **1,007** | **1,110** | **1,280** | **1,377** | **1,413** |
<!--/auto-->

- **Ten minutes of farming,** minute 15 to 25, with waves, camps and crates only: about 6,900 souls for an average player. That is one 6,400 item. Kills and assists bring 2,800 in the same time.
- **The biggest reserve is waves.** One wave alone is about 500 souls at minute 12, one every 30 seconds. An average player gets under 400 a minute from them until minute 20.

### How long you save for each item

At the income of a normal Wraith. Ahead or behind: multiply with your own souls a minute.

<!--auto:wait-->
| Step | Item | You pay | Souls a minute then | Minutes of saving | Done at minute |
| --- | --- | --- | --- | --- | --- |
| 1 | Monster Rounds | 800 | 492 | 0.4 | 0 |
| 2 | Quicksilver Reload | 1,600 | 492 | 3.3 | 4 |
| 3 | Headshot Booster | 800 | 492 | 1.6 | 5 |
| 4 | Rapid Rounds | 800 | 767 | 1.3 | 7 |
| 5 | Extra Health | 800 | 767 | 1.0 | 8 |
| 6 | Bullet Resist Shredder | 1,600 | 767 | 1.9 | 10 |
| 7 | Surge of Power | 3,200 | 967 | 3.2 | 13 |
| 8 | Fortitude | 2,400 | 1,100 | 2.2 | 15 |
| 9 | Tesla Bullets | 3,200 | 1,180 | 2.7 | 18 |
| 10 | Swift Striker | 800 | 1,180 | 0.7 | 18 |
| 11 | Cheat Death | 6,400 | 1,380 | 4.9 | 23 |
| 12 | Spirit Shredder | 1,600 | 1,380 | 1.2 | 24 |
| 13 | Spirit Rend | 1,600 | 1,380 | 1.1 | 26 |
| 14 | Spellslinger | 6,400 | 1,440 | 4.4 | 30 |
| 15 | Boundless Spirit | 6,400, minus 400 from selling | 1,470 | 4.1 | 34 |
| 16 | Mercurial Magnum | 4,800 | 1,530 | 3.2 | 37 |
<!--/auto-->

### What a death costs

<!--auto:death-->
| You die at minute | Dead for | Your souls a minute | You do not earn | They get | Gap between you and them |
| --- | --- | --- | --- | --- | --- |
| 10 | 26 s | 967 | 419 | about 700 | about 1,100 |
| 15 | 36 s | 1,180 | 708 | about 950 | about 1,700 |
| 20 | 50 s | 1,380 | 1,150 | about 1,200 | about 2,400 |
| 25 | 66 s | 1,440 | 1,584 | about 1,450 | about 3,000 |
| 30 | 75 s | 1,470 | 1,838 | about 1,700 | about 3,500 |
| 35 | 83 s | 1,530 | 2,116 | about 1,950 | about 4,100 |
<!--/auto-->

- Half of the players who die at that minute are back sooner. Haunted souls you carry are lost on top.
- **After minute 20 one death opens a gap of a third to more than half of a 6,400 item.** That is why the last ten minutes are about not dying alone.
- Kill rewards between minute 0 and 40 are an even climb between the two known ends. (judgment) A richer victim pays more.

## What the sums assume

<!--auto:assume-->
- **Aim:** 57 of 100 bullets hit and 13 of 100 hits are heads. That is what an average Haze does against heroes. Good aim is her best tenth: 65 and 19. (stats) We have no such count for Wraith yet, so the same numbers are used here.
- **The enemy** is a middle one: half of all players have more health, half less. Resists are the average. Counted from the items of 3,600 players in 300 normal games of December 2026. Shields and resists that only work sometimes are left out, so real enemies last longer.
- **Nobody hides, heals, dodges or helps.** You stand in full gun range and never stop shooting. Real kills take much longer: the middle one lasts about 13 seconds, with all breaks and helpers in it. (stats) Use the seconds here to compare your own items and stages, not as a promise.
- **Luck is averaged.** One reload at a bad moment moves a kill time by two to five seconds, that is why some times go up after a good item. Comparisons of items use the average of 6 to 14 seconds.
- **How bonuses add up:** weapon damage from shop and items is one sum, fire rate is one sum. Resists of different items multiply. Cuts to enemy resist multiply with each other, then come off in points, and can go below zero.
- **What is switched on:** effects that start with an ability run from second 0. Burst Fire runs half of the time. Enchanter's Emblem counts, you are above 65% health. Below-half-health effects do not count.
- **What the sums cannot see:** stuns, silences, slows, less healing for the enemy, speed, barriers, and dying before you shoot. An item with a small number here can still be the best one. When sums and matches disagree, the matches decide the order.
- **Money:** all totals are scoreboard souls. Real players carry 500 to 1,500 unspent, so add about a minute.
- None of this was tried out in a match.
<!--/auto-->

Only for Wraith:

- You start with four cards in hand and all of them hit, half a second apart: a Diamond first (less resist), then a Spade (more damage), then two plain ones. That is a good hand: only about 43 of 100 random hands have both. New cards are thrown as soon as they come.
- Full Auto is pressed at second 0. In the last column of the damage table Telekinesis comes first and the clock starts when they land.
- Every card counts as a cast for Spellslinger. (not tested)
- Hearts, Clubs and Jokers are left out. The numbers for the lift alone are in [playing.md](playing.md), against enemies who bought more armour.

**The middle enemy, by minute**

<!--auto:enemy-->
| Minute | 6 | 9 | 12 | 15 | 20 | 22 | 25 | 28 | 30 | 35 | 40 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Health | 1,067 | 1,314 | 1,527 | 1,871 | 2,367 | 2,553 | 2,749 | 2,935 | 3,051 | 3,292 | 3,513 |
| Bullet resist | 1% | 2% | 4% | 5% | 7% | 8% | 9% | 10% | 11% | 12% | 14% |
| Spirit resist | 0% | 1% | 3% | 4% | 8% | 10% | 12% | 15% | 17% | 21% | 25% |
<!--/auto-->

## Sources

- Prices, item values, hero and ability values, levels, shop bonus: `data/items.json`, `data/heroes.json`, `data/rules.json`.
- Enemy health, aim, income, time dead: own counts from deadlock-api.com, normal games of December 2026. They stand at the top of `tools/build_math.py`.
- Kill rewards and wave values: [economy.md](../../game/economy.md).
