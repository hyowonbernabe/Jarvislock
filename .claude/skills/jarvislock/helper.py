# /// script
# requires-python = "==3.12.*"
# dependencies = ["faster-whisper==1.2.1", "ctranslate2==4.9.4", "av==19.1.0"]
# ///
"""The one key. Tap: a small text box. Hold: talk. Press while it speaks: silence.

Started by the /jarvis command, talks to it in JSON lines: {"ask"|"status"|"facts"|"error"} out, {"say"} in.
Takes one key for itself, records only while that key is held, and never touches the game.
Settings: knowledge/me/helper.json, all optional: {"key": "F8", "mic": "part of a name", "voice": "...", "speed": 1}
"""
import ctypes, json, os, queue, re, subprocess, sys, tempfile, threading, time, tkinter as tk, wave, winreg
from ctypes import wintypes
from pathlib import Path

import live

user32, kernel32, winmm = ctypes.WinDLL("user32"), ctypes.WinDLL("kernel32", use_last_error=True), ctypes.WinDLL("winmm")
TAP = 0.3           # seconds: shorter is a tap, longer is talking
QUIET = 120         # loudest sample below this (of 32767) means the microphone gave nothing
settings_file = live.ROOT / "knowledge/me/helper.json"
SETTINGS = json.loads(settings_file.read_text("utf-8-sig")) if settings_file.exists() else {}
KEY = str(SETTINGS.get("key", "F8")).upper()
FIRST = ("My match has started. Read what you need about these heroes now, so later answers are quick. "
         "Then tell me in one sentence who on their team is the biggest problem for me.")
screen = queue.Queue()      # work for the window thread
lock = threading.Lock()


def send(**message):
    with lock:
        print(json.dumps(message), flush=True)


def status(text, seconds=0):
    send(status=text)
    screen.put(("show", text, seconds))


def trouble(text):
    send(error=text)
    screen.put(("show", text, 12))


def key_code(name):
    """F1 to F24, or a Windows key number such as 0xDC for any other key."""
    m = re.fullmatch(r"F(\d+)", name)
    return 0x6F + int(m[1]) if m else int(name, 0)


def plain(text):
    """What a voice should read: no markdown, links or table lines."""
    text = re.sub(r"```[\s\S]*?```|^[ \t]*\|.*$", " ", text, flags=re.M)
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
    return re.sub(r"\s+", " ", re.sub(r"^\s*(?:[-*#>]+|\d+\.)\s+|[*_`#]", "", text, flags=re.M)).strip()


class Voice:
    """Windows' own voice in one PowerShell process that stays open, so answers start at once."""
    SCRIPT = ("[Console]::InputEncoding=[Text.Encoding]::UTF8; Add-Type -AssemblyName System.Speech;"
              "$s=New-Object System.Speech.Synthesis.SpeechSynthesizer; $s.Rate=[int]$env:JL_SPEED;"
              "$s.SelectVoiceByHints('NotSet','NotSet',0,'en-US'); if($env:JL_VOICE){$s.SelectVoice($env:JL_VOICE)};"
              "if($env:JL_WAV){$s.SetOutputToWaveFile($env:JL_WAV)};"
              "while($null -ne ($l=[Console]::In.ReadLine())){if($l -eq '?'){[Console]::Out.WriteLine($p -and -not $p.IsCompleted); continue};"
              " $s.SpeakAsyncCancelAll(); $p=if($l){$s.SpeakAsync($l)}};"
              "$s.SpeakAsyncCancelAll(); $s.Dispose()")

    def __init__(self):
        env = os.environ | {"JL_SPEED": str(SETTINGS.get("speed", 1)), "JL_VOICE": SETTINGS.get("voice", "")}
        self.process = subprocess.Popen(["powershell", "-NoProfile", "-Command", self.SCRIPT], env=env, encoding="utf8",
                                        stdin=subprocess.PIPE, stdout=subprocess.PIPE, creationflags=0x08000000)

    def say(self, line):
        self.process.stdin.write(line + "\n")
        self.process.stdin.flush()

    def stop(self):
        """True if it was speaking."""
        try:
            self.say("?")
            speaking = self.process.stdout.readline().strip() == "True"
            self.say("")
        except OSError:         # the voice is gone, the text on screen still works
            return False
        return speaking


class Microphone:
    """Records through Windows' own recorder. Open and close on the thread that reads the key."""
    def __init__(self):
        self.names = []
        for i in range(winmm.waveInGetNumDevs()):
            caps = ctypes.create_unicode_buffer(64)
            winmm.waveInGetDevCapsW(i, caps, 80)
            self.names.append(ctypes.wstring_at(ctypes.addressof(caps) + 8))
        wanted = SETTINGS.get("mic", "").lower()
        self.number = next((i for i, n in enumerate(self.names) if wanted and wanted in n.lower()), None)

    def mci(self, command):
        if error := winmm.mciSendStringW(command, None, 0, None):
            text = ctypes.create_unicode_buffer(200)
            winmm.mciGetErrorStringW(error, text, 200)
            raise OSError(text.value)

    def start(self):
        winmm.mciSendStringW("close jl", None, 0, None)
        self.mci("open new type waveaudio alias jl")
        self.mci("set jl format tag pcm bitspersample 16 channels 1 samplespersec 16000 bytespersec 32000 alignment 2")
        if self.number is not None:
            self.mci(f"set jl input {self.number}")
        self.mci("record jl")

    def stop(self, keep):
        file = Path(tempfile.gettempdir()) / f"jarvislock-{time.time_ns()}.wav"
        self.mci("stop jl")
        if keep:
            self.mci(f'save jl "{file}"')
        self.mci("close jl")
        return file


class Ears:
    """Speech to text on this computer. Nothing you say leaves it, except the words in your question to Claude."""
    def __init__(self):
        from faster_whisper import WhisperModel
        make = lambda local: WhisperModel("small.en", device="cpu", compute_type="int8", cpu_threads=4, local_files_only=local)
        try:
            self.model = make(True)
        except Exception:       # first start on this computer
            status("Downloading the speech model once, about 480 MB")
            self.model = make(False)
        # Names it would otherwise mishear. The model reads about 220 tokens of them, so heroes come first.
        used = sorted(live.load("stats/items/haze.json")["items"], key=lambda i: -i["uses"])
        self.names = ", ".join([*live.HEROES.values(), *(i["item"] for i in used)])

    def text(self, file):
        import numpy as np
        with wave.open(str(file)) as w:
            sound = np.frombuffer(w.readframes(w.getnframes()), np.int16)
        if not len(sound) or abs(sound.astype(np.int32)).max() < QUIET:
            return None
        parts, _ = self.model.transcribe(sound.astype(np.float32) / 32768, language="en", beam_size=1, hotwords=self.names,
                                         vad_filter=True, condition_on_previous_text=False)
        return " ".join(p.text.strip() for p in parts if p.no_speech_prob < 0.8).strip()


class Window:
    """A note at the left edge that ignores the mouse, and the text box."""
    def __init__(self):
        front = user32.GetForegroundWindow()
        self.root = tk.Tk()
        self.root.withdraw()
        self.root.update()
        user32.SetForegroundWindow(front)       # a new program takes the keyboard once, so give it back
        self.note = self.top(0.85)
        self.label = tk.Label(self.note, fg="#f3ead6", bg="#14181d", font=("Segoe UI", 12), justify="left", wraplength=380, padx=14, pady=10)
        self.label.pack()
        self.box = self.top(0.95)
        self.entry = tk.Entry(self.box, width=60, font=("Segoe UI", 14), fg="#f3ead6", bg="#14181d", insertbackground="#f3ead6", relief="flat")
        self.entry.pack(padx=14, pady=(10, 2))
        tk.Label(self.box, text="Ask the coach. Enter sends, Escape closes.", fg="#9a9384", bg="#14181d", font=("Segoe UI", 10)).pack(padx=14, pady=(0, 8), anchor="w")
        self.entry.bind("<Return>", lambda _: self.close(True))
        self.entry.bind("<Escape>", lambda _: self.close(False))
        self.game, self.timer = None, None
        self.root.after(30, self.work)

    def top(self, alpha):
        w = tk.Toplevel(self.root, bg="#14181d", highlightthickness=1, highlightbackground="#c8963e", highlightcolor="#c8963e")
        w.withdraw()
        w.overrideredirect(True)
        w.attributes("-topmost", True, "-alpha", alpha)
        return w

    def show(self, text, seconds):
        if self.timer:
            self.root.after_cancel(self.timer)
            self.timer = None
        if not text:
            return self.note.withdraw()
        self.label.config(text=text)
        self.note.geometry(f"+20+{self.root.winfo_screenheight() // 3}")
        self.note.deiconify()
        self.note.update_idletasks()
        handle = int(self.note.wm_frame(), 16)
        # click through, not in the taskbar, never takes the keyboard from the game
        user32.SetWindowLongW(handle, -20, user32.GetWindowLongW(handle, -20) | 0x80000 | 0x20 | 0x80 | 0x8000000)
        if seconds:
            self.timer = self.root.after(int(seconds * 1000), self.note.withdraw)

    def type(self):
        if self.box.winfo_viewable():
            return self.close(False)
        self.game = user32.GetForegroundWindow()
        self.entry.delete(0, "end")
        self.box.update_idletasks()
        self.box.geometry(f"+{(self.root.winfo_screenwidth() - self.box.winfo_reqwidth()) // 2}+{self.root.winfo_screenheight() * 2 // 3}")
        self.box.deiconify()
        self.take_keyboard(5)

    def take_keyboard(self, tries):
        """Windows may refuse while the player presses other keys, so ask a few times."""
        handle = int(self.box.wm_frame(), 16)
        user32.SetForegroundWindow(handle)
        self.entry.focus_force()
        if tries and user32.GetForegroundWindow() != handle:
            self.root.after(60, lambda: self.box.state() == "normal" and self.take_keyboard(tries - 1))    # not once it is closed

    def close(self, send_it):
        text = self.entry.get().strip()
        self.box.withdraw()
        user32.SetForegroundWindow(self.game)
        if send_it and text:
            ask(text)

    def work(self):
        while not screen.empty():
            what, *rest = screen.get()
            {"show": self.show, "type": self.type, "quit": self.root.quit}[what](*rest)
        self.root.after(30, self.work)


def ask(text):
    screen.put(("show", f"You: {text}\nThinking...", 90))
    send(ask=text)


def watch_key(mic, voice, recordings):
    code = key_code(KEY)
    # Alone and together with Alt, Ctrl and Shift, which players hold down all the time
    if not [user32.RegisterHotKey(None, 1 + held, 0x4000 | held, code) for held in range(8)][0]:
        trouble(f"Another program already uses {KEY}. Put another key in knowledge/me/helper.json.")
        return screen.put(("quit",))
    message = wintypes.MSG()
    while user32.GetMessageW(ctypes.byref(message), None, 0, 0) > 0:
        if message.message != 0x0312:
            continue
        pressed, was_speaking, held, works = time.time(), voice.stop(), False, True
        try:
            mic.start()
        except OSError as error:        # a tap still opens the box
            works = False
            trouble(f"Microphone: {error}")
        while user32.GetAsyncKeyState(code) & 0x8000 and time.time() - pressed < 60:
            if not held and time.time() - pressed > TAP:
                held = True
                if works:
                    screen.put(("show", "Listening...", 0))
            time.sleep(0.01)
        try:
            if works and (file := mic.stop(held)) and held:
                screen.put(("show", "One moment...", 0))
                recordings.put(file)
        except OSError as error:
            trouble(f"Microphone: {error}")
        if not held:
            screen.put(("show", "", 0) if was_speaking else ("type",))


def understand(ears, mic, recordings):
    while True:
        file = recordings.get()
        try:
            if not ears:
                raise OSError("speech recognition did not start")
            text = ears.text(file)
        except Exception as error:
            status(f"Talking does not work: {error}. Tap to type instead.", 8)
            continue
        finally:
            file.unlink(missing_ok=True)
        if text:
            ask(text)
        elif text is None:
            status(f"Heard nothing. Microphones here: {', '.join(mic.names) or 'none'}. Pick one in knowledge/me/helper.json.", 10)
        else:
            status("Did not catch that. Try again.", 4)


def find_game():
    """My Steam id (compared on this computer only, never sent) and the places where Deadlock may write its log."""
    with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Valve\Steam") as steam, winreg.OpenKey(steam, "ActiveProcess") as now:
        me = 76561197960265728 + winreg.QueryValueEx(now, "ActiveUser")[0]
        libraries = Path(winreg.QueryValueEx(steam, "SteamPath")[0]) / "steamapps/libraryfolders.vdf"
    folders = re.findall(r'"path"\s+"([^"]+)"', libraries.read_text("utf8"))
    return me, [Path(f.replace("\\\\", "\\")) / "steamapps/common/Deadlock/game/citadel/console.log" for f in folders]


def follow_match():
    """Looks for a running match, then renews the facts every 20 seconds."""
    addresses, greeted, lookups, told = {}, set(), [], ""
    while True:
        try:
            me, logs = find_game()
            log = max((l for l in logs if l.exists()), key=lambda l: l.stat().st_mtime, default=None)
            match = live.running_match(log.read_text("utf8", "replace")) if log else None
            now = time.time()
            lookups = [t for t in lookups if now - t < 3600]        # the server allows six an hour, so wait longer each time
            if match and match not in addresses and len(lookups) < 5 and now - max(lookups, default=0) > 60 * len(lookups):
                lookups.append(now)
                addresses[match] = live.broadcast_url(match)
            broadcast = addresses.get(match)
            facts = live.snapshot(broadcast, me) if broadcast and live.is_live(broadcast) else None
            state = "Live match facts are on." if facts else "Match found, no live facts yet." if match else "No match running. The key works."
            everyone = facts and facts.count("\nEnemy: ") == (4 if "Street Brawl" in facts else 6)
            if everyone and match not in greeted:
                greeted.add(match)
                send(facts=facts)
                ask(FIRST)
        except Exception as error:      # no internet, server busy
            facts, state = None, f"No live match data right now ({type(error).__name__}). The coach still works."
        send(facts=facts or "", **({"status": state} if state != told else {}))     # old facts would mislead, so drop them
        told = state
        time.sleep(20)


def main():
    if os.name != "nt":
        sys.exit("The key works on Windows only.")
    try:
        key_code(KEY)
    except ValueError:
        return send(error=f"knowledge/me/helper.json: '{KEY}' is not a key. Use F1 to F24, or a Windows key number such as 0xDC.")
    # Only one at a time. The newest session wins: ask the older helper to end, then wait until it has.
    leave = kernel32.CreateEventW(None, False, False, "JarvisLockLeave")
    mutex = kernel32.CreateMutexW(None, True, "JarvisLockHelper")       # kept until this program ends
    if ctypes.get_last_error() == 183:
        kernel32.SetEvent(leave)
        kernel32.WaitForSingleObject(mutex, 8000)
    for old in Path(tempfile.gettempdir()).glob("jarvislock-*.wav"):       # left behind if the last run ended badly
        old.unlink(missing_ok=True)
    kernel32.SetPriorityClass(ctypes.c_void_p(-1), 0x4000)      # below normal, so the game goes first
    # Read Claude's lines from a copy of the input. While a thread waits on the real one, Windows blocks every library
    # that looks at it as it loads, and the speech model would never get ready.
    lines = os.fdopen(os.dup(0), encoding="utf8")
    os.dup2(os.open(os.devnull, os.O_RDONLY), 0)
    status("Starting...")
    window, voice, mic, recordings = Window(), Voice(), Microphone(), queue.Queue()

    def start():
        # The key works at once. What is said before the speech model is loaded waits in line.
        threading.Thread(target=watch_key, args=(mic, voice, recordings), daemon=True).start()
        ready = f"Ready. Tap {KEY} to type, hold it to talk."
        hint = ""
        try:
            if not any(l.exists() for l in find_game()[1]):
                hint = " Live match facts are off: add -condebug to Deadlock's launch options in Steam."
            threading.Thread(target=follow_match, daemon=True).start()
        except OSError:
            hint = " No Steam found here, so no live match facts."
        try:
            threading.Thread(target=understand, args=(Ears(), mic, recordings), daemon=True).start()
        except Exception as error:
            trouble(f"Speech recognition did not start: {error}")
            ready = f"Tap {KEY} to type. Talking does not work, speech recognition did not start."
            threading.Thread(target=understand, args=(None, mic, recordings), daemon=True).start()
        status(ready + hint, 12)

    def listen():
        for line in lines:
            text = json.loads(line).get("say", "")
            if text:
                text = plain(text)
                screen.put(("show", text, 5 + len(text) / 11))
                try:
                    voice.say(text)
                except OSError:         # the voice is gone, the text on screen still works
                    pass
        screen.put(("quit",))           # the session closed or /jarvis was typed again

    def replaced():
        kernel32.WaitForSingleObject(leave, -1)
        send(error="JarvisLock moved to another Claude session.")
        screen.put(("quit",))

    threading.Thread(target=replaced, daemon=True).start()
    threading.Thread(target=start, daemon=True).start()
    threading.Thread(target=listen, daemon=True).start()
    window.root.mainloop()
    try:
        voice.process.stdin.close()
    except OSError:
        pass
    os._exit(0)         # at once, also in the middle of a download, so a newer session gets the key


if __name__ == "__main__":
    main()
