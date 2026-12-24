# /// script
# requires-python = "==3.12.*"
# dependencies = ["faster-whisper==1.2.1", "ctranslate2==4.9.4", "av==19.1.0"]
# ///
"""Checks when a recording ends and what each press does. No key, sound or microphone is used. Windows only.

uv run --script .claude/skills/jarvislock/test_helper.py
"""
import os, queue, subprocess, tempfile, wave
from pathlib import Path
from types import SimpleNamespace as Fake

import numpy as np
from faster_whisper.vad import get_vad_model

import helper

RATE, noise = helper.RATE, np.random.default_rng(1)

assert helper.key_numbers("CTRL+SHIFT+F") == (6, 0x46) and helper.key_numbers("CAPS LOCK") == (0, helper.CAPS) and helper.key_numbers("+")[0] == 0
for wrong in ("WIN+F", "CTRL+", "CTRL+NOPE"):
    try:
        helper.key_numbers(wrong)
    except ValueError:
        continue
    raise AssertionError(f"{wrong} is not a key")


def spoken(text):
    """Windows' voice, written to a file instead of played, without the silence around it."""
    with tempfile.TemporaryDirectory() as folder:
        file = Path(folder) / "speech.wav"
        script = ("Add-Type -AssemblyName System.Speech; $s=New-Object System.Speech.Synthesis.SpeechSynthesizer;"
                  "$s.SetOutputToWaveFile($env:JL_WAV,(New-Object System.Speech.AudioFormat.SpeechAudioFormatInfo(16000,'Sixteen','Mono')));"
                  "$s.Speak($env:JL_TEXT); $s.Dispose()")
        subprocess.run(["powershell", "-NoProfile", "-Command", script], env=os.environ | {"JL_WAV": str(file), "JL_TEXT": text}, check=True)
        with wave.open(str(file)) as w:
            sound = np.frombuffer(w.readframes(w.getnframes()), np.int16)
    loud = np.flatnonzero(abs(sound.astype(int)) > 300)
    return sound[loud[0]:loud[-1]]


def quiet(seconds):
    return noise.normal(0, 60, int(RATE * seconds)).astype(np.int16)


def clicks(seconds):
    """Loud key presses, six a second."""
    sound = quiet(seconds)
    for at in range(0, len(sound) - 400, RATE // 6):
        sound[at:at + 400] += (noise.normal(0, 6000, 400) * np.exp(-np.arange(400) / 60)).astype(np.int16)
    return sound


def ends(*parts):
    """The second at which the microphone stops by itself."""
    sound, mic = np.concatenate(parts), helper.Microphone()
    mic.speech, mic.last_word, mic.began, mic.collect = speech, None, 0, lambda again: None
    for at in range(1600, len(sound), 1600):
        mic.sound = sound[:at]
        helper.time = Fake(time=lambda: at / RATE)
        if mic.finished():
            return at / RATE


def presses(*held, speaking=False, silent_after=3, key="F8"):
    """What the window is told when the key is pressed this many times, each held for this many seconds."""
    helper.screen, clock, line, recordings = queue.Queue(), [0.0], list(held), queue.Queue()
    down, capitals, own = [0.0], [0], []

    def next_press(*_):
        if not line:
            return 0
        down[0] = clock[0] + line.pop(0)
        capitals[0] ^= 1
        return 1

    def message(m, *_):
        m._obj.message = 0x0312
        return next_press()

    def send_key(_, __, up, ___):
        if not up:
            capitals[0] ^= 1
            own.append(1)

    helper.time = Fake(time=lambda: clock[0], sleep=lambda s: clock.__setitem__(0, clock[0] + s))
    helper.user32 = Fake(RegisterHotKey=lambda *_: 1, VkKeyScanW=lambda c: c, GetMessageW=message, GetAsyncKeyState=lambda _: 0x8000 if clock[0] < down[0] else 0,
                         GetKeyState=lambda _: capitals[0], keybd_event=send_key,
                         PeekMessageW=lambda *_: own.pop() if own else next_press() if clock[0] > 1 else 0)
    began = []
    mic = Fake(start=lambda: began.append(clock[0]), stop=lambda: "sound", finished=lambda: clock[0] - began[-1] > silent_after)
    helper.KEY = key
    helper.watch_key(mic, Fake(stop=lambda: speaking), recordings)
    assert key != "CAPS LOCK" or not capitals[0], "capitals stay off"
    return [helper.screen.get()[:2] for _ in range(helper.screen.qsize())], recordings.qsize()


question = spoken("I am Haze against Seven and Dynamo. What do I buy?")
speech, length = get_vad_model(), len(question) / RATE
near = lambda got, want: got is not None and abs(got - want) < 0.4
done = 0.5 + length + helper.SILENCE
assert near(ends(quiet(0.5), question, quiet(5)), done), "silence ends it"
assert near(ends(quiet(0.5), question, clicks(5)), done), "key presses are not speech"
assert near(ends(quiet(0.5), question, quiet(1), question, quiet(5)), done + 1 + length), "a short pause does not end it"
assert near(ends(clicks(12)), helper.NO_SPEECH), "nothing said"

on, off = ("listen", True), ("listen", False)
assert presses(0.1) == ([on, off], 1), "a tap listens until silence"
assert presses(0.1, 0.1, silent_after=99) == ([on, off], 1), "a second press ends it, and starts nothing new"
assert presses(1) == ([("type",)], 0), "holding opens the box"
assert presses(0.1, speaking=True) == ([("show", "")], 0), "a tap while it speaks only stops the voice"
for held, options in (((0.1,), {}), ((0.1, 0.1), {"silent_after": 99}), ((1,), {}), ((0.1,), {"speaking": True})):
    assert presses(*held, key="CAPS LOCK", **options) == presses(*held, **options), "Caps Lock does the same as any key"
    assert presses(*held, key="CTRL+SHIFT+F", **options) == presses(*held, **options), "so does a combination"

# The natural voice, without Edge: what Windows' own voice is asked to say instead
spare = []
helper.Voice = lambda: Fake(say=spare.append, stop=lambda: False, busy=lambda: False)
helper.subprocess = Fake(Popen=lambda *_, **__: None, DEVNULL=None)
voice = helper.EdgeVoice("Ava")
voice.say("early")
assert spare == ["early"], "Windows speaks until Edge is ready"
voice.heard(0, "ready")
voice.say("one")
first = voice.id
voice.heard(first, "start")
assert voice.busy(), "speaking until Edge says it ended"
assert voice.stop() and not voice.stop(), "it knows whether it was speaking"
voice.heard(first, "error")
assert spare == ["early"], "stopping is not a failure"
voice.say("two")
voice.heard(voice.id, "end")
assert not voice.busy() and not voice.stop() and spare == ["early"], "said to the end"
voice.say("three")
voice.heard(voice.id, "error")
assert spare == ["early", "three"], "Windows takes over when Edge fails"

# The status, drawn without a window: every word fits on its strip and looks different, also without the game's lettering
for lettering in helper.game_font(), b"":
    picture, looks = helper.Picture(helper.STATUS_SIZE, lettering), set()
    words = [*helper.SIGNS, "Heard nothing", "Say it again", "Mic problem", "Can't hear you", "No voice", "No Edge voice", "Typing only", "Key is taken"]
    for word in words:
        helper.draw_status(picture, word, 0)
        assert (picture.pixels[8:30, 172:176] == picture.pixels[8, 172]).all(), f"{word} is too long"
        looks.add(picture.pixels.tobytes())
    assert len(looks) == len(words), "each word looks different"
print("helper: all good")
