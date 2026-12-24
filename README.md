<p align="center">
  <picture>
    <source media="(max-width: 640px)" srcset="assets/readme/top-phone.webp">
    <img src="assets/readme/top.webp" width="100%" alt="Joining the fight as Jarvislock. A free coach for Deadlock that you talk to while you play. Fan-made. A figure in a coat and hat, with a glowing keyhole for a face, stands at a microphone in front of a full moon.">
  </picture>
</p>

**Jarvislock is a build coach for [Deadlock](https://store.steampowered.com/app/1422450/Deadlock/), Valve's hero shooter. Ask what to buy and it names three items in buying order, then tells you why.** It runs inside [Claude Code](https://code.claude.com/docs/en/overview) on your own Claude subscription, and it answers from a folder of notes about the current patch.

[Install](#install-it-with-one-prompt) | [Use it in a match](#use-it-in-a-match) | [The one key](#the-one-key) | [Make it yours](#make-it-yours) | [What works today](#what-works-today) | [Fair play](#fair-play)

## Install it with one prompt

Copy this into Claude Code. Claude asks you where to put it, downloads it and walks you through the rest:

<!-- install-prompt -->
```text
Set up Jarvislock for me, the free Deadlock coach:
https://github.com/hyowonbernabe/Jarvislock
Read its INSTALL.md and follow it step by step.
Ask me where to put it, walk me through everything,
and ask before you download or install anything.
```
<!-- /install-prompt -->

- **Where to paste it:** in the [Claude desktop app](https://code.claude.com/docs/en/desktop-quickstart), click the **Code** tab, choose **Local** and any folder. Or in a terminal, after typing `claude`. It does not work in a normal chat.
- **What it costs:** Jarvislock is free. Claude Code is not part of Claude's free plan, so you need [a paid one](https://claude.com/pricing). Questions count towards its normal limits.
- **What it does to your computer:** nothing without asking you first. [`INSTALL.md`](INSTALL.md) is what Claude follows, and you can read it before you start. You can also [do it by hand](#set-it-up-by-hand).

<!-- stamp -->
**Last updated: 24 December 2026.** Based on Deadlock's patch notes up to **22 December 2026** ([The Broker arrives for the holidays](knowledge/patches/2026-12-22.md)). Last balance patch: 30 November 2026. Win rates: 1 December 2026 to 21 December 2026.
<!-- /stamp -->

> [!NOTE]
> This is a fan project. It is not made, approved or endorsed by Valve or Anthropic. Deadlock and its names belong to Valve.

## What an exchange looks like

<p align="center">
  <picture>
    <source media="(max-width: 640px)" srcset="assets/readme/example-phone.webp">
    <img src="assets/readme/example.webp" width="100%" alt="Example. The player asks: I'm Haze and my core is done. They group as five, with Seven and Lady Geist, and Geist keeps healing. What do I buy? The coach answers, with the pictures of the items: 1 Silencer, 2 Inhibitor, 3 Mercurial Magnum. Seven and Geist kill you with abilities, so silence them first. Inhibitor cuts the healing that keeps Geist alive. Magnum is your damage, and since they stand together, Ricochet comes after it.">
  </picture>
  <br>
  <sub>An example, not a screenshot. The items and the reason come from the notes in this folder on 24 December 2026.</sub>
</p>

You can keep talking after that. Tell it who is causing trouble, what you bought, or that you disagree, and ask again.

## What it knows

<p align="center">
  <picture>
    <source media="(max-width: 640px)" srcset="assets/readme/knowledge-phone.webp">
    <img src="assets/readme/knowledge.webp" width="100%" alt="It looks things up. It does not guess. Every hero and every item, in files you can open. Behind it the shelves of the shop, and below it the heads of all heroes.">
  </picture>
</p>

Everything the coach says should come from two folders you can open and read yourself: [`knowledge/`](knowledge) for advice and [`data/`](data) for exact numbers.

| Folder | What is in it |
|---|---|
| [`knowledge/heroes/`](knowledge/heroes) | All 44 heroes: what their abilities do, how they win and how to beat them. Haze, Wraith and Seven have a full set of pages each. |
| [`knowledge/items/`](knowledge/items) | All 156 items in the shop, and a page that starts from the problem you have |
| [`knowledge/game/`](knowledge/game) | Rules, the map, objectives, souls (the money in Deadlock), laning and team fights |
| [`knowledge/patches/`](knowledge/patches) | Game updates since 30 October 2026, one page each, and what changed, hero by hero and item by item |
| [`knowledge/events/`](knowledge/events) | The 67 free holiday picks of the Christmas 2026 event |
| `knowledge/me/` | You: your heroes, your builds, how you like your answers |
| [`data/`](data) | Exact numbers for every hero and item, win rates for every hero against every other hero, and 291 community builds |

The coach knows Haze, Wraith and Seven best. For any other hero it works from that hero's page and what their players usually buy, so the reasons are more general. You can [give your hero the full set](#make-it-yours).

**Just want the build?** `docs/best-builds.html` in your copy shows the whole build for Haze, Wraith and Seven: one numbered list with the reason for every item, and a short question wherever your match can change it. Press an item to see what it does. Open it with a double click. The same as text: [Haze](knowledge/heroes/haze/best-build.md), [Wraith](knowledge/heroes/wraith/best-build.md), [Seven](knowledge/heroes/seven/best-build.md).

The win rates cover 1 to 21 December 2026, after the last balance patch: about 4.9 million matches at all ranks. [`knowledge/GUIDE.md`](knowledge/GUIDE.md) sets the rules for the notes: nothing from memory, and anything that is opinion or statistics gets labelled as such.

It can still be wrong. If an answer looks off, ask "where did you get that?" and it can show you the file.

## How it works

<p align="center">
  <picture>
    <source media="(max-width: 640px)" srcset="assets/readme/how-it-works-phone.webp">
    <img src="assets/readme/how-it-works.webp" width="100%" alt="Four posters. 1: You ask, out loud or typed, with a microphone. 2: It opens the rules, with a locked book. 3: It looks things up, with a magnifying glass over item cards. 4: It answers, three names and then why, with a gramophone.">
  </picture>
</p>

1. **You ask** a question in Claude Code, the version of Claude that can read files on your computer.
2. **It opens the rules.** [`CLAUDE.md`](CLAUDE.md) tells Claude how to coach: item names first, a short reason, then stop.
3. **It looks things up** in the notes on your hero, the enemies and the items.
4. **It answers.** In the same conversation it remembers both teams and what you own.

There is no server and nothing else to pay for. It is a folder of text files, one optional add-on, and Claude.

## Set it up by hand

[The prompt at the top](#install-it-with-one-prompt) does all of this with you. If you would rather do it yourself, you need:

- **A paid Claude plan** (Pro, Max, Ultra, Team or Enterprise). The free plan [does not include Claude Code](https://claude.com/pricing). Questions count towards your plan's normal usage limits.
- **Windows 10 or 11.** Mac and Linux work too, see [below](#mac-linux-or-the-terminal).

You do not need to know how to code, and you do not need Deadlock on the same computer.

### Windows, step by step

1. **Install the Claude desktop app.** Get it from [the official page](https://code.claude.com/docs/en/desktop-quickstart), run the installer and sign in. Claude Code is already inside the app.
2. **Download Jarvislock.** [Get the ZIP file](https://github.com/hyowonbernabe/Jarvislock/archive/refs/heads/main.zip), right-click it and choose **Extract All**. Put it in a folder of its own, for example `C:\Jarvislock`, not inside a folder you already use with Claude.
3. **Find the right folder.** Open the extracted folder until you can see a file called `CLAUDE.md`. Windows often puts a folder inside a folder, and the inner one is the one you want.
4. **Open that folder in Claude.** Click the **Code** tab. In the row under the message box, set the first control to **Local**, then click the folder control next to it, choose **Open folder…** and pick the folder from step 3. Claude may ask whether you trust the folder. Saying yes also loads the small add-on behind [the one key](#the-one-key), and an add-on can do anything on your computer that you can. Ours only adds the `/jarvis` command until you use it, and you can read its code in `.claude/skills/jarvislock/`. Do not want it? Delete that folder first. The coach works without it.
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

The desktop app has a [Mac version and a Linux beta](https://code.claude.com/docs/en/desktop-quickstart), and the steps above are nearly the same there. The Linux version is for Ubuntu and Debian. The one key is Windows only.

If you prefer a terminal (a window where you type commands), install Claude Code:

```powershell
# Windows PowerShell
irm https://claude.ai/install.ps1 | iex
```

```bash
# Mac, Linux
curl -fsSL https://claude.ai/install.sh | bash
```

Open a new terminal, then download Jarvislock with [Git](https://git-scm.com/downloads) and start Claude inside it:

```bash
git clone https://github.com/hyowonbernabe/Jarvislock.git
cd Jarvislock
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

<p align="center">
  <picture>
    <source media="(max-width: 640px)" srcset="assets/readme/one-key-phone.webp">
    <img src="assets/readme/one-key.webp" width="100%" alt="One key. Hands stay on the game. Tap F8 and talk, it sends when you go silent. Hold F8 and type in a small box over the game. Tap F8 to hush it. A gloved finger presses a large F8 key.">
  </picture>
</p>

On Windows you never have to leave the game. One key does it all, and the answer is spoken. It needs Claude Code 2.1.336 or newer: type `/status` in a session to see yours, and update the Claude app if it is older.

| You do | What happens |
|---|---|
| Tap **F8** and talk | It listens, and sends what you said once you go silent for a moment. A second tap sends at once. English only |
| Hold **F8** | A small text box opens over the game. Enter sends, Escape closes |
| Press **F8** while it speaks | It goes quiet |

A small status at the top right says what the coach is doing: listening, thinking or speaking. It goes away when there is nothing to say. Drag it anywhere, right-click it to hide it. In the game you need a free mouse pointer for that, so hold the key: the text box opens, the status shows up too, and **Show status** in the box brings a hidden one back. The full answer is always in Claude.

With live match facts switched on (step 3), it also knows both teams, everyone's items and your souls, so "what next" is enough.

### Set it up, once

1. **Install uv**, a small free tool that fetches the parts the key needs. Open the Start menu, type `PowerShell`, press Enter and paste this. If it asks you to agree to terms, read them and answer:

   ```powershell
   winget install --id astral-sh.uv -e
   ```

   Then close the Claude app completely, also the icon next to the clock, and open it again. If Windows does not know `winget`, use [uv's own installer](https://docs.astral.sh/uv/getting-started/installation/).

2. **Set Deadlock to borderless window** in its video settings. Windows cannot show anything over a true full screen game.
3. **Switch on live match facts.** In Steam, right-click Deadlock, choose **Properties**, and on the **General** tab type `-condebug` under **Launch Options**. Restart Deadlock if it is running. Deadlock then writes a plain text log, which is how Jarvislock learns which match you are in. Everything else works without this.

### Every match

1. Start a new session in this folder and send `/jarvis`. The first time, it downloads the speech model, about 600 MB in total. A small status at the top right of the screen says **Ready**.
2. Play. With live match facts on, the coach reads up on all twelve heroes once your match is found (one or two minutes in), and tells you who to watch. Without them, tell it both teams yourself.
3. Send `/jarvis` again to stop. If you forget and start it in a new session, the new one takes over the key. After `/clear` the key keeps working, so do not send `/jarvis` again.

<details>
<summary><b>Something went wrong</b></summary>

| What you see | What to do |
|---|---|
| `/jarvis` is unknown | Update the Claude app and start a new session in this folder. Still unknown? Then Claude does not trust this folder yet, and it does not say so. Say yes if it asks. If it never asks, move Jarvislock to a place of its own, outside any folder you already use with Claude, and open it again |
| "Could not start uv" | Do step 1 again, close the Claude app completely and open it. If uv is there, update the Claude app |
| "Heard nothing" | In Windows, open **Settings > Privacy & security > Microphone** and switch on **Let desktop apps access your microphone**. Or name your microphone, see below |
| "Another program already uses F8" | Choose another key, see below |
| The box does not show over the game | Set Deadlock to borderless window. On two screens, look at the main one |

</details>

<details>
<summary><b>Change the key, the microphone or the voice</b></summary>

Ask Claude in this folder, for example "set my coach key to F9". Or make the file `knowledge/me/helper.json` yourself. Everything in it is optional:

```json
{ "key": "F9", "mic": "Headset", "voice": "Microsoft Zira Desktop", "speed": 2 }
```

- `key`: `Caps Lock`, F1 to F24, the character on a key such as `` ` ``, or a [Windows key number](https://learn.microsoft.com/en-us/windows/win32/inputdev/virtual-key-codes) such as `0xDC`. With `Ctrl`, `Shift` or `Alt` in front it is a combination, such as `Ctrl+Shift+F`: hold those and tap or hold the last key. The game still sees `Ctrl`, `Shift` and `Alt`, and does with them what it always does. No other program, the game included, sees that key or combination while Jarvislock runs, so pick one you do not use, not in chat either. `Caps Lock` is easy to reach from WASD, is on small keyboards too, and does nothing in Deadlock unless you gave it a job. It then no longer switches capitals.
- `mic`: part of the microphone's name. Without it, Windows' default is used. If nothing is heard, the Jarvislock panel in Claude lists the names.
- `voice`: `Edge Ava` sounds natural. `Edge Andrew`, `Edge Emma` and `Edge Brian` work too. These voices come from Microsoft Edge, which is already on Windows, so there is nothing to install. They need internet, about 200 MB of memory, and Microsoft gets the text of the answer to turn it into sound. Without internet, Windows' own voice takes over. To keep it all on your computer, leave this out, or give the exact name of an installed voice, usually `Microsoft David Desktop` or `Microsoft Zira Desktop`. Those sound like a robot.
- `speed`: from -10 to 10. Without it, 1.

</details>

<details>
<summary><b>What it listens to, and what leaves your computer</b></summary>

- The microphone goes on when you press the key and off when you go silent for a second and a half, tap again, or say nothing for eight seconds. If you hold the key for the text box, or press it to stop the voice, that first moment of sound is thrown away. After a minute it always stops. The status on screen says "Listening" the whole time, unless you hid it. Speech becomes text on your own computer, and the recording is never saved to a file. The text goes to Claude as your question.
- Answers are read aloud on your own computer. Only if you choose an `Edge` voice is the text of each spoken answer sent to Microsoft, through the read-aloud feature of Edge.
- Live facts come from Valve's own spectator broadcast, through [deadlock-api.com](https://deadlock-api.com). Jarvislock sends it the number of your match and nothing about you. Your Steam number is compared on your computer to find your line in the list. The facts are sent to Claude together with your questions. They hold hero names, items, souls, kills and deaths, no player names and no Steam numbers.
- The facts are about half a minute old. Some matches have no broadcast, and then you tell it the teams yourself.
- It is a separate program with an ordinary window. It does not touch the game, its memory or its files, apart from reading that log and one of the game's fonts, so that the status looks like the rest of the screen.

More detail: [how the one key is built](docs/the-one-key.md).

</details>

## Make it yours

<p align="center">
  <picture>
    <source media="(max-width: 640px)" srcset="assets/readme/your-hero-phone.webp">
    <img src="assets/readme/your-hero.webp" width="100%" alt="The heads of the heroes in rows, and one tile among them with a keyhole on it: yours.">
  </picture>
</p>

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
My build is <name>, BuildID <number>.
First add her wherever Haze, Wraith and
Seven are listed as main heroes: CLAUDE.md,
knowledge/GUIDE.md, knowledge/heroes/README.md,
tools/refresh.py and tools/check.py. Keep her
page in knowledge/heroes/others/. Then run
tools/refresh.py to get her detailed numbers.
Then follow the guide and write the same set
of files Haze has, around my build.
```

The BuildID is on the build's page in the game, see [how to find it](knowledge/me/README.md#find-your-builds-name-id-and-version). The first run downloads several hundred files from a server run by volunteers.

This needs [Python 3](https://www.python.org/downloads/), takes a while, and uses more of your plan than a question does. Read the result before you trust it.

## Keep it current after a patch

<p align="center">
  <picture>
    <source media="(max-width: 640px)" srcset="assets/readme/new-patch-phone.webp">
    <img src="assets/readme/new-patch.webp" width="100%" alt="New patch? New notes. A newspaper with the coach on the front page.">
  </picture>
</p>

**The easy way:** once this page has been updated, open your Jarvislock folder in Claude Code and say `update Jarvislock`. By hand: run `git pull` if you used Git. If not, download the ZIP again and copy your own files from `knowledge/me/` into the new folder.

Added a main hero of your own? Keep your old folder. Copy your hero's folder from `knowledge/heroes/` as well, then paste the "Make it one of the main heroes" request again and say that the pages are already written and only need checking against the new patch.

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

2. Run it from the Jarvislock folder:

   ```bash
   python tools/refresh.py --fresh
   ```

   It makes several hundred requests to a server run by volunteers, so expect it to take a while and do not run it more often than you need. If it ends with "Missing downloads", run it again without `--fresh`.

3. **Update the advice.** The script only changes the numbers in `data/`. The written notes in `knowledge/` stay as they were until someone revises them, so ask Claude Code:

   ```text
   There was a balance patch and data/ is
   fresh. Follow knowledge/GUIDE.md. First
   add a page for the patch, the way
   knowledge/patches/README.md says. Then
   update every file in knowledge/ that is
   now wrong.
   ```

4. Check the result with `python tools/check.py`. It finds items that no longer exist and pages with missing parts.
5. Run `python tools/stamp.py`. It writes the new dates into the "Last updated" line, or tells you which patch note still has no page.

On Mac and Linux, write `python3` instead of `python`.

If Deadlock is installed, the script also reads the game's English text files from the disk, for holiday items and a few abilities. Without it, those texts stay as they are. If your copy is not in Steam's default folder, set `DEADLOCK_DIR` to where it is.

## Remove it

Open the folder in Claude Code and say `remove Jarvislock`. It shows you everything that was installed and asks before it deletes anything. By hand: delete the folder, and take `-condebug` out of the launch options. The key's other parts are listed at the end of [`INSTALL.md`](INSTALL.md#remove).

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

The Claude desktop app also has a voice call of its own, a **Talk to Claude** button in public beta. It is Anthropic's feature, not part of Jarvislock. It stays on until you end the call, instead of only after you tap a key.

## Fair play

<p align="center">
  <picture>
    <source media="(max-width: 640px)" srcset="assets/readme/fair-play-phone.webp">
    <img src="assets/readme/fair-play.webp" width="100%" alt="You play. It only talks. It never reads or changes the game's memory, never clicks, aims, moves or buys, and never passes on enemy positions, health or cooldowns.">
  </picture>
</p>

- It never reads or changes the game's memory, and it never touches the running game.
- It never clicks, aims, moves or buys. You play.
- It knows what you tell it, public statistics about past matches, and, if you switch that on, what the public broadcast of your match shows on the scoreboard: heroes, items, souls, levels, kills and deaths. Enemy positions, health, cooldowns and other players' unspent souls are never passed on.
- The key only starts and stops Jarvislock's own microphone and text box. It sends nothing to the game.
- `tools/refresh.py` can read text files from your Deadlock folder, as described above. It changes nothing there.

We cannot speak for Valve. If a tournament or league has rules about outside help, ask before you use this.

## Help improve it

<p align="center">
  <picture>
    <source media="(max-width: 640px)" srcset="assets/readme/star-phone.webp">
    <img src="assets/readme/star.webp" width="100%" alt="A gloved thumbs up in front of a rising sun over the city. Nice. If it wins you a lane, star it.">
  </picture>
</p>

**If it wins you a lane, [star it](https://github.com/hyowonbernabe/Jarvislock).** That is how other players find it.

Wrong advice is the most useful thing to report. [Open an issue](https://github.com/hyowonbernabe/Jarvislock/issues/new/choose) (needs a free GitHub account) or read [CONTRIBUTING.md](CONTRIBUTING.md).

## Credits

- **[deadlock-api.com](https://deadlock-api.com)** supplies the match statistics, community builds, and hero and item data. It is run by the community, not by Valve. None of this would work without it.
- **[DeadlockScout](https://github.com/sputhuffup-debug/DeadlockScout)** (BSD licence) showed which lines in Deadlock's log name the match.
- **[faster-whisper](https://github.com/SYSTRAN/faster-whisper)** (MIT licence) turns speech into text on your computer.
- **Valve** makes Deadlock and writes the patch notes the advice is based on.
- **Players** who wrote the guides and builds we learned from are named in the Sources section of the pages that use them.
- **[Claude Code](https://code.claude.com/docs/en/overview)** by Anthropic runs the coach, and was used to write much of this project.

The coach, the street, the posters, the lettering and the logo here were drawn for Jarvislock. The small pictures of items, abilities and heroes come from the game and belong to Valve: those in `assets/game/`, and those you see inside some of the pictures on this page.

## Licence

The code, the original writing and our own artwork are under the [MIT licence](LICENSE). Game data, the pictures from the game, hero and item names, and other Deadlock material are **not** covered by it. They belong to Valve.

<p align="center">
  <img src="assets/logo.svg" width="72" alt="Jarvislock logo: a stepped tower with a keyhole in it">
</p>
