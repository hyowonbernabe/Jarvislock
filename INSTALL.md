# Set up Jarvislock

For the Claude that was asked to set up, update or remove Jarvislock. If you are a person, the steps by hand are in the [README](README.md#set-it-up-by-hand).

## How to work

- The person may never have used a terminal. Plain words, one step at a time, one question at a time.
- Look first, then do only what is missing. Everything here can be started again. Where a check already passes, go on to the next step.
- Before you download or install anything, say what it is, where it comes from and how big it is, then wait for a yes.
- Nothing here needs administrator rights, with one exception: Microsoft's runtime in step 3, if it is missing. If Windows asks for them anywhere else, tell the person to say no, and stop.
- Never change Claude's permission settings, and never tell the person to loosen them. If something is blocked, give them the command to run themselves.
- Never change anything in the folders of Steam or Deadlock. Settings there are for the person to change.
- Do not ask for names, email addresses, account names or passwords. Nothing they tell you here is sent to the makers of Jarvislock.

## 1. Look first

This has to run on the person's own computer. If this session runs in the cloud, over SSH or in WSL, stop and tell them to start a **Local** one.

Find out which system this is. Then ask whether Jarvislock was set up here before, and where. Look in the folder they name, one folder deeper, and in the one suggested in step 2 for a `CLAUDE.md` that begins with `# Jarvislock`. If it is there, do not make a second copy: do [Update](#update) there, then go on with step 3.

## 2. Download it

It is about 8 MB, from GitHub. Ask where. Suggest `C:\Jarvislock` on Windows and `~/Jarvislock` on Mac and Linux. It needs a folder of its own that does not exist yet or is empty, and not in OneDrive or a folder for temporary files. On Windows also **not inside this session's folder or any other folder they use with Claude**: inside a folder that Claude already trusts, it may not ask about the new one, and then the key never loads.

With Git, and with the folder they chose at the end:

```bash
git clone https://github.com/hyowonbernabe/Jarvislock.git "C:/Jarvislock"
```

Without Git, do not install it. On Windows, in PowerShell, with their folder in the first line:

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

If you read this page on the web, read it again from the folder now. Tools that fetch pages can leave parts out.

## 3. The key, on Windows only

| | Windows 10 or 11 | Mac, Linux |
|---|---|---|
| Ask in Claude Code, three items and why | yes | yes |
| The one key: talk or type over the game, spoken answers, live match facts | yes | no |

On Mac and Linux, do not offer the key: say that it is for Windows, and go to step 5. On Windows, look what is there already. This changes nothing:

```powershell
foreach ($p in 'winget', 'uv') { "$p $([bool](Get-Command $p -ErrorAction SilentlyContinue))" }
"runtime $(Test-Path "$env:SystemRoot\System32\msvcp140.dll")"
```

Ask whether they want the key, and say what it would download, without the parts that are there already. No? Then the add-on behind it does nothing. If they do not want to have it at all, offer to delete `.claude/skills/jarvislock` in the new folder, the coach works without it. Go to step 5.

| What | From | Download |
|---|---|---|
| uv, a small free tool that fetches the other parts | winget, Microsoft's installer | 16 MB |
| Speech recognition, and Python if it is missing | Hugging Face, PyPI, GitHub | about 600 MB, 750 MB on disk. Once, at the first `/jarvis` |

**The version.** The key needs Claude Code 2.1.336 or newer. Let them type `/status` to see theirs. Do not go by `claude --version`: the app and the terminal can have different ones. If it is older, in the app: press `Alt`, then **Help > Check for Updates…**. In a terminal: `claude update`. It counts from the next start of Claude, which comes in step 7.

**The runtime.** If `runtime` is `False`, say this before you install: speech recognition needs Microsoft's Visual C++ runtime, winget installs it together with uv, and Windows asks for administrator rights for it (19 MB). Most gaming computers have it already. If they do not want that, add `--skip-dependencies`. Typing with the key and spoken answers then still work, talking does not. If only the runtime is missing, or there is no winget, they can get it from [Microsoft](https://learn.microsoft.com/en-us/cpp/windows/latest-supported-vc-redist) themselves.

**uv.** Is it there? Go to step 4. If not, ask for a yes to installing it. Wanting the key is not that yet:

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
- There is no `winget`: ask again, for [uv's own installer](https://docs.astral.sh/uv/getting-started/installation/). It has the same size, needs no administrator, and comes from astral.sh. Let them run it.

## 4. The key and the voice

Two questions, one after the other. If they take both defaults, there is nothing to write.

1. **Which key?** Default `F8`. While Jarvislock runs, no other program sees that key, the game included, so it must be one they do not use, not in chat either. `F9`, `Caps Lock` or a combination such as `Ctrl+Shift+F` work too. With a combination, the game still sees `Ctrl` and `Shift` and does with them what it always does. On many laptops the F keys need `Fn`.
2. **Which voice?** The default is Windows' own. It sounds like a robot, and everything stays on the computer. `Edge Ava` sounds natural, but needs internet, and the text of every spoken answer goes to Microsoft to be turned into sound. Say that before they choose.

Write what they chose to `knowledge/me/helper.json` in the Jarvislock folder:

```json
{ "key": "F8", "voice": "Edge Ava" }
```

If the file exists, change only these two entries and keep the rest: the program saves its own there. It reads the file when it starts, so a running one has to be stopped and started with `/jarvis`. Everything else that can go in there is in the README, under "Change the key, the microphone or the voice".

## 5. Who the coach talks to

Three questions, one after the other. "I don't know" and "skip" are fine answers.

1. Which heroes do you play, most played first?
2. How do you like to play them? For example close or from far away, fighting early or farming first.
3. Should the coach keep it short, or explain its reasons?

Write it to `knowledge/me/profile.md`, in the shape of `knowledge/me/profile.example.md`, with only what they said. If the file exists, leave it and ask what to change. It stays on their computer. Their builds help the coach most, but need the game open: tell them they can say "set up my profile" in the Jarvislock folder later.

## 6. Two settings only they can change

Only for the key, and only on the computer with Deadlock. Without the key, go to step 7. Wait after each one.

1. **Borderless window.** In Deadlock's video settings. Windows cannot show anything over a true full screen game.
2. **Live match facts, if they want them.** With these, the coach knows both teams, everyone's items and their souls by itself. In Steam, right-click Deadlock, choose **Properties**, and on the **General** tab look at **Launch Options**. Add `-condebug` at the end, with a space in front, and keep everything that is already there. Then restart Deadlock. The game now writes a plain text log, Jarvislock reads the number of the match from it, and asks [deadlock-api.com](https://deadlock-api.com) for that match. It sends nothing about the player.

## 7. Open the folder

This session cannot become the coach. It needs a new one in the new folder. Give them these steps in one message, with their folder in it, and tell them to save or photograph it first: closing Claude hides it.

1. Was uv or Claude itself installed or updated just now? Then close Claude first. In the app: completely, also the icon next to the clock. In a terminal: open a new window.
2. In the app: **Code** tab, new session, **Local**, then the folder control, **Open folder…**, and pick the Jarvislock folder. In a terminal: `cd` to that folder, then `claude`.
3. Claude may ask whether they trust the folder. Say honestly what a yes means: it loads the small add-on behind the key, and an add-on can do anything on the computer that they can. This one only adds the command `/jarvis` until they use it, and its code is in `.claude/skills/jarvislock/`.
4. Paste this there. Without the key, on Mac and Linux too, give them `I do not want the key.` as the second sentence:

```text
Continue with INSTALL.md from step 8. I want the key.
```

## 8. Try it

You are now in the new session, in the Jarvislock folder. Read "How to work" at the top first. It still counts.

1. **One question.** Let them send: `I'm Haze with 12,000 souls against Seven and Dynamo. What do I buy?` Answer it as the coach, by the rules in `CLAUDE.md`. **Check:** three item names come first, then a short reason. Without the key, go to the last line of this step.
2. **The key.** Say once more that the first start downloads about 600 MB and takes a few minutes, unless it was done before. Then let them send `/jarvis`. You cannot do that for them. The Jarvislock panel in Claude says that it is downloading, and later a small status at the top right of the screen. **Check:** that status says **Ready**.
3. **Talk.** They tap the key, ask something, go silent, and hear the answer. Holding the key opens a text box. With a combination such as `Ctrl+Shift+F`, they hold `Ctrl` and `Shift` and tap or hold only the last key.
4. **Stop.** They send `/jarvis` again.

**If it fails:**

- `/jarvis` is unknown: Claude does not trust the folder. Did they say no? Then open it again and say yes. Were they never asked? Then it is inside a folder that Claude trusts already. Move it to a place of its own, see step 2. Neither? Then their Claude is too old, see step 3.
- Anything else: the README, under "The one key", "Something went wrong".

Finish with how to use it: a new session for every match, `/jarvis` if they want the key, tell it both teams if live match facts are off, then ask. After a patch: "update Jarvislock", in this folder.

## Update

Work in the folder they have, wherever it is. Nothing here touches `knowledge/me/`, where their profile and settings are.

1. If the key is running, let them send `/jarvis` to stop it.
2. Is `.claude/skills/jarvislock` missing? Then they did not want the key. An update can bring it back, so delete it again at the end.
3. Is there a `.git` folder? Then run `git pull`. If Git refuses because files were changed here, show them which ones with `git status --short` and ask. Never throw changes away on your own.
4. No `.git` folder: ask whether they changed anything outside `knowledge/me/`, such as a main hero of their own. If so, copy the whole folder first. Then ask for a yes to about 8 MB and do the download without Git from step 2 again, with their folder in the first line. This time it is meant to write over the old files.
5. **Check:** the "Last updated" line in `README.md` has a new date, or it was already the newest. Let them start a new session.

## Remove

Show them the whole list, then ask. Delete only what they say yes to.

1. Ask them to send `/jarvis` if the key is running, and to take `-condebug` out of Deadlock's launch options in Steam themselves.
2. The speech model, 460 MB: `%USERPROFILE%\.cache\huggingface\hub\models--Systran--faster-whisper-small.en`. Only this one folder. The ones next to it belong to other programs.
3. If they chose an `Edge` voice: `%TEMP%\jarvislock-edge`.
4. The other parts of the key, 270 MB: `uv cache clean faster-whisper ctranslate2 av onnxruntime numpy`, then `uv cache prune`. Both only remove what uv can fetch again.
5. uv itself, only if it came with Jarvislock and they use it for nothing else: `uv cache clean`, `uv python uninstall 3.12`, then `winget uninstall --id astral-sh.uv -e`. If it came with its own installer, [uv says how](https://docs.astral.sh/uv/getting-started/installation/#uninstallation).
6. The Jarvislock folder, last. Ask whether they want to keep `knowledge/me/`, and copy it to a place they choose first. Windows cannot delete a folder that a session has open, so they close this session and delete the folder themselves.
