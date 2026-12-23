<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="100%" alt="JarvisLock. What do I buy? Three items, and why. A figure in a coat and hat stands on a city street, where the full moon and the light on the road form a keyhole.">
  </picture>
</p>

**JarvisLock is a build coach for [Deadlock](https://store.steampowered.com/app/1422450/Deadlock/), Valve's hero shooter. Ask what to buy and it names three items in buying order, then tells you why.** It runs inside [Claude Code](https://code.claude.com/docs/en/overview) on your own Claude subscription, and it answers from a folder of notes about the current patch.

<!-- stamp -->
**Last updated: 24 December 2026.** Based on Deadlock's patch notes up to **22 December 2026** ([The Broker arrives for the holidays](knowledge/patches/2026-12-22.md)). Last balance patch: 30 November 2026. Win rates: 1 December 2026 to 21 December 2026.
<!-- /stamp -->

[Set it up](#set-it-up-yourself) | [Use it in a match](#use-it-in-a-match) | [The one key](#the-one-key) | [Make it yours](#make-it-yours) | [What works today](#what-works-today) | [Fair play](#fair-play)

> [!NOTE]
> This is a fan project. It is not affiliated with or endorsed by Valve or Anthropic. Deadlock and its names belong to Valve.

## What an exchange looks like

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/example-dark.svg">
    <img src="assets/example-light.svg" width="760" alt="Example. The player asks: I'm Haze and my core is done. They group as five, with Seven and Lady Geist, and Geist keeps healing. What do I buy? The coach answers on a theatre marquee: 1 Silencer, 2 Ricochet, 3 Inhibitor. Seven and Geist kill you with abilities, so silence them first. They stand close together, so Ricochet spreads that silence to two more enemies, and later the healing cut from Inhibitor too.">
  </picture>
  <br>
  <sub>An example, not a screenshot. The items and the reason come from the notes in this folder on 24 December 2026.</sub>
</p>

You can keep talking after that. Tell it who is causing trouble, what you bought, or that you disagree, and ask again.

## What it knows

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/knowledge-dark.svg">
    <img src="assets/knowledge-light.svg" width="760" alt="The knowledge folder drawn as a filing cabinet with six drawers: heroes, items, game, patches, events and me.">
  </picture>
</p>

Everything the coach says should come from two folders you can open and read yourself: [`knowledge/`](knowledge) for advice and [`data/`](data) for exact numbers.

| Folder | What is in it |
|---|---|
| [`knowledge/heroes/`](knowledge/heroes) | All 44 heroes: what their abilities do, how they win and how to beat them. Haze, Wraith and Seven have a full set of pages each. |
| [`knowledge/items/`](knowledge/items) | All 156 items in the shop, and a page that starts from the problem you have |
| [`knowledge/game/`](knowledge/game) | Rules, the map, objectives, souls (the money in Deadlock), laning and team fights |
| [`knowledge/patches/`](knowledge/patches) | Game updates since 30 October 2026, one page each, and what changed for every hero and item |
| [`knowledge/events/`](knowledge/events) | The 69 free holiday picks of the Christmas 2026 event |
| `knowledge/me/` | You: your heroes, your builds, how you like your answers |
| [`data/`](data) | Exact numbers for every hero and item, win rates for every hero against every other hero, and 291 community builds |

The win rates cover 1 to 21 December 2026, after the last balance patch: about 4.9 million matches at all ranks. [`knowledge/GUIDE.md`](knowledge/GUIDE.md) sets the rules for the notes: nothing from memory, and anything that is opinion or statistics gets labelled as such.

It can still be wrong. If an answer looks off, ask "where did you get that?" and it can show you the file.

## How it works

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/how-it-works-dark.svg">
    <img src="assets/how-it-works-light.svg" width="760" alt="A subway map with four stops: you ask, rules, lookup, answer. A second line brings game data, match numbers, patch notes and guides into the lookup stop.">
  </picture>
</p>

1. **You ask** a question in Claude Code, the version of Claude that can read files on your computer.
2. **It opens the rules.** [`CLAUDE.md`](CLAUDE.md) tells Claude how to coach: item names first, a short reason, then stop.
3. **It looks things up** in the notes on your hero, the enemies and the items.
4. **It answers.** In the same conversation it remembers both teams and what you own.

There is no server and nothing else to pay for. It is a folder of text files and Claude. Only [the one key](#the-one-key) needs a small extra tool, and you can leave it out.

## Set it up yourself

You need:

- **A paid Claude plan** (Pro, Max, Ultra, Team or Enterprise). The free plan [does not include Claude Code](https://claude.com/pricing). Questions count towards your plan's normal usage limits.
- **Windows 10 or 11.** Mac and Linux work too, see [below](#mac-linux-or-the-terminal).

You do not need to know how to code, and you do not need Deadlock on the same computer.

### Windows, step by step

1. **Install the Claude desktop app.** Get it from [the official page](https://code.claude.com/docs/en/desktop-quickstart), run the installer and sign in. Claude Code is already inside the app.
2. **Download JarvisLock.** [Get the ZIP file](https://github.com/hyowonbernabe/JarvisLock/archive/refs/heads/main.zip), right-click it and choose **Extract All**. Put it somewhere you will find again, such as Documents.
3. **Find the right folder.** Open the extracted folder until you can see a file called `CLAUDE.md`. Windows often puts a folder inside a folder, and the inner one is the one you want.
4. **Open that folder in Claude.** Click the **Code** tab. In the row under the message box, set the first control to **Local**, then click the folder control next to it, choose **Open folder…** and pick the folder from step 3. If Claude asks whether you trust the folder, say yes.
5. **Ask something.** Paste this:

   ```text
   I'm Haze against Seven and Dynamo.
   What do I buy?
   ```

If three item names come back first and a short reason follows, it works.

<details>
<summary><b>Something went wrong</b></summary>

| What you see | What to do |
|---|---|
| A prompt to upgrade in the Code tab | Your account is on the free plan. Claude Code needs a paid one. |
| A long, general answer without three items up front | Claude is in the wrong folder. Start a new session and pick the folder that contains `CLAUDE.md`. |
| Claude asks for permission | Reading the notes is all a question needs. Allow it to read or search in this folder. Say no to anything you do not understand and ask what it is for. |
| Anything else during installation | [Claude Code troubleshooting](https://code.claude.com/docs/en/troubleshoot-install) |

</details>

### Mac, Linux or the terminal

<details>
<summary><b>Show the steps</b></summary>

The desktop app has a [Mac version and a Linux beta](https://code.claude.com/docs/en/desktop-quickstart), and the steps above are the same there.

If you prefer a terminal (a window where you type commands), install Claude Code:

```powershell
# Windows PowerShell
irm https://claude.ai/install.ps1 | iex
```

```bash
# Mac, Linux
curl -fsSL https://claude.ai/install.sh | bash
```

Open a new terminal, then download JarvisLock with [Git](https://git-scm.com/downloads) and start Claude inside it:

```bash
git clone https://github.com/hyowonbernabe/JarvisLock.git
cd JarvisLock
claude
```

The first start asks you to log in and to trust the folder. New to terminals? Read the [terminal guide](https://code.claude.com/docs/en/terminal-guide).

</details>

## Use it in a match

1. **Start a new session for each match.** Click new session in the app, or type `/clear`. The coach remembers the whole conversation, so an old match would confuse it.
2. **When the heroes are locked, tell it both teams.** One message is enough:

   ```text
   I'm Wraith.
   With: Abrams, Ivy, Dynamo, Vyper,
   Kelvin.
   Against: Seven, Haze, Lash, Bebop,
   McGinnis, Viscous.
   ```

3. **Ask while you are dead, walking back or shopping.** Short is fine:

   | You type | You get |
   |---|---|
   | `what do I buy` | Three items in buying order, and why |
   | `bought the first two, seven is killing us` | New advice that counts what you own |
   | `how do I beat lash` | What to do first, then detail if it matters |
   | `what does dynamo's ult do` | A straight answer with the current numbers |

On Windows, [the one key](#the-one-key) reaches the coach without leaving the game. You can also type from your phone: enter `/remote-control` in the session, then open it in the Claude app. This is [a Claude Code feature](https://code.claude.com/docs/en/remote-control), and your computer has to stay on.

## The one key

On Windows you never have to leave the game. One key does it all, and the answer is spoken.

| You do | What happens |
|---|---|
| Tap **F8** | A small text box opens over the game. Enter sends, Escape closes |
| Hold **F8** and talk | It listens for as long as you hold the key, then sends what you said |
| Press **F8** while it speaks | It goes quiet |

With live match facts switched on (step 3), it also knows both teams, everyone's items and your souls, so "what next" is enough.

### Set it up, once

1. **Install uv**, a small free tool that fetches the parts the key needs. Open PowerShell, paste this, then restart the Claude app:

   ```powershell
   winget install --id astral-sh.uv -e
   ```

2. **Set Deadlock to borderless window** in its video settings. Windows cannot show anything over a true full screen game.
3. **Switch on live match facts.** In Steam, right-click Deadlock, choose **Properties**, and type `-condebug` under **Launch Options**. Deadlock then writes a plain text log, which is how JarvisLock learns which match you are in. Everything else works without this.

### Every match

1. Start a new session in this folder and send `/jarvis`. The first time, it downloads the speech model, about 600 MB in total. A note at the left edge of the screen says **Ready**.
2. Play. When your match is found, the coach reads up on all twelve heroes and tells you who to watch.
3. Send `/jarvis` again to stop. If you forget and start it in a new session, the new one takes over the key.

<details>
<summary><b>Change the key, the microphone or the voice</b></summary>

Make a file `knowledge/me/helper.json`. Everything in it is optional:

```json
{ "key": "F9", "mic": "Headset", "voice": "Microsoft Zira Desktop", "speed": 2 }
```

- `key`: F1 to F24, or a [Windows key number](https://learn.microsoft.com/en-us/windows/win32/inputdev/virtual-key-codes) such as `0xDC`. No other program, the game included, sees that key while JarvisLock runs, so pick one you do not use.
- `mic`: part of the microphone's name. Without it, Windows' default is used. If nothing is heard, the note on screen lists the names.
- `voice`: `Microsoft David Desktop` or `Microsoft Zira Desktop`. Without it, Windows picks an English one.
- `speed`: from -10 to 10. Normal is 1.

</details>

<details>
<summary><b>What it listens to, and what leaves your computer</b></summary>

- The microphone is on only while you hold the key. Speech becomes text on your own computer, and the recording is deleted straight away. The text goes to Claude as your question.
- Live facts come from Valve's own spectator broadcast, through [deadlock-api.com](https://deadlock-api.com). JarvisLock sends it the number of your match and nothing about you. Your Steam number is compared on your computer to find your line in the list.
- The facts are about half a minute old. Some matches have no broadcast, and then you tell it the teams yourself.
- It is a separate program with an ordinary window. It does not touch the game, its memory or its files, apart from reading that log.

More detail: [how the one key is built](docs/the-one-key.md).

</details>

## Make it yours

**Tell it about you.** Open the folder in Claude Code, fill in the gaps and paste:

```text
Write my profile to knowledge/me/profile.md.
I play <your heroes>.
I follow these builds: <names as shown in
the game>.
Add this rule: when I ask what to buy, pick
from my build first, and say so when you go
outside it.
```

Git, the tool that publishes this project, ignores that file, so it does not end up on GitHub. Claude does read it when it answers you, like anything else in the conversation.

**Add your own main heroes.** Every hero has a page, but Haze, Wraith and Seven get a full set of files, each written around one popular community build. To give your hero the same treatment, open the folder in Claude Code and ask:

```text
Make Vindicta one of the main heroes.
First add her wherever Haze, Wraith and
Seven are listed: CLAUDE.md, the guide in
knowledge/GUIDE.md, tools/refresh.py and
tools/check.py. Then run tools/refresh.py
to get her detailed numbers. Then follow
the guide and write the same set of files
Haze has, around the build I use:
<name of your build>.
```

This needs [Python 3](https://www.python.org/downloads/), takes a while, and uses more of your plan than a question does. Read the result before you trust it.

## Keep it current after a patch

**The easy way:** download the ZIP again once this page has been updated, and copy your own files from `knowledge/me/` into the new folder. If you used Git, run `git pull`.

**Do it yourself:** [`tools/refresh.py`](tools/refresh.py) downloads the current heroes, items, community builds and match statistics, and rebuilds `data/`. You need [Python 3](https://www.python.org/downloads/) and nothing else.

1. Open `tools/refresh.py` and change the dates near the top:

   | Name | Set it to |
   |---|---|
   | `LAST_BALANCE_PATCH` | The day of the patch |
   | `LAST_BIG_PATCH` | The same day, if the patch was big enough to make older builds outdated |
   | `STATS_FROM` | The day after the patch |
   | `STATS_TO` | The last full day you want counted |
   | `WPA_FROM` | A shorter window inside those dates, about two weeks |

   Give it about a week after a patch. Before that there are too few matches to learn from.

2. Run it from the JarvisLock folder:

   ```bash
   python tools/refresh.py --fresh
   ```

   It makes several hundred requests to a server run by volunteers, so expect it to take a while and do not run it more often than you need. If it ends with "Missing downloads", run it again without `--fresh`.

3. **Update the advice.** The script only changes the numbers in `data/`. The written notes in `knowledge/` stay as they were until someone revises them, so ask Claude Code:

   ```text
   There was a balance patch and data/ is
   fresh. Follow knowledge/GUIDE.md, read
   the patch notes, and update every file
   in knowledge/ that is now wrong.
   ```

4. Check the result with `python tools/check.py`. It finds items that no longer exist and pages with missing parts.

If Deadlock is installed, the script also reads the game's English text files from the disk for holiday item descriptions. If your copy is not in Steam's default folder, set `DEADLOCK_DIR` to where it is.

## What works today

| | Status |
|---|---|
| Ask in Claude Code and get three items with a reason | **Works** |
| Ask about heroes, items, rules and patches | **Works** |
| Remember both teams and your items during a conversation | **Works** |
| Refresh the numbers after a patch | **Works** |
| One key for typing and talking while the game is in front | **New**, Windows only |
| Spoken answers, cut short with the same key | **New**, Windows only |
| Both teams, items and souls filled in from the public broadcast | **New**, needs `-condebug` |
| A panel in Claude that shows what the coach knows about the match | **New**, opens with `/jarvis` |

New means tested on one computer. Tell us when it does not work on yours.

The Claude desktop app also has a voice call of its own, a **Talk to Claude** button in public beta. It is Anthropic's feature, not part of JarvisLock. It listens all the time instead of only while you hold a key.

## Fair play

- It never reads or changes the game's memory, and it never touches the running game.
- It never clicks, aims, moves or buys. You play.
- It knows what you tell it, public statistics about past matches, and, if you switch that on, what the public broadcast of your match shows on the scoreboard: heroes, items, souls, levels, kills and deaths. Enemy positions, health, cooldowns and unspent souls are never passed on.
- The key only starts and stops JarvisLock's own microphone and text box. It sends nothing to the game.
- `tools/refresh.py` can read text files from your Deadlock folder, as described above. It changes nothing there.

We cannot speak for Valve. If a tournament or league has rules about outside help, ask before you use this.

## Help improve it

Wrong advice is the most useful thing to report. [Open an issue](https://github.com/hyowonbernabe/JarvisLock/issues/new/choose) or read [CONTRIBUTING.md](CONTRIBUTING.md).

## Credits

- **[deadlock-api.com](https://deadlock-api.com)** supplies the match statistics, community builds, and hero and item data. It is run by the community, not by Valve. None of this would work without it.
- **[DeadlockScout](https://github.com/sputhuffup-debug/DeadlockScout)** (BSD licence) showed which lines in Deadlock's log name the match.
- **[faster-whisper](https://github.com/SYSTRAN/faster-whisper)** (MIT licence) turns speech into text on your computer.
- **Valve** makes Deadlock and writes the patch notes the advice is based on.
- **Players** who wrote the guides and builds we learned from are named in the Sources section of the pages that use them.
- **[Claude Code](https://code.claude.com/docs/en/overview)** by Anthropic runs the coach, and was used to write much of this project.

All artwork here was drawn for JarvisLock. None of it comes from the game.

## Licence

The code, the original writing and the artwork are under the [MIT licence](LICENSE). Game data, hero and item names, and other Deadlock material are **not** covered by it. They belong to Valve.

<p align="center">
  <img src="assets/logo.svg" width="72" alt="JarvisLock logo: a stepped tower with a keyhole in it">
</p>
