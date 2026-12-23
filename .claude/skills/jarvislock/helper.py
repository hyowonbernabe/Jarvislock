# /// script
# requires-python = "==3.12.*"
# dependencies = ["faster-whisper==1.2.1", "ctranslate2==4.9.4", "av==19.1.0"]
# ///
"""The one key. Tap: a small text box. Hold: talk. Press while it speaks: silence.

Started by the /jarvis command, talks to it in JSON lines: {"ask"|"status"|"facts"|"error"} out, {"say"} in.
Watches one key, records only while that key is held, and never touches the game.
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
SETTINGS = json.loads(settings_file.read_text("utf8")) if settings_file.exists() else {}
KEY = SETTINGS.get("key", "F8").upper()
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


def key_code(name):
    """F1 to F24, a letter, a digit, or a number such as 0xDC for any other key."""
    if m := re.fullmatch(r"F(\d+)", name):
        return 0x6F + int(m[1])
    return ord(name) if len(name) == 1 and name.isalnum() else int(name, 0)


def plain(text):
    """What a voice should read: no markdown, links or table lines."""
    text = re.sub(r"```.*?```|^\s*\|.*$", " ", text, flags=re.S | re.M)
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
    return re.sub(r"\s+", " ", re.sub(r"^\s*(?:[-*#>]+|\d+\.)\s+|[*_`#]", "", text, flags=re.M)).strip()


class Voice:
    """Windows' own voice in one PowerShell process that stays open, so answers start at once."""
    SCRIPT = ("[Console]::InputEncoding=[Text.Encoding]::UTF8; Add-Type -AssemblyName System.Speech;"
              "$s=New-Object System.Speech.Synthesis.SpeechSynthesizer; $s.Rate=[int]$env:JL_SPEED;"
              "if($env:JL_VOICE){$s.SelectVoice($env:JL_VOICE)}; if($env:JL_WAV){$s.SetOutputToWaveFile($env:JL_WAV)};"
              "while($null -ne ($l=[Console]::In.ReadLine())){$s.SpeakAsyncCancelAll(); if($l){[void]$s.SpeakAsync($l)}};"
              "$s.SpeakAsyncCancelAll(); $s.Dispose()")

    def __init__(self):
        env = os.environ | {"JL_SPEED": str(SETTINGS.get("speed", 1)), "JL_VOICE": SETTINGS.get("voice", "")}
        self.process = subprocess.Popen(["powershell", "-NoProfile", "-Command", self.SCRIPT], env=env, encoding="utf8",
                                        stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, creationflags=0x08000000)
        self.until = 0

    def say(self, text):
        self.process.stdin.write(plain(text) + "\n")
        self.process.stdin.flush()
        self.until = time.time() + 1 + len(text) / (15 * 1.1 ** SETTINGS.get("speed", 1))   # measured: 16 letters a second at speed 1

    def stop(self):
        """True if it was speaking."""
        speaking, self.until = time.time() < self.until, 0
        if speaking:
            self.process.stdin.write("\n")
            self.process.stdin.flush()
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
        self.file = Path(tempfile.gettempdir()) / f"jarvislock-{os.getpid()}.wav"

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
        self.mci("stop jl")
        if keep:
            self.mci(f'save jl "{self.file}"')
        self.mci("close jl")
        return self.file if keep else None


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
        file.unlink()
        if not len(sound) or abs(sound.astype(np.int32)).max() < QUIET:
            return None
        parts, _ = self.model.transcribe(sound.astype(np.float32) / 32768, language="en", beam_size=1, hotwords=self.names,
                                         vad_filter=True, condition_on_previous_text=False)
        return " ".join(p.text.strip() for p in parts if p.no_speech_prob < 0.8).strip()


class Window:
    """A note at the left edge that ignores the mouse, and the text box."""
    def __init__(self):
        self.root = tk.Tk()
        self.root.withdraw()
        self.note = self.top(0.85)
        self.label = tk.Label(self.note, fg="#f3ead6", bg="#14181d", font=("Segoe UI", 12), justify="left", wraplength=380, padx=14, pady=10)
        self.label.pack()
        self.box = self.top(0.95)
        self.entry = tk.Entry(self.box, width=60, font=("Segoe UI", 14), fg="#f3ead6", bg="#14181d", insertbackground="#f3ead6", relief="flat")
        self.entry.pack(padx=12, pady=10)
        self.entry.bind("<Return>", lambda _: self.close(True))
        self.entry.bind("<Escape>", lambda _: self.close(False))
        self.game, self.timer = None, None
        self.root.after(30, self.work)

    def top(self, alpha):
        w = tk.Toplevel(self.root, bg="#14181d")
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
        handle = int(self.note.wm_frame(), 16)
        # click through, not in the taskbar, never takes the keyboard from the game
        user32.SetWindowLongW(handle, -20, user32.GetWindowLongW(handle, -20) | 0x80000 | 0x20 | 0x80 | 0x8000000)
        if seconds:
            self.timer = self.root.after(int(seconds * 1000), self.note.withdraw)

    def type(self):
        self.game = user32.GetForegroundWindow()
        self.entry.delete(0, "end")
        self.box.update_idletasks()
        self.box.geometry(f"+{(self.root.winfo_screenwidth() - self.box.winfo_reqwidth()) // 2}+{self.root.winfo_screenheight() * 2 // 3}")
        self.box.deiconify()
        user32.SetForegroundWindow(int(self.box.wm_frame(), 16))
        self.entry.focus_force()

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
    screen.put(("show", f"You: {text}\nThinking...", 0))
    send(ask=text)


def watch_key(mic, voice, recordings):
    if not user32.RegisterHotKey(None, 1, 0x4000, key_code(KEY)):
        send(error=f"Another program already uses {KEY}. Put another key in knowledge/me/helper.json.")
        return screen.put(("quit",))
    message = wintypes.MSG()
    while user32.GetMessageW(ctypes.byref(message), None, 0, 0) > 0:
        if message.message != 0x0312:
            continue
        pressed, was_speaking, shown = time.time(), voice.stop(), False
        try:
            mic.start()
            recording = True
        except OSError as error:
            recording = False
            send(error=f"Microphone: {error}")
        while user32.GetAsyncKeyState(key_code(KEY)) & 0x8000 and time.time() - pressed < 60:
            if recording and not shown and time.time() - pressed > TAP:
                shown = True
                screen.put(("show", "Listening...", 0))
            time.sleep(0.01)
        held = time.time() - pressed > TAP
        if recording:
            file = mic.stop(held)
        if held and recording:
            recordings.put(file)
        elif not held:
            screen.put(("show", "", 0) if was_speaking else ("type",))


def understand(ears, mic, recordings):
    while True:
        file = recordings.get()
        screen.put(("show", "...", 0))
        try:
            text = ears.text(file)
        except Exception as error:
            status(f"Could not read the recording: {error}", 6)
            continue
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


def follow_match(me, logs):
    """Looks for a running match, then renews the facts every 20 seconds."""
    known, broadcast, greeted, next_try = None, None, False, 0
    while True:
        try:
            log = next((l for l in logs if l.exists()), None)
            match = live.running_match(log.read_text("utf8", "replace")) if log else None
            if match != known:
                known, broadcast, greeted, next_try = match, None, False, 0
                send(facts="")
            if known and not broadcast and time.time() > next_try:
                next_try = time.time() + 300        # the server allows six of these an hour
                broadcast = live.broadcast_url(known)
            if broadcast and live.is_live(broadcast) and (facts := live.snapshot(broadcast, me)):
                send(facts=facts)
                if not greeted and "Me: " in facts:
                    greeted = True
                    ask(FIRST)
        except Exception as error:      # no internet, server busy: old facts would mislead, so drop them
            send(facts="", status=f"No live match data right now ({type(error).__name__}). The coach still works.")
        time.sleep(20)


def main():
    if os.name != "nt":
        sys.exit("The key works on Windows only.")
    mutex = kernel32.CreateMutexW(None, False, "JarvisLockHelper")      # kept until this program ends
    if ctypes.get_last_error() == 183:
        send(error="JarvisLock already runs in another Claude session. Stop it there with /jarvis first.")
        return
    kernel32.SetPriorityClass(kernel32.GetCurrentProcess(), 0x4000)     # below normal, so the game goes first
    status("Starting...")
    window, voice, mic, recordings = Window(), Voice(), Microphone(), queue.Queue()

    def start():
        try:
            ears = Ears()
        except Exception as error:
            send(error=f"No speech recognition ({error}). Typing still works.")
        else:
            threading.Thread(target=understand, args=(ears, mic, recordings), daemon=True).start()
        threading.Thread(target=watch_key, args=(mic, voice, recordings), daemon=True).start()
        ready = f"Ready. Tap {KEY} to type, hold it to talk."
        try:
            me, logs = find_game()
        except OSError:
            return status(ready + " No Steam found here, so no live match facts.", 12)
        threading.Thread(target=follow_match, args=(me, logs), daemon=True).start()
        if not any(l.exists() for l in logs):
            ready += " Live match facts are off: add -condebug to Deadlock's launch options in Steam."
        status(ready, 12)

    def listen():
        for line in sys.stdin:
            text = json.loads(line).get("say", "")
            if text:
                screen.put(("show", plain(text), 5 + len(text) / 11))
                voice.say(text)
        screen.put(("quit",))           # the session closed or /jarvis was typed again

    threading.Thread(target=start, daemon=True).start()
    threading.Thread(target=listen, daemon=True).start()
    window.root.mainloop()
    voice.process.stdin.close()
    del mutex


if __name__ == "__main__":
    main()
