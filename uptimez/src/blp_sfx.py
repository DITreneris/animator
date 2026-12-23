"""Blooper 1b's effects: the squeaky caster (sound_iwry's motif), the slat, the tag, the robot. Clear in the hall, dull behind the glass, silent under the line.
python3 blp_sfx.py <out.wav>   (times from blp_1b)"""
import sys, re, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, sosfiltfilt
SR = 48000; src = open("blp_1b.py").read()
CUT, END = 1.4, 251 / 30
BACK, STOP, SAY, HUSH, GO, DASH = eval(re.search(r"BACK, STOP, SAY, HUSH, GO, DASH = ([\d., ]+)", src)[1]); HITS = eval(re.search(r"HITS = (\(.+?\))", src)[1])
rng = np.random.default_rng(5); tt = lambda d: np.arange(int(d * SR)) / SR
bp = lambda x, a, b: sosfilt(butter(2, (a, b), "band", fs=SR, output="sos"), x)
hall, room = np.zeros(int(END * SR) + SR), np.zeros(int(END * SR) + SR)


def add(bus, x, t, g): i = int(t * SR); bus[i:i + len(x)] += x * g


def squeak(d, r0, r1=None, f=1450):                                   # one dry chirp a turn, its rate following the speed
    t = tt(d); r = np.linspace(r0, r1 or r0, len(t)); ph = 2 * np.pi * np.cumsum(r) / SR
    p = 2 * np.pi * np.cumsum(f + 260 * np.sin(ph) + 90 * np.sin(2 * np.pi * 13 * t)) / SR
    x = (np.sin(p) + .35 * np.sin(2 * p) + .15 * np.sin(3 * p)) * np.clip(np.sin(ph + 1.2), 0, 1) ** 3
    return x * np.minimum(1, np.minimum(t, d - t) / .04)


def roll(d):
    t = tt(d); return bp(rng.standard_normal(len(t)), 90, 420) * (1 + .4 * np.sin(2 * np.pi * 7 * t)) * np.minimum(1, np.minimum(t, d - t) / .05)


def thud(): t = tt(.3); return np.sin(2 * np.pi * (62 + 50 * np.exp(-t * 40)) * t) * np.exp(-t * 16) + .5 * bp(rng.standard_normal(len(t)), 300, 1800) * np.exp(-t * 60)
def clink(f=2350): t = tt(.25); return (np.sin(2 * np.pi * f * t) + .5 * np.sin(2 * np.pi * f * 1.58 * t)) * np.exp(-t * 28)
def tap(): t = tt(.06); return bp(rng.standard_normal(len(t)), 1200, 4200) * np.exp(-t * 90)                       # the card on the throne
def boop(a, b, d=.11): t = tt(d); f = np.linspace(a, b, len(t)); p = 2 * np.pi * np.cumsum(f) / SR; return (np.sin(p) + .2 * np.sin(2 * p)) * np.minimum(1, np.minimum(t, d - t) / .012)


def film_1b():
    add(hall, squeak(CUT, 4.6), 0, .16); add(hall, roll(CUT), 0, .32)
    for h in HITS:
        add(hall, thud(), h + .15, .75); add(hall, clink(), h + .16, .10); [add(hall, tap(), h + .17 + d, g) for d, g in ((0, .55), (.09, .35), (.17, .2))]
    add(hall, boop(900, 1250), .12, .11); add(hall, boop(1250, 1500, .09), .25, .10)
    add(room, squeak(1.35, 4.6), CUT, .30); add(room, roll(1.35), CUT, .5)
    add(room, squeak(STOP - BACK - .1, 5.2, 2.4), BACK + .1, .32); add(room, roll(STOP - BACK - .1), BACK + .1, .5)
    add(room, squeak(.2, 3.0, 2.0, 1150), STOP - .06, .34)                                                               # the brake
    [add(room, tap(), STOP + d, g) for d, g in ((.17, 1.3), (.52, .8), (.86, .4))]                                        # the tag at the ends of its swing
    add(room, boop(700, 1050, .13), HUSH + .22, .34)                                                                     # "?"
    add(room, squeak(DASH - GO, 2.6, 6.0), GO, .32); add(room, roll(DASH - GO), GO, .55)
    add(room, squeak(END - DASH - .02, 9.0, 9.0, 1600), DASH + .02, .36); add(room, roll(END - DASH - .02), DASH + .02, .8)
    add(room, boop(900, 1900, .42), DASH + .12, .26)                                                                     # wheee


if __name__ == "__main__":
    film_1b()
    L = round(END * SR); lo = sosfiltfilt(butter(2, 1300, fs=SR, output="sos"), room)[:L]; o = hall[:L] + lo
    for i in (0, L): e = 240; w = np.linspace(0, 1, e); o[:e] *= w if i == 0 else 1; o[-e:] *= w[::-1] if i else 1
    sf.write(sys.argv[1], np.stack([o, o], 1), SR, subtype="PCM_24"); print("sfx peak", abs(o).max(), "under the line rms", np.sqrt(np.mean(o[int((SAY + .8) * SR):int(HUSH * SR)] ** 2)))
