# How the one key is built, and why

For people who want to change it. Players only need [the README](../README.md#the-one-key). Checked on 24 December 2026 with Claude Code 2.1.355 on Windows 11.

## The rule

Use what Claude Code, Windows or Valve already offer. Write code only for what is missing.

| Need | What does it | Ours? |
|---|---|---|
| Thinking, reading the notes, remembering the match | The Claude Code session itself | no |
| Coaching rules | `CLAUDE.md` | text only |
| One key while the game is in front | Windows' global hotkeys. Claude Code has none on Windows that reaches an open session | `helper.py` |
| Typing over the game | A small ordinary window. It gives the keyboard back to the game afterwards | `helper.py` |
| Microphone | Windows' own sound input, on from a tap until you go silent | `helper.py` |
| Noticing that you went silent | The speech detector inside faster-whisper. It knows speech from keyboard noise, loudness alone does not | library |
| Speech to text | [faster-whisper](https://github.com/SYSTRAN/faster-whisper), on this computer, with hero and item names as hints | library |
| Spoken answers | Windows' built in voices, or the natural ones of Microsoft Edge if you choose one. Edge runs without a window and is told what to say through a page that only this computer can open | `helper.py` |
| Getting text into the session and answers out | A Claude Code hooks module | `hooks/register.tsx` |
| Match facts | Valve's public broadcast through [deadlock-api.com](https://deadlock-api.com) | `live.py` |

Everything lives in `.claude/skills/jarvislock/`. Claude Code loads an add-on from there by itself once you trust the folder ([docs](https://code.claude.com/docs/en/plugins/loading#plugins-shared-through-a-repository)). Until somebody sends `/jarvis`, it only adds that command. The helper, the key and the microphone stay off.

## How a question travels

1. The helper hears the key and gets text, typed or spoken.
2. It prints one line of JSON. The hooks module reads it and submits the text to the open session as if you had typed it.
3. With every question, the module adds the newest match facts under "Match right now".
4. Claude answers. The module hands the finished answer back, and the helper reads it aloud. Only questions asked with the key are read aloud.

## How it finds your match

With `-condebug`, Deadlock writes a text log. It names the match number when a match starts. The helper asks deadlock-api.com once for the address of that match's broadcast, then reads the scoreboard from it every 20 seconds. When the match ends or the broadcast stops, the facts are dropped, so old ones never pass as current.

- The broadcast starts a little after the match does, and some matches never get one.
- Facts are about half a minute old.
- Without a key the server allows 6 new matches an hour, so the address is fetched once per match.
- Only what the scoreboard shows is passed on. Unspent souls are private in the game, so they are passed on for the player alone.

## Tried and rejected

- **Claude's "Talk to Claude" voice call.** It is good, but it stays on until you end the call, hears you talk to your team, and has no key. It stays an option for people who like it.
- **Claude Code's own dictation (`/voice`).** It works in the terminal and in VS Code, only while that window is in front, and an add-on cannot start it.
- **Claude's own voice for the answers.** Only the voice call has it. An add-on can only use the voices of the system.
- **A speech model on this computer, such as Kokoro.** Natural, but a large download that would work next to the game.
- **Windows voice typing (Win+H).** No download, but it types into the window in front, which is the game.
- **Overwolf.** A second program to install, and a sign-up fee for developers.
- **Reading the screen.** Slow, and wrong whenever the scoreboard is closed.
- **Reading the game's memory.** Never. That is what cheats do.

## Test it without a match

```bash
python .claude/skills/jarvislock/live.py <match id>
```

This prints the facts of any running match. The numbers of public matches running now are at <https://api.deadlock-api.com/v1/matches/active>, field `match_id`.

```bash
uv run --script .claude/skills/jarvislock/test_helper.py
```

This checks when a recording ends and what a tap, a second tap and holding the key do. It uses no key and no microphone.
