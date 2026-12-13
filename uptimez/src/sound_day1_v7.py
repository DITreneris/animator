"""Day One v4 rough cut 16 sound: sound_day1_v6's mix plus a music bed with a beat and a bass (Tomas 9 Dec 20:29:
"pridek dar muzikos su beat ir bass"). Synthesised with numpy (no licence, nothing downloaded), in the manner of
sound_pt43.music_bed (kick, clap, hat) with a sub bass line and a plucked stab.
The loop: 48 beats fill the film exactly (119.2 bpm, 12 bars of 4), every tail wraps through the join (s5.add), and the
grid is shifted so a beat lands on the fist's hit. The bed ducks under whatever is loud in the film's own mix (the
voices and the foley), so the dry dialogue stays in front.
Rough cut 16: gain -1.4, music +3, CEIL 0.86 (-15.8 LUFS, -1.2 dBTP after AAC; other pairs overshoot).
Usage: python3 sound_day1_v7.py ../sofia-day-one/uptimez_day1_loop_v3_1080.mp4 [gain_db] [music_db]  -> day1_mix_v7.wav"""
import sys
import numpy as np
import sound_day1_v5 as s5
import sound_day1_v6 as s6

SR, L = s5.SR, s5.L
CEIL = 0.86
BEATS = 48
BEAT = s5.film.DURATION / BEATS
rng = np.random.default_rng(716)


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12.0)


def kick():
    t = s5.tt(0.32)
    f = 46 + 95 * np.exp(-t * 34)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9) * np.minimum(1, t / 0.002)


def clap():
    t = s5.tt(0.13)
    n = rng.standard_normal(len(t))
    return (n - s5.lp(n, 7)) * np.exp(-t * 32) * 0.6


def hat(open_=False):
    t = s5.tt(0.11 if open_ else 0.04)
    return np.diff(rng.standard_normal(len(t)), prepend=0) * np.exp(-t * (28 if open_ else 95)) * 0.3


def bass(m, d):
    t = s5.tt(d); f = hz(m)
    a = np.sin(2 * np.pi * f * t) + 0.45 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t * 6) + 0.18 * np.sin(2 * np.pi * 3 * f * t) * np.exp(-t * 10)
    return a * np.minimum(1, t / 0.006) * np.minimum(1, (d - t) / 0.03) * np.exp(-t * 1.6)


def stab(notes, d=0.22):
    t = s5.tt(d)
    a = sum(np.sin(2 * np.pi * hz(m) * t) + 0.3 * np.sin(2 * np.pi * 2 * hz(m) * t) for m in notes)
    return a * np.exp(-t * 16) * np.minimum(1, t / 0.003) / len(notes)


# A minor, two bars each: Am  F  C  G   (bass roots A1 F1 C2 G1; the stab a triad an octave and a half up)
ROOTS = [33, 33, 29, 29, 36, 36, 31, 31, 33, 33, 29, 31]
TRIAD = {33: (57, 60, 64), 29: (53, 57, 60), 36: (55, 60, 64), 31: (55, 59, 62)}
# the bass in 16ths of a bar: (step, semitones over the root, length in 16ths)
LINE = [(0, 0, 3), (3, 0, 1), (6, 12, 2), (8, 0, 2), (11, 7, 1), (12, 10, 2), (14, 12, 2)]


def bed(t_hit):
    drums, low, top = np.zeros(L), np.zeros(L), np.zeros(L)
    off = t_hit % BEAT                                       # a beat on the fist's hit
    s16 = BEAT / 4
    for bar in range(BEATS // 4):
        t0 = off + bar * 4 * BEAT
        root = ROOTS[bar]
        for b in range(4):
            s5.add(drums, kick(), t0 + b * BEAT, 0.9 if b in (0, 2) else 0.55)
            if b in (1, 3):
                s5.add(drums, clap(), t0 + b * BEAT, 0.5)
            for h in range(2):
                s5.add(drums, hat(open_=(b == 3 and h == 1 and bar % 2 == 1)), t0 + b * BEAT + h * BEAT / 2, 0.22 if h else 0.14)
        s5.add(drums, kick(), t0 + 3.5 * BEAT, 0.45)        # the push into the next bar
        for st, up, ln in LINE:
            s5.add(low, bass(root + up, ln * s16 * 0.95), t0 + st * s16, 0.55)
        for st in (2, 5, 10, 13):                           # off-beat stabs
            s5.add(top, stab(TRIAD[root]), t0 + st * s16, 0.22)
    return drums * 0.55 + low * 0.60 + top * 0.5


def duck(mix, depth=0.62):
    """1 where the film is quiet, 1 - depth under a voice or a loud effect; 40 ms attack, 250 ms release, wrapped."""
    e = np.abs(mix)
    n = int(0.04 * SR)
    e = np.convolve(np.concatenate([e[-n:], e, e[:n]]), np.ones(n) / n, mode="same")[n:-n]
    r = np.exp(-1.0 / (0.25 * SR))
    out = np.empty(L); v = 0.0
    for _ in range(2):                                       # twice round, so the start knows the end
        for i in range(L):
            v = e[i] if e[i] > v else v * r
            out[i] = v
    out = np.roll(out, -int(0.05 * SR))                     # 50 ms of look-ahead: the bed is down before the hit, not after
    return 1.0 - depth * np.clip(out / 0.06, 0, 1)


if __name__ == "__main__":
    import day1_film_bp as b
    gain = 10 ** (float(sys.argv[2]) / 20) if len(sys.argv) > 2 else 1.0
    mg = 10 ** (float(sys.argv[3]) / 20) if len(sys.argv) > 3 else 1.0
    mix = s5.build(sys.argv[1])
    s5.add(mix, s6.pam_don(), s6.film_time(b.PAM_LINE[0]) + 0.03)
    t_hit = (s5.mt.HIT - 1 - s5.film.OPEN_F0) / s5.FPS
    m = bed(t_hit) * 0.16 * mg
    out = mix + m * duck(mix)
    out = CEIL * np.tanh(out * gain / CEIL)             # lower than v5's 0.89: the bass overshoots more after AAC
    s5.write(out, "day1_mix_v7.wav")
    print(f"beat {BEAT:.4f} s = {60 / BEAT:.1f} bpm; hit at {t_hit:.2f} s; music rms {np.sqrt(np.mean(m ** 2)):.4f}, film rms {np.sqrt(np.mean(mix ** 2)):.4f}; "
          f"peak {np.abs(out).max():.3f}; wrap step {abs(out[0] - out[-1]):.4f}")
