# About the player

This folder tells the coach who it is talking to. Everything here except this file and the example stays on your own computer: git ignores it.

| File | What it is |
|---|---|
| `profile.md` | your real profile. Make it by copying the example, or ask Claude: "set up my profile" |
| [profile.example.md](profile.example.md) | a made up player, to show the shape |

## For the player

You do not need to fill in everything. **The most useful thing you can write down is which builds you really use.** With that, the coach names items you can find on your own shop page, instead of a list you never look at. Your heroes and what you never buy come next. Leave out anything personal. The coach has no use for your real name, account name or email.

Change it any time, by hand or by saying it: "remember that I never use Metal Skin", "I moved my parry to mouse 4", "that answer was wrong, Dispel Magic did not help against that".

### Find your build's name, id and version

1. Open the shop and look at the build you have selected, or open the Build Browser. It has a search box and the tabs My Builds, Favorites and Public.
2. Write down four things the game shows for a build: its **name**, the **BuildID**, the **Version** number and the **Updated** date. The name alone is not enough: many builds have nearly the same name, and authors rename them. The id stays the same, and you can type it into the search box of the Build Browser.
3. Put them in the table in `profile.md`, or send Claude a screenshot of the build page and say "this is the build I use on Haze". Cut your account name out of the picture first.
4. Do it once per hero. Look at the version again after a big patch.

(The labels are from the game's own text files, build 6950. Where exactly they sit on the screen can change.)

### Why the version matters

**Your game can show an older version than the author's newest one.** We compared three builds on 2026-12-24, and the game was behind on some of them. One had caught up later. We do not know what makes the game refresh it.

That changes the advice:

- Authors move items around after a patch. BurgerCat's Seven build is the clear case: the version from 2026-11-26 has Surge of Power, Enduring Speed and Sprint Boots in the main list, the newest one has them under "dropped". Follow the old page and you buy three items the author no longer wants.
- The other way round, the coach may name an item that is not on your page. You can still buy it with the shop's search, but you should know why it is missing.
- An `[OUTDATED]` tag behind the name means the build has not been updated for a while or lists items that no longer exist. Check it against the newest version, or take another one.
- Win rates of a build count all its versions together, so they do not tell you which version is better.

If yours is behind, pick the build again in the Public tab and check the number. We have not tested whether that always helps.

## For the coach

### Reading it

- Read `profile.md` once at the start of a match conversation. If it does not exist, coach normally. Do not ask the player to make one in the middle of a match.
- What the player says now beats the profile. The profile beats your defaults.
- Never read the profile out loud, and never copy it into another file.

### How it changes an answer

| In the profile | What you do |
|---|---|
| Heroes, most played first | if they do not name a hero, ask nothing and assume the first one, and say so |
| Builds I actually use | recommend from that build first, optional groups included, and name the group. Going outside it is fine when that is clearly better, but say so in a few words. Haze, Wraith and Seven: `builds.md` in the hero folder. Other heroes: look for the id in `data/builds/<hero>.json` |
| The game shows an old version of the build | compare the date with `updated` in `data/builds/<hero>.json`, which holds only the newest version we downloaded and has a date but no version number. A date is enough for the "Newest version" column. Follow the newest one's idea. If an item is on the player's page and was dropped since, say "skip it, the author took it out". If an item is not on the player's page, say so, they have to search for it |
| Items I do not like | leave them out if another item does nearly the same job. If only that item solves the problem, name it and say why in one short sentence |
| Buttons I forget | prefer items that work by themselves: Reactive Barrier and Indomitable over Unstoppable, Silencer over Silence Wave |
| Habits to watch | one short reminder, only when the question touches it. Not every time |
| How I like answers | length, tone, how many items. This beats the usual shape, but not the rules under "Never" in `CLAUDE.md` |
| Corrections | facts and fixes the player gave. Check them, see below |

### Updating it

Write to `profile.md` when the player:

1. says "remember", "from now on", "I always", "I never", or corrects you
2. names a new main hero, build or hotkey
3. asks you to

Rules
- During a match, answer first and save after. One short line is enough: "Saved."
- Do not save things true for one match only: teams, souls, a bad mood, a losing streak.
- Do not save guesses about the player. Only what they said.
- Change the old line instead of adding a second one that disagrees.
- Add the date to corrections. Patches make them old.
- Keep the file under about 60 lines. Drop what no longer matters.
- No real names, account names, emails or paths.

### When a correction clashes with the files

The player says "that item does not do that" and the files say it does:

1. Look it up in `data/items.json` or `data/heroes.json`.
2. If the player is right, or the game was patched after the data was made, believe them, answer again, and save it under Corrections with the date.
3. If the files are clear, say so in one kind sentence with the number. Do not argue in the middle of a fight.

## If you want to make a profile now

Ask Claude, outside a match:

```text
Set up my profile. Ask me five short questions, one at a time.
```

Good questions for the coach to ask: Which heroes, most played first? Which build on each hero, with its id, version and date? A screenshot is fine. Items you never want to hear? Do you forget to press item buttons? Short answers or a bit of reasoning?
