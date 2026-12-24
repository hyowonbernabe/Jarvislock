# Haze: the math behind the best build

Every sum behind [best-build.md](best-build.md), so you can check it. For questions about "why" and numbers, not for a fight. The tables are worked out from `data/` by `tools/build_math.py` and filled in by `python tools/best_builds.py --write`: never change them by hand. The words around them were written for the patch below.

<!--auto:stamp-->
- **Checked:** 24 December 2026, game build 6950. No price or value behind it has changed since.
- **Newest patch note read:** [22 December 2026, The Broker arrives for the holidays](../../patches/2026-12-22.md) ([Valve's post](https://store.steampowered.com/news/app/1422450/view/675140507765047883)). No balance change for normal matches.
- **Last balance patch:** [30 November 2026, Mid-Boss and Rift fix](../../patches/2026-11-30.md) ([Valve's post](https://store.steampowered.com/news/app/1422450/view/680768104678034212)). **Last big one:** [26 November 2026, Thanksgiving balance update](../../patches/2026-11-26.md) ([Valve's post](https://store.steampowered.com/news/app/1422450/view/680768104678032838)).
- **Win rates and tests:** normal and ranked games, 1 December 2026 to 21 December 2026, after all of these balance patches.
<!--/auto-->

## What the sums say

- **Your damage is bullets and stacks, about half and half** over a 10 second fight. Once the stacks are full, Fixation adds about 26 to every bullet, twice as much as the bullet itself. That is with its last upgrade, from about 14,400 souls earned. Before it, 16. So landing more bullets on one person is worth more than making each bullet bigger.
- **Full stacks take about 8 seconds** from 12,000 souls on, with normal aim. It is about 12 before that and 7 from Mercurial Magnum on. Good aim saves a second. All this only if the dagger with its second upgrade gave you the first 15. Whoever breaks sight before that has escaped most of your damage.
- **Your biggest jump in damage comes at 12,000 souls:** Surge of Power cuts the time to kill a middle enemy from about 11 to 8 seconds, mostly because you no longer need a second reload. After that the time stays between 7 and 9 for the rest of the game, because they buy health as fast as you buy damage. Hollow Point is the next one, as long as you stay above 65% health (that part is not in these numbers). The spike that wins games is a different one, Silencer at 21,600: hardly any damage, but the clearest step in the matches.
- **Mercurial Magnum is the biggest damage step after the core:** about 3,000 to 4,000 in ten seconds. On paper it beats Silencer by a wide margin. In matches Silencer first is 2.7 to 2.9 points better, because a silenced enemy does not fight back.
- **Bullet Dance** hits with every bullet, so it helps bad aim more than good aim. Press it instead of a reload, it needs no ammo. At 6,400 souls it turns a 12 second kill into 5, as long as they stay inside 16m. With the core it saves about 4 seconds, with Mercurial Magnum about 3.
- **Good aim is worth about 18% more damage** at every stage, as much as a 6,400 item.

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
| weapon | 7. Burst Fire | 9,600 | 13 | +12 to +46% | 10% more damage in a 10 second fight |
| spirit | 8. Surge of Power | 12,000 | 15 | +15 to +38 | 20% more damage in a 10 second fight |
| vitality | 11. Fortitude | 24,000 | 24 | +15 to +38% | 369 more health, 16% more than without it |
<!--/auto-->

- **Which group is worth most:** see "What a bit more is worth" below. In the middle of the game 10 more spirit is worth as much as 20% more weapon damage.
- **Why weapon is still first:** it comes with Burst Fire, and that item alone gives 28% more damage at that moment, about as much as Surge of Power. In matches it is 1.4 to 1.9 points ahead of both others from minute 12.
- **Burst Fire before the Shredder** would bring weapon 1,600 souls sooner and delays nothing on this list. Still not worth it: the Shredder is the strongest 1,600 item in the tests, and saving 3,200 in lane means no new item for four minutes. (judgment)
- **On the silence path** spirit comes first, at 9,600, and weapon waits until Burst Fire.

### After every single buy

<!--auto:thresholds-->
| Step | Item | Souls | Minute | Weapon, gun damage | Vitality, base health | Spirit, spirit power | What changes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Extra Spirit | 800 | 0 | 0 (+0%) | 0 (+0%) | 800 (+7) | spirit +0 to +7 |
| 2 | Rapid Rounds | 1,600 | 2 | 800 (+9%) | 0 (+0%) | 800 (+7) | weapon +0 to +9% |
| 3 | Swift Striker | 2,400 | 4 | 1,600 (+12%) | 0 (+0%) | 800 (+7) | weapon +9 to +12% |
| 4 | Extra Health | 3,200 | 5 | 1,600 (+12%) | 800 (+9%) | 800 (+7) | vitality +0 to +9% |
| 5 | Enchanter's Emblem | 4,800 | 7 | 1,600 (+12%) | 2,400 (+15%) | 800 (+7) | vitality +9 to +15% |
| 6 | Bullet Resist Shredder | 6,400 | 9 | 1,600 (+12%) | 2,400 (+15%) | 2,400 (+15) | spirit +7 to +15 |
| 7 | Burst Fire | 9,600 | 13 | 4,800 (+46%) | 2,400 (+15%) | 2,400 (+15) | **weapon +12 to +46%, the big jump** |
| 8 | Surge of Power | 12,000 | 15 | 4,800 (+46%) | 2,400 (+15%) | 4,800 (+38) | **spirit +15 to +38, the big jump** |
| 9 | Hollow Point | 15,200 | 17 | 8,000 (+62%) | 2,400 (+15%) | 4,800 (+38) | weapon +46 to +62% |
| 10 | Silencer | 21,600 | 22 | 14,400 (+74%) | 2,400 (+15%) | 4,800 (+38) | weapon +62 to +74% |
| 11 | Fortitude | 24,000 | 24 | 14,400 (+74%) | 4,800 (+38%) | 4,800 (+38) | **vitality +15 to +38%, the big jump** |
| 12 | Quicksilver Reload | 25,600 | 25 | 14,400 (+74%) | 4,800 (+38%) | 6,400 (+45) | spirit +38 to +45 |
| 13 | Mercurial Magnum | 30,400 | 28 | 14,400 (+74%) | 4,800 (+38%) | 11,200 (+59) | spirit +45 to +59 |
| 14 | Spirit Resilience | 33,600 | 30 | 14,400 (+74%) | 8,000 (+46%) | 11,200 (+59) | vitality +38 to +46% |
| 15 | Crippling Headshot | 40,000 | 35 | 20,800 (+86%) | 8,000 (+46%) | 11,200 (+59) | weapon +74 to +86% |
| 16 | Frenzy | 46,400 | 39 | 27,200 (+100%) | 8,000 (+46%) | 11,200 (+59) | weapon +86 to +100% |
| 17 | Siphon Bullets | 52,000 | 42 | 27,200 (+100%) | 12,800 (+50%) | 11,200 (+59) | vitality +46 to +50% |
<!--/auto-->

### Would another order bring a jump sooner?

Two neighbours swapped, everything else the same.

<!--auto:swaps-->
| Swap | Comes sooner | Comes later |
| --- | --- | --- |
| Burst Fire before Bullet Resist Shredder | weapon at 8,000 instead of 9,600 | nothing |
| Surge of Power before Burst Fire | spirit at 8,800 instead of 12,000 | weapon at 12,000 instead of 9,600 |
| Fortitude before Silencer | vitality at 17,600 instead of 24,000 | nothing |
<!--/auto-->

### On the branches

The totals when the branch is bought, before you go back to the main line.

<!--auto:routes-->
| Branch | After step | Buys | Souls | Weapon | Vitality | Spirit | Still under 4,800 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Gun lane | 4 | Battle Vest | 4,800 | 1,600 (+12%) | 2,400 (+15%) | 800 (+7) | weapon and vitality and spirit |
| Hard lane | 4 | Battle Vest then Enchanter's Emblem | 6,400 | 1,600 (+12%) | 4,000 (+20%) | 800 (+7) | weapon and vitality and spirit |
| Silence path | 6 | Silence Wave | 9,600 | 1,600 (+12%) | 2,400 (+15%) | 5,600 (+38) | weapon and vitality |
| Hex path | 6 | Slowing Hex | 8,000 | 1,600 (+12%) | 2,400 (+15%) | 4,000 (+19) | weapon and vitality and spirit |
| Safe path | 8 | Fortitude | 14,400 | 4,800 (+46%) | 4,800 (+38%) | 4,800 (+38) | none |
| Abilities | 10 | Spirit Resilience | 24,800 | 14,400 (+74%) | 5,600 (+38%) | 4,800 (+38) | none |
| Guns | 10 | Inhibitor | 28,000 | 14,400 (+74%) | 8,800 (+46%) | 4,800 (+38) | none |
| Being held | 10 | Unstoppable | 28,000 | 14,400 (+74%) | 8,800 (+46%) | 4,800 (+38) | none |
| Being caught | 10 | Indomitable | 28,000 | 14,400 (+74%) | 8,800 (+46%) | 4,800 (+38) | none |
| One huge hit | 10 | Spellbreaker | 28,000 | 14,400 (+74%) | 8,800 (+46%) | 4,800 (+38) | none |
| Headshots | 11 | Weakening Headshot then Crippling Headshot | 30,400 | 20,800 (+86%) | 4,800 (+38%) | 4,800 (+38) | none |
| Ricochet | 14 | Ricochet | 40,000 | 20,800 (+86%) | 8,000 (+46%) | 11,200 (+59) | none |
| Far ahead | 15 | Glass Cannon | 46,400 | 27,200 (+100%) | 8,000 (+46%) | 11,200 (+59) | none |
| They stacked armour | 15 | Armor Piercer | 46,400 | 27,200 (+100%) | 8,000 (+46%) | 11,200 (+59) | none |
| Very long game | 15 | Siphon Bullets then Healing Tempo | 52,000 | 20,800 (+86%) | 19,200 (+54%) | 11,200 (+59) | none |
<!--/auto-->

### What selling costs

With the whole build, after the last step. Only cheap items, nobody sells the others.

<!--auto:selling-->
| Sell | You get back | Group | Souls in that group | Bonus you lose |
| --- | --- | --- | --- | --- |
| Swift Striker | 800 | weapon | 27,200 to 25,600 | nothing |
| Bullet Resist Shredder | 800 | spirit | 11,200 to 9,600 | +59 to +52 |
| Burst Fire | 1,600 | weapon | 27,200 to 24,000 | nothing |
| Surge of Power | 1,600 | spirit | 11,200 to 8,000 | +59 to +52 |
| Hollow Point | 1,600 | weapon | 27,200 to 24,000 | nothing |
| Fortitude | 1,600 | vitality | 12,800 to 9,600 | +50 to +46% |
| Spirit Resilience | 1,600 | vitality | 12,800 to 9,600 | +50 to +46% |
<!--/auto-->

## Damage

Against one middle enemy, with everything pressed. How it is worked out: [What the sums assume](#what-the-sums-assume).

<!--auto:damage-->
| Step | Item | Souls | One bullet | Shots a second | Spirit | Damage in 5 s | in 10 s | Typical enemy health | Dead after | Dead after, good aim | Same, with Bullet Dance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Extra Spirit | 800 | 5.4 | 9.5 | 18 | 212 | 512 | 1,067 | 23.9 s | 19.4 s | 23.9 s |
| 2 | Rapid Rounds | 1,600 | 6.2 | 10.4 | 18 | 342 | 669 | 1,067 | 18.3 s | 14.3 s | 18.3 s |
| 3 | Swift Striker | 2,400 | 6.5 | 11.4 | 19 | 350 | 685 | 1,067 | 17.0 s | 13.2 s | 17.0 s |
| 4 | Extra Health | 3,200 | 6.9 | 11.4 | 20 | 380 | 735 | 1,067 | 13.0 s | 11.6 s | 13.0 s |
| 5 | Enchanter's Emblem | 4,800 | 7.2 | 11.4 | 21 | 441 | 827 | 1,188 | 13.3 s | 11.9 s | 5.5 s |
| 6 | Bullet Resist Shredder | 6,400 | 8.1 | 11.4 | 30 | 700 | 1,276 | 1,339 | 12.1 s | 8.5 s | 5.0 s |
| 7 | Burst Fire | 9,600 | 11.3 | 12.4 | 32 | 798 | 1,481 | 1,589 | 11.1 s | 7.5 s | 4.2 s |
| 8 | Surge of Power | 12,000 | 11.9 | 12.4 | 46 | 1,041 | 2,000 | 1,835 | 8.0 s | 6.9 s | 4.2 s |
| 9 | Hollow Point | 15,200 | 13.9 | 12.4 | 48 | 1,333 | 2,706 | 2,105 | 7.2 s | 6.3 s | 3.9 s |
| 10 | Silencer | 21,600 | 16.2 | 12.4 | 50 | 1,443 | 2,941 | 2,570 | 8.0 s | 6.9 s | 4.3 s |
| 11 | Fortitude | 24,000 | 16.4 | 12.4 | 51 | 1,445 | 2,944 | 2,680 | 8.2 s | 7.1 s | 4.4 s |
| 12 | Quicksilver Reload | 25,600 | 16.7 | 12.4 | 58 | 1,626 | 3,271 | 2,753 | 7.7 s | 6.7 s | 4.3 s |
| 13 | Mercurial Magnum | 30,400 | 17.2 | 12.4 | 80 | 2,411 | 4,309 | 2,947 | 7.2 s | 6.1 s | 4.0 s |
| 14 | Spirit Resilience | 33,600 | 17.5 | 12.4 | 81 | 2,397 | 4,288 | 3,065 | 7.3 s | 6.3 s | 4.1 s |
| 15 | Crippling Headshot | 40,000 | 19.2 | 12.4 | 82 | 2,695 | 4,943 | 3,268 | 7.1 s | 6.1 s | 4.0 s |
| 16 | Frenzy | 46,400 | 21.2 | 13.8 | 83 | 2,802 | 5,379 | 3,450 | 6.8 s | 5.8 s | 3.9 s |
| 17 | Siphon Bullets | 52,000 | 23.0 | 13.8 | 84 | 2,814 | 5,479 | 3,513 | 6.8 s | 5.9 s | 3.9 s |
<!--/auto-->

### Where it comes from

In the first 10 seconds, at the end of each stage.

<!--auto:shares-->
| Where the damage comes from | Early, 6,400 souls | Mid, 21,600 souls | Mid-late, 33,600 souls | Late, 52,000 souls |
| --- | --- | --- | --- | --- |
| Bullets | 35% | 44% | 42% | 49% |
| Fixation | 34% | 36% | 36% | 35% |
| Fixation bursts | 18% | 11% | 9% | 7% |
| Sleep Dagger | 13% | 8% | 8% | 5% |
| Magnum bullets |  |  | 4% | 4% |
| **All gun damage** | **70%** | **80%** | **79%** | **84%** |
<!--/auto-->

### What a bit more is worth

How much more damage in about 10 seconds you get from the same small step in each value. The best answer to "gun or spirit".

<!--auto:worth-->
| What you add | Early, 6,400 souls | Mid, 21,600 souls | Mid-late, 33,600 souls | Late, 52,000 souls |
| --- | --- | --- | --- | --- |
| 10% more weapon damage | +2.9% | +2.4% | +2.3% | +2.2% |
| 10% more fire rate | +6.5% | +4.9% | +3.1% | +2.9% |
| 10 more spirit | +7.3% | +5.0% | +4.8% | +3.9% |
| 20% more bullets in the magazine | +3.6% | +3.4% | +3.3% | +2.7% |
<!--/auto-->

### At which distance

<!--auto:range-->
| Distance | 10 m | 15 m | 20 m | 25 m | 30 m | 40 m | 50 m |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Gun damage left | 100% | 100% | 100% | 83% | 65% | 31% | 10% |
<!--/auto-->

Sleep Dagger and the Fixation bursts do the same at every distance. The Fixation bonus on your bullets does not, it gets weaker together with the bullet.

## One shot, worked out

<!--auto:example 10-->
After step 10, Silencer: 21,600 souls on the scoreboard. Minus the 600 you start with that is level 26, so 25 boons.

- **One bullet:** (5.26 + 25 boons x 0.143) x (1 + 74% shop + 9% items) = 8.83 x 1.83 = **16.2**. A headshot does 1.65 times that, 26.7.
- **Shots a second:** 9.52 x (1 + 30% fire rate from items) = **12.38**.
- **Spirit:** 38 shop + 25 boons x 0.5 + 0 items = **50**, and 15 more above 65% health.
- **Health:** (695 + 25 boons x 35) x (1 + 15% shop) + 335 items = **2,140**.
- **What lands:** 57 of 100 bullets hit, 13 of 100 hits are heads. So an average shot is worth 16.2 x 0.57 x (1 + 0.13 x 0.65) = **10.0** before resists.
- **Fixation:** 0.2 + 0.11 + 0.00035 x 83 weapon damage = 0.339 for every stack. 80 stacks make **+27.1 on every bullet that hits**, against a bullet of 16.2. With normal aim one shot brings 0.72 stacks, so 80 stacks take 111 shots, or 91 after a dagger with its second upgrade.
- **What gets through:** the typical enemy at this moment has 2,570 health, 8% bullet resist and 10% spirit resist. Your resist cuts come off that in points, below zero they add damage.
<!--/auto-->

## Health

<!--auto:health-->
| Step | Item | Souls | Base health | Threshold bonus | From items | Health | Resist, bullet / spirit | Lasts as long against guns as | against spirit as | Healed a second while you shoot |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Extra Spirit | 800 | 730 | +0% | 0 | **730** | 0% / 0% | 730 | 730 |  |
| 2 | Rapid Rounds | 1,600 | 800 | +0% | 0 | **800** | 0% / 0% | 800 | 800 |  |
| 3 | Swift Striker | 2,400 | 835 | +0% | 0 | **835** | 0% / 0% | 835 | 835 |  |
| 4 | Extra Health | 3,200 | 905 | +9% | 210 | **1,196** | 0% / 0% | 1,196 | 1,196 |  |
| 5 | Enchanter's Emblem | 4,800 | 975 | +15% | 210 | **1,331** | 0% / 18% | 1,331 | 1,623 |  |
| 6 | Bullet Resist Shredder | 6,400 | 1,045 | +15% | 210 | **1,412** | 9% / 18% | 1,551 | 1,722 |  |
| 7 | Burst Fire | 9,600 | 1,185 | +15% | 210 | **1,573** | 9% / 18% | 1,728 | 1,918 |  |
| 8 | Surge of Power | 12,000 | 1,290 | +15% | 210 | **1,693** | 9% / 18% | 1,861 | 2,065 |  |
| 9 | Hollow Point | 15,200 | 1,395 | +15% | 335 | **1,939** | 9% / 18% | 2,131 | 2,365 |  |
| 10 | Silencer | 21,600 | 1,570 | +15% | 335 | **2,140** | 9% / 28% | 2,352 | 2,966 |  |
| 11 | Fortitude | 24,000 | 1,605 | +38% | 500 | **2,715** | 9% / 28% | 2,983 | 3,762 |  |
| 12 | Quicksilver Reload | 25,600 | 1,640 | +38% | 500 | **2,763** | 9% / 28% | 3,036 | 3,829 |  |
| 13 | Mercurial Magnum | 30,400 | 1,710 | +38% | 500 | **2,860** | 9% / 28% | 3,143 | 3,963 |  |
| 14 | Spirit Resilience | 33,600 | 1,745 | +46% | 500 | **3,048** | 9% / 49% | 3,349 | 6,034 |  |
| 15 | Crippling Headshot | 40,000 | 1,815 | +46% | 625 | **3,275** | 9% / 49% | 3,599 | 6,483 |  |
| 16 | Frenzy | 46,400 | 1,885 | +46% | 785 | **3,537** | 9% / 49% | 3,887 | 7,002 | 44 |
| 17 | Siphon Bullets | 52,000 | 1,920 | +50% | 785 | **3,665** | 18% / 38% | 4,475 | 5,950 | 46 |
<!--/auto-->

- Haze starts with 695 health and gains only 35 a level, less than Wraith (37) and Seven (43). You never become a tank. Vitality buys you time, the kill still has to come first.
- **Extra Health is the most health for the money in this build:** 210 for 800 souls, almost a quarter on top of what you have at minute 5.
- **Spirit Resilience** makes you last half again as long against abilities, and does nothing against guns. That is why it is bought against a name and not by habit.

## Close choices: sums against matches

Each item bought at that step instead of the one in the build. "What the matches say" comes from the tests in [best-build.md](best-build.md#how-this-was-decided) and `data/stats/items/haze.json`, in points of win rate.

### The first 3,200 item, step 7

<!--auto:close 7: Burst Fire = best from minute 12, by 1.4 to 1.9 points | Surge of Power = about 1 point ahead of Fortitude | Fortitude = level with Surge before minute 10-->
| Item | Costs | More damage in about 10 s | per 1,000 souls | More health against guns / spirit | per 1,000 souls | What the matches say |
| --- | --- | --- | --- | --- | --- | --- |
| Burst Fire | 3,200 | +354 (28%) | 111 | +0 / +0 | 0 | best from minute 12, by 1.4 to 1.9 points |
| Surge of Power | 2,400 | +324 (26%) | 135 | +0 / +0 | 0 | about 1 point ahead of Fortitude |
| Fortitude | 2,400 | +0 (0%) | 0 | +472 / +524 | 207 | level with Surge before minute 10 |
<!--/auto-->

Sums and matches agree: damage first, and in matches Burst Fire wins. Surge costs less because you own Extra Spirit, Fortitude because you own Extra Health.

### The third 3,200 item, step 9

<!--auto:close 9: Hollow Point = 3.2 points ahead of Fortitude for owners of Burst Fire and Surge of Power, 4.1 on the main build | Fortitude = the safe choice, when you keep dying | Spirit Resilience = level with Fortitude-->
| Item | Costs | More damage in about 10 s | per 1,000 souls | More health against guns / spirit | per 1,000 souls | What the matches say |
| --- | --- | --- | --- | --- | --- | --- |
| Hollow Point | 3,200 | +300 (12%) | 94 | +137 / +152 | 45 | 3.2 points ahead of Fortitude for owners of Burst Fire and Surge of Power, 4.1 on the main build |
| Fortitude | 2,400 | +0 (0%) | 0 | +534 / +592 | 235 | the safe choice, when you keep dying |
| Spirit Resilience | 3,200 | +0 (0%) | 0 | +353 / +1,507 | 291 | level with Fortitude |
<!--/auto-->

The damage of Hollow Point counts only while you are over 65% health, so it is not in the damage column. It is worth about as much as a quarter more gun damage in the first seconds, and those decide a kill from the dark.

### The first 6,400 item, step 10

<!--auto:close 10: Silencer = best first big item | Mercurial Magnum = 2.7 to 2.9 behind | Crippling Headshot = 1.6 to 2.7 behind | Siphon Bullets = 1.7 to 1.9 behind | Spiritual Overflow = ahead only with under 18,000 souls | Boundless Spirit = clearly below average on Haze (-1.6)-->
| Item | Costs | More damage in about 10 s | per 1,000 souls | More health against guns / spirit | per 1,000 souls | What the matches say |
| --- | --- | --- | --- | --- | --- | --- |
| Silencer | 6,400 | +85 (3%) | 13 | +0 / +356 | 28 | best first big item |
| Mercurial Magnum | 6,400 | +982 (35%) | 154 | +0 / +0 | 0 | 2.7 to 2.9 behind |
| Crippling Headshot | 6,400 | +402 (14%) | 63 | +137 / +152 | 23 | 1.6 to 2.7 behind |
| Siphon Bullets | 6,400 | +106 (4%) | 17 | +856 / +594 | 113 | 1.7 to 1.9 behind |
| Spiritual Overflow | 6,400 | +529 (19%) | 83 | +99 / +110 | 16 | ahead only with under 18,000 souls |
| Boundless Spirit | 6,400 | +984 (35%) | 154 | +82 / +91 | 14 | clearly below average on Haze (-1.6) |
<!--/auto-->

**Here sums and matches disagree, and the matches decide.** Silencer adds very little damage. What it does add, a silence on whoever you shoot, no sum can show. Boundless Spirit is the opposite: great on paper, one of the worst on Haze in real games, because nobody stands still for ten seconds.

### The third 6,400 item, step 15

<!--auto:close 15: Crippling Headshot = level with Magnum, clearly good (+1.3) | Frenzy = clearly good (+1.6) | Siphon Bullets = average (+0.2)-->
| Item | Costs | More damage in about 10 s | per 1,000 souls | More health against guns / spirit | per 1,000 souls | What the matches say |
| --- | --- | --- | --- | --- | --- | --- |
| Crippling Headshot | 6,400 | +589 (15%) | 92 | +137 / +247 | 30 | level with Magnum, clearly good (+1.3) |
| Frenzy | 6,400 | +296 (8%) | 46 | +176 / +317 | 38 | clearly good (+1.6) |
| Siphon Bullets | 6,400 | +138 (4%) | 22 | +473 / +144 | 48 | average (+0.2) |
<!--/auto-->

Crippling Headshot leads in both. Its cut also helps everybody who shoots the same target, which is not in the number. Frenzy looks weaker here than it is: its best part starts below half health.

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

At the income of a normal Haze. Ahead or behind: multiply with your own souls a minute.

<!--auto:wait-->
| Step | Item | You pay | Souls a minute then | Minutes of saving | Done at minute |
| --- | --- | --- | --- | --- | --- |
| 1 | Extra Spirit | 800 | 500 | 0.4 | 0 |
| 2 | Rapid Rounds | 800 | 500 | 1.6 | 2 |
| 3 | Swift Striker | 800 | 500 | 1.6 | 4 |
| 4 | Extra Health | 800 | 500 | 1.6 | 5 |
| 5 | Enchanter's Emblem | 1,600 | 817 | 2.3 | 7 |
| 6 | Bullet Resist Shredder | 1,600 | 817 | 1.9 | 9 |
| 7 | Burst Fire | 3,200 | 983 | 3.2 | 13 |
| 8 | Surge of Power | 2,400 | 1,117 | 2.1 | 15 |
| 9 | Hollow Point | 3,200 | 1,210 | 2.7 | 17 |
| 10 | Silencer | 6,400 | 1,420 | 4.9 | 22 |
| 11 | Fortitude | 2,400 | 1,420 | 1.7 | 24 |
| 12 | Quicksilver Reload | 1,600 | 1,420 | 1.1 | 25 |
| 13 | Mercurial Magnum | 4,800 | 1,530 | 3.1 | 28 |
| 14 | Spirit Resilience | 3,200 | 1,530 | 2.1 | 30 |
| 15 | Crippling Headshot | 6,400 | 1,520 | 4.2 | 35 |
| 16 | Frenzy | 6,400 | 1,580 | 4.1 | 39 |
| 17 | Siphon Bullets | 6,400, minus 800 from selling | 1,580 | 3.5 | 42 |
<!--/auto-->

### What a death costs

<!--auto:death-->
| You die at minute | Dead for | Your souls a minute | You do not earn | They get | Gap between you and them |
| --- | --- | --- | --- | --- | --- |
| 10 | 26 s | 983 | 426 | about 700 | about 1,100 |
| 15 | 36 s | 1,210 | 726 | about 950 | about 1,700 |
| 20 | 50 s | 1,420 | 1,183 | about 1,200 | about 2,400 |
| 25 | 66 s | 1,530 | 1,683 | about 1,450 | about 3,100 |
| 30 | 75 s | 1,520 | 1,900 | about 1,700 | about 3,600 |
| 35 | 83 s | 1,580 | 2,186 | about 1,950 | about 4,100 |
<!--/auto-->

- Half of the players who die at that minute are back sooner. Haunted souls you carry are lost on top.
- **After minute 20 one death opens a gap of a third to more than half of a 6,400 item.** That is why the last ten minutes are about not dying alone.
- Kill rewards between minute 0 and 40 are an even climb between the two known ends. (judgment) A richer victim pays more.

## What the sums assume

<!--auto:assume-->
- **Aim:** 57 of 100 bullets hit and 13 of 100 hits are heads. That is what an average Haze does against heroes. Good aim is her best tenth: 65 and 19. (stats)
- **The enemy** is a middle one: half of all players have more health, half less. Resists are the average. Counted from the items of 3,600 players in 300 normal games of December 2026. Shields and resists that only work sometimes are left out, so real enemies last longer.
- **Nobody hides, heals, dodges or helps.** You stand in full gun range and never stop shooting. Real kills take much longer: the middle one lasts about 13 seconds, with all breaks and helpers in it. (stats) Use the seconds here to compare your own items and stages, not as a promise.
- **Luck is averaged.** One reload at a bad moment moves a kill time by two to five seconds, that is why some times go up after a good item. Comparisons of items use the average of 6 to 14 seconds.
- **How bonuses add up:** weapon damage from shop and items is one sum, fire rate is one sum. Resists of different items multiply. Cuts to enemy resist multiply with each other, then come off in points, and can go below zero.
- **What is switched on:** effects that start with an ability run from second 0. Burst Fire runs half of the time. Enchanter's Emblem counts, you are above 65% health. Below-half-health effects do not count.
- **What the sums cannot see:** stuns, silences, slows, less healing for the enemy, speed, barriers, and dying before you shoot. An item with a small number here can still be the best one. When sums and matches disagree, the matches decide the order.
- **Money:** all totals are scoreboard souls. Real players carry 500 to 1,500 unspent, so add about a minute.
- None of this was tried out in a match.
<!--/auto-->

Only for Haze:

- The dagger hits, then you shoot at once. Each stack counts the same on body and head: a headshot gives 3 stacks but does not multiply the bonus. If it does, you do about 3% more. (not tested)
- Fixation bursts (first upgrade) are counted at 20, 40, 60 and 80 stacks only. If they go on at full stacks, you do up to 2% more. (not tested)
- With Bullet Dance: you press it at second 3, or instead of the first reload if that comes sooner, and it takes 0.4 seconds to start. Every bullet hits, none counts as a headshot. (the second half is not tested)
- Lifesteal from the last Smoke Bomb upgrade and the health Siphon Bullets steals are not counted.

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
