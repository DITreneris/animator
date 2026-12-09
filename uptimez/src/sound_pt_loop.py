"""Sound for the Prompt Telephone loop (board v8, 9 bars of 56 frames, 16.8 s; v4: ring-out on the THUD, room tone, soft theme back). Every character voiced (grill 9 Dec):
the series voices (DON am_onyx 1.08 per animator uptimez/CLAUDE.md, PAM bf_emma 1.05, RUSH am_adam 1.15) and the laptop (af_nicole). The bed is
sound_pt43's corporate marimba at 128 BPM, one chord per two beats, 18 chords = 36 beats: it loops on the beat. Tails
past the end wrap to the start (loop sound). Synths are sound_pt43's, copied (that script runs on import).
Usage: python3 sound_pt_loop.py OUT.wav   -> 48 kHz float mix, before loudness."""
import os
import sys
import numpy as np
import soundfile as sf
from kokoro_onnx import Kokoro
import pt_loop as P

SR = 48000
L = int(round(P.L * SR))
B = P.BAR
rng = np.random.default_rng(11)
_KD = os.environ.get("KOKORO_DIR", os.path.join(os.path.dirname(os.path.abspath(__file__)), "models"))
K = Kokoro(os.path.join(_KD, "kokoro-v1.0.int8.onnx"), os.path.join(_KD, "voices-v1.0.bin"))
VOICE = {"DON": ("am_onyx", 1.08), "PAM": ("bf_emma", 1.05), "RUSH": ("am_adam", 1.15), "LAPTOP": ("af_nicole", 1.0)}


def tt(d):
    return np.arange(int(d * SR)) / SR


def lowpass(x, k):
    return np.convolve(x, np.ones(k) / k, mode="same")


def add(buf, sig, t, g=1.0):
    """Wraps past the end: the loop's tails land at its start."""
    i = int(t * SR) % L
    n = len(sig)
    first = min(n, L - i)
    buf[i:i + first] += sig[:first] * g
    if n > first:
        buf[:n - first] += sig[first:] * g


def say(who, text, fit=None):
    """A line, trimmed; fit: the most seconds it may take (sped up, never more than x1.15)."""
    v, sp = VOICE[who]
    a, sr = K.create(text, voice=v, speed=sp, lang="en-us")
    a = np.asarray(a, np.float32)
    idx = np.where(np.abs(a) > 0.01)[0]
    a = a[max(0, idx[0] - 200): idx[-1] + 800]
    r = 1.0
    if fit and len(a) / sr > fit:
        r = min(1.15, (len(a) / sr) / fit)
    n = int(len(a) * SR / sr / r)
    out = np.interp(np.arange(n) * (sr * r) / SR, np.arange(len(a)), a)
    out = out + 0.35 * (out - lowpass(out, 8))                                       # presence (sound_pt43.punch)
    out = out / (np.abs(out).max() + 1e-9)
    out = np.tanh(out * 1.6) / np.tanh(1.6)
    if who == "LAPTOP":                                                              # a small speaker
        out = out - lowpass(out, 40) * 0.8
        out = out / (np.abs(out).max() + 1e-9)
    return out


def marimba(f, d=0.45):
    t = tt(d)
    return (np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * f * 4 * t) * np.exp(-t * 30)) * np.exp(-t * 7)


def kick():
    t = tt(0.3); f = 50 + 70 * np.exp(-t * 30)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 10)


def clap():
    t = tt(0.12); n = rng.standard_normal(len(t))
    return (n - lowpass(n, 6)) * np.exp(-t * 35) * 0.6


def hat():
    t = tt(0.04)
    return np.diff(rng.standard_normal(len(t)), prepend=0) * np.exp(-t * 90) * 0.3


def music_bed():
    out = np.zeros(L)
    beat = B / 4                                   # 56 frames a bar
    chords = [(261.6, 329.6, 392.0), (196.0, 246.9, 293.7), (220.0, 261.6, 329.6), (174.6, 220.0, 261.6)]
    for ch in range(18):
        r, th, fi = chords[ch % 4]
        t0 = ch * 2 * beat
        for i, f in enumerate((r * 2, th * 2, fi * 2, th * 2)):
            add(out, marimba(f), t0 + i * beat / 2, 0.22)
        add(out, marimba(r / 2, 0.8), t0, 0.35)
        for j in range(2):
            add(out, kick(), t0 + j * beat, 0.32)
            add(out, clap(), t0 + j * beat + beat / 2, 0.2)
        for j in range(8):
            add(out, hat(), t0 + j * beat / 4, 0.09)
    return out


def soft_note(f, d=1.6):
    """the theme 'moved': a slow attack, a long decay, no click"""
    t = tt(d)
    return np.sin(2 * np.pi * f * t) * np.minimum(1, t / 0.04) * np.exp(-t * 2.6)


def soft_theme(t_from):
    """v4: the theme back, soft, under Don's last line and the laptop's eye-roll; its last beat is a pickup into bar 1."""
    out = np.zeros(L)
    beat = B / 4
    chords = [(261.6, 329.6, 392.0), (196.0, 246.9, 293.7), (220.0, 261.6, 329.6), (174.6, 220.0, 261.6)]
    n0 = int(round(t_from / (2 * beat)))
    for ch in range(n0, 18):
        r, th, fi = chords[ch % 4]
        t0 = ch * 2 * beat
        add(out, soft_note(r / 2, 2.2), t0, 0.30)
        for i, f in enumerate((r, fi, th * 2, fi)):
            add(out, soft_note(f), t0 + i * beat / 2, 0.16)
    t1 = 18 * 2 * beat - beat                                        # the pickup: the last beat of the loop
    for j, g in enumerate((0.10, 0.14, 0.20, 0.28)):
        add(out, hat(), t1 + j * beat / 4, g)
    add(out, kick(), t1 + beat / 2, 0.22)
    return out


def ring_out():
    """v4: the music STOPS on the THUD with its chord ringing out (a stop that resolves; a 30 ms cut to zero read as
    a fault, Tomas 9 Dec: 'skamba kaip klaida')."""
    d = 2.6; t = tt(d)
    out = np.zeros(len(t))
    for f, g in ((130.8, 0.5), (261.6, 0.35), (329.6, 0.25), (392.0, 0.25)):
        out += g * (np.sin(2 * np.pi * f * t) + 0.2 * np.sin(2 * np.pi * f * 4 * t) * np.exp(-t * 25)) * np.exp(-t * 2.2)
    return out


def room_tone():
    """v4: the office under everything (never digital zero): a low air hum."""
    n = np.random.default_rng(5).standard_normal(L)
    low = lowpass(lowpass(n, 90), 60)
    low = low / (np.sqrt(np.mean(low ** 2)) + 1e-9)
    t = np.arange(L) / SR
    k = round(100 * L / SR) / (L / SR)                               # a hum that is periodic over the loop
    return low * 0.012 + 0.004 * np.sin(2 * np.pi * k * t)


def room(x, decay=0.5, wet=0.12, seed=3):
    """A short shared room, circular over the loop (tails wrap the seam)."""
    n = int(decay * 2.5 * SR)
    ir = np.random.default_rng(seed).standard_normal(n) * np.exp(-np.arange(n) / SR * 6.9 / decay)
    ir[:int(0.008 * SR)] = 0
    ir = ir / (np.sqrt(np.sum(ir ** 2)) + 1e-9)
    irp = np.zeros(L); irp[:n] = ir
    return x + wet * np.fft.irfft(np.fft.rfft(x) * np.fft.rfft(irp), L)


def slam():
    t = tt(0.4)
    return np.sin(2 * np.pi * 70 * t) * np.exp(-t * 14) + lowpass(rng.standard_normal(len(t)), 20) * np.exp(-t * 40) * 2


def clunk():
    t = tt(0.35)
    s = np.sin(2 * np.pi * 240 * t) * np.exp(-t * 22) + 0.5 * np.sin(2 * np.pi * 410 * t) * np.exp(-t * 30)
    b = np.zeros(len(t)); p = int(0.12 * SR); b[p:] = s[:len(t) - p] * 0.35
    return s + b


def squeak(d=0.75):
    t = tt(d); f = 1400 + 500 * np.sin(t * 40)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-((t - d / 2) / (d / 2.2)) ** 2) * 0.5


def pssht(d=0.55):
    t = tt(d); n = np.diff(rng.standard_normal(len(t)), prepend=0)
    return n * np.minimum(1, t * 60) * np.exp(-t * 4) * 0.9


def typing(d):
    out = np.zeros(int(d * SR)); tpos = 0.0
    while tpos < d - 0.05:
        b = np.sin(2 * np.pi * 2800 * tt(0.012)) * np.exp(-tt(0.012) * 300)
        b += np.diff(rng.standard_normal(len(b)), prepend=0) * 0.3
        p = int(tpos * SR); out[p:p + len(b)] += b * rng.uniform(0.3, 0.6)
        tpos += rng.uniform(0.07, 0.13)
    return out


def chime():
    t = tt(0.6)
    return (np.sin(2 * np.pi * 880 * t) + 0.6 * np.sin(2 * np.pi * 1320 * t)) * np.exp(-t * 6) * 0.5


def thud():
    t = tt(0.3)
    return np.sin(2 * np.pi * 80 * t) * np.exp(-t * 18) + lowpass(rng.standard_normal(len(t)), 15) * np.exp(-t * 50)


def pop():
    t = tt(0.08)
    return np.sin(2 * np.pi * (600 + 900 * t / 0.08) * t) * np.exp(-t * 50)


def whoosh(d=0.4):
    t = tt(d)
    return lowpass(rng.standard_normal(len(t)), 10) * np.sin(np.pi * t / d) * 1.4


# when each line starts, and the most it may last (inside its shot); measured lengths 9 Dec: 1.91 1.18 0.76 0.50 1.32
# 0.47 0.80 1.07 0.57 s
THUD_T = 1.31
LINES = [("DON", "Make it bold! Authentic! Viral!", 0.04, 1.80),
         ("PAM", "Bold and viral!", B + 0.12, 1.20),
         ("RUSH", "Ew. Bold.", 2 * B + 0.30, 0.90),
         ("RUSH", "Bald.", 3 * B + 1.15, 0.60),
         ("LAPTOP", "Did you mean: Bold?", 4 * B + 0.72, 1.15),
         ("RUSH", "No!", 5 * B + 1.30, 0.50),
         ("DON", "...Finally.", 7 * B + 0.08, 0.70),
         ("DON", "A post about me.", 7 * B + 0.74, 1.12),
         ("LAPTOP", "Ugh.", 8 * B + 0.55, 0.60)]
SFX = [(slam, 7 / 30, 0.9), (squeak, B + 0.19, 0.35), (clunk, B + 1.55, 0.6), (pssht, 2 * B + 0.19, 0.5),
       (clunk, 2 * B + 1.60, 0.6), (lambda: typing(0.55), 3 * B + 0.60, 0.5), (chime, 4 * B + 0.75, 0.45),
       (thud, 5 * B + THUD_T, 0.9), (pop, 6 * B + 0.02, 0.5), (chime, 6 * B + 0.10, 0.3), (whoosh, 8 * B + 1.30, 0.5)]


def main(out):
    voice = np.zeros(L); fx = np.zeros(L)
    for who, text, t0, fit in LINES:
        add(voice, say(who, text, fit), t0, 0.9)
    for fn, t0, g in SFX:
        add(fx, fn(), t0, g)
    for j in range(14):                                                            # v4: the like count runs up (bar 7,
        q = j / 13.0                                                                # frames 14-44), ticks slowing
        add(fx, hat(), 6 * B + (14 + 30 * (1 - (1 - q) ** 2)) / 30, 0.16)
    import json
    cues = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "pt_lips.json"))).get("cues", {})
    for i, wd in enumerate(("BOLD!", "AUTHENTIC!", "VIRAL!")):          # v4: each tile lands with a small pop, rising
        if wd in cues:
            add(fx, pop() * (1.0 + 0.0 * i), cues[wd], 0.28)
            add(fx, marimba((523.3, 659.3, 784.0)[i], 0.3), cues[wd], 0.16)
    bed = music_bed()
    env = np.convolve(np.abs(voice) > 0.02, np.ones(int(0.12 * SR)) / int(0.12 * SR), mode="same")
    duck = 1.0 - 0.55 * np.clip(env * 3, 0, 1)                                     # the bed ducks under the voice
    t_hit = 5 * B + THUD_T                                                         # v4: the bed stops ON the thud,
    i0 = int(t_hit * SR)
    gate = np.ones(L); gate[i0:] = 0.0
    gate[i0 - int(0.03 * SR):i0] = np.linspace(1, 0, int(0.03 * SR))
    tail = np.zeros(L); add(tail, ring_out(), t_hit, 0.55)                         # its chord ringing out (2.6 s),
    soft = soft_theme(7 * B)                                                       # then the theme back, soft (bar 8)
    music = room(bed * 0.45 * gate + tail + soft * 0.42, decay=1.2, wet=0.22, seed=9)
    voice = room(voice, decay=0.45, wet=0.10)                                      # one small office for every voice
    mix = voice + room(fx * 0.8, decay=0.45, wet=0.10, seed=4) + music * duck + room_tone()
    mix = mix / (np.abs(mix).max() + 1e-9) * 0.7
    sf.write(out, np.stack([mix, mix], 1).astype(np.float32), SR, subtype="FLOAT")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "pt_loop_mix.wav")
