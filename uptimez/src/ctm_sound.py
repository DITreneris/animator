"""Coming to the Meeting: the sound pass for the animatic v18 (16 Dec, ledger 160; Tomas: "garso efektai ieškai mūsų
repo … reikia mums paslaptingos muzikos").

Effects from the series' own synths (no licence): sound_on (thump, hiss, metal_click), sound_iwry (squeak),
sound_bc_mix5 (steps, chime), sound_day1_v5 (click, whoosh). The music is a sparse cue on sound_on_jazz's band
(Office Noir: 80 BPM, A minor, walking bass, brushes, vibes), with no horn: it comes in as Father arrives (1.2), stays
under the climb and the office search, drops out for "M… m… boom." and for "Clear." / "Not anymore.", then vibes alone
under the Client's arrival and a soft lounge vamp in the car. It is ducked under every line.

build(tm, out) takes the animatic's timeline (shots with start, len, lines) and writes one 48 kHz mono wav.
"""
import numpy as np
import soundfile as sf

import sound_on_jazz as J
import sound_on as so
import sound_iwry as si
import sound_bc_mix5 as bm
import sound_day1_v5 as d5

SR = 48000
rng = np.random.default_rng(1216)


def put(buf, a, t0, g=1.0):
    J.put(buf, np.asarray(a, dtype=np.float64), t0, g)


def norm(a, peak):
    a = np.asarray(a, dtype=np.float64)
    return a / (np.abs(a).max() + 1e-9) * peak


def lowpass(a, n):
    return np.convolve(a, np.ones(n) / n, mode="same")


# ---------------------------------------------------------------------------------------------------- the effects
def rag(d=0.2):                     # Pam's rag: a short dry squeak (the same on the scalp and on the glass)
    return norm(si.squeak(d, rate=9.0), 0.05)


def glass_thump():                  # the leaf on her face / his forehead on the glass: a dull thump and a little ring
    t = np.arange(int(0.35 * SR)) / SR
    ring = np.sin(2 * np.pi * 2450 * t) * np.exp(-t / 0.05) * 0.15
    return norm(np.pad(so.thump(), (0, len(t) - len(so.thump()))) + ring, 0.28)


def heavy_steps(n, gap):            # the big men: low, padded, in step
    return norm(lowpass(bm.steps(n, gap), 6), 0.14)


def light_steps(n, gap):
    return norm(bm.steps(n, gap), 0.08)


def ding():                         # the lift has arrived
    return norm(bm.chime([1318.5, 1046.5], gap=0.16, d=0.9), 0.12)


def doors(d=0.55):                  # the lift's doors slide (a long soft whoosh) and meet
    w = d5.whoosh(d)
    return norm(lowpass(w, 4), 0.06)


def button():
    return norm(d5.click(1700), 0.10)


def accept():                       # the intercom's light goes green
    t = np.arange(int(0.22 * SR)) / SR
    a = (np.sin(2 * np.pi * 880 * t) * (t < 0.1) + np.sin(2 * np.pi * 1320 * t) * (t >= 0.1)) * np.exp(-(t % 0.1) / 0.06)
    return norm(a, 0.07)


def crackle(d=0.3):                 # the earpieces: a burst of radio static
    n = rng.standard_normal(int(d * SR))
    band = lowpass(n, 3) - lowpass(n, 12)
    gate = (rng.random(len(n)) > 0.6).astype(float)
    gate = lowpass(gate, 200)
    return norm(band * gate * np.sin(np.pi * np.arange(len(n)) / len(n)), 0.05)


def puff():                         # the machine lets out one small grey puff
    return norm(so.hiss(0.4), 0.05)


def clack():                        # the step stool
    return norm(so.metal_click(1400, 0.08), 0.08)


# ---------------------------------------------------------------------------------------------------- the music
def mystery(buf, t0, t1, level):
    """the band without its horn: walking bass, brushes and a quiet ride, the vibes' comp"""
    J.groove(buf, t0, t1, level=level, drums=0.55)


def vibes(buf, t0, t1, level):
    t, bar = t0, 0
    while t < t1 - 0.3:
        J.put(buf, J.chord(J.CHORDS[bar % 4][1], 2.6, 1.0), t, level)
        J.put(buf, J.bass(J.hz(J.CHORDS[bar % 4][0][0]), 1.2), t, level * 0.6)
        t += J.BEAT * 4; bar += 1


def lounge(buf, t0, t1, level):
    """the car's music: a soft major vamp, two beats a chord (the office radio of Downloads Expedition, sparser)"""
    chords = [["C4", "E4", "G4", "B4"], ["A3", "C4", "E4", "G4"], ["D4", "F4", "A4", "C5"], ["G3", "B3", "D4", "F4"]]
    roots = ["C3", "A2", "D3", "G2"]
    beat = 60.0 / 96
    t, i = t0, 0
    while t < t1 - 0.2:
        J.put(buf, J.chord(chords[i % 4], beat * 2, 0.8), t, level)
        J.put(buf, J.bass(J.hz(roots[i % 4]), beat * 1.6), t, level * 0.7)
        t += beat * 2; i += 1


def cut(buf, x0, x1, f=0.12):
    """music out from x0 (a short fade) to x1 (a short fade back)"""
    i0, i1, n = int(x0 * SR), int(x1 * SR), int(f * SR)
    if i0 >= len(buf):
        return
    buf[i0:i0 + n] *= np.linspace(1, 0, min(n, len(buf) - i0))
    buf[i0 + n:i1] = 0
    m = min(n, len(buf) - i1)
    if m > 0:
        buf[i1:i1 + m] *= np.linspace(0, 1, m)


# ---------------------------------------------------------------------------------------------------- the build
EVENTS = [   # shot, seconds into it, sound
    ("0.1", 0.25, lambda: rag()), ("0.1", 0.62, lambda: rag()),
    ("1.1pre", 0.97, glass_thump),
    ("1.1c", 0.60, button), ("1.1c", 0.75, accept),
    ("1.2", 0.0, lambda: heavy_steps(4, 0.26)),
    ("1.3", 0.15, lambda: heavy_steps(3, 0.3)),
    ("1.4b", 1.75, lambda: doors(0.6)),                  # the doors close on "soon" (the test's frames 125-141)
    ("1.5", 0.37, button), ("1.5", 0.70, button), ("1.5", 1.30, lambda: norm(d5.click(1500), 0.14)),
    ("1.6", 0.0, ding), ("1.6", 0.1, doors), ("1.6", 0.55, lambda: heavy_steps(5, 0.24)),
    ("1.7", 0.0, lambda: light_steps(2, 0.3)),
    ("3.1a", 0.88, glass_thump), ("3.1a", 0.98, lambda: rag(0.15)),     # the forehead meets the glass (frame ~27)
    ("3.1b", 0.1, lambda: heavy_steps(3, 0.26)),
    ("3.5", 0.1, lambda: rag(0.16)), ("3.5", 0.35, lambda: rag(0.16)), ("3.5", 0.7, puff), ("3.5", 0.85, lambda: rag(0.16)),
    ("3.6", 0.85, crackle), ("3.6", 1.35, clack), ("3.6", 1.7, clack),
    ("3.6b", 1.3, lambda: rag(0.22)),
    ("2.1", 0.1, lambda: light_steps(3, 0.3)),
    ("2.2", 0.0, ding), ("2.2", 0.1, doors),
    ("2.3b", 0.55, lambda: norm(d5.click(1800), 0.07)),
    ("2.4", 0.0, ding), ("2.4", 0.05, doors),
]


def build(tm, out):
    S = {s["shot"]: s["start"] for s in tm["shots"]}
    E = {s["shot"]: s["start"] + s["len"] for s in tm["shots"]}
    total = tm["total"]
    fx = np.zeros(int(total * SR) + SR)
    for sid, at, f in EVENTS:
        if sid in S:
            put(fx, f(), S[sid] + at)
    mu = np.zeros_like(fx)
    if "1.2" in S and "3.6" in S:
        mystery(mu, S["1.2"], S["3.6"], 0.38)
        if "3.2b" in S:                                           # "M… m… boom." in silence, back after Sofía waits
            back = E.get("1.5w", E["3.2b"])
            cut(mu, S["3.2b"], back)
    if "2.1a" in S and "2.3b" in S:
        vibes(mu, S["2.1a"], S["2.3b"], 0.4)
    if "2.3b" in S and "2.4" in S:
        lounge(mu, S["2.3b"], S["2.4"], 0.22)
    duck = np.ones_like(mu)                                        # under every line: -14 dB
    for s in tm["shots"]:
        for l in s["lines"]:
            i0, i1 = int((l["start"] - 0.1) * SR), int((l["start"] + l["len"] + 0.15) * SR)
            duck[max(0, i0):i1] = 0.2
    duck = np.convolve(duck, np.ones(int(0.08 * SR)) / int(0.08 * SR), mode="same")
    mix = fx + mu * duck
    mix = mix[:int(total * SR)]
    peak = np.abs(mix).max()
    if peak > 0.6:
        mix *= 0.6 / peak
    sf.write(out, mix.astype(np.float32), SR)
    return out
