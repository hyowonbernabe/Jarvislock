# Seven: the math behind the best build

Every sum behind [best-build.md](best-build.md), so you can check it. For questions about "why" and numbers, not for a fight. The tables are worked out from `data/` by `tools/build_math.py` and filled in by `python tools/best_builds.py --write`: never change them by hand. The words around them were written for the patch below.

<!--auto:stamp-->
- **Checked:** 24 December 2026, game build 6950. No price or value behind it has changed since.
- **Newest patch note read:** [22 December 2026, The Broker arrives for the holidays](../../patches/2026-12-22.md) ([Valve's post](https://store.steampowered.com/news/app/1422450/view/675140507765047883)). No balance change for normal matches.
- **Last balance patch:** [30 November 2026, Mid-Boss and Rift fix](../../patches/2026-11-30.md) ([Valve's post](https://store.steampowered.com/news/app/1422450/view/680768104678034212)). **Last big one:** [26 November 2026, Thanksgiving balance update](../../patches/2026-11-26.md) ([Valve's post](https://store.steampowered.com/news/app/1422450/view/680768104678032838)).
- **Win rates and tests:** normal and ranked games, 1 December 2026 to 21 December 2026, after all of these balance patches.
<!--/auto-->

## What the sums say

- **Gun or spirit? Spirit.** One burst of three bullets that hits at all brings one shock. In the middle of the game, with misses counted, the shock is worth about 45 for every burst you fire and the three bullets together about 35. If all three hit the body the two are about equal. What decides it: every enemy next to the target takes about 80 on top.
- **Against one enemy the kill takes its time:** 12 to 20 seconds for a middle one from 8,000 souls on, with gun, Power Surge and stun. With a ball that keeps them inside for a moment, and shooting while you slide, it is about 9 to 14 (judgment). So do not chase a healthy enemy alone. At 20m with Surge, stun and ball ready the fight is fine.
- **With two more enemies close by, your damage is two to three times as high.** Stand where they stand together.
- **The best steps:** the last Power Surge upgrade with Superior Duration at 9,600 souls (the Surge then lasts 26 seconds instead of 12), then Boundless Spirit and Escalating Exposure late. Transcendent Cooldown does not show in a ten second fight: it means the next Surge is ready before this one ends. Spirit Burn (+10%) and Indomitable (nothing) hardly move the number and are still the best big items in matches.
- **Good aim is worth 8 to 12%.** One bullet of three is enough for the shock, so a near miss costs you less than it costs others.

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
| spirit | 7. Superior Duration | 9,600 | 13 | +19 to +38 | 10% more damage in a 10 second fight |
| vitality | 9. Spirit Lifesteal | 13,600 | 16 | +20 to +38% | 272 more health, 14% more than without it |
| weapon | never |  |  |  |  |
<!--/auto-->

- **Gun against spirit items, the sum:** the table below shows what 10% weapon damage, 10% fire rate and 10 spirit are worth. Against one enemy they are not far apart, and with very good aim (three of four bullets hit, a third are heads) they are level. As soon as others stand near, 10 spirit is worth four to five times as much as 10% weapon damage.
- **Fire rate looks good on paper** (more bursts are more shocks), and is one of the worst things to buy in matches: Swift Striker -3.8 and Burst Fire -4.7 points. You pay for it with spirit.
- **4,800 in weapon** would lift the bonus from 9% to 46%. That is about 10% more damage against one enemy and 4% with two more close by, for 4,000 souls. Mystic Vulnerability gives 23% for 1,600 in that same pile.
- **Mystic Slow at step 5** is what makes spirit jump at 9,600 instead of 10,400.

### After every single buy

<!--auto:thresholds-->
| Step | Item | Souls | Minute | Weapon, gun damage | Vitality, base health | Spirit, spirit power | What changes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Monster Rounds | 800 | 0 | 800 (+9%) | 0 (+0%) | 0 (+0) | weapon +0 to +9% |
| 2 | Enchanter's Emblem | 2,400 | 4 | 800 (+9%) | 1,600 (+12%) | 0 (+0) | vitality +0 to +12% |
| 3 | Mystic Expansion | 3,200 | 5 | 800 (+9%) | 1,600 (+12%) | 800 (+7) | spirit +0 to +7 |
| 4 | Healbane | 4,800 | 8 | 800 (+9%) | 3,200 (+20%) | 800 (+7) | vitality +12 to +20% |
| 5 | Mystic Slow | 6,400 | 9 | 800 (+9%) | 3,200 (+20%) | 2,400 (+15) | spirit +7 to +15 |
| 6 | Duration Extender | 8,000 | 11 | 800 (+9%) | 3,200 (+20%) | 4,000 (+19) | spirit +15 to +19 |
| 7 | Superior Duration | 9,600 | 13 | 800 (+9%) | 3,200 (+20%) | 5,600 (+38) | **spirit +19 to +38, the big jump** |
| 8 | Greater Expansion | 12,000 | 15 | 800 (+9%) | 3,200 (+20%) | 8,000 (+52) | spirit +38 to +52 |
| 9 | Spirit Lifesteal | 13,600 | 16 | 800 (+9%) | 4,800 (+38%) | 8,000 (+52) | **vitality +20 to +38%, the big jump** |
| 10 | Spirit Burn | 20,000 | 21 | 800 (+9%) | 4,800 (+38%) | 14,400 (+59) | spirit +52 to +59 |
| 11 | Indomitable | 26,400 | 26 | 800 (+9%) | 11,200 (+50%) | 14,400 (+59) | vitality +38 to +50% |
| 12 | Transcendent Cooldown | 32,800 | 30 | 800 (+9%) | 11,200 (+50%) | 20,800 (+66) | spirit +59 to +66 |
| 13 | Boundless Spirit | 38,800 | 34 | 0 (+0%) | 11,200 (+50%) | 27,200 (+75) | weapon +9 to +0%, spirit +66 to +75 |
| 14 | Mystic Vulnerability | 40,400 | 35 | 0 (+0%) | 11,200 (+50%) | 28,800 (+100) | spirit +75 to +100 |
| 15 | Escalating Exposure | 45,200 | 38 | 0 (+0%) | 11,200 (+50%) | 33,600 (+100) | nothing |
| 16 | Infuser | 50,000 | 42 | 0 (+0%) | 16,000 (+54%) | 33,600 (+100) | vitality +50 to +54% |
<!--/auto-->

### Would another order bring a jump sooner?

Two neighbours swapped, everything else the same.

<!--auto:swaps-->
| Swap | Comes sooner | Comes later |
| --- | --- | --- |
| Spirit Lifesteal before Greater Expansion | vitality at 11,200 instead of 13,600 | nothing |
<!--/auto-->

### On the branches

The totals when the branch is bought, before you go back to the main line.

<!--auto:routes-->
| Branch | After step | Buys | Souls | Weapon | Vitality | Spirit | Still under 4,800 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Guns | 1 | Battle Vest | 2,400 | 800 (+9%) | 1,600 (+12%) | 0 (+0) | weapon and vitality and spirit |
| Cultist | 1 | Cultist Sacrifice | 3,200 | 3,200 (+18%) | 0 (+0%) | 0 (+0) | weapon and vitality and spirit |
| One stun or grab | 8 | Reactive Barrier | 13,600 | 800 (+9%) | 4,800 (+38%) | 8,000 (+52) | weapon |
| Spirit damage | 8 | Spirit Resilience | 15,200 | 800 (+9%) | 6,400 (+42%) | 8,000 (+52) | weapon |
| Burn or root | 8 | Dispel Magic | 15,200 | 800 (+9%) | 6,400 (+42%) | 8,000 (+52) | weapon |
| Stunned | 9 | Indomitable then Spirit Burn | 26,400 | 800 (+9%) | 11,200 (+50%) | 14,400 (+59) | weapon |
| Dynamo | 9 | Unstoppable then Spirit Burn | 26,400 | 800 (+9%) | 11,200 (+50%) | 14,400 (+59) | weapon |
| Nobody can hold you | 10 | Transcendent Cooldown then Boundless Spirit | 32,800 | 800 (+9%) | 4,800 (+38%) | 27,200 (+75) | weapon |
| Plain damage | 10 | Infuser | 24,800 | 800 (+9%) | 9,600 (+46%) | 14,400 (+59) | weapon |
| Gun | 12 | Mercurial Magnum | 39,200 | 800 (+9%) | 11,200 (+50%) | 27,200 (+75) | weapon |
| Ult | 12 | Lightning Scroll | 37,600 | 800 (+9%) | 11,200 (+50%) | 25,600 (+75) | weapon |
| One huge spirit hit | 12 | Spellbreaker | 39,200 | 800 (+9%) | 17,600 (+54%) | 20,800 (+66) | weapon |
<!--/auto-->

### What selling costs

With the whole build, after the last step. Only cheap items, nobody sells the others.

<!--auto:selling-->
| Sell | You get back | Group | Souls in that group | Bonus you lose |
| --- | --- | --- | --- | --- |
| Enchanter's Emblem | 800 | vitality | 16,000 to 14,400 | +54 to +50% |
| Healbane | 800 | vitality | 16,000 to 14,400 | +54 to +50% |
| Mystic Slow | 800 | spirit | 33,600 to 32,000 | nothing |
| Superior Duration | 1,600 | spirit | 33,600 to 30,400 | nothing |
| Greater Expansion | 1,600 | spirit | 33,600 to 30,400 | nothing |
<!--/auto-->

## Damage

Against one middle enemy, with Power Surge on and one stun. No ball, no ult, no sliding. How it is worked out: [What the sums assume](#what-the-sums-assume).

<!--auto:damage-->
| Step | Item | Souls | One bullet | Shots a second | Spirit | Damage in 5 s | in 10 s | Typical enemy health | Dead after | Dead after, good aim | Damage in 10 s, two more enemies close by |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Monster Rounds | 800 | 12.5 | 5.8 | 1 | 305 | 458 | 1,067 | 30.5 s | 24.5 s | 690 |
| 2 | Enchanter's Emblem | 2,400 | 13.3 | 5.8 | 4 | 390 | 560 | 1,067 | 25.1 s | 19.6 s | 1,023 |
| 3 | Mystic Expansion | 3,200 | 13.9 | 5.8 | 14 | 526 | 760 | 1,067 | 18.6 s | 16.0 s | 1,629 |
| 4 | Healbane | 4,800 | 14.4 | 5.8 | 23 | 566 | 816 | 1,190 | 19.6 s | 16.5 s | 1,808 |
| 5 | Mystic Slow | 6,400 | 15.0 | 5.8 | 33 | 607 | 874 | 1,342 | 23.5 s | 18.1 s | 1,999 |
| 6 | Duration Extender | 8,000 | 15.5 | 5.8 | 39 | 632 | 909 | 1,456 | 19.6 s | 16.5 s | 2,106 |
| 7 | Superior Duration | 9,600 | 16.1 | 5.8 | 60 | 774 | 1,108 | 1,589 | 16.0 s | 12.1 s | 2,807 |
| 8 | Greater Expansion | 12,000 | 16.9 | 5.8 | 78 | 852 | 1,217 | 1,835 | 16.5 s | 15.0 s | 3,172 |
| 9 | Spirit Lifesteal | 13,600 | 17.5 | 5.8 | 88 | 895 | 1,278 | 1,975 | 17.0 s | 15.5 s | 3,372 |
| 10 | Spirit Burn | 20,000 | 18.8 | 5.8 | 100 | 1,191 | 1,752 | 2,482 | 16.0 s | 15.0 s | 4,285 |
| 11 | Indomitable | 26,400 | 19.7 | 5.8 | 104 | 1,181 | 1,739 | 2,800 | 18.6 s | 17.0 s | 4,232 |
| 12 | Transcendent Cooldown | 32,800 | 20.5 | 5.8 | 114 | 1,189 | 1,750 | 3,062 | 19.6 s | 18.1 s | 4,276 |
| 13 | Boundless Spirit | 38,800 | 19.3 | 5.8 | 178 | 1,365 | 2,008 | 3,259 | 18.6 s | 17.0 s | 5,326 |
| 14 | Mystic Vulnerability | 40,400 | 19.3 | 5.8 | 207 | 1,549 | 2,270 | 3,309 | 16.5 s | 15.5 s | 6,198 |
| 15 | Escalating Exposure | 45,200 | 19.5 | 5.8 | 208 | 1,692 | 2,550 | 3,445 | 15.0 s | 11.6 s | 7,054 |
| 16 | Infuser | 50,000 | 20.1 | 5.8 | 211 | 1,691 | 2,548 | 3,513 | 15.5 s | 12.1 s | 7,035 |
<!--/auto-->

### Where it comes from

In the first 10 seconds, at the end of each stage.

<!--auto:shares-->
| Where the damage comes from | Early, 6,400 souls | Mid, 20,000 souls | Mid-late, 32,800 souls | Late, 50,000 souls |
| --- | --- | --- | --- | --- |
| Shocks | 45% | 41% | 41% | 51% |
| Bullets | 47% | 28% | 29% | 19% |
| Static Charge | 8% | 17% | 17% | 17% |
| Spirit Burn |  | 14% | 13% | 14% |
| **All gun damage** | **47%** | **28%** | **29%** | **19%** |
<!--/auto-->

### What a bit more is worth

How much more damage in about 10 seconds you get from the same small step in each value. The best answer to "gun or spirit".

<!--auto:worth-->
| What you add | Early, 6,400 souls | Mid, 20,000 souls | Mid-late, 32,800 souls | Late, 50,000 souls |
| --- | --- | --- | --- | --- |
| 10% more weapon damage | +4.5% | +2.6% | +2.7% | +1.9% |
| 10% more fire rate | +8.5% | +4.3% | +4.4% | +5.8% |
| 10 more spirit | +5.3% | +3.2% | +3.0% | +2.7% |
| 20% more bullets in the magazine | +4.2% | +3.6% | +3.7% | +4.0% |
| 10% more weapon damage, two more enemies close by | +2.0% | +1.0% | +1.1% | +0.7% |
| 10% more fire rate, two more enemies close by | +9.5% | +4.9% | +5.0% | +6.3% |
| 10 more spirit, two more enemies close by | +9.1% | +4.7% | +4.4% | +3.6% |
| 20% more bullets in the magazine, two more enemies close by | +3.6% | +3.9% | +4.0% | +4.7% |
<!--/auto-->

### At which distance

<!--auto:range-->
| Distance | 10 m | 15 m | 20 m | 25 m | 30 m | 40 m | 50 m |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Gun damage left | 100% | 100% | 100% | 88% | 76% | 52% | 28% |
<!--/auto-->

The stun, the ball and the ult do the same at every distance. **The shock does not:** it gets weaker past 20m together with the bullets.

## One shot, worked out

<!--auto:example 10-->
After step 10, Spirit Burn: 20,000 souls on the scoreboard. Minus the 600 you start with that is level 25, so 24 boons.

- **One bullet:** (11.23 + 24 boons x 0.252) x (1 + 9% shop + 0% items) = 17.28 x 1.09 = **18.8**. A headshot does 1.65 times that, 31.1.
- **Shots a second:** 5.83 x (1 + 0% fire rate from items) = **5.83**.
- **Spirit:** 59 shop + 24 boons x 1.1 + 15 items = **100**, and 15 more above 65% health.
- **Health:** (695 + 24 boons x 43) x (1 + 38% shop) + 140 items = **2,523**.
- **What lands:** 57 of 100 bullets hit, 13 of 100 hits are heads. So an average shot is worth 18.8 x 0.57 x (1 + 0.13 x 0.65) = **11.6** before resists.
- **One shock:** 18 + 0.37 x 115 spirit = **61**. Once for every burst of three, if at least one bullet lands. That is between 57% of bursts (all three hit or miss together) and 92% (each on its own), the sums take the middle, **75%** (judgment). So a shock is worth 45 for every burst you fire, the three bullets together 35.
- **Every jump to somebody else:** 18 + 0.55 x 115 spirit = **81**. Up to four of them for every burst.
- **What gets through:** the typical enemy at this moment has 2,482 health, 8% bullet resist and 9% spirit resist. Your resist cuts come off that in points, below zero they add damage.
<!--/auto-->

## Health

<!--auto:health-->
| Step | Item | Souls | Base health | Threshold bonus | From items | Health | Resist, bullet / spirit | Lasts as long against guns as | against spirit as | Healed a second while you shoot |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Monster Rounds | 800 | 738 | +0% | 0 | **738** | 0% / 0% | 738 | 738 |  |
| 2 | Enchanter's Emblem | 2,400 | 867 | +12% | 0 | **971** | 0% / 18% | 971 | 1,184 |  |
| 3 | Mystic Expansion | 3,200 | 953 | +12% | 0 | **1,067** | 0% / 18% | 1,067 | 1,302 |  |
| 4 | Healbane | 4,800 | 1,039 | +20% | 0 | **1,247** | 0% / 18% | 1,247 | 1,520 |  |
| 5 | Mystic Slow | 6,400 | 1,125 | +20% | 50 | **1,400** | 0% / 18% | 1,400 | 1,707 |  |
| 6 | Duration Extender | 8,000 | 1,211 | +20% | 50 | **1,503** | 0% / 18% | 1,503 | 1,833 |  |
| 7 | Superior Duration | 9,600 | 1,297 | +20% | 50 | **1,606** | 8% / 18% | 1,746 | 1,959 |  |
| 8 | Greater Expansion | 12,000 | 1,426 | +20% | 50 | **1,761** | 8% / 26% | 1,914 | 2,386 |  |
| 9 | Spirit Lifesteal | 13,600 | 1,512 | +38% | 140 | **2,227** | 8% / 26% | 2,420 | 3,017 | 12 |
| 10 | Spirit Burn | 20,000 | 1,727 | +38% | 140 | **2,523** | 8% / 26% | 2,743 | 3,419 | 19 |
| 11 | Indomitable | 26,400 | 1,856 | +50% | 140 | **2,924** | 17% / 34% | 3,531 | 4,402 | 19 |
| 12 | Transcendent Cooldown | 32,800 | 1,985 | +50% | 140 | **3,118** | 17% / 34% | 3,765 | 4,694 | 19 |
| 13 | Boundless Spirit | 38,800 | 2,071 | +50% | 215 | **3,322** | 17% / 34% | 4,011 | 5,001 | 23 |
| 14 | Mystic Vulnerability | 40,400 | 2,071 | +50% | 215 | **3,322** | 17% / 39% | 4,011 | 5,436 | 27 |
| 15 | Escalating Exposure | 45,200 | 2,114 | +50% | 215 | **3,386** | 17% / 45% | 4,089 | 6,142 | 31 |
| 16 | Infuser | 50,000 | 2,200 | +54% | 225 | **3,613** | 17% / 50% | 4,364 | 7,282 | 186 |
<!--/auto-->

- Seven gains the most health of the three with every level (43), and has good resists against both. At 26,400 souls he lasts a quarter longer against abilities than against guns.
- **Guns are the hole.** Reactive Barrier in place of Spirit Lifesteal or Bullet Resilience late, if a gun hero hunts you.
- Your lifesteal is small in a duel. It counts per enemy hit, so in a pile it is two to three times this number. (judgment)

## Close choices: sums against matches

Each item bought at that step instead of the one in the build. "What the matches say" comes from the tests in [best-build.md](best-build.md#how-this-was-decided) and `data/stats/items/seven.json`, in points of win rate.

### The first 3,200 item, step 7

<!--auto:close 7: Superior Duration = one of the best (+1.3), costs only 1,600 now | Greater Expansion = the best (+2.2) | Mystic Vulnerability = good (+0.4) | Swift Striker = clearly worse (-3.8) | Burst Fire = clearly worse (-4.7)-->
| Item | Costs | More damage in about 10 s | per 1,000 souls | More health against guns / spirit | per 1,000 souls | What the matches say |
| --- | --- | --- | --- | --- | --- | --- |
| Superior Duration | 1,600 | +401 (17%) | 251 | +140 / +0 | 44 | one of the best (+1.3), costs only 1,600 now |
| Greater Expansion | 2,400 | +548 (22%) | 228 | +0 / +225 | 47 | the best (+2.2) |
| Mystic Vulnerability | 1,600 | +544 (23%) | 340 | +0 / +170 | 53 | good (+0.4) |
| Swift Striker | 1,600 | +287 (12%) | 179 | +0 / +0 | 0 | clearly worse (-3.8) |
| Burst Fire | 3,200 | +455 (18%) | 142 | +0 / +0 | 0 | clearly worse (-4.7) |
<!--/auto-->

With two more enemies close by. Superior Duration is worth far more than this: ten seconds of fight cannot show that the Surge now lasts 26. The two gun items look fine here and are the worst in matches.

### The first 6,400 item, step 10

<!--auto:close 10: Spirit Burn = best first big item, 4.9 ahead of Escalating Exposure | Escalating Exposure = good, later | Boundless Spirit = average (0.0), better next to Indomitable | Mercurial Magnum = clearly worse (-2.0) | Indomitable = clearly good (+1.8) | Silencer = clearly worse (-3.5)-->
| Item | Costs | More damage in about 10 s | per 1,000 souls | More health against guns / spirit | per 1,000 souls | What the matches say |
| --- | --- | --- | --- | --- | --- | --- |
| Spirit Burn | 6,400 | +375 (10%) | 59 | +0 / +0 | 0 | best first big item, 4.9 ahead of Escalating Exposure |
| Escalating Exposure | 6,400 | +1,049 (27%) | 164 | +0 / +700 | 55 | good, later |
| Boundless Spirit | 6,400 | +1,174 (30%) | 183 | +82 / +102 | 14 | average (0.0), better next to Indomitable |
| Mercurial Magnum | 6,400 | +1,075 (28%) | 168 | +0 / +0 | 0 | clearly worse (-2.0) |
| Indomitable | 6,400 | +0 (0%) | 0 | +555 / +692 | 97 | clearly good (+1.8) |
| Silencer | 6,400 | +201 (5%) | 31 | +0 / +466 | 36 | clearly worse (-3.5) |
<!--/auto-->

**Sums and matches disagree, and the matches decide.** Spirit Burn adds the least damage of the spirit items. What wins games is the part no sum shows: 70% less healing on everyone it burns. Indomitable adds none and is the second best.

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

At the income of a normal Seven. Ahead or behind: multiply with your own souls a minute.

<!--auto:wait-->
| Step | Item | You pay | Souls a minute then | Minutes of saving | Done at minute |
| --- | --- | --- | --- | --- | --- |
| 1 | Monster Rounds | 800 | 500 | 0.4 | 0 |
| 2 | Enchanter's Emblem | 1,600 | 500 | 3.2 | 4 |
| 3 | Mystic Expansion | 800 | 500 | 1.6 | 5 |
| 4 | Healbane | 1,600 | 800 | 2.3 | 8 |
| 5 | Mystic Slow | 1,600 | 800 | 1.9 | 9 |
| 6 | Duration Extender | 1,600 | 1,000 | 1.6 | 11 |
| 7 | Superior Duration | 1,600 | 1,000 | 1.5 | 13 |
| 8 | Greater Expansion | 2,400 | 1,117 | 2.1 | 15 |
| 9 | Spirit Lifesteal | 1,600 | 1,190 | 1.4 | 16 |
| 10 | Spirit Burn | 6,400 | 1,190 | 5.2 | 21 |
| 11 | Indomitable | 6,400 | 1,380 | 4.6 | 26 |
| 12 | Transcendent Cooldown | 6,400 | 1,450 | 4.4 | 30 |
| 13 | Boundless Spirit | 6,400, minus 400 from selling | 1,470 | 4.1 | 34 |
| 14 | Mystic Vulnerability | 1,600 | 1,470 | 1.1 | 35 |
| 15 | Escalating Exposure | 4,800 | 1,560 | 3.1 | 38 |
| 16 | Infuser | 4,800 | 1,560 | 3.1 | 42 |
<!--/auto-->

### What a death costs

<!--auto:death-->
| You die at minute | Dead for | Your souls a minute | You do not earn | They get | Gap between you and them |
| --- | --- | --- | --- | --- | --- |
| 10 | 26 s | 1,000 | 433 | about 700 | about 1,100 |
| 15 | 36 s | 1,190 | 714 | about 950 | about 1,700 |
| 20 | 50 s | 1,380 | 1,150 | about 1,200 | about 2,400 |
| 25 | 66 s | 1,450 | 1,595 | about 1,450 | about 3,000 |
| 30 | 75 s | 1,470 | 1,838 | about 1,700 | about 3,500 |
| 35 | 83 s | 1,560 | 2,158 | about 1,950 | about 4,100 |
<!--/auto-->

- Half of the players who die at that minute are back sooner. Haunted souls you carry are lost on top.
- **After minute 20 one death opens a gap of a third to more than half of a 6,400 item.** That is why the last ten minutes are about not dying alone.
- Kill rewards between minute 0 and 40 are an even climb between the two known ends. (judgment) A richer victim pays more.

## What the sums assume

<!--auto:assume-->
- **Aim:** 57 of 100 bullets hit and 13 of 100 hits are heads. That is what an average Haze does against heroes. Good aim is her best tenth: 65 and 19. (stats) We have no such count for Seven yet, so the same numbers are used here.
- **The enemy** is a middle one: half of all players have more health, half less. Resists are the average. Counted from the items of 3,600 players in 300 normal games of December 2026. Shields and resists that only work sometimes are left out, so real enemies last longer.
- **Nobody hides, heals, dodges or helps.** You stand in full gun range and never stop shooting. Real kills take much longer: the middle one lasts about 13 seconds, with all breaks and helpers in it. (stats) Use the seconds here to compare your own items and stages, not as a promise.
- **Luck is averaged.** One reload at a bad moment moves a kill time by two to five seconds, that is why some times go up after a good item. Comparisons of items use the average of 6 to 14 seconds.
- **How bonuses add up:** weapon damage from shop and items is one sum, fire rate is one sum. Resists of different items multiply. Cuts to enemy resist multiply with each other, then come off in points, and can go below zero.
- **What is switched on:** effects that start with an ability run from second 0. Burst Fire runs half of the time. Enchanter's Emblem counts, you are above 65% health. Below-half-health effects do not count.
- **What the sums cannot see:** stuns, silences, slows, less healing for the enemy, speed, barriers, and dying before you shoot. An item with a small number here can still be the best one. When sums and matches disagree, the matches decide the order.
- **Money:** all totals are scoreboard souls. Real players carry 500 to 1,500 unspent, so add about a minute.
- None of this was tried out in a match.
<!--/auto-->

Only for Seven:

- Power Surge is pressed at second 0, Static Charge goes off after 3.5 seconds. **Lightning Ball and Storm Cloud are not in the numbers.** The ult against shooting is compared in [playing.md](playing.md).
- One hit of the three bullets is enough for the shock. 75 of 100 bursts shock with normal aim, 80 with good aim. (judgment, the possible range is 57 to 92)
- Spirit Burn starts when stun and shocks reach 500 in 5 seconds on one target. Whether that counts before or after resists is not known. The stun makes it safe, good aim alone can do it too. The burn on the neighbours is not counted.
- "Two more enemies close by" means both stand within reach of the jumps for the whole time and are in the stun.
- How long a hero stays in the ball is not measured: under a second if they can walk, about 2.5 seconds if it lands on somebody in the maxed stun. (judgment) Sliding is not counted. With endless ammo while you slide you get up to 30% more bursts.
- Duration Extender sits on Power Surge. Superior Duration also makes Spirit Burn last 9 seconds instead of 7.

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
