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


def door_open():                     # v45: the street door: the handle clicks, the heavy leaf swings
    a = np.zeros(int(0.45 * SR))
    c = so.metal_click(1100, 0.06); a[:len(c)] += norm(c, 0.09)
    w = norm(lowpass(d5.whoosh(0.35), 6), 0.05); a[int(0.04 * SR):int(0.04 * SR) + len(w)] += w[:len(a) - int(0.04 * SR)]
    return a


# v45 (Tomas "daryk viska", 17 Dec): the effects lost when shots were renamed or re-timed, put back on today's shots.
# 1.1pre (the LED and the door, frames measured on v44): she presses 0.12, green 1.57, the guard's door 2.25, the leaf
# meets her 2.55 (just before the cut to 1.1); 1.2n: IN_12C (guards 0-1.35, Father and Sofia from ~0.9); 2.1a: the
# Client's walk 0-2.3 (WALK_21B); 2.2b: the lift arrives on the cut.
EVENTS45 = [("1.1pre", 0.12, button), ("1.1pre", 1.57, accept), ("1.1pre", 2.25, door_open),
            ("1.1pre", 2.55, glass_thump), ("1.1pre", 2.62, lambda: rag(0.18)),
            ("1.2n", 0.0, lambda: heavy_steps(5, 0.26)), ("1.2n", 0.95, lambda: light_steps(4, 0.3)),
            ("2.1a", 0.05, lambda: light_steps(7, 0.33)),
            ("2.2b", 0.0, ding)]
DROP45 = [("1.1pre", 0.97)]          # the old leaf-on-her-face thump: since v43's hold it fell at 4.27 s, door still shut

# v46 (Tomas 17 Dec: the v45 effects can't be heard): measured on v45, every new effect sat 4-24 dB under the music.
# Louder takes, a bright glass knock on the hit (phone speakers lose the low thump), and the music ducked under each.
def glass_hit():
    t = np.arange(int(0.4 * SR)) / SR
    knock = (np.sin(2 * np.pi * 820 * t) * np.exp(-t / 0.03) + 0.6 * np.sin(2 * np.pi * 2450 * t) * np.exp(-t / 0.06)
             + 0.35 * np.sin(2 * np.pi * 3900 * t) * np.exp(-t / 0.04))
    th = np.pad(so.thump(), (0, max(0, len(t) - len(so.thump()))))[:len(t)]
    return norm(norm(th, 1.0) * 0.8 + norm(knock, 1.0), 0.55)


def door_open46():
    a = np.zeros(int(0.55 * SR))
    c = norm(so.metal_click(1100, 0.06), 0.32); a[:len(c)] += c
    cr = norm(si.squeak(0.3, rate=3.0), 0.14); i = int(0.05 * SR); a[i:i + len(cr)] += cr[:len(a) - i]
    w = norm(lowpass(d5.whoosh(0.4), 3), 0.2); a[i:i + len(w)] += w[:len(a) - i]
    return a


EVENTS46 = [("1.1pre", 0.12, lambda: norm(d5.click(1700), 0.3)), ("1.1pre", 1.57, lambda: norm(accept(), 0.22)),
            ("1.1pre", 2.25, door_open46), ("1.1pre", 2.55, glass_hit), ("1.1pre", 2.64, lambda: norm(rag(0.18), 0.16)),
            ("1.2n", 0.0, lambda: norm(heavy_steps(5, 0.26), 0.4)), ("1.2n", 0.95, lambda: norm(light_steps(4, 0.3), 0.25)),
            ("2.1a", 0.05, lambda: norm(light_steps(7, 0.33), 0.28)),
            ("2.2b", 0.0, lambda: norm(ding(), 0.32))]
DUCK46 = [("1.1pre", 0.05, 0.5, 0.4), ("1.1pre", 1.5, 0.4, 0.4), ("1.1pre", 2.2, 0.75, 0.35),
          ("1.2n", 0.0, 2.3, 0.6), ("2.1a", 0.0, 2.4, 0.6), ("2.2b", 0.0, 0.9, 0.4)]   # shot, at, length, music gain

# v47 (Tomas 17 Dec, option A): his own door recordings (coming-to-the-meeting/sfx_tomas/rec94-97, m4a + 48 kHz wav)
# in place of the synth door (v46's "door" was a squeak). One event taken whole from each, nothing edited inside it:
# rec97 1.25-1.85 (the handle's click, onset 1.373), rec97 1.80-2.60 (the leaf swinging, faded out), rec96 0.50-1.80 (the
# hit, onset 0.678). Picked by measurement (not by ear): rec94/95 hold quieter clicks, rec96 two loud low hits, rec97 a
# click, a long faint swing and a slam.
import os as _os
_SFXT = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "coming-to-the-meeting", "sfx_tomas")


def take(name, t0, t1, peak, fade_out=0.04):
    a, sr = sf.read(_os.path.join(_SFXT, name + ".wav"))
    a = a if a.ndim == 1 else a.mean(1)
    if sr != SR:
        a = np.interp(np.arange(int(len(a) * SR / sr)) * sr / SR, np.arange(len(a)), a)
    a = a[int(t0 * SR):int(t1 * SR)].copy()
    n = int(0.004 * SR); a[:n] *= np.linspace(0, 1, n)
    m = int(fade_out * SR); a[-m:] *= np.linspace(1, 0, m)
    return norm(a, peak)


# onsets: the handle 5.55 s (1.1pre 2.25), the hit 5.85 s (2.55) as v45-v46
EVENTS47 = [("1.1pre", 0.12, lambda: norm(d5.click(1700), 0.3)), ("1.1pre", 1.57, lambda: norm(accept(), 0.22)),
            ("1.1pre", 2.25 - (1.373 - 1.25), lambda: take("rec97", 1.25, 1.85, 0.35, 0.1)),
            ("1.1pre", 2.30 - (2.008 - 1.80), lambda: take("rec97", 1.80, 2.60, 0.3, 0.25)),   # swing onset 5.60
            ("1.1pre", 2.55 - (0.678 - 0.50), lambda: take("rec96", 0.50, 1.80, 0.55, 0.3)),
            ("1.2n", 0.0, lambda: norm(heavy_steps(5, 0.26), 0.4)), ("1.2n", 0.95, lambda: norm(light_steps(4, 0.3), 0.25)),
            ("2.1a", 0.05, lambda: norm(light_steps(7, 0.33), 0.28)),
            ("2.2b", 0.0, lambda: norm(ding(), 0.32))]

# v48 (Tomas 17 Dec: "97 is the opening and the slam, 96 is being pressed against the glass, 95 the door opening and
# closing, but quiet"): the opening as v47 (rec97's click and swing), the door's hit is rec97's slam (4.30-5.90, onset
# 4.856) at 5.85 s, then her press on the glass rec96 (0.50-1.80, onset 0.678) at 6.00 s (1.1, where she is pressed).
EVENTS48 = [e for e in EVENTS47 if not (e[0] == "1.1pre" and abs(e[1] - (2.55 - (0.678 - 0.50))) < 1e-6)] + [
    ("1.1pre", 2.55 - (4.856 - 4.30), lambda: take("rec97", 4.30, 5.90, 0.55, 0.3)),
    ("1.1", 0.10 - (0.678 - 0.50), lambda: take("rec96", 0.50, 1.80, 0.42, 0.3))]

# v49 (Tomas 17 Dec: 1.3, Father walking into the lift, back in place of the still 1.4a): his steps at the v46 level,
# the old quiet "1.3" steps dropped.
EVENTS49 = EVENTS48 + [("1.3", 0.15, lambda: norm(heavy_steps(3, 0.3), 0.32))]
DROP49 = DROP45 + [("1.3", 0.15)]
DUCK49 = DUCK46 + [("1.3", 0.1, 1.0, 0.6)]

EVENTS25 = [("3.4a", 0.55, lambda: norm(d5.click(900), 0.12)), ("3.4a", 1.62, glass_thump)]   # the plant: box in, lid shut


def build(tm, out, spans=None, extra=(), one=False, drop=(), fxduck=()):
    """spans (v23, opt-in): the music as a list of (cue, first shot, last shot) for an intercut order; None = the
    block order's spans below, as in v18-v22"""
    S = {s["shot"]: s["start"] for s in tm["shots"]}
    E = {s["shot"]: s["start"] + s["len"] for s in tm["shots"]}
    total = tm["total"]
    fx = np.zeros(int(total * SR) + SR)
    for sid, at, f in list(EVENTS) + list(extra):
        if (sid, at) in drop:                     # v45 opt-in: an effect left in the wrong place
            continue
        if sid in S:
            put(fx, f(), S[sid] + at)
    mu = np.zeros_like(fx)
    if one:                                       # v44 (Tomas): one music under the whole film, no switches at cuts
        mystery(mu, 0.0, total, 0.38)
        if "3.2b" in S:                                           # "Mm… boom." in silence (kept)
            cut(mu, S["3.2b"], E["3.2b"])
    elif spans is not None:
        cue = {"mystery": (mystery, 0.38), "vibes": (vibes, 0.4), "lounge": (lounge, 0.22)}
        for name, a, b in spans:
            fn, lv = cue[name]
            fn(mu, S[a], E[b], lv)
        if "3.2b" in S:                                           # "M… m… boom." in silence
            cut(mu, S["3.2b"], E["3.2b"])
    elif "1.2" in S and "3.6" in S:
        mystery(mu, S["1.2"], S["3.6"], 0.38)
        if "3.2b" in S:                                           # "M… m… boom." in silence, back after Sofía waits
            back = E.get("1.5w", E["3.2b"])
            cut(mu, S["3.2b"], back)
    if not one and "2.1a" in S and "2.3b" in S:
        vibes(mu, S["2.1a"], S["2.3b"], 0.4)
    if not one and "2.3b" in S and "2.4" in S:
        lounge(mu, S["2.3b"], S["2.4"], 0.22)
    duck = np.ones_like(mu)                                        # under every line: -14 dB
    for s in tm["shots"]:
        for l in s["lines"]:
            i0, i1 = int((l["start"] - 0.1) * SR), int((l["start"] + l["len"] + 0.15) * SR)
            duck[max(0, i0):i1] = 0.2
    for sid, at, ln, g in fxduck:                 # v46 opt-in: the music down under an effect
        if sid in S:
            i0, i1 = int((S[sid] + at) * SR), int((S[sid] + at + ln) * SR)
            duck[max(0, i0):i1] = np.minimum(duck[max(0, i0):i1], g)
    duck = np.convolve(duck, np.ones(int(0.08 * SR)) / int(0.08 * SR), mode="same")
    mix = fx + mu * duck
    if one:                                       # a room under everything: no digital silence anywhere
        rng = np.random.default_rng(7)
        n_ = rng.standard_normal(len(mix))
        for _ in range(3):
            n_ = np.convolve(n_, np.ones(24) / 24, mode="same")              # dark, soft
        n_ *= 10 ** (-52 / 20) / (np.sqrt((n_ ** 2).mean()) + 1e-12)
        mix = mix + n_
    mix = mix[:int(total * SR)]
    peak = np.abs(mix).max()
    if peak > 0.6:
        mix *= 0.6 / peak
    sf.write(out, mix.astype(np.float32), SR)
    return out
