# /// script
# requires-python = "==3.12.*"
# dependencies = ["faster-whisper==1.2.1", "ctranslate2==4.9.4", "av==19.1.0"]
# ///
"""The one key. Tap: talk, it stops by itself when you go silent. Hold: a small text box. Press while it speaks: silence.

Started by the /jarvis command, talks to it in JSON lines: {"ask"|"status"|"facts"|"error"} out, {"say"} in.
Takes one key for itself, records only from a tap until you go silent, and never touches the running game.
Its look follows the game's own: the lettering is read from the installed game, everything else is drawn here.
Settings: knowledge/me/helper.json, all optional: {"key": "F8", "mic": "part of a name", "voice": "Edge Ava", "speed": 1}
This program adds "place" and "status" when the player drags or hides the status on screen.
"""
import ctypes, json, os, queue, re, secrets, struct, subprocess, sys, tempfile, threading, time, tkinter as tk, winreg
from ctypes import wintypes
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import numpy as np

import live

user32, kernel32, winmm = ctypes.WinDLL("user32"), ctypes.WinDLL("kernel32", use_last_error=True), ctypes.WinDLL("winmm")
TAP = 0.3           # seconds: shorter is a tap, longer is holding
SILENCE = 1.5       # seconds without speech that end a recording. Higher if it cuts you off, lower if it feels slow
NO_SPEECH = 8       # seconds to wait for the first word
LONGEST = 60        # seconds, whatever happens
CAPS = 0x14         # Windows' number for Caps Lock
MODIFIERS = {"ALT": 1, "CTRL": 2, "SHIFT": 4}
RATE = 16000        # samples a second, what the speech models want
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


def status(text, word, seconds=0):
    """The whole text goes to the panel in Claude, one or two words to the screen."""
    send(status=text)
    screen.put(("show", word, seconds))


def trouble(text, word):
    send(error=text)
    screen.put(("show", word, 8))


def remember(**change):
    """Adds to the settings file, which may have changed since the start."""
    try:
        now = json.loads(settings_file.read_text("utf-8-sig")) if settings_file.exists() else {}
        settings_file.write_text(json.dumps(now | change) + "\n", "utf8")
    except (OSError, ValueError):       # somebody is editing it, so this once it is not remembered
        pass


def key_code(name):
    """Caps Lock, F1 to F24, the character on a key, or a Windows key number such as 0xDC."""
    if name == "CAPS LOCK":
        return CAPS
    if len(name) == 1:
        code = user32.VkKeyScanW(ord(name)) & 0xFF
        if code == 0xFF:
            raise ValueError(name)      # not on this keyboard
        return code
    m = re.fullmatch(r"F(\d+)", name)
    return 0x6F + int(m[1]) if m else int(name, 0)


def key_numbers(name):
    """A key, alone or in a combination such as Ctrl+Shift+F: (what to hold, the key)."""
    *held, key = [name] if len(name) == 1 else name.split("+")
    try:
        return sum({MODIFIERS[h.strip()] for h in held}), key_code(key.strip())
    except KeyError as unknown:
        raise ValueError(name) from unknown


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

    def __init__(self, name=""):
        self.lock = threading.RLock()
        env = os.environ | {"JL_SPEED": str(SETTINGS.get("speed", 1)), "JL_VOICE": name}
        self.process = subprocess.Popen(["powershell", "-NoProfile", "-Command", self.SCRIPT], env=env, encoding="utf8",
                                        stdin=subprocess.PIPE, stdout=subprocess.PIPE, creationflags=0x08000000)

    def say(self, line):
        with self.lock:
            self.process.stdin.write(line + "\n")
            self.process.stdin.flush()

    def busy(self):
        with self.lock:
            self.say("?")
            return self.process.stdout.readline().strip() == "True"

    def stop(self):
        """True if it was speaking."""
        try:
            with self.lock:
                speaking = self.busy()
                self.say("")
        except OSError:         # the voice is gone, the answer is still in Claude
            return False
        return speaking


class EdgeVoice:
    """A natural voice from Microsoft Edge, which comes with Windows, in an Edge without a window.

    Microsoft turns the text into sound, so it needs internet. Without it, or before Edge is ready, Windows' own voice speaks.
    """
    PAGE = """<!doctype html><script>
const tell = (id, what) => fetch('heard', {method: 'POST', body: JSON.stringify([id, what])})
const find = () => speechSynthesis.getVoices().find(v => v.lang.startsWith('en') && v.name.includes('(Natural)') && v.name.toLowerCase().includes(NAME))
const wait = setInterval(() => { if (find()) { clearInterval(wait); tell(0, 'ready') } }, 200)
new EventSource('lines').onmessage = event => {
  const [id, text] = JSON.parse(event.data)
  speechSynthesis.cancel()
  if (!text) return
  const say = new SpeechSynthesisUtterance(text)
  say.voice = find()
  say.rate = RATE
  for (const what of ['start', 'end', 'error']) say.addEventListener(what, () => tell(id, what))
  speechSynthesis.speak(say)
}
</script>"""
    FLAGS = ["--headless=new", "--disable-gpu", "--disable-extensions", "--disable-sync", "--disable-background-networking",
             "--disable-component-update", "--no-first-run", "--autoplay-policy=no-user-gesture-required"]

    def __init__(self, name):
        edge = winreg.QueryValue(winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths\msedge.exe")
        self.spare, self.lines, self.lock = Voice(), queue.Queue(), threading.RLock()
        self.id, self.text, self.ready, self.speaking, self.late = 0, "", False, False, None
        page = self.PAGE.replace("NAME", json.dumps(name.lower())).replace("RATE", str(3 ** (SETTINGS.get("speed", 1) / 10)))
        secret = f"/{secrets.token_urlsafe()}/"         # other programs and web pages cannot guess the address
        voice = self

        class Link(BaseHTTPRequestHandler):
            def answer(self, code, kind="text/html"):
                self.send_response(code)
                self.send_header("Content-Type", kind)
                self.end_headers()

            def do_GET(self):
                if self.path == secret:
                    self.answer(200)
                    self.wfile.write(page.encode())
                elif self.path == secret + "lines":
                    self.answer(200, "text/event-stream")
                    while True:
                        self.wfile.write(f"data: {json.dumps(voice.lines.get())}\n\n".encode())
                else:
                    self.answer(404)

            def do_POST(self):
                if self.path == secret + "heard":
                    voice.heard(*json.loads(self.rfile.read(int(self.headers["Content-Length"]))))
                self.answer(204)

            def log_message(self, *_):
                pass

        server = ThreadingHTTPServer(("127.0.0.1", 0), Link)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        subprocess.Popen([edge, *self.FLAGS, f"--user-data-dir={Path(tempfile.gettempdir()) / 'jarvislock-edge'}",
                          f"http://127.0.0.1:{server.server_port}{secret}"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    def say(self, text):
        with self.lock:
            self.stop()
            if not self.ready:
                return self.spare.say(text)
            self.text, self.speaking = text, True
            self.lines.put([self.id, text])
            self.late = threading.Timer(3, self.heard, [self.id, "error"])
            self.late.start()

    def busy(self):
        with self.lock:
            return self.speaking or self.spare.busy()

    def heard(self, id, what):
        """What Edge reports. News about a line that was stopped has an old id."""
        with self.lock:
            if what == "ready":
                self.ready = True
            elif id == self.id and self.speaking:
                self.late.cancel()
                if what != "start":
                    text = self.text
                    self.stop()
                    if what == "error":
                        self.spare.say(text)

    def stop(self):
        """True if it was speaking."""
        with self.lock:
            speaking, self.speaking = self.speaking, False
            self.id += 1
            if speaking:
                self.late.cancel()
                self.lines.put([self.id, ""])
            return self.spare.stop() or speaking


def pick_voice():
    name = SETTINGS.get("voice", "")
    if not name.lower().startswith("edge"):
        return Voice(name)
    try:
        return EdgeVoice(name[4:].strip() or "Ava")
    except OSError:
        trouble("Microsoft Edge is not on this computer, so Windows' own voice speaks.", "No Edge voice")
        return Voice()


class Header(ctypes.Structure):
    """WAVEHDR: one piece of sound that Windows fills."""
    _fields_ = [("data", ctypes.c_void_p), ("size", wintypes.DWORD), ("filled", wintypes.DWORD), ("user", ctypes.c_void_p),
                ("flags", wintypes.DWORD), ("loops", wintypes.DWORD), ("next", ctypes.c_void_p), ("reserved", ctypes.c_void_p)]


class Microphone:
    """Records through Windows' own sound input, in memory only. Use it from one thread."""
    def __init__(self):
        self.names = []
        for i in range(winmm.waveInGetNumDevs()):
            caps = ctypes.create_unicode_buffer(64)
            winmm.waveInGetDevCapsW(i, caps, 80)
            self.names.append(ctypes.wstring_at(ctypes.addressof(caps) + 8))
        wanted = SETTINGS.get("mic", "").lower()
        self.number = next((i for i, n in enumerate(self.names) if wanted and wanted in n.lower()), -1)     # -1 is Windows' default
        self.speech = None      # tells speech from noise, once it is loaded

    def call(self, name, *args):
        if error := getattr(winmm, name)(*args):
            text = ctypes.create_unicode_buffer(200)
            winmm.waveInGetErrorTextW(error, text, 200)
            raise OSError(text.value)

    def start(self):
        self.sound, self.last_word, self.turn, self.handle = np.zeros(0, np.int16), None, 0, ctypes.c_void_p()
        self.began = time.time()
        plain_sound = struct.pack("<HHIIHHH", 1, 1, RATE, RATE * 2, 2, 16, 0)       # 16 bit, one channel
        self.call("waveInOpen", ctypes.byref(self.handle), self.number, plain_sound, None, None, 0)
        self.memory = [ctypes.create_string_buffer(RATE // 5) for _ in range(20)]     # 20 pieces of 0.1 seconds, used in turn
        self.pieces = [Header(data=ctypes.addressof(m), size=len(m)) for m in self.memory]
        try:
            for piece in self.pieces:
                self.call("waveInPrepareHeader", self.handle, ctypes.byref(piece), ctypes.sizeof(piece))
                self.call("waveInAddBuffer", self.handle, ctypes.byref(piece), ctypes.sizeof(piece))
            self.call("waveInStart", self.handle)
        except OSError:
            self.stop()
            raise

    def collect(self, again):
        """Takes the pieces that are full, in order, and hands them back to Windows."""
        for _ in self.pieces:
            piece = self.pieces[self.turn]
            if not piece.flags & 1:         # not full yet
                return
            self.sound = np.append(self.sound, np.frombuffer(ctypes.string_at(piece.data, piece.filled), np.int16))
            piece.flags &= ~1
            if again:
                self.call("waveInAddBuffer", self.handle, ctypes.byref(piece), ctypes.sizeof(piece))
            self.turn = (self.turn + 1) % len(self.pieces)

    def finished(self):
        """True once the player went silent, never spoke, or talked for a minute."""
        self.collect(True)
        now, waited = len(self.sound) / RATE, time.time() - self.began      # the clock, in case no sound arrives at all
        if waited > LONGEST or not self.speech:
            return waited > LONGEST
        recent = self.sound[-RATE:]
        recent = recent[len(recent) % 512:].astype(np.float32) / 32768      # a copy, the model writes into it
        words = np.flatnonzero(self.speech(recent) > 0.5) if len(recent) else []
        if len(words) > 2:                  # a tenth of a second, so a key click does not count
            self.last_word = now - (len(recent) / 512 - words[-1] - 1) * 512 / RATE
        return waited > NO_SPEECH if self.last_word is None else now - self.last_word > SILENCE

    def stop(self):
        winmm.waveInReset(self.handle)      # hands back every piece, the last one partly filled
        self.collect(False)
        for piece in self.pieces:
            winmm.waveInUnprepareHeader(self.handle, ctypes.byref(piece), ctypes.sizeof(piece))
        winmm.waveInClose(self.handle)
        return self.sound


class Ears:
    """Speech to text on this computer. Nothing you say leaves it, except the words in your question to Claude."""
    def __init__(self):
        from faster_whisper import WhisperModel
        make = lambda local: WhisperModel("small.en", device="cpu", compute_type="int8", cpu_threads=4, local_files_only=local)
        try:
            self.model = make(True)
        except Exception:       # first start on this computer
            status("Downloading the speech model once, about 480 MB", "Downloading")
            self.model = make(False)
        # Names it would otherwise mishear. The model reads about 220 tokens of them, so heroes come first.
        used = sorted(live.load("stats/items/haze.json")["items"], key=lambda i: -i["uses"])
        self.names = ", ".join([*live.HEROES.values(), *(i["item"] for i in used)])

    def text(self, sound):
        if not len(sound) or abs(sound.astype(np.int32)).max() < QUIET:
            return None
        parts, _ = self.model.transcribe(sound.astype(np.float32) / 32768, language="en", beam_size=1, hotwords=self.names,
                                         vad_filter=True, condition_on_previous_text=False)
        return " ".join(p.text.strip() for p in parts if p.no_speech_prob < 0.8).strip()


# The colours of Deadlock's kill feed and chat. Its blue and orange stand for the teams, so they are not used here
INK, PAPER, MINT, RED, SHADOW = 0xFF10130D, 0xFFFFEFD7, 0xFF99FFD6, 0xFFD73232, 0xFF0C0C0C
FAINT, SHADE, EDGE = 0xB8FFEFD7, 0x900C0C0C, 0x30FFEFD7     # partly see-through: small print, soft shadow, rim of a dark strip
FONT, SPARE_FONT = "VALVE Oracle SemiBold", "Franklin Gothic Medium"        # the game's own, and one that every Windows has
STATUS_SIZE, BOX_SIZE = (184, 42), (640, 86)        # shadow included
POSE = 300      # milliseconds a moving sign stays as it is. The game moves its own signs in such steps


def arc(x, y, r, start, end):
    return [(x + r * np.cos(a), y + r * np.sin(a)) for a in np.radians(np.linspace(start, end, 9))]


def dots(high):
    """Three squares, one in the air: how the game shows that somebody is typing."""
    return [(0, [(x + lean, y), (x + 5.5 + lean, y), (x + 5.5, y + 5.5), (x, y + 5.5)])
            for x, y, lean in ((7.2 * i, 3.5 if i == high else 9.5, 1.5 if i == high else 0) for i in range(3))]


# The signs are drawn on a field of 20 by 20, as lines of (thickness, or 0 for a filled shape, points)
MICROPHONE = [(0, arc(10, 4.5, 3.5, 180, 360) + arc(10, 9.5, 3.5, 0, 180)), (2, arc(10, 9.5, 6, 0, 180)), (2, [(10, 15), (10, 19)]),
              (2, [(6, 19), (14, 19)])]
SPEAKER = [(0, [(0, 7), (4, 7), (9, 2), (9, 18), (4, 13), (0, 13)]), (2, arc(8, 10, 5, -45, 45))]
ARROW = (-1.3, 0), (-1.3, -5.5), (-4, -5.5), (0, -10), (4, -5.5), (1.3, -5.5), (1.3, 0)
KEYHOLE = arc(10, 6, 5.5, 125, 415) + [(15.5, 20), (4.5, 20)]        # Jarvislock's own
SIGNS = {       # one with several pictures moves
    "Listening": [MICROPHONE, MICROPHONE + [(2, arc(10, 8, 10, a - 28, a + 28)) for a in (0, 180)]],
    "Thinking": [dots(0), dots(1), dots(2), dots(3)],
    "Speaking": [SPEAKER, SPEAKER + [(2, arc(8, 10, 9.5, -45, 45))]],
    "Starting": [[(3, arc(10, 10, 7, a, a + 270))] for a in (0, 90, 180, 270)],
    "Downloading": [[(0, [(8, y), (12, y), (12, y + 5), (16, y + 5), (10, y + 11), (4, y + 5), (8, y + 5)]),
                     (2.5, [(2, 14), (2, 18.5), (18, 18.5), (18, 14)])] for y in (0, 2, 4)],
    "Ready": [[(0, [(1, 11), (4, 8), (8, 12), (16.5, 3), (19.5, 6), (8, 18)])]],
    "Drag me": [[(0, [(10 + x * c - y * s, 10 + x * s + y * c) for x, y in ARROW]) for c, s in ((1, 0), (0, 1), (-1, 0), (0, -1))]],
}
PROBLEM = [[(0, [(6.5, 1), (13.5, 1), (12, 13), (8, 13)]), (0, [(7.5, 15), (12.5, 15), (12.5, 19.5), (7.5, 19.5)])]]      # any other word


def game_font():
    """The game's lettering, read from where Steam put it. Into memory, so that the file stays free for an update of the game."""
    try:
        return next((f.read_bytes() for log in find_game()[1] if (f := log.parent / "panorama/fonts/valveoracle-semibold.ttf").exists()), b"")
    except OSError:
        return b""      # the spare font does


class Picture:
    """What a window shows, drawn by GDI+, a part of Windows. Partly see-through, so slanted edges are clean on any background."""
    gdiplus, gdi32 = ctypes.WinDLL("gdiplus"), ctypes.WinDLL("gdi32")

    def call(self, name, *args):
        if error := getattr(self.gdiplus, "Gdip" + name)(*(ctypes.c_float(a) if isinstance(a, float) else a for a in args)):
            raise OSError(f"GDI+ {name}: {error}")

    def make(self, name, *args):
        thing = ctypes.c_void_p()
        self.call(name, *args, ctypes.byref(thing))
        return thing

    def __init__(self, size, lettering):
        self.size, self.lettering, bits = size, lettering, ctypes.c_void_p()       # GDI+ needs the lettering to stay
        self.gdiplus.GdiplusStartup(ctypes.byref(ctypes.c_void_p()), struct.pack("<IxxxxQii", 1, 0, 0, 0), None)
        self.gdi32.CreateCompatibleDC.restype = self.gdi32.CreateDIBSection.restype = ctypes.c_void_p
        self.sheet = ctypes.c_void_p(self.gdi32.CreateCompatibleDC(None))
        kind = struct.pack("<IiiHHIIiiII", 40, size[0], -size[1], 1, 32, 0, 0, 0, 0, 0, 0)
        self.gdi32.SelectObject(self.sheet, ctypes.c_void_p(self.gdi32.CreateDIBSection(self.sheet, kind, 0, ctypes.byref(bits), None, 0)))
        self.pixels = np.ctypeslib.as_array(ctypes.cast(bits, ctypes.POINTER(ctypes.c_uint8)), (size[1], size[0], 4))
        self.canvas = self.make("GetImageGraphicsContext", self.make("CreateBitmapFromScan0", *size, size[0] * 4, 0xE200B, bits))
        self.call("SetSmoothingMode", self.canvas, 5)
        self.path, self.brush, self.pen = self.make("CreatePath", 1), self.make("CreateSolidFill", 0), self.make("CreatePen1", 0, 1.0, 2)
        self.plain = self.make("StringFormatGetGenericTypographic")
        try:
            fonts = self.make("NewPrivateFontCollection")
            self.call("PrivateAddMemoryFont", fonts, lettering, len(lettering))
            self.face, self.font = FONT, self.make("CreateFontFamilyFromName", FONT, fonts)
        except OSError:
            self.face, self.font = SPARE_FONT, self.make("CreateFontFamilyFromName", SPARE_FONT, None)
        em, above = ctypes.c_uint16(), ctypes.c_uint16()
        self.call("GetEmHeight", self.font, 0, ctypes.byref(em))
        self.call("GetCellAscent", self.font, 0, ctypes.byref(above))
        self.above = above.value / em.value
        noise = np.random.default_rng(3).random((size[1], size[0] + 3))
        self.grain = 1 - 0.07 * sum(noise[:, i:i + size[0]] for i in range(4))[..., None] / 4       # paper is never quite even

    def shape(self, color, points, thick=0, x=0, y=0, scale=1):
        flat = (ctypes.c_float * (2 * len(points)))(*(n * scale + m for p in points for n, m in zip(p, (x, y))))
        self.call("ResetPath", self.path)
        self.call("AddPathLine2" if thick else "AddPathPolygon", self.path, flat, len(points))
        if not thick:
            return self.fill(color)
        self.call("SetPenColor", self.pen, color)
        self.call("SetPenWidth", self.pen, float(thick * scale))
        self.call("DrawPath", self.canvas, self.pen, self.path)

    def part(self, color, points):
        """A piece of the strip. A dark one gets a faint rim, or it would be lost in a dark scene."""
        self.shape(color, points)
        if color == INK:
            self.shape(EDGE, points + points[:2], 1)

    def write(self, text, x, y, size, color):
        """y is the line the letters stand on."""
        self.call("ResetPath", self.path)
        self.call("AddPathString", self.path, text, -1, self.font, 0, float(size), struct.pack("<4f", x, y - self.above * size, 0, 0), self.plain)
        self.fill(color)

    def fill(self, color):
        self.call("SetSolidFillColor", self.brush, color)
        self.call("FillPath", self.canvas, self.brush, self.path)

    def onto(self, window):
        self.pixels[..., :3] = self.pixels[..., :3] * self.grain
        user32.UpdateLayeredWindow(int(window.wm_frame(), 16), None, None, struct.pack("<ii", *self.size), self.sheet, bytes(8), 0,
                                   bytes((0, 0, 255, 1)), 2)


def draw_status(picture, word, pose):
    """A strip out of the kill feed: a tab with a sign, a slanted cut, the word. Paper while a voice is on, red for a problem, else dark."""
    picture.pixels[:] = 0
    tab, plate = [(1, 1), (48, 0), (32, 37), (0, 36)], [(40, 3), (179, 1), (178, 33), (26, 34)]
    back, front = (RED, PAPER) if word not in SIGNS else (PAPER, INK) if word in ("Listening", "Speaking") else (INK, PAPER)
    picture.shape(SHADE if back == INK else SHADOW, [tab[0], tab[1], (47, 3), plate[1], plate[2], (33, 34), tab[2], tab[3]], x=3, y=3)
    picture.part(back, plate)
    picture.part(MINT if word == "Listening" else front, tab)
    poses = SIGNS.get(word, PROBLEM)
    for thick, points in poses[pose % len(poses)]:
        picture.shape(INK if word == "Listening" or front == PAPER else PAPER, points, thick, 8.5, 8, 1.08)
    picture.write(word.upper(), 50, 24, 16.5, front)


def draw_box(picture, letters, caret, marked, ticked, on_tick):
    """A slip of paper to write on, and below it what the keys do. letters: each with its place. marked: from where to where."""
    picture.pixels[:] = 0
    slip, under = [(1, 3), (634, 0), (614, 47), (0, 46)], [(30, 40), (606, 40), (592, 78), (34, 77)]
    for shadow, color, part in (SHADE, INK, under), (SHADOW, PAPER, slip):
        picture.shape(shadow, part, x=3, y=3)
        picture.part(color, part)
    picture.part(INK, [slip[0], (56, 2.7), (37, 46), slip[3]])
    picture.shape(PAPER, KEYHOLE, 0, 11, 14)
    if marked:
        picture.shape(MINT, [(marked[0], 9), (marked[1], 9), (marked[1], 38), (marked[0], 38)])
    for letter, x in letters:
        picture.write(letter, x, 31, 21, INK)
    if caret is not None:
        picture.shape(INK, [(caret, 11), (caret + 2, 11), (caret + 2, 36), (caret, 36)])
    picture.write("Ask the coach. Enter sends, Escape closes.", 50, 67, 14.5, FAINT)
    picture.write("Show status", 503, 67, 14.5, PAPER if on_tick else FAINT)
    square = [(0, 0), (16, 0), (16, 16), (0, 16)]
    if ticked:
        picture.shape(MINT, square, 0, 477, 54)
        picture.shape(INK, SIGNS["Ready"][0][0][1], 0, 478.5, 55.5, 0.65)
    else:
        picture.shape(FAINT, square + square[:2], 2, 478, 55, 0.875)
    if on_tick:
        picture.shape(PAPER, square + square[:2], 1.4, 473.5, 50.5, 1.45)


class Window:
    """A small status that says what the coach is doing, and the text box. The status can be dragged and hidden."""
    def __init__(self):
        front = user32.GetForegroundWindow()
        self.root = tk.Tk()
        self.root.withdraw()
        self.root.update()
        user32.SetForegroundWindow(front)       # a new program takes the keyboard once, so give it back
        self.word, self.game, self.timer, self.listening = "", None, None, False
        self.key, self.held = key_numbers(KEY)[1], False       # held: since the box opened, so it types nothing into it
        self.shown = tk.BooleanVar(value=SETTINGS.get("status", True))

        self.step, self.typed, self.drawn, lettering = None, (None,), None, game_font()
        self.strip, self.slip = Picture(STATUS_SIZE, lettering), Picture(BOX_SIZE, lettering)
        # not in the taskbar, never takes the keyboard from the game, also not when it is dragged
        self.note = self.top(self.strip, 0x80 | 0x8000000)
        self.note.config(cursor="fleur")
        self.note.bind("<Button-1>", self.grab)
        self.note.bind("<B1-Motion>", self.drag)
        self.note.bind("<ButtonRelease-1>", lambda _: remember(place=self.place))
        self.note.bind("<Button-3>", lambda _: self.shown.set(False) or self.toggle())
        # Top right: by Deadlock's own layout files nothing sits there in a match. Low enough to leave the buttons of other windows free
        self.place = SETTINGS.get("place") or [self.root.winfo_screenwidth() - self.note.winfo_reqwidth() - 12, 100]

        # The entry and the tick box do the work, but Windows does not show them: the picture over them shows what they hold
        self.box = self.top(self.slip)
        Picture.gdi32.AddFontMemResourceEx(lettering, len(lettering), None, ctypes.byref(wintypes.DWORD()))        # for this program only
        self.entry = tk.Entry(self.box, font=(self.slip.face, -21), bd=0, highlightthickness=0)
        self.entry.place(x=62, y=8, width=540, height=32)
        self.tick = tk.Checkbutton(self.box, variable=self.shown, command=self.toggle)
        self.tick.place(x=472, y=49, width=118, height=27)
        self.entry.bind("<Return>", lambda _: self.close(True))
        self.entry.bind("<Escape>", lambda _: self.close(False))
        self.entry.bind("<Key>", lambda e: "break" if self.held and e.keycode == self.key else None)
        self.root.after(30, self.work)

    def top(self, picture, style=0):
        w = tk.Toplevel(self.root, width=picture.size[0], height=picture.size[1])
        w.overrideredirect(True)
        w.attributes("-topmost", True)
        w.geometry("+-9999+-9999")      # it exists only once it was shown, so do that where nobody sees it
        w.update()
        handle = int(w.wm_frame(), 16)
        user32.SetWindowLongW(handle, -20, user32.GetWindowLongW(handle, -20) | 0x80000 | style)
        picture.onto(w)         # now, still empty: Windows refuses every later one if the window was hidden before its first picture
        w.withdraw()
        return w

    def show(self, word, seconds=0):
        if self.timer:
            self.root.after_cancel(self.timer)
            self.timer = None
        if self.listening:      # as long as the microphone is on, it says so
            word, seconds = "Listening", 0
        self.word = word
        if seconds:
            self.timer = self.root.after(int(seconds * 1000), lambda: self.show(""))
        self.draw()

    def draw(self):
        word = self.word or ("Drag me" if self.box.state() == "normal" else "")
        if self.step:
            self.root.after_cancel(self.step)
            self.step = None
        if not word or not self.shown.get():
            return self.note.withdraw()
        self.pose(word, 0)
        self.move(*self.place)
        self.note.deiconify()

    def pose(self, word, number):
        draw_status(self.strip, word, number)
        self.strip.onto(self.note)
        if len(SIGNS.get(word, PROBLEM)) > 1:
            self.step = self.root.after(POSE, self.pose, word, number + 1)

    def show_box(self):
        """Draws what the entry and the tick box hold, once something about them changed."""
        entry, focus, now = self.entry, self.box.focus_get(), time.time()
        text, at = "".join(c + " " * (c > "\uffff") for c in entry.get()), entry.index("insert")       # Tk counts an emoji as two
        marked = entry.selection_present() and (entry.index("sel.first"), entry.index("sel.last"))
        if self.typed[:-1] != (text, at, marked):
            self.typed = text, at, marked, now
        caret = focus is entry and (now - self.typed[-1]) % 1 < 0.5       # blinks, but not while typing
        look = text, at, marked, entry.xview(), caret, focus is self.tick, self.shown.get()
        if look == self.drawn:
            return
        self.drawn = look
        letters = [entry.tk.call(entry, "bbox", i) for i in range(len(text))]       # tkinter's own bbox is another one
        places = [62 + left for left, *_ in letters] + [62 + letters[-1][0] + letters[-1][2] if text else 62]
        seen = [(c, x) for c, x, end in zip(text, places, places[1:]) if x >= 60 and end <= 604]
        draw_box(self.slip, seen, places[at] if caret and 60 <= places[at] <= 604 else None,
                 marked and [min(max(places[i], 60), 604) for i in marked], self.shown.get(), focus is self.tick)
        self.slip.onto(self.box)

    def move(self, x, y):
        """Never off the screens, also when one was unplugged."""
        left, top, wide, high = (user32.GetSystemMetrics(n) for n in (76, 77, 78, 79))
        self.place = [max(left, min(x, left + wide - self.note.winfo_reqwidth())), max(top, min(y, top + high - self.note.winfo_reqheight()))]
        self.note.geometry("+{}+{}".format(*self.place))

    def grab(self, event):
        self.grip = event.x_root - self.place[0], event.y_root - self.place[1]

    def drag(self, event):
        self.move(event.x_root - self.grip[0], event.y_root - self.grip[1])

    def toggle(self):
        remember(status=self.shown.get())
        self.draw()

    def listen(self, on):
        self.listening = on
        self.show("Thinking", 600)

    def finished(self, word):
        if self.word == word:       # not when something newer is shown
            self.show("")

    def type(self):
        if self.box.winfo_viewable():
            return self.close(False)
        self.game = user32.GetForegroundWindow()
        self.entry.delete(0, "end")
        self.box.geometry(f"+{(self.root.winfo_screenwidth() - self.box.winfo_reqwidth()) // 2}+{self.root.winfo_screenheight() * 2 // 3}")
        self.show_box()
        self.box.deiconify()
        self.held = True
        self.draw()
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
        self.draw()
        user32.SetForegroundWindow(self.game)
        if send_it and text:
            ask(text)

    def work(self):
        self.root.after(30, self.work)      # first, so that no mistake below can end it
        while not screen.empty():
            what, *rest = screen.get()
            {"show": self.show, "finished": self.finished, "listen": self.listen, "type": self.type, "quit": self.root.quit}[what](*rest)
        if self.box.state() == "normal":
            self.show_box()
        self.held = self.held and bool(user32.GetAsyncKeyState(self.key) & 0x8000)


def ask(text):
    screen.put(("show", "Thinking", 600))
    send(ask=text)


def capitals_off(code):
    """Caps Lock as the key still switches capitals on. A second press switches them off, and only this program gets it."""
    if code != CAPS:
        return
    latest = time.time() + 5        # programs that share a keyboard between computers can leave it pressed
    while user32.GetAsyncKeyState(CAPS) & 0x8000 and time.time() < latest:
        time.sleep(0.01)
    if user32.GetKeyState(CAPS) & 1:
        user32.keybd_event(CAPS, 0x3A, 0, None)
        user32.keybd_event(CAPS, 0x3A, 2, None)
        time.sleep(0.1)
        while user32.PeekMessageW(ctypes.byref(wintypes.MSG()), None, 0x0312, 0x0312, 1):      # not a press by the player
            pass


def watch_key(mic, voice, recordings):
    modifiers, code = key_numbers(KEY)
    # A single key also together with Alt, Ctrl and Shift, which players hold down all the time
    if not [user32.RegisterHotKey(None, 1 + held, 0x4000 | held, code) for held in ([modifiers] if modifiers else range(8))][0]:
        trouble(f"Another program already uses {KEY}. Put another key in knowledge/me/helper.json.", "Key is taken")
        return screen.put(("quit",))
    message = wintypes.MSG()
    while user32.GetMessageW(ctypes.byref(message), None, 0, 0) > 0:
        if message.message != 0x0312:
            continue
        pressed, was_speaking, works = time.time(), voice.stop(), True
        try:
            mic.start()                     # at once, so the first word is not lost
        except OSError as error:            # holding still opens the box
            works = False
            trouble(f"Microphone: {error}", "Mic problem")
        while (held := user32.GetAsyncKeyState(code) & 0x8000) and time.time() - pressed < TAP:
            time.sleep(0.01)
        if works and not held and not was_speaking:
            screen.put(("listen", True))
            capitals_off(code)
            try:
                # Until silence, or the next press, which is taken out of the line here so that it does not start a new recording
                while not mic.finished() and not user32.PeekMessageW(ctypes.byref(message), None, 0x0312, 0x0312, 1):
                    time.sleep(0.1)
            except OSError as error:        # unplugged while recording
                trouble(f"Microphone: {error}", "Mic problem")
            screen.put(("listen", False))
            recordings.put(mic.stop())
            capitals_off(code)
            continue
        if works:
            mic.stop()
        if held:
            screen.put(("type",))
        elif was_speaking:
            screen.put(("show", ""))
        capitals_off(code)


def understand(ears, mic, recordings):
    while True:
        sound = recordings.get()
        try:
            if not ears:
                raise OSError("speech recognition did not start")
            text = ears.text(sound)
        except Exception as error:
            status(f"Talking does not work: {error}. Hold {KEY} to type instead.", "Can't hear you", 8)
            continue
        if text:
            ask(text)
        elif text is None:
            status(f"Heard nothing. Microphones here: {', '.join(mic.names) or 'none'}. Pick one in knowledge/me/helper.json.", "Heard nothing", 5)
        else:
            status("Did not catch that. Try again.", "Say it again", 4)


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


def end_together():
    """Windows ends the voice programs together with this one, however it ends."""
    job, limits = ctypes.c_void_p(kernel32.CreateJobObjectW(None, None)), ctypes.create_string_buffer(144)
    struct.pack_into("<I", limits, 16, 0x2000)
    kernel32.SetInformationJobObject(job, 9, limits, 144)
    kernel32.AssignProcessToJobObject(job, ctypes.c_void_p(-1))


def main():
    if os.name != "nt":
        sys.exit("The key works on Windows only.")
    try:
        key_numbers(KEY)
    except ValueError:
        return send(error=f"knowledge/me/helper.json: '{KEY}' is not a key. Use Caps Lock, F1 to F24, one character such as `, a Windows key number such as 0xDC, or a combination such as Ctrl+Shift+F.")
    # Only one at a time. The newest session wins: ask the older helper to end, then wait until it has.
    leave = kernel32.CreateEventW(None, False, False, "JarvisLockLeave")
    mutex = kernel32.CreateMutexW(None, True, "JarvisLockHelper")       # kept until this program ends
    if ctypes.get_last_error() == 183:
        kernel32.SetEvent(leave)
        kernel32.WaitForSingleObject(mutex, 8000)
    kernel32.SetPriorityClass(ctypes.c_void_p(-1), 0x4000)      # below normal, so the game goes first
    # Read Claude's lines from a copy of the input. While a thread waits on the real one, Windows blocks every library
    # that looks at it as it loads, and the speech model would never get ready.
    lines = os.fdopen(os.dup(0), encoding="utf8")
    os.dup2(os.open(os.devnull, os.O_RDONLY), 0)
    status("Starting...", "Starting")
    end_together()
    window, voice, mic, recordings = Window(), pick_voice(), Microphone(), queue.Queue()

    def start():
        # The key works at once. What is said before the speech model is loaded waits in line.
        threading.Thread(target=watch_key, args=(mic, voice, recordings), daemon=True).start()
        ready, word = f"Ready. Tap {KEY} to talk, hold it to type.", "Ready"
        hint = ""
        try:
            if not any(l.exists() for l in find_game()[1]):
                hint = " Live match facts are off: add -condebug to Deadlock's launch options in Steam."
            threading.Thread(target=follow_match, daemon=True).start()
        except OSError:
            hint = " No Steam found here, so no live match facts."
        try:
            from faster_whisper.vad import get_vad_model
            mic.speech = get_vad_model()        # until then, a second press ends a recording
            threading.Thread(target=understand, args=(Ears(), mic, recordings), daemon=True).start()
        except Exception as error:
            send(error=f"Speech recognition did not start: {error}")
            ready, word = f"Hold {KEY} to type. Talking does not work, speech recognition did not start.", "Typing only"
            threading.Thread(target=understand, args=(None, mic, recordings), daemon=True).start()
        status(ready + hint, word, 5)

    def until_quiet(latest):
        try:
            while voice.busy() and time.time() < latest:
                time.sleep(0.3)
        except OSError:
            pass
        screen.put(("finished", "Speaking"))

    def listen():
        for line in lines:
            text = json.loads(line).get("say", "")
            if text:
                text = plain(text)
                screen.put(("show", "Speaking"))
                try:
                    voice.say(text)
                    threading.Thread(target=until_quiet, args=(time.time() + 10 + len(text) / 8,), daemon=True).start()
                except OSError:         # the voice is gone, the answer is still in Claude
                    screen.put(("show", "No voice", 8))
        screen.put(("quit",))           # the session closed or /jarvis was typed again

    def replaced():
        kernel32.WaitForSingleObject(leave, -1)
        send(error="Jarvislock moved to another Claude session.")
        screen.put(("quit",))

    threading.Thread(target=replaced, daemon=True).start()
    threading.Thread(target=start, daemon=True).start()
    threading.Thread(target=listen, daemon=True).start()
    window.root.mainloop()
    os._exit(0)         # at once, also in the middle of a download, so a newer session gets the key


if __name__ == "__main__":
    main()
