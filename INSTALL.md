# Set up Jarvislock

For the Claude that was asked to set up, update or remove Jarvislock. If you are a person, the steps by hand are in the [README](README.md#set-it-up-by-hand).

## How to work

- The person may never have used a terminal. Plain words, one step at a time, one question at a time.
- Look first, then do only what is missing. Everything here can be started again. Where a check already passes, go on to the next step.
- Before you download or install anything, say what it is, where it comes from and how big it is, then wait for a yes.
- Nothing here needs administrator rights, with the one exception named in step 3. If Windows asks for them anywhere else, tell the person to say no, and stop.
- Never change Claude's permission settings, and never tell the person to loosen them. If something is blocked, give them the command to run themselves.
- Never change anything in the folders of Steam or Deadlock. Settings there are for the person to change.
- Do not ask for names, email addresses, account names or passwords. Nothing they tell you here is sent to the makers of Jarvislock.

## 1. Look, then say what will happen

This has to run on the person's own computer. If this session runs in the cloud, over SSH or in WSL, stop and tell them to start a **Local** one.

Find out which system this is, and whether Jarvislock is there already: a folder with a `CLAUDE.md` that begins with `# Jarvislock`. If it is, go to [Update](#update).

| | Windows 10 or 11 | Mac, Linux |
|---|---|---|
| Ask in Claude Code, three items and why | yes | yes |
| The one key: talk or type over the game, spoken answers, live match facts | yes | no |

On Windows, this shows what is there. It changes nothing:

```powershell
foreach ($p in 'git', 'winget', 'uv') { "$p $([bool](Get-Command $p -ErrorAction SilentlyContinue))" }
"runtime $(Test-Path "$env:SystemRoot\System32\msvcp140.dll")"
```

Then tell them what you would download, and ask whether they want the key. Without it, the first line is all they need.

| What | From | Download | For |
|---|---|---|---|
| Jarvislock | GitHub | 3 MB | the coach |
| uv, a small free tool that fetches the other parts | winget, Microsoft's installer | 16 MB | the key |
| Speech recognition, and Python if it is missing | Hugging Face, PyPI, GitHub | about 600 MB, once, at the first `/jarvis` | the key |

## 2. Download it

Ask where. Suggest `C:\Jarvislock` on Windows and `~/Jarvislock` on Mac and Linux. It needs a folder of its own that does not exist yet or is empty, and not in OneDrive. On Windows also **not inside this session's folder or any other folder they use with Claude**: inside a folder that Claude already trusts, it may not ask about the new one, and then the key never loads.

With Git, on every system:

```bash
git clone https://github.com/hyowonbernabe/Jarvislock.git "C:/Jarvislock"
```

Without Git, do not install it. On Windows, in PowerShell:

```powershell
$to = 'C:\Jarvislock'
$file = "$env:TEMP\jarvislock.tar.gz"
curl.exe -fsSL -o $file https://github.com/hyowonbernabe/Jarvislock/archive/refs/heads/main.tar.gz
New-Item -ItemType Directory -Force $to | Out-Null
& "$env:SystemRoot\System32\tar.exe" -xzf $file --strip-components=1 -C $to
Remove-Item $file
```

On Mac and Linux:

```bash
to="$HOME/Jarvislock"
mkdir -p "$to" && curl -fsSL https://github.com/hyowonbernabe/Jarvislock/archive/refs/heads/main.tar.gz | tar -xz --strip-components=1 -C "$to"
```

**Check:** `CLAUDE.md`, `knowledge` and `data` are directly in that folder, not one folder deeper.
**If it fails:** no internet, or the folder cannot be written to. Try one in their own user folder.

Mac, Linux, or no key wanted: go to step 5.

## 3. uv, for the key

**Check:** `uv --version` answers. Then go to step 4.

If `runtime` was `False` in step 1, say this before you install: speech recognition needs Microsoft's Visual C++ runtime, winget installs it together with uv, and Windows asks for administrator rights for it. Most gaming computers have it already. If they do not want that, add `--skip-dependencies`. Typing with the key and spoken answers then still work, talking does not.

```powershell
winget install --id astral-sh.uv -e --source winget
```

**Check** in this session, which does not know the new program yet:

```powershell
$env:Path = [Environment]::GetEnvironmentVariable('Path', 'Machine') + ';' + [Environment]::GetEnvironmentVariable('Path', 'User')
uv --version
```

**If it fails:**

- It asks to agree to terms: do not agree for them. Give them the command to run in PowerShell.
- There is no `winget`: use [uv's own installer](https://docs.astral.sh/uv/getting-started/installation/). It needs no administrator either.

## 4. The key and the voice

Two questions. If they take both defaults, there is nothing to write.

1. **Which key?** Default `F8`. While Jarvislock runs, no other program sees that key, the game included, so it must be one they do not use, not in chat either. `F9`, `Caps Lock` or a combination such as `Ctrl+Shift+F` work too. With a combination, the game still sees `Ctrl` and `Shift` and does with them what it always does. On many laptops the F keys need `Fn`.
2. **Which voice?** The default is Windows' own. It sounds like a robot, and everything stays on the computer. `Edge Ava` sounds natural, but needs internet, and the text of every spoken answer goes to Microsoft to be turned into sound. Say that before they choose.

Write what they chose to `knowledge/me/helper.json` in the Jarvislock folder:

```json
{ "key": "F8", "voice": "Edge Ava" }
```

If the file exists, change only these two entries and keep the rest: the program saves its own there. It reads the file when it starts, so a running one has to be stopped and started with `/jarvis`. Everything else that can go in there is in the README, under "Change the key, the microphone or the voice".

## 5. Who the coach talks to

Ask three short things, one at a time: which heroes they play, most played first. How they like to play them. Short answers, or a bit of reasoning. "I don't know" and "skip" are fine.

Write it to `knowledge/me/profile.md`, in the shape of `knowledge/me/profile.example.md`, with only what they said. If the file exists, leave it and ask what to change. It stays on their computer. Their builds help the coach most, but need the game open: tell them they can say "set up my profile" in the Jarvislock folder later.

## 6. Two settings only they can change

For the key, on the computer with Deadlock. Wait after each one.

1. **Borderless window.** In Deadlock's video settings. Windows cannot show anything over a true full screen game.
2. **Live match facts, if they want them.** With these, the coach knows both teams, everyone's items and their souls by itself. In Steam, right-click Deadlock, choose **Properties**, and on the **General** tab look at **Launch Options**. Add `-condebug` at the end, with a space in front, and keep everything that is already there. Then restart Deadlock. The game now writes a plain text log, Jarvislock reads the number of the match from it, and asks [deadlock-api.com](https://deadlock-api.com) for that match. It sends nothing about the player.

## 7. Open the folder

This session cannot become the coach. It needs a new one in the new folder. Before they leave, give them these steps and the line at the end to copy.

1. Was uv installed just now? Then close Claude first, or it will not find uv. In the app: completely, also the icon next to the clock. In a terminal: open a new window.
2. In the app: **Code** tab, new session, **Local**, then the folder control, **Open folder…**, and pick the Jarvislock folder. In a terminal: `cd C:\Jarvislock`, then `claude`.
3. Claude may ask whether they trust the folder. Say honestly what a yes means: it loads the small add-on behind the key, and an add-on can do anything on the computer that they can. This one only adds the command `/jarvis` until they use it, and its code is in `.claude/skills/jarvislock/`. No key wanted? Delete that folder first.
4. Paste this there:

```text
Continue with INSTALL.md from step 8.
```

## 8. Try it

You are now in the new session, in the Jarvislock folder.

1. **One question.** Let them send: `I'm Haze against Seven and Dynamo. What do I buy?` Answer it as the coach, by the rules in `CLAUDE.md`. **Check:** three item names come first, then a short reason.
2. **The version**, for the key. Let them type `/status`. It needs Claude Code 2.1.336 or newer. Do not go by `claude --version`: the app and the terminal can have different ones. If it is older, in the app: press `Alt`, then **Help > Check for Updates…**. In a terminal: `claude update`.
3. **The key.** Let them send `/jarvis`. You cannot do that for them. The first time it downloads for a few minutes, and a small status at the top right of the screen says so. **Check:** it says **Ready**. Then they tap the key, ask something, and hear the answer. Holding the key opens a text box.
4. **To stop it,** they send `/jarvis` again.

**If it fails:** look in the README, under "The one key", "Something went wrong". The most common one: `/jarvis` is unknown because Claude does not trust the folder yet. Then the folder has to move to a place of its own, see step 2.

Finish with how to use it: a new session for every match, `/jarvis` if they want the key, tell it both teams if live match facts are off, then ask. After a patch: "update Jarvislock", in this folder.

## Update

Nothing here touches `knowledge/me/`, where their profile and settings are.

1. If the key is running, let them send `/jarvis` to stop it.
2. Is there a `.git` folder? Then run `git pull`. If Git refuses because files were changed here, show them which ones with `git status --short` and ask. Never throw changes away on your own.
3. No `.git` folder: ask whether they changed anything outside `knowledge/me/`, such as a main hero of their own. If so, copy the whole folder first. Then do the download without Git from step 2 again, into the same folder.
4. **Check:** the "Last updated" line in `README.md` has a new date, or it was already the newest. Let them start a new session.

## Remove

Show them the whole list, then ask. Delete only what they say yes to.

1. Let them send `/jarvis` if the key is running, and take `-condebug` out of Deadlock's launch options in Steam.
2. The Jarvislock folder. Ask whether they want to keep `knowledge/me/`. Windows cannot delete a folder that a session has open, so let them close it and delete the folder themselves.
3. The speech model, 460 MB: `%USERPROFILE%\.cache\huggingface\hub\models--Systran--faster-whisper-small.en`. Only this one folder. The ones next to it belong to other programs.
4. If they chose an `Edge` voice: `%TEMP%\jarvislock-edge`.
5. The other parts of the key, 270 MB: `uv cache clean faster-whisper ctranslate2 av onnxruntime numpy`, then `uv cache prune`. Both only remove what uv can fetch again.
6. uv itself, only if it came with Jarvislock and they use it for nothing else: `uv cache clean`, then `winget uninstall --id astral-sh.uv -e`.
