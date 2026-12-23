# What the coach can use that already exists

Checked on 2026-12-24 with Claude Code 2.1.355 inside the Claude desktop app for Windows, on Windows 11.

**Short answer:** typing to the coach works today with no new code. Talking to it should too, through the desktop app's "Talk to Claude" button, but nobody has tried that behind a full screen game yet. Only a global key, a match panel and automatic match facts need something built.

## Verdict

| Need | What to use | Status | Confidence |
|---|---|---|---|
| Talk and hear answers | "Talk to Claude" voice call in the Code tab, opened on this folder | native, public beta | high that it exists and uses the open session; **needs the user to try it** behind a game |
| Global key: tap to type, hold to talk | Nothing in Claude does this on Windows. One helper script, connected by a small mod | small script + mod | high that nothing built in does it; medium for the script and mod, not tried |
| Turning speech into text for that key | First choice: Windows voice typing (Win+H) inside the script's box, no download. For true hold to talk: whisper.cpp, an extra download | native, or small script | medium, **needs the user to try it** |
| Spoken answers for that key | Windows' built in voices, played by the same script | small script | high |
| Cut an answer off | In a call, talk over it. With the script, press the key again | native, or small script | medium |
| Adding match facts to each question | A prompt hook (a Claude Code feature that adds text to every question) | native | high |
| Getting those match facts | Not a Claude feature. A public feed exists, but gave no facts when tested | open question | low |
| Match panel | A pane drawn by a mod. A full screen game hides it unless there is a second screen | mod | high |
| One conversation per match | New session, or `/clear` | native | high |
| Lasting player profile | A file in `knowledge/me/` | native | high |
| Phone as second screen | Remote Control: read and type into the same session | native | high |
| Phone as microphone and speaker | Phone keyboard dictation as the microphone. Spoken answers on the phone are unproven | native in part | **needs the user to try it** |
| Fast answers | Short `CLAUDE.md`, hero files read once at match start, one model all match | native | medium, speed not measured |
| Refresh after a patch | Maintainer runs `tools/refresh.py`. Players download the new version | native | high |
| Install by strangers | Download the folder, open it in the Code tab, trust it | native | high |

"Mod" means a small add-on that runs inside Claude Code. "Native" means no code from us.

## Recommended setup, least custom code first

**Step 1. No code.**

1. Open the project folder in the Code tab of the Claude desktop app.
2. Start a new session for each match. Pick the model before the match and leave it alone.
3. Say or type your hero and both teams. Claude reads the matching files once.
4. Press **Talk to Claude** and play. Talk over an answer to stop it.
5. The call listens all the time, so Claude also hears you talk to your team. A headset mute switch may work as push to talk (test 3).

**Step 2. Still no code: a phone or second screen.** Type `/remote-control` in the session, then open the same session in the Claude app on the phone.

**Step 3. Settings only.** Put a prompt hook in the project's `.claude/settings.json` once there are match facts to add. It runs a command and gives its output to Claude with every question.

**Step 4. The one custom piece.** The global key needs this, even if every voice call test passes: a call has no key, no text box and no hold to talk. The tests decide how urgent it is and how much it must do.

- One Windows script (PowerShell comes with Windows 11). It watches one key, shows a small box on top of the game, and speaks answers. Start with tap only, and use Win+H in the box to talk. Add hold to talk after that.
- One small mod that starts the script, passes its text to the open session, and hands finished answers back to be spoken. It can put the match facts straight into the text it sends, so it does not depend on the hook in step 3.
- This route comes from reading the documentation and type files. It has not been run.

## Need by need

### 1. One global key

| Option | Tap to type | Hold to talk | Why or why not |
|---|---|---|---|
| Script + mod | yes | yes | Same session, and Claude stays in the background. Typing in the box takes the keyboard from the game for a moment. Needs building |
| Script's box + Win+H | yes | no | Least code for talking: Windows types what you say into the box. The box has the keyboard while you talk |
| Quick Entry, Ctrl+Alt+Space | yes | no | Built for normal chats, and brings the Claude window to the front after sending |
| Global dictation in the desktop app | no | Mac only | The Windows app reports it as unavailable |
| `/voice` dictation ([docs](https://code.claude.com/docs/en/voice-dictation)) | no | yes | Only while Claude's text box has focus |
| Windows voice typing (Win+H) alone | no | no | Types into the window that has focus, which is the game |
| PowerToys | no | no | Its [Keyboard Manager](https://learn.microsoft.com/en-us/windows/powertoys/keyboard-manager) can start a program from a shortcut, but no hold and release action was found, and it cannot reach the session. One more install |
| Web page installed as a Windows app from Claude | yes | no | Sees key presses but not releases. Needs three keys, such as Ctrl+Shift+J. Each stranger needs their own copy |
| Mod hotkeys | no | no | Work only while Claude has focus |

How the script reaches the same conversation: a mod can start a program and keep it open (`$.process.open`), then send its text as the player's own words (`$.prompt.submit` with `asUser: true`). This comes from the type file shipped with Claude Code ([public copy](https://github.com/anthropics/claude-code/blob/main/mods/types/claude-code.d.ts)). Three rules to design around:

- A question sent while Claude is still answering waits its turn.
- If the player stops Claude mid answer, the mod's questions are refused until the player types something. So the key must stop the **voice** only, never the answer itself.
- The script ends when the session ends.

Other ways in, and why they lose:

- [Channels](https://code.claude.com/docs/en/channels): research preview. Our own channel would need a developer flag at every start.
- [Messages between sessions](https://code.claude.com/docs/en/cross-session-messaging): arrive as "another session", not as the player.
- [`claude -p`](https://code.claude.com/docs/en/headless): starts Claude again for every question and needs a separate sign in to the command line version.

**Speech to text, tested.** Four typical questions, spoken by a computer voice into a file (no microphone), then read by Windows' offline recogniser in under 0.4 seconds each:

| Said | Heard |
|---|---|
| What should I buy next against Seven and Haze? | What should I buy next against seven N. Hayes |
| They have a Mo and Krill and a Lady Geist, do I need Knockdown? | They have a demo in cruel and a Lady Geist do I need not be a |
| I have six thousand souls, is Echo Shard worth it? | I have 6000 souls is echo shard worth it |
| How do I beat Infernus in lane? | How do I begin furnace in lane |

One in four was right. Giving it our hero and item names did not fix it: two came back empty, one was right, one was still garbled. A real voice may do better or worse.

So, in this order: try Win+H in the box (test 7). If it gets the names right, no speech engine is needed. If true hold to talk matters, whisper.cpp is expected to be better than the offline recogniser, but was not tested here.

### 2. Spoken answers

- **Voice call:** Claude speaks, and you can talk over it. [Desktop docs](https://code.claude.com/docs/en/desktop#talk-to-claude-in-a-voice-call), [voice help article](https://support.claude.com/en/articles/11101966-using-voice-mode).
- **`$.audio.speak` does not work on Windows.** The installed program contains only two ways to speak: the Mac `say` command, and a web browser's voice for mods running in a web page. On anything else it fails with "no speech synthesizer". This comes from inspecting the program, not from running a mod.
- **Windows' own voice works.** Tested silently: two English voices are present, starting took about 0.2 seconds, and stopping mid sentence worked.
- The finished answer is available to a mod (`turn.complete`, field `answer`) and to a settings hook ([`Stop`](https://code.claude.com/docs/en/hooks#stop), field `last_assistant_message`). A `Stop` hook alone could read answers aloud without a mod, but has no key to stop it.

### 3. The voice call behind a game

**Project files: yes.** The docs say the call "passes your requests to the session", and the session is the one with this folder's `CLAUDE.md` and files. Reading files in the folder needs no permission click. Other actions can, and those must be answered on screen.

**Still working while the game covers it: probably, not proven.**

- In the app's code for Code tab calls, being hidden is recorded, but nothing was found that hangs up because of it.
- Calls can end for other reasons, including a long silence, and the app also reacts to a microphone that sends no sound. The time limits were not found. A match has long silences.
- No global key was found to start, mute or end a call.
- The button reaches accounts gradually, so some players may not have it.
- Calls count toward the plan's usage limits.

### 4. Match facts

**Adding them is easy.** A [`UserPromptSubmit` hook](https://code.claude.com/docs/en/hooks#userpromptsubmit) adds whatever a command prints. It has 30 seconds, so it should read a ready file, not fetch from the internet. A mod can do the same.

**Getting them is the real problem.** Claude has no view into the game. The best lead is the public [deadlock-api.com](https://api.deadlock-api.com/openapi.json), already used by `tools/refresh.py`. It documents a live feed for a match number, and its data list includes hero, level, souls, kills, deaths, assists and items. In a short test on public matches it gave **no facts**: some answered "table not found", others said the broadcast had not started, 14 and 27 minutes after the match began. The first error may be a mistake in our question, so the feed is unproven, not ruled out. Open points:

- whether it works for the player's own match, and how to find that match number
- how far behind the game it runs
- without a key it allows 6 new matches an hour
- fairness: the feed may hold more than the player can see. Use only what the in game scoreboard shows

Until then, the player says the facts out loud. `CLAUDE.md` already tells Claude to remember them.

### 5. Match panel

| Option | Verdict |
|---|---|
| Mod pane beside the chat | Best with a second screen. Not visible behind the game, and not shown on the phone |
| Small window drawn by the helper script | Best with one screen. Reuses the script |
| Web page installed as a Windows app | Can float on top, but every stranger must publish their own copy |
| Status line ([docs](https://code.claude.com/docs/en/statusline)) | One line of text inside Claude. Hidden behind the game |

### 6. One conversation per match, and a profile

- Start a new session, or type `/clear`, for each match. Old ones stay in the [session list](https://code.claude.com/docs/en/sessions).
- Keep the profile as a plain file in `knowledge/me/`. Claude can update it after a match when asked. The project is already set up so personal files there are not uploaded.

### 7. Speed and the large knowledge folder

- **Keep `CLAUDE.md` short.** It loads every time. The docs suggest [under 200 lines](https://code.claude.com/docs/en/memory). Ours is well below.
- **Do not import the knowledge files into it.** Imports load everything at the start.
- **Read the match's files once, at the start.** They stay in the conversation, and Claude reuses what it has already processed ([prompt caching](https://code.claude.com/docs/en/prompt-caching)). On a subscription that lasts an hour between questions.
- **Do not change model or effort mid match.** That usually makes Claude process the whole conversation again.
- **Model:** start with Sonnet at low or medium effort. The [model list](https://platform.claude.com/docs/en/about-claude/models/overview) rates Sonnet 5.6 "fast", Haiku 5.5 "fastest" and Opus 5.6 "moderate". Nobody has timed them on this project yet.
- **Skills** suit occasional jobs such as "start match" or "refresh data".
- **Subagents** (helper Claudes) suit the refresh. They are wrong for live questions: they start without the conversation.
- **Output styles** could hold the speaking rules, but `CLAUDE.md` already does.
- **Fast mode** costs extra on subscriptions. Do not rely on it.

### 8. Phone

- [Remote Control](https://code.claude.com/docs/en/remote-control) shows the same session on the phone while it keeps running on the PC with the project files. It needs a paid plan, and the PC must stay on.
- The phone keyboard's microphone button turns speech into text, so the phone can be the microphone without touching the game.
- Voice calls on the phone are documented for [cloud sessions](https://code.claude.com/docs/en/mobile). For a session on your own PC the docs do not say.

### 9. Refresh after patches

- The maintainer runs `python tools/refresh.py --fresh`, following the note at the top of that file.
- A [scheduled task](https://code.claude.com/docs/en/desktop-scheduled-tasks) can run it, but only while the app is open. Each person creates it on their own PC, so it does not come with the download. A session start hook could warn when the data is old.

### 10. Install by strangers

- **Now:** download the folder, open it in the Code tab, accept the trust question. `CLAUDE.md` does the rest.
- **Later, with a mod:** put it in `.claude/skills/<name>/` in this project. The docs say such an add-on [loads after the folder is trusted](https://code.claude.com/docs/en/plugins/loading#plugins-shared-through-a-repository), with no separate install. The folder opened must be the top one. Not tried with a mod yet.
- **Alternative:** a [marketplace](https://code.claude.com/docs/en/plugins/host-marketplace), a list people install add-ons from. Two more commands for the player, but it brings updates.

### Community projects checked

Licence and last change as shown on GitHub.

| Project | Licence | Last change | Fit |
|---|---|---|---|
| [Handy](https://github.com/cjpais/Handy) | MIT | 2026-12-22 | Good offline push to talk for Windows. Pastes into the focused window, so it needs the script's box open. One install |
| [whisper.cpp](https://github.com/ggml-org/whisper.cpp) | MIT | 2026-12-11 | Speech to text engine our script could call |
| [VoiceMode](https://github.com/mbailey/voicemode) | MIT | 2026-12-22 | Two way voice for Claude Code. Several installs, no global key found |
| [open-voice](https://github.com/AfterRealm/open-voice) | MIT | 2026-10-09 | Hold to talk on Windows, but only into a focused Claude window |
| [claude-voice](https://github.com/adjit/claude-voice) | MIT | 2026-03-08 | Reads answers aloud on Windows. Useful example |
| [claude-stt](https://github.com/jarrodwatts/claude-stt) | MIT | 2026-03-13 | Archived |
| [mcp-voice-hooks](https://github.com/johnmatthewtennant/mcp-voice-hooks) | none stated | 2026-07-31 | No licence, so do not copy code |
| [AutoHotkey](https://www.autohotkey.com) | GPL-2.0 | 2026-12-21 | Makes the key part easy, but is one more install |

None of them does all three on Windows: a global hold key, the same session without focus, and spoken answers.

## Tests only the user can do

Each takes about a minute, except the silence test. Tests 1 to 3 decide how urgent step 4 is, and test 7 decides whether it needs its own speech engine. The global key needs step 4 either way.

1. **Is the button there?** Open this folder in the Code tab, start a new session, and look for the icon with five vertical bars in the prompt box.
2. **Does it know the project, and survive the game?** First set the session's mode menu to **Manual**, so you see the same permission questions a new player would. Start a call. Ask: "What exactly does Echo Shard cost?" (6,400 souls in our files) and note whether a permission question appears on screen. Ask: "What does your project file say to do first when I ask what to buy?" It should say: give three item names. Cover Claude completely with the game in borderless window for 90 seconds, then ask again. If it fails, leave a strip of Claude visible or use a second screen, and repeat.
3. **Does silence end it?** During a practice match, say nothing for 10 minutes, then ask something. Repeat with the headset muted, if it has a mute switch.
4. **Can you cut it off?** Ask for a long answer, then talk over it.
5. **Are questions passed on as normal prompts?** After a call, check that your spoken questions show in the session. Match facts depend on this.
6. **Phone.** Type `/remote-control`, open the session on the phone, and look for the same five bar icon. If it is missing, use the keyboard's microphone button and send a question.
7. **Does Windows understand you?** Open Notepad, press Win+H, and say the four test questions above. If the names come out right, the script needs no speech engine.
8. **Quick Entry.** With the game in front, press Ctrl+Alt+Space and send a line. Expected: Claude jumps in front of the game.

## What not to build

- A separate chat app or our own connection to Claude. The Code tab is the app.
- Our own speech recogniser or voice.
- Anything that reads the game's memory or draws inside the game. Anti cheat risk. A key listener and an ordinary window are enough.
- A custom channel server.
- Spoken answers through `$.audio.speak` on Windows.
- A new `claude -p` run, or a subagent, for every question.
- A key based on Quick Entry.
- Anything on Dispatch. The [desktop docs](https://code.claude.com/docs/en/desktop) say it is retired.
- A speech engine for the helper script, before test 7 is done.
