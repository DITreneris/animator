"""Father's lines in Tomas's own voice (25 Dec: "Visit him." in Kokoro B2 "killed" him; he records Father himself).

Drop the takes in office/father_rec/ as visit_him.wav, be_polite.wav, good.wav (any rate, mono or stereo; .m4a/.mp3
also read through ffmpeg). Opt-in: FTM_FATHER_REC=1 swaps dh_voices.father_line for this in ftm_insert_v2's process
only; a line with no file falls back to the Kokoro voice. Dry, as the series' voices: no room, no echo.

Chain: mono -> 48 kHz -> high-pass 70 Hz -> silence trimmed (-40 dB, 30 ms kept) -> optional pitch (FTM_FATHER_SEMIS,
default 0: his own voice) -> the same level as the Kokoro line (bc.norm). Lengths are checked against the shot's room.
"""
import os, subprocess
import numpy as np
import soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
DIR = os.path.join(HERE, "office", "father_rec")
SR = 48000
SLUG = {"Visit him.": "visit_him", "Be polite.": "be_polite", "Good.": "good"}
MAX_S = {"Visit him.": 1.6, "Be polite.": 1.6, "Good.": 1.4}   # room in the shot after the line starts (Good.: club B is 2.0 s, the line at 0.35)


def _read(path):
    if path.endswith(".wav"):
        a, sr = sf.read(path, always_2d=True)
    else:
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
                             capture_output=True, check=True).stdout
        a, sr = np.frombuffer(raw, np.float32)[:, None], SR
    a = a.mean(1).astype(np.float64)
    if sr != SR:
        a = np.interp(np.linspace(0, len(a) - 1, int(len(a) * SR / sr)), np.arange(len(a)), a)
    return a


def _hp(a, fc=70.0):
    k = np.exp(-2 * np.pi * fc / SR); y = np.zeros_like(a); p = 0.0; px = 0.0
    for i, x in enumerate(a):          # one-pole high-pass (short lines, speed is fine)
        p = k * (p + x - px); px = x; y[i] = p
    return y


def _trim(a, db=-40.0, keep=0.03):
    env = np.sqrt(np.convolve(a ** 2, np.ones(480) / 480, "same"))
    on = np.where(env > env.max() * 10 ** (db / 20))[0]
    if not len(on):
        return a
    s = max(0, on[0] - int(keep * SR)); e = min(len(a), on[-1] + int(keep * SR))
    b = a[s:e].copy(); f = int(0.008 * SR)
    b[:f] *= np.linspace(0, 1, f); b[-f:] *= np.linspace(1, 0, f)
    return b


def path_for(txt):
    s = SLUG.get(txt)
    if not s:
        return None
    for ext in (".wav", ".m4a", ".mp3", ".aac", ".ogg"):
        p = os.path.join(DIR, s + ext)
        if os.path.exists(p):
            return p
    return None


def line(txt, fallback):
    p = path_for(txt)
    if p is None:
        return fallback(txt)
    import sound_bc as bc
    a = _trim(_hp(_read(p)))
    semis = float(os.environ.get("FTM_FATHER_SEMIS", "0"))
    if semis:
        import sound_on as so
        a = so.pitch(a, semis)
    a = np.asarray(bc.norm(a), np.float64)
    n = len(a) / SR
    if n > MAX_S.get(txt, 9):
        print("FATHER REC: %r is %.2f s, the shot has room for %.2f s" % (txt, n, MAX_S[txt]))
    else:
        print("FATHER REC: %r %.2f s from %s" % (txt, n, os.path.basename(p)))
    return a


def install(dv):
    orig = dv.father_line
    dv.father_line = lambda txt: line(txt, orig)
