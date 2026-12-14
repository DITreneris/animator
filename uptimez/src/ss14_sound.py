"""Secret Santa v14 sound: ss_sound_v6.py (v13's mix) with one change (Tomas 14 Dec, the motion audit "darom": the THUNK
lands exactly on its impact frame). v13 stamped HR's THUNK at 9.955 s, under Don's "approved!"; v14 shows the THUNK as the
robot's own shot after his line (ss14_animatic: 10.85-11.40), so the stamp, its ding and the sting it cuts dead move to
THUNK_V13 (v13 seconds; the impact frame of ss14_motion). Everything else is v6's. Writes ss_mix_v14.wav (v13 time).
v6's own docstring follows.
"""
THUNK_V13 = 10.95

"""v6 (30 Nov), for ss_anim6.py: the new first second: a soft whoosh as the tag goes up (0.10 s), the kiss (0.27 s), THUNK on
DON (0.75 s), THUNK on the kiss (0.92 s; the times of the drawings, 12 a second), then v5's pull-out whoosh; the old
cold open's lift, kiss, stamp and cap pop are gone. Voices and everything after 1.3 s as v5. Writes ss_mix_v6.wav.
v5 (18 Nov), for ss_anim5.py: the cold open 1.3x slower (0..1 s -> 0..1.3 s), everything after it 0.3 s later.
Writes ss_mix_v5.wav. v4 (18 Nov), for ss_anim4.py: the cold open retimed (her head comes down 0.06 s, the kiss 0.24 s, back up 0.34 s,
THUNK 0.66 s, the cap 0.86 s). Writes ss_mix_v4.wav. v3 (18 Nov), a copy of ss_sound.py (kept) for ss_anim3.py: the cold open's tag whoosh, the kiss, the THUNK on the
kiss, and the cap pop moved to the later uncap. Writes ss_mix_v3.wav (the lip data is v1's, unchanged: ss_lips_v3.json).

Sound for "Secret Santa", animatic v1. The takes (ss_takes/, ss_takes_v1.json) are placed by ss_timing.remap; the
effects are written in storyboard-v2 time (ss_sb.py) and placed the same way. An original soft jingle-bell bed (glock
melody, sleigh-bell shakes, a low bass, about 110 bpm, G-Em-C-D) ducks under the lines, goes low under Pam's hurt and
her tag (7-9) and drops out entirely with the kiss stamp (13): Pam's stare and the robot's lines play in the quiet.
Don's entrance gets a tiny heroic brass sting, cut dead by the robot's THUNK. The three stamps grow: THUNK, THUNK!,
THUNK. (take A). Synth effects only.
Usage: python3 ss_sound.py -> ss_mix_v1.wav, ss_lips_v1.json (per-frame loudness for lip-sync)"""
import json
import numpy as np
import soundfile as sf
import sound_iwry as si
import sound_xmas as sx
import ss_sb
import ss_timing as T

SR = si.SR
P = ss_sb.PANELS
DUR = round(T.duration(P) + 0.8 + 0.3 + 16 / 30.0 + 0.45, 3)
L = int(SR * DUR)
rng = np.random.default_rng(61)
add, lp, tt = si.add, si.lp, si.tt
TAKES = json.load(open("ss_takes_v1.json"))
START = {fn.__name__: t0 for t0, t1, fn in P}


EXTRA, HOLD_AT = 0.8, 38.951                       # v4.1: the film is 0.8 s longer after the tags insert (ss_anim4)


WONT_AT, WONT_HOLD = 1139 / 30.0, 16 / 30.0       # v6.2b: the hold after "He won't." (ss_anim6)


def R(t):
    a = T.remap(t, P)
    a = a + EXTRA if a > HOLD_AT else a
    a = a * 1.3 if a <= 1.0 else a + 0.3                        # v5
    a = a + WONT_HOLD if a >= WONT_AT - 2 / 30.0 else a
    import ss_anim6 as A6                                       # v7: the slow glasses-off (ss_anim6.STRETCH)
    return A6.unwarp(a)


# ---------------------------------------------------------------- effects
def pop(f0=520, d=0.09):
    t = tt(d)
    return np.sin(2 * np.pi * (f0 + 900 * t / d) * t) * np.exp(-t * 45)


def click(f=3000, g=1.0):
    t = tt(0.05)
    return (np.sign(np.sin(2 * np.pi * f * t)) * 0.4 + lp(rng.standard_normal(len(t)), 1)) * np.exp(-t * 110) * g


def ding(f=1320, d=0.8):
    t = tt(d)
    return (np.sin(2 * np.pi * f * t) + 0.4 * np.sin(2 * np.pi * 2 * f * t)) * np.exp(-t * 5)


def buzz(d=0.45):
    t = tt(d)
    return np.sign(np.sin(2 * np.pi * 110 * t)) * 0.45 * np.minimum(1, (d - t) * 20)


def thud(f=70, d=0.5):
    t = tt(d)
    return (np.sin(2 * np.pi * f * t) + 0.5 * lp(rng.standard_normal(len(t)), 20)) * np.exp(-t * 9)


def stamp(weight):
    """1: an ordinary office THUNK; 2: THUNK!, heavier, a wood crack; 3: THUNK., the biggest, a low boom under it."""
    a = np.zeros(int(0.35 * SR))
    add(a, sx.thunk(0.25, 120), 0.0, 0.7); add(a, thud(90, 0.3), 0.0, 0.5)
    if weight >= 2:
        a = np.concatenate([a, np.zeros(SR)])[:int(0.6 * SR)]
        add(a, thud(65, 0.5), 0.0, 0.8)
        add(a, lp(rng.standard_normal(int(0.05 * SR)), 1) * np.exp(-tt(0.05) * 60), 0.0, 0.5)
    if weight >= 3:
        a = np.concatenate([a, np.zeros(SR)])
        add(a, sx.boom(), 0.0, 0.9)
    return a * (0.8, 1.0, 1.15)[weight - 1]


def sting(cut=0.42):
    """A tiny heroic brass sting (saw-ish triad, a rising fifth), cut dead after `cut` seconds."""
    t = tt(cut)
    out = np.zeros(len(t))
    for f in (196, 247, 294, 392):
        ph = 2 * np.pi * f * t * (1 + 0.003 * np.sin(2 * np.pi * 5 * t))
        out += sum(np.sin(h * ph) / h for h in range(1, 7))
    out *= np.minimum(1, t / 0.02)
    return out / np.max(np.abs(out)) * 0.6


def squeak(d=0.22):
    t = tt(d)
    f = 2400 + 500 * np.sin(2 * np.pi * 9 * t)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / d) * 0.35


def scratch(d):
    n = rng.standard_normal(int(d * SR))
    t = tt(d)
    g = 0.5 + 0.5 * np.abs(np.sin(2 * np.pi * 7 * t))
    return (n - lp(n, 3)) * g * np.sin(np.pi * t / d) * 0.12


def mwah():
    t = tt(0.16)
    smack = lp(rng.standard_normal(len(t)), 2) * np.exp(-t * 60) * 0.6
    tone = np.sin(2 * np.pi * (300 - 120 * t / 0.16) * t) * np.exp(-t * 18) * 0.4
    return smack + tone


# ---------------------------------------------------------------- the bed
def bells(d=0.18):
    out = np.zeros(int(d * SR))
    for i in range(6):
        add(out, np.sin(2 * np.pi * (5200 + 900 * rng.random()) * tt(0.04)) * np.exp(-tt(0.04) * 110), i * 0.022, 0.35)
    return out


def bed(d):
    out = np.zeros(int(d * SR) + SR)
    beat = 60 / 110
    roots = (196, 165, 131, 147)                                     # G, Em, C, D
    melody = [784, 740, 659, 587, 659, 740, 784, 0, 659, 587, 523, 494, 523, 587, 659, 0]
    n = int(d / (beat / 2)) + 1
    for i in range(n):
        bar = (i // 8) % 4
        m = melody[i % 16]
        if m and i % 2 == 0:
            add(out, sx.glock(m, 0.5), i * beat / 2, 0.30)
        if i % 4 == 0:
            t = tt(0.5)
            add(out, np.sin(2 * np.pi * roots[bar] / 2 * t) * np.exp(-t * 5), i * beat / 2, 0.55)
        add(out, bells(), i * beat / 2, 0.22 if i % 2 == 0 else 0.12)
    return out[:int(d * SR)]


def ring(roots=(392, 494, 587, 784), d=2.6, tau=0.55):
    """v14: the last chord rings out (rules-sound 2: 1.5-2.5 s, never a gate): glock partials and a soft low root,
    exponential decay, about -40 dB at 2.2 s."""
    t = tt(d)
    out = np.zeros(len(t))
    for f in roots:
        out += (np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 4)) * 0.25
    out += 0.5 * np.sin(2 * np.pi * roots[0] / 4 * t)
    return out * np.exp(-t / tau) * np.minimum(1, t / 0.004)


def theme(d):
    """v14: the theme come back soft (rules-sound 2): the glock tune and the bass of bed(), no sleigh bells."""
    out = np.zeros(int(d * SR) + SR)
    beat = 60 / 110
    roots = (196, 165, 131, 147)
    melody = [784, 740, 659, 587, 659, 740, 784, 0, 659, 587, 523, 494, 523, 587, 659, 0]
    for i in range(int(d / (beat / 2)) + 1):
        bar = (i // 8) % 4
        m = melody[i % 16]
        if m and i % 2 == 0:
            add(out, sx.glock(m, 0.5), i * beat / 2, 0.30)
        if i % 4 == 0:
            t = tt(0.5)
            add(out, np.sin(2 * np.pi * roots[bar] / 2 * t) * np.exp(-t * 5), i * beat / 2, 0.55)
    return out[:int(d * SR)]


# Tomas 14 Dec ("mes jau turejome sofia irasyta musu repo"): Don's "Sofía." (take 8, heard "Soviet" by Whisper even
# alone) replaced by the word from the series' own recording on_voices/don_sofia.wav ("Sofía, did you steal my heart?"),
# 0.06-0.62 s, 30 ms fade out, matched to take 8's RMS: Whisper hears "Sophia".
TAKE_V14 = {8: "ss_takes_v14/08_don_sofia.npy"}
SOFIA_LEN = 0.56

BED_UNDER = 12.0          # dB under the voices while they speak (rules-sound 4: 10-14; at 17 nobody hears it)
TARGET_LUFS, CEIL_DB = -16.0, -2.2      # the AAC encode overshoots by ~0.7 dB (v14k 540: -0.9 dBTP)


def mix():
    import ss14_timemap as TM
    D14 = TM.duration()
    L14 = int(D14 * SR)

    def at(t13):
        return TM.m14(t13)

    def put(buf, a, t13, g=1.0):
        t = at(t13)
        if t is not None:
            add(buf, a, t, g)
    voice = np.zeros(L14)
    lines = []
    for l in TAKES:
        a = np.load(TAKE_V14.get(l["id"], "ss_takes/%02d.npy" % l["id"]))
        a0 = R(START[l["panel"]] + l["at"])
        put(voice, a, a0)
        lines.append((l["who"], l["text"], at(a0), a))
    fx = np.zeros(L14)

    def addf(a, t, g=1.0):
        put(fx, a, R(t), g)
    S = START
    put(fx, sx.whoosh(0.14), 0.10, 0.20)
    put(fx, mwah(), 0.27, 0.75)
    put(fx, ding(1976, 0.35), 0.48, 0.18)
    put(fx, sx.whoosh(0.25), 1.30, 0.25)
    addf(click(3400, 0.5), S["s2b"] + 0.05, 0.5)
    addf(thud(65, 0.5), S["s3b"], 1.0); addf(sx.thunk(0.2, 140), S["s3b"] + 0.02, 0.6)
    cut = THUNK_V13 - R(S["s3b"] + 0.05)
    addf(sting(cut), S["s3b"] + 0.05, 0.35)
    put(fx, stamp(1), THUNK_V13, 0.8); put(fx, ding(1568, 0.5), THUNK_V13 + 0.05, 0.15)
    addf(click(2600, 0.6), S["s4b"] + 0.55, 0.6)
    addf(pop(), S["s4b"] + 2.05, 0.4)
    addf(squeak(), S["s6b"] + 0.8, 0.5); addf(ding(2640, 0.4), S["s6b"] + 0.95, 0.12)
    addf(scratch(0.75), S["s8b"] + 0.25, 1.0); addf(scratch(0.65), S["s8b"] + 1.15, 1.0)
    addf(mwah(), S["s8b"] + 1.95, 0.7)
    addf(buzz(), S["s10b"] + 0.25, 0.3)
    addf(stamp(1), S["s11b"] + 0.33, 1.0)
    addf(stamp(2), S["s12b"] + 0.4, 1.0)
    addf(stamp(3), S["s13b"] + 0.95, 1.0)
    addf(thud(110, 0.25), S["s15b"] + 1.1, 0.5)
    addf(sx.rustle(0.5), S["s15b"] + 1.8, 0.5)
    addf(ding(), S["s15b"] + 3.3, 0.35); addf(stamp(1), S["s15b"] + 3.3, 0.35)
    addf(sx.rustle(0.35), S["s16b"] + 0.05, 0.4)

    # the music, in v14 time
    T3 = at(R(S["s13b"] + 0.95))                      # stamp 3: the music stops ON the hit
    TA = at(R(S["s15b"] + 3.3))                       # APPROVED: the theme's button
    TR = at(36.34) - 0.6                              # the theme back under "Will Don get it?" .. "You're welcome."
    music = np.zeros(L14)
    b = bed(T3 + 0.05)
    lev = np.ones(len(b))
    i0, i1 = int(at(R(S["s7b"])) * SR), int(at(R(S["s10b"])) * SR)
    lev[i0:i1] = 0.45                                 # low under the hurt and the tag (v1's choice, kept)
    lev = lp(lev, 2400)
    fo = int(0.03 * SR)
    lev[-fo:] *= np.linspace(1, 0, fo)               # the bed stops on the hit ...
    music[:len(b)] += b * lev
    add(music, ring(), T3, 0.55)                     # ... and its last chord rings out
    th = theme(TA - TR + 0.05)
    env = np.minimum(1, tt(len(th) / SR) / 1.2)      # slow attack, no drums
    env[-fo:] *= np.linspace(1, 0, fo)
    add(music, th * env, TR, 0.55)
    add(music, ring((392, 494, 587, 784), 2.6, 0.5), TA, 0.30)   # the button rings into the held print
    TE = at(TM.HOLD[0] + 0.01)                        # after the hold (room alone under it: Q5): the theme back, soft,
    th2 = theme(D14 - TE)                             # into the loop's first bar (rules-sound 2: never 5 s of room)
    env2 = np.minimum(1, tt(len(th2) / SR) / 0.6)
    add(music, th2 * env2, TE, 0.45)
    room = lp(rng.standard_normal(L14), 160) * 0.04  # the room under the whole film (rules-sound 1)
    venv = lp(np.abs(voice), 4800)
    duck = 1 - 0.55 * np.clip(venv / 0.05, 0, 1)
    on = venv > 0.01

    def rms(x):
        return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)
    m0 = music * duck
    gm = 10 ** ((rms(voice[on]) - BED_UNDER - rms(m0[on])) / 20)
    # Tomas 14 Dec ("pam balsas girdisi su fonu, kaip roboto, ypatingai pradzioje"): BED_UNDER held on average let the
    # bed's sleigh-bell blips (5-6 kHz) sit only ~7 dB under Pam's whispered first line. Each line now gets its own
    # duck, so the bed is at least BED_UNDER + 1 dB under THAT line (rules-sound 4), 80 ms ramps.
    m1 = m0 * gm
    env = np.ones(L14)
    for who, txt, t0, a in lines:
        if t0 is None:
            continue
        i0, i1 = int((t0 - 0.10) * SR), int((t0 + len(a) / SR + 0.10) * SR)
        v_db, b_db = rms(voice[i0:i1]), rms(m1[i0:i1])
        need = (v_db - BED_UNDER - 1.0) - b_db
        if need < 0:
            env[i0:i1] = np.minimum(env[i0:i1], 10 ** (need / 20))
    env = lp(env, int(0.08 * SR))
    m1 = m1 * env
    for who, txt, t0, a in lines:
        if t0 is not None:
            i0, i1 = int(t0 * SR), int((t0 + len(a) / SR) * SR)
            print("  %-4s %-42s bed %.1f dB under" % (who, txt[:42], rms(voice[i0:i1]) - rms(m1[i0:i1])))
    out = voice + fx * duck + m1 + room
    # 14 Dec: no bus soft-clip (v13's tanh 1.6x): with the release gain it ground the voices into the limiter
    # (Pam's line limited 7.4 dB, "kaip roboto"); the peaks are handled by master() alone
    v_db, m_db = rms(voice[on]), rms(m1[on])
    print("bed under the voices: %.1f dB (voice %.1f, bed %.1f)" % (v_db - m_db, v_db, m_db))
    sf.write("/tmp/ss14_pre.wav", np.stack([out, out], 1), SR)
    master("/tmp/ss14_pre.wav", "ss_mix_v14.wav")
    return lines, D14


def master(src, dst):
    """one linear gain to TARGET_LUFS, then a peak limiter, lowered until the true peak is under CEIL_DB
    (lesson 463: no dynamic loudnorm; rules-sound 4: alimiter needs level=disabled)."""
    import re
    import subprocess

    def meas(f):
        r = subprocess.run(["ffmpeg", "-nostats", "-i", f, "-af", "ebur128=peak=true", "-f", "null", "-"],
                           capture_output=True, text=True).stderr
        return (float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1]), float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", r)[-1]))
    I0 = meas(src)[0]
    g, lim = TARGET_LUFS - I0, CEIL_DB - 0.3
    for _ in range(8):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-af",
                        "volume=%.2fdB,aresample=192000,alimiter=limit=%.4f:level=disabled:attack=1:release=60:asc=1,"
                        "aresample=%d" % (g, 10 ** (lim / 20), SR),     # limited at 4x: true peaks, not samples
                        "-ar", str(SR), "-c:a", "pcm_s24le", dst], check=True)
        I, tp = meas(dst)
        if tp <= CEIL_DB and abs(I - TARGET_LUFS) <= 0.6:
            break
        if tp > CEIL_DB:
            lim -= tp - CEIL_DB + 0.2
        g += TARGET_LUFS - I
    print("master: %.1f LUFS in -> %.1f LUFS, true peak %.1f dBFS (gain %.1f dB, limit %.1f dB)" % (I0, I, tp, g, lim))


if __name__ == "__main__":
    mix()
