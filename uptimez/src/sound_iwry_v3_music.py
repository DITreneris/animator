"""I Will Replace You v3: a music bed with a beat (Tomas 11 Dec: "reikia uždėti muzikytę su beat'u").
Three candidates, synthesized (no licence), whole bars over the 25.0 s loop so the music has no join
(rules-sound 3, rules-loops: notes past the end wrap to the start):
  A  "Cafeteria funk": 96 bpm, 10 bars. Kick, clap on 2 and 4, eighth hats, a bouncy bass, plucked 7th chords.
  B  "Robot bounce": 144 bpm, 15 bars. Four-on-the-floor kick, offbeat hats, a square-ish bass arp, a blip lead.
  C  "Lo-fi lunch": 96 bpm, 10 bars, swung. A soft boom-bap, a warm bass, muted plucked chords.
The bed ducks 6 dB under the v2 track's voices (speech-band envelope) and sits 12 dB under them while they speak
(rules-sound 4: 10-14 dB; measured, GAIN per candidate).
Usage: python3 sound_iwry_v3_music.py <v2 mp4> <A|B|C> <out.wav>"""
import sys
import subprocess
import numpy as np
import soundfile as sf
import types
if "kokoro_onnx" not in sys.modules:              # sound_iwry loads the voice model on import; no voices are made here
    try:
        import kokoro_onnx  # noqa: F401
    except ImportError:
        sys.modules["kokoro_onnx"] = types.SimpleNamespace(Kokoro=lambda *a, **k: None)
import sound_fs_music as fm
import sound_iwry_v3 as s3

SR = fm.SR
L = int(SR * 25.0)
rng = np.random.default_rng(311)
tt, hz, pluck, bass = fm.tt, fm.hz, fm.pluck, fm.bass


GAIN = {"A": 0.55, "B": 0.40, "C": 0.67}   # bed 12 dB under the voices while they speak


def put(out, a, t, g=1.0):
    i = int(round(t * SR)) % L
    n = len(a)
    first = min(n, L - i)
    out[i:i + first] += a[:first] * g
    if n > first:                                 # the tail wraps across the seam
        out[:n - first] += a[first:] * g


def kick(d=0.32, f0=110, f1=44):
    t = tt(d)
    f = f1 + (f0 - f1) * np.exp(-t * 28)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9) * np.minimum(1, t / 0.002)


def hat(d=0.05, k=90):
    t = tt(d)
    n = rng.standard_normal(len(t))
    n = n - np.convolve(n, np.ones(4) / 4, "same")   # high-passed noise
    return n * np.exp(-t * k) * 0.5


def snap(d=0.16):
    return fm.clap(d)


def boom(d=0.4):
    return kick(d, 90, 40) * 1.1


def square(m, d, decay=6.0):
    t = tt(d); f = hz(m)
    a = sum(np.sin(2 * np.pi * f * h * t) / h for h in (1, 3, 5, 7))
    return a * np.exp(-t * decay) * np.minimum(1, t / 0.004) * 0.6


def blip(m, d=0.14):
    t = tt(d); f = hz(m)
    return np.sin(2 * np.pi * f * t) * np.exp(-t * 22) * np.minimum(1, t / 0.002)


def muted(ms, d):
    return sum(pluck(m, d, 0.6) for m in ms) * 0.35


def bed(kind):
    out = np.zeros(L)
    if kind in ("A", "C"):
        bpm, bars = 96.0, 10
    else:
        bpm, bars = 144.0, 15
    b = 60.0 / bpm                                # one beat
    assert abs(bars * 4 * b - 25.0) < 1e-9
    prog = [(43, (59, 62, 65, 69)), (45, (60, 64, 67, 71)), (50, (60, 65, 69, 72)), (43, (59, 62, 65, 69))]
    for bar in range(bars):
        t0 = bar * 4 * b
        root, ch = prog[bar % 4]
        sw = (lambda x: x) if kind != "C" else (lambda x: x + (0.17 * b if (x / (b / 2)) % 2 >= 0.999 else 0))
        if kind == "A":
            for k_ in (0, 1.5, 2.5):
                put(out, kick(), t0 + k_ * b, 0.55)
            for k_ in (1, 3):
                put(out, snap(), t0 + k_ * b, 0.30)
            for e in range(8):
                put(out, hat(), t0 + e * b / 2, 0.10 if e % 2 else 0.14)
            for k_, m in ((0, root), (0.75, root + 12), (1.5, root + 7), (2.5, root), (3.25, root + 10)):
                put(out, bass(m, 0.35), t0 + k_ * b, 0.42)
            put(out, fm.chord(ch, 0.5), t0 + 0.5 * b, 0.16)
            put(out, fm.chord(ch, 0.4), t0 + 2.5 * b, 0.12)
        elif kind == "B":
            for k_ in range(4):
                put(out, kick(0.25, 120, 50), t0 + k_ * b, 0.55)
                put(out, hat(0.04, 120), t0 + k_ * b + b / 2, 0.15)
            for e in range(8):
                put(out, square(root + (0, 12, 7, 12)[e % 4], b / 2 * 0.9), t0 + e * b / 2, 0.22)
            if bar % 2 == 1:
                for k_, m in ((0, 74), (0.5, 76), (1, 79), (2, 76)):
                    put(out, blip(m + 0), t0 + k_ * b, 0.16)
        else:                                     # C: swung lo-fi
            for k_ in (0, 2.5):
                put(out, boom(), t0 + k_ * b, 0.55)
            for k_ in (1, 3):
                put(out, snap(0.2), t0 + k_ * b, 0.22)
            for e in range(8):
                put(out, hat(0.04, 110), sw(t0 + e * b / 2), 0.08)
            for k_, m in ((0, root), (1.5, root + 7), (2, root + 12), (3.5, root + 3)):
                put(out, bass(m, 0.5, 3.5), sw(t0 + k_ * b), 0.40)
            put(out, muted(ch, 1.2), t0, 0.5)
            put(out, muted(ch, 0.8), sw(t0 + 2.5 * b), 0.35)
    return out / max(1e-9, np.max(np.abs(out)))


def voice_env(track):
    """0..1: how much speech the v2 track has (300-3400 Hz energy, attack 30 ms, release 250 ms)."""
    spec = np.fft.rfft(track)
    f = np.fft.rfftfreq(len(track), 1 / SR)
    spec[(f < 300) | (f > 3400)] = 0
    band = np.fft.irfft(spec, len(track))
    w = int(0.03 * SR)
    rms = np.sqrt(np.convolve(band ** 2, np.ones(w) / w, "same"))
    gate = np.clip((20 * np.log10(rms + 1e-9) + 42) / 10, 0, 1)   # -42 dBFS: nothing, -32: full speech
    env = np.zeros_like(gate)
    a, r = 1 - np.exp(-1 / (0.03 * SR)), 1 - np.exp(-1 / (0.25 * SR))
    e = 0.0
    for _ in range(2):                            # twice round: the loop's start carries the end's state
        for i in range(0, len(gate), 48):
            g = gate[i]
            e += ((a if g > e else r) * 48) * (g - e)
            e = min(1.0, max(0.0, e))
            env[i:i + 48] = e
    return env


if __name__ == "__main__":
    src, kind, dst = sys.argv[1], sys.argv[2], sys.argv[3]
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.float32).astype(np.float64)[:L]
    a = np.pad(a, (0, L - len(a)))
    fx = np.zeros(L)
    s3.add(fx, s3.tick(3400), 24.43, 0.18)        # v3's own foley, as sound_iwry_v3
    m = bed(kind)
    duck = 10 ** (-6 * voice_env(a) / 20)
    out = a + fx + m * GAIN[kind] * duck
    sf.write(dst, np.stack([out, out], 1), SR, subtype="FLOAT")
    print(kind, "peak", round(float(np.max(np.abs(out))), 3), "duck min dB", round(20 * np.log10(duck.min()), 1))
