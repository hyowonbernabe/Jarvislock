# Christmas 2026: the Broker's free gifts

**Temporary event. It started on 2026-12-22 and Valve gave no end date.** Once the booths are gone, ignore this whole folder. How to tell: no Broker booths on the map and no gift at 7:00.

## Quick

- You get **four free gifts per match**, at **7:00, 14:00, 21:00 and 28:00**. Each time you choose one of three. They cost no souls.
- The gifts have **four slots of their own**, so they never push out something you bought.
- With the gifts you may carry **five button items** instead of four.
- **Always collect.** Six booths on the map, and the icon on the minimap shakes when a gift is waiting. A bad gift is still better than an empty slot (judgment).
- **Go when nothing is burning.** While you choose, you cannot act. After about 4s you become untouchable, for up to 45s.
- Every gift has one small random drawback. See [The drawback](#the-drawback).

| Gift | Time | All gifts, ranked |
|---|---|---|
| First | 7:00 | [tier-1.md](tier-1.md) |
| Second | 14:00 | [tier-2.md](tier-2.md) |
| Third | 21:00 | [tier-3.md](tier-3.md) |
| Fourth | 28:00 | [tier-4.md](tier-4.md) |

Gift name unclear? [names.md](names.md).

## How to choose, in ten seconds

1. Look for a name from your hero's "Take" list below, from left to right.
2. None there? Take whichever is always on and gives health, speed or resist.
3. Never take one from the "Avoid" list only because it sounds fun.
4. Already holding four button items you bought? A fifth is the limit, so prefer a gift that is always on.

"Take" and "Avoid" come from the win-added numbers of the first two event days (stats). Names in *italics* look good or bad but could still be chance.

### Haze

| Gift | Take, best first | Avoid, worst first |
|---|---|---|
| 1 | No Peeking, Snow Boots, Christmas Cracker, Stocking Stuffer | *Jack-in-the-Box*, *Sugar Cookie* |
| 2 | Six Geese A-Laying, Snowblind, Advent Calendar, Sleigh Bell | Spiked Eggnog, *Gift Exchange* |
| 3 | New Year's Countdown, *Jolly Old Elf*, *Snow Angel*, Christmas Miracle, Scrooge's Ledger | White Elephant, Warm Mittens, Two Turtle Doves |
| 4 | *Shake The Globe*, *Letter to Santa*, *Eight Maids a-Milking* | To All A Good Night, Popgun, Ugly Sweater, Mistletoe, Ghost of Christmas Present |

- New Year's Countdown fits her best: she never stops hitting one target, every count takes 2% of its max health, and it ends in a 1.5s stun and damage to the whole group.
- Advent Calendar: put it on Sleep Dagger. It only goes on abilities you press, so Fixation does not work, and the other two deal no spirit damage (judgment).

### Wraith

| Gift | Take, best first | Avoid, worst first |
|---|---|---|
| 1 | No Peeking, Charity Kettle, Snow Boots, Hand Warmers | nothing is proven bad |
| 2 | Six Geese A-Laying, Wish You Were Here, Sleigh Bell, *Santa's Workshop* | *Gift Exchange*, *Boxing Day*, *Icicle Drop* |
| 3 | New Year's Countdown, Christmas Miracle, *Snow Angel*, *Scrooge's Ledger* | Home for Christmas, White Elephant |
| 4 | Eight Maids a-Milking, *Shake The Globe*, *Letter to Santa* | Popgun, Candy Cane Hook, To All A Good Night, Krampusnacht, Ghost of Christmas Present |

- Ghost of Christmas Present cannot go on Project Mind (source: game files, 2026-12).
- Wish You Were Here scores well on her even in gun builds, because her cards reach far.

### Seven

| Gift | Take, best first | Avoid, worst first |
|---|---|---|
| 1 | Wind-Up Toy, Charity Kettle, Snow Boots, No Peeking, Peppermint, Gingerbread Man | Lump of Coal, Hand Warmers, Stocking Stuffer |
| 2 | Wish You Were Here, Christmas Morning, Advent Calendar, Santa's Workshop | Icicle Drop, *Snow Shovel*, *Gift Exchange* |
| 3 | Snow Angel, Static Sweater, Stroke of Midnight, *Jolly Old Elf*, Christmas Miracle | Rolling Snowball, Two Turtle Doves, *White Elephant* |
| 4 | Shake The Globe, Eight Maids a-Milking, Letter to Santa, *Star of Wonder* | Popgun, To All A Good Night, Deep Freeze Rounds, Candy Cane Hook, Ghost of Christmas Past |

- Advent Calendar: put it on Lightning Ball, which hits someone in nearly every fight (judgment).
- Shake The Globe: do not press it while you float in Storm Cloud. We do not know if it ends your own ult.
- Static Sweater answers the usual way Seven dies: a gun hero shooting them out of the sky.

### Any other hero

| Gift | Safe on everyone | Usually bad |
|---|---|---|
| 1 | No Peeking, Snow Boots, Charity Kettle, Gingerbread Man; Peppermint on casters | nothing is proven bad |
| 2 | Six Geese A-Laying, Advent Calendar; Wish You Were Here on long range casters | Gift Exchange, Gift of the Magi, Icicle Drop |
| 3 | Jolly Old Elf, Snow Angel, Christmas Miracle, Static Sweater; New Year's Countdown on guns | White Elephant, Christmas Snare, Two Turtle Doves, Santa's Sleigh |
| 4 | Shake The Globe, Letter to Santa, Ghost of Christmas Yet To Come | To All A Good Night, Popgun, Mistletoe, Candy Cane Hook, Ghost of Christmas Present |

Each hero's own numbers are in `data/stats/broker.json` under `by_hero`.

## Traps

- **Most tier 4 gifts are worse than they look.** Only Shake The Globe, Letter to Santa and Ghost of Christmas Yet To Come are proven good on average.
- **Ghost of Christmas Present** is the most picked tier 4 gift and loses value. Casting a spell twice every 22s sounds better than it is.
- **To All A Good Night** speeds up the enemies next to you as well, then puts everyone to sleep.
- **Popgun** pushes people out of your own range.
- **Six Geese A-Laying** does nothing until you hatch it. Remind the player around 24 to 28 minutes, or earlier if the game is about to be decided (judgment).
- **No Peeking** needs a walk every 100s. Remind the player that hiding spots show on the minimap.
- **Letter to Santa** taken at 28:00 arrives at about 34:00. Skip it if the game is nearly over. Wish for Eternal Gift: see [tier-4.md](tier-4.md#letter-to-santa-what-to-wish-for).
- **Numbers to ignore:** "Six Geese A-Laying (Hatched)" and the tier 1 "White Elephant" have very good stats but cannot be chosen. The first is what is left after hatching. The second is what a victim of the tier 3 White Elephant holds.

## The drawback

Each gift rolls one of these at random. The real number can be up to 35% higher or lower.

| Drawback | Tier 1 | Tier 2 | Tier 3 | Tier 4 | Hurts most |
|---|---|---|---|---|---|
| Longer ability cooldowns | 3% | 4% | 5% | 6% | casters |
| Less ability range and radius | 4% | 6% | 8% | 10% | Seven |
| Shorter ability duration | 2% | 4% | 6% | 8% | Seven, Haze's ult |
| Less spirit power | 5 | 10 | 13 | 17 | casters |
| Less gun damage | 6% | 10% | 14% | 18% | Haze, Wraith |
| Less fire rate | 4% | 6% | 8% | 10% | Haze, Wraith |
| Less max health | 60 | 90 | 120 | 150 | nobody much |
| Less bullet and melee resist | 3% | 4% | 5% | 6% | nobody much |
| Less spirit resist | 3% | 4% | 5% | 6% | nobody much |
| Less move speed | 0.4m | 0.6m | 0.8m | 1m | Haze |
| Slower stamina recovery | 6% | 8% | 12% | 1 stamina less instead | Wraith, Haze |

(source: game files, 2026-12)

- **Between two gifts of about the same value, let the drawback decide** if the offer shows it. We could not check in game whether it does. Gun damage on Seven costs nothing. On Haze at tier 4 it costs 18%.
- Some gifts can never roll a drawback that would ruin them. Popgun, for example, never loses gun damage.

## Who can get what

- **One player per team:** Snowblind, Snow Day, North Wind, White Elephant, Shake The Globe. Snow Day and Shake The Globe also come up less often.
- **Only for the losing team:** Secret Santa.
- **Not offered to some heroes:** Icicle Rounds to Graves. Snowblind and New Year's Countdown to Graves and Deadman Danny. Two Turtle Doves to Drifter.
- **The three Ghosts** come as a set in 1 of 10 tier 4 offers.
- When someone takes a tier 3 or 4 gift, everybody in the match sees it. Listen for Popgun, Shake The Globe or a Secret Santa on the other side.
- **Street Brawl:** one gift each round, tiers 1, 2, 3, 4, 4, with 40s of extra buying time. Never offered there: Charity Kettle, No Peeking, Christmas Morning, Six Geese A-Laying, Naughty List, Secret Santa, Scrooge's Ledger, White Elephant, Home for Christmas, Ghost of Christmas Yet To Come, Letter to Santa.

(source: game files, 2026-12)

## Playing against gifts

| Enemy has | Do this |
|---|---|
| Six Geese A-Laying | you hear loud geese; hunt that player before they hatch, they deal 12% less damage |
| No Peeking | break presents you find in quiet corners |
| New Year's Countdown | get behind a wall as soon as numbers appear over your head |
| Ghost of Christmas Yet To Come | walk to the unmarked quarter of the map; you have 120s |
| Shake The Globe | save an air dash and expect a fight right after |
| Christmas Truce | wait 5s, keep your ult |
| Static Sweater | stop shooting for a moment or switch target before 350 damage in 2.5s |
| Return To Sender | do not shoot someone who parries or winds up a heavy punch |
| Naughty List | whoever killed them takes 80% more gun damage: let someone else fight them |
| Secret Santa on you | buy the gift at once, you cannot buy anything else until you do |
| Christmas Miracle | keep shooting: the save lasts 2s and gives back only 15% health |

(judgment, from the item texts)

## How this differs from the old Broker

- **Autumn 2026:** the Broker traded. You gave a tier 3 or tier 4 item you owned and got a "corrupted" version: stronger, with a random drawback. He came at about 30 minutes. This started on 2026-09-29 and was taken out of standard and ranked on 2026-10-02 (source: deadlock.wiki, 2026-12).
- **Now:** nothing is traded. You get new festive items for free, much earlier. Only the random drawback stayed.
- **Can you get corrupted items today?** Do not count on it. We found no way to get one in the official post or in the item texts. A small number of corrupted items still shows up in match data since 2026-12-22, and we could not find out why.

## When does it end

- Valve said the Broker would be shut down "around Christmas time" and hinted at a weekend return (source: Valve, 2026-12-22). The Deadlock Wiki lists 2026-12-22 to 2026-12-25.
- The date 2027-01-12 that many sites give is the end of the whole winter event with its snow and Hideout presents. It is not a promise for the Broker.

## Sources

- Item texts and numbers: `data/items.json`. Rankings: `data/stats/broker.json`, matches from 2026-12-22 to the morning of 2026-12-24.
- [The Broker arrives, Valve, 2026-12-22](https://store.steampowered.com/news/app/1422450/view/675140507765047883)
- [GameTracking-Deadlock, public copy of the game files](https://github.com/SteamDatabase/GameTracking-Deadlock): slots, times, drawbacks, limits.
- [The Broker, Deadlock Wiki](https://deadlock.wiki/The_Broker): history and dates.
- [All 67 Broker items explained, deadlock.one](https://deadlock.one/en/news/deadlock-winter-event-2026-all-67-broker-items-explained)
- [Win rates of the gifts, ESTNN](https://estnn.com/deadlock-broker-christmas-items-win-rates/)
- [Winter event dates, deadlockhandbook.com](https://deadlockhandbook.com/news/holiday-event-december-10-2026/)
