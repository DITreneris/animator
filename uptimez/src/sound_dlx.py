"""Sound for the Downloads Expedition loop (9 bars on the beat, 504 frames, 16.8 s). The series voices and the
synthesised effects of sound_pt_loop; no music (review 9 Dec: an ordinary office procedure, no comic effects):
the office is its room tone, the wall clock on every beat and Pam's typing; the shaft is a low drone; the shredder
is its motor. Every effect on its picture's contact frame (rules-sound).
Usage: python3 sound_dlx.py OUT.wav"""
import sys
import numpy as np
import soundfile as sf
import sound_pt_loop as S
import dlx_loop as L

SR = S.SR
F = 1 / 30.0
T = [f * F for f in L.STARTS]                    # the bars' starts, s
DUR = L.N * F
assert abs(DUR * SR - S.L) < 2, "the two loops are the same length; S.add wraps at S.L"
LINES = [("PAM", "Where's the final?", T[0] + 0.06, 1.05),
         ("RUSH", "Got it.", T[4] + 0.13, 0.60),
         ("PAM", "New version.", T[5] + 0.10, 0.95),
         ("DON", "Got the original?", T[6] + 0.07, 1.08),
         ("RUSH", "Downloads.", T[6] + 1.17, 0.69)]
rng = np.random.default_rng(23)


def fade(x, a=0.05, b=0.08):
    n1, n2 = int(a * SR), int(b * SR)
    x = x.copy(); x[:n1] *= np.linspace(0, 1, n1); x[-n2:] *= np.linspace(1, 0, n2)
    return x


def motor(d):
    """The office shredder: the motor runs up, a steady hum with the cutters' grind, runs down."""
    t = S.tt(d)
    f = 58 + 52 * np.clip(t / 0.18, 0, 1) - 40 * np.clip((t - (d - 0.25)) / 0.25, 0, 1)
    ph = 2 * np.pi * np.cumsum(f) / SR
    hum = sum(np.sin(ph * h) / h for h in (1, 2, 3, 4, 6))
    grind = S.lowpass(rng.standard_normal(len(t)), 6) * (0.6 + 0.4 * np.sin(2 * np.pi * 23 * t))
    x = hum * 0.5 + (grind - S.lowpass(grind, 60)) * 1.4
    return fade(x / np.abs(x).max(), 0.04, 0.22)


def drone(d):
    t = S.tt(d)
    x = np.sin(2 * np.pi * 49 * t) + 0.6 * np.sin(2 * np.pi * 73.7 * t + 0.4 * np.sin(2 * np.pi * 0.31 * t))
    x = x + 0.5 * S.lowpass(rng.standard_normal(len(t)), 400) * 6
    return fade(x / np.abs(x).max(), 0.35, 0.45)


def scrape(d=0.28):
    """The desk's feet dragged over the floor."""
    t = S.tt(d)
    x = S.lowpass(rng.standard_normal(len(t)), 8) * (0.7 + 0.3 * np.sin(2 * np.pi * 37 * t)) * np.exp(-t * 9)
    x = x - S.lowpass(x, 80)
    return fade(x / (np.abs(x).max() + 1e-9), 0.004, 0.1)


def drip():
    t = S.tt(0.5)
    f = 1500 + 900 * np.exp(-t * 60)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 28)


def beep():
    t = S.tt(0.14)
    return fade(np.sin(2 * np.pi * 1760 * t) * 0.8, 0.004, 0.02)


def motor2(d, load_from, load_to):
    """The motor under load: its pitch sags while the beard is in it, and comes back before it stops."""
    t = S.tt(d)
    sag = np.clip((t - load_from) / 0.3, 0, 1) * (1 - np.clip((t - load_to) / 0.2, 0, 1))
    f = (58 + 52 * np.clip(t / 0.18, 0, 1) - 40 * np.clip((t - (d - 0.25)) / 0.25, 0, 1)) * (1 - 0.14 * sag)
    ph = 2 * np.pi * np.cumsum(f) / SR
    hum = sum(np.sin(ph * h) / h for h in (1, 2, 3, 4, 6))
    grind = S.lowpass(rng.standard_normal(len(t)), 6) * (0.6 + 0.4 * np.sin(2 * np.pi * 23 * t)) * (0.55 + 0.75 * sag)
    x = hum * 0.5 + (grind - S.lowpass(grind, 60)) * 1.4
    return fade(x / np.abs(x).max(), 0.04, 0.22)


def creak(d=0.32):
    t = S.tt(d)
    f = 240 + 70 * np.sin(2 * np.pi * 3.1 * t)
    x = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * S.lowpass(rng.standard_normal(len(t)), 30) * 6
    return fade(S.lowpass(x, 5) / (np.abs(x).max() + 1e-9), 0.03, 0.12)


OFFICE = [(0, 1), (3, 9)]                        # bars heard in the office (1 and 4-9), by index ranges
SFX = [(creak, T[0] + 5 * F, 0.30), (creak, T[0] + 13 * F, 0.26), (S.tick, T[0] + 22 * F, 0.35),      # the rope; the lamp
       (S.thud, T[0] + 33 * F, 0.50), (scrape, T[0] + 33 * F, 0.55), (lambda: scrape(0.16), T[0] + 39 * F, 0.20),   # the desk jerks and settles
       (creak, T[3] + 4 * F, 0.26), (creak, T[3] + 13 * F, 0.26), (S.pat, T[3] + 23 * F, 0.22), (S.slam, T[3] + 32 * F, 0.55),
       (S.pat, T[4] + 18 * F, 0.22), (lambda: S.rustle(0.2), T[4] + 17 * F, 0.20),
       (lambda: S.rustle(0.32), T[5] + 3 * F, 0.24), (lambda: S.rustle(0.25), T[5] + 37 * F, 0.24),
       (S.pat, T[6] + 34 * F, 0.20), (S.pat, T[6] + 43 * F, 0.18), (S.pat, T[6] + 52 * F, 0.14),          # Don's steps, going
       (S.tick, T[7] + 4 * F, 0.30), (lambda: motor2(62 * F, 20 * F, 56 * F), T[7] + 4 * F, 0.50),     # one run: the sheet, then the beard under load
       (lambda: S.rustle(0.3), T[7] + 5 * F, 0.20), (S.tick, T[7] + 66 * F, 0.22), (beep, T[7] + 69 * F, 0.16),
       (lambda: S.squeak(0.3), T[8] + 6 * F, 0.22), (S.pat, T[8] + 12 * F, 0.14), (S.pat, T[8] + 20 * F, 0.14),
       (lambda: S.rustle(0.2), T[8] + 32 * F, 0.16)]                                                  # the door; two steps; the rope taken up
CAVE = [(lambda: S.whoosh(0.8), T[1] + 2 * F, 0.16), (creak, T[1] + 10 * F, 0.22), (S.tick, T[1] + 27 * F, 0.22),
        (drip, T[1] + 48 * F, 0.30),                                                                   # the hold: one drop
        (lambda: S.rustle(0.35), T[2] + 2 * F, 0.22), (lambda: S.rustle(0.4), T[2] + 12 * F, 0.32)]


def main(out):
    voice = np.zeros(S.L); fx = np.zeros(S.L); bed = np.zeros(S.L)
    for who, text, t0, fit in LINES:
        S.add(voice, S.say(who, text, fit), t0, 0.9)
    for fn, t0, g in SFX:
        S.add(fx, fn(), t0, g)
    office = np.zeros(S.L)
    for a, b in OFFICE:
        t0, t1 = T[a], (T[b] if b < 9 else DUR)
        i0, i1 = int(t0 * SR), int(t1 * SR)
        office[i0:i1] = 1.0
        beat = 14 * F
        n = int(round((t1 - t0) / beat))
        for j in range(n):                                               # the wall clock, on the beat
            S.add(fx, S.tick(), t0 + j * beat, 0.10 if j % 2 == 0 else 0.07)
    office = S.lowpass(office, int(0.04 * SR))
    for a, b, g in ((0, 1, 0.16), (4, 7, 0.26), (8, 9, 0.22)):          # Pam types whenever we are upstairs (not at the shredder's end of the room)
        t0, t1 = T[a], (T[b] if b < 9 else DUR)
        S.add(fx, fade(S.typing(t1 - t0 - 0.1), 0.05, 0.1), t0 + 0.05, g)
    S.add(bed, drone(34 * F + 0.1), T[1] - 0.1, 0.30)                    # the shaft; it stops when the light finds KEVIN
    S.add(bed, drone(T[3] - T[2] + 0.1), T[2] - 0.05, 0.30)              # and is there again at the bottom
    cave = np.zeros(S.L)
    for fn, t0, g in CAVE:
        S.add(cave, fn(), t0, g)
    tone = S.room_tone() * office
    voice = S.room(voice, decay=0.45, wet=0.10)
    fx = S.room(fx * 0.8, decay=0.45, wet=0.10, seed=4)
    bed = S.room(bed, decay=1.6, wet=0.3, seed=9)
    fx = fx + S.room(cave * 0.8, decay=1.5, wet=0.38, seed=6)            # down there everything rings longer
    mix = voice + fx + bed + tone
    g = 0.7 / (np.abs(mix).max() + 1e-9)
    sf.write(out, np.stack([mix, mix], 1).astype(np.float32) * g, SR, subtype="FLOAT")
    db = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) * g + 1e-9)
    print("bar   voice     fx    bed   room")
    for b in range(9):
        sl = slice(int(T[b] * SR), int((T[b + 1] if b < 8 else DUR) * SR))
        print("%3d  %6.1f %6.1f %6.1f %6.1f" % (b + 1, db(voice[sl]), db(fx[sl]), db(bed[sl]), db(tone[sl])))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "dlx_loop_mix.wav")
