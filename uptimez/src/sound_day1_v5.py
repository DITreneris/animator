"""Sound for How Sofía Survived Day One v4 (day1_anim_v4.py). Writes day1_mix_v5.wav.

The middle is loop v3's own mix (voices, foley, stings, room), cut at the same places as the picture
(day1_anim_v4.KEEP) with short cross-fades: the staging there is v3's, so its sounds still sit on their actions.
New, synthesised here with numpy, for the new opening and the new end:
  opening   button click, lamp buzz, hatch clack, the arm's servo rising, ratchet as it cocks, the swing, the hit
            (a thud and the hoop ringing as it swings), the arm going back, hatch shut;
  end       the pour and steam, the note flipping up, the approval train driving off (chuffs fading, a whistle),
            her reach, the note slapping down, the lamp dying.
Her two reactions are takes already in the repo (Tomas, 9 Dec: "mes turejome jau sofia irasyta oh ir ew"):
  "Oh"   ob_voices/oh/oh_A.wav        (The Onboarding's pick, 17 Nov)            on the fist's hit
  "Eww." fs_voices/film_v7/7.4.wav    (First Search; Pam and Sofía in unison)    when the note drops on her fingers
The new foley is mixed at the level of the dialogue: rough cut 6 had it 10 dB under and it was not heard.
Rules kept (docs/rules-loops.md): the sound runs through the join (every tail wraps, no fade), the room tone is
continuous, events are placed by sample, the level is set by a memoryless saturator, measured after AAC.
Usage: python3 sound_day1_v5.py ../sofia-day-one/uptimez_day1_loop_v3_1080.mp4 [gain_db]
"""
import subprocess, sys, wave
import numpy as np
import day1_anim_v4 as film
import day1_motion_test_v4 as mt

SR = 48000
FPS = film.FPS
L = int(round(film.DURATION * SR))
rng = np.random.default_rng(23)


def tt(d):
    return np.arange(int(d * SR)) / SR


def add(buf, a, t0, g=1.0):
    i = int(round(t0 * SR))
    idx = (i + np.arange(len(a))) % L                       # tails wrap across the join
    np.add.at(buf, idx, a * g)


def lp(x, n):
    return np.convolve(x, np.ones(n) / n, mode="same")


def noise(d):
    return rng.standard_normal(int(d * SR))


def env(d, a=0.004, r=None):
    t = tt(d); r = d if r is None else r
    return np.minimum(1, t / a) * np.exp(-t / r * 4)


def click(f=1900):
    d = 0.05
    return (np.sin(2 * np.pi * f * tt(d)) * 0.6 + (noise(d) - lp(noise(d), 12)) * 0.5) * env(d, 0.001, 0.03)


def buzz(f, d):
    t = tt(d)
    return np.sign(np.sin(2 * np.pi * f * t)) * 0.3 * np.minimum(1, t / 0.005) * np.minimum(1, (d - t) / 0.01)


def clack(low=260):
    d = 0.09
    return (lp(noise(d), 18) * 1.6 + np.sin(2 * np.pi * low * tt(d)) * 0.8) * env(d, 0.001, 0.05)


def servo(d, f0, f1, wob=9.0):
    t = tt(d)
    f = f0 + (f1 - f0) * (t / d) ** 0.8
    ph = 2 * np.pi * np.cumsum(f) / SR
    a = (np.sin(ph) + 0.45 * np.sin(2 * ph) + 0.25 * np.sin(3 * ph)) * (1 + 0.15 * np.sin(2 * np.pi * wob * t))
    return (a * 0.5 + lp(noise(d), 6) * 0.25) * np.minimum(1, t / 0.02) * np.minimum(1, (d - t) / 0.03)


def ratchet(n, d):
    out = np.zeros(int(d * SR))
    for i in range(n):
        c = click(2600 + 120 * i) * 0.5
        j = int(i * d / n * SR)
        out[j:j + len(c)] += c[:len(out) - j]
    return out


def whoosh(d=0.13):
    t = tt(d)
    x = noise(d); x = lp(x, 10) - lp(x, 60)
    return x * 3.0 * (t / d) ** 2 * np.minimum(1, (d - t) / 0.01)


def thud():
    d = 0.14; t = tt(d)
    return np.sin(2 * np.pi * (95 - 180 * t) * t) * np.exp(-t / 0.035) + lp(noise(d), 30) * 0.8 * np.exp(-t / 0.012)


def hoop_ring(d=0.9):
    t = tt(d)                                               # a thin gold ring: inharmonic partials, a swing's tremolo
    a = sum(g * np.sin(2 * np.pi * f * t) * np.exp(-t / r) for f, g, r in ((2140, 1.0, 0.28), (3380, 0.6, 0.2), (5230, 0.35, 0.12), (7900, 0.15, 0.07)))
    return a * (0.75 + 0.25 * np.cos(2 * np.pi * 3.2 * t)) * np.minimum(1, t / 0.0015)


def pour(d):
    t = tt(d)
    x = lp(noise(d), 5) - lp(noise(d), 40) * 0.4
    return x * 0.9 * np.minimum(1, t / 0.06) * np.minimum(1, (d - t) / 0.08) * (1 + 0.2 * np.sin(2 * np.pi * 13 * t))


def hiss(d):
    t = tt(d); x = noise(d)
    return (x - lp(x, 6)) * 0.5 * np.minimum(1, t / 0.1) * np.minimum(1, (d - t) / 0.15)


def fwip(d=0.07, up=True):
    t = tt(d); x = noise(d); x = x - lp(x, 8)
    e = (t / d) ** 2 if up else (1 - t / d) ** 2
    return x * 0.9 * e


def slap():
    d = 0.08; t = tt(d)
    return (lp(noise(d), 4) * 1.5 + np.sin(2 * np.pi * 210 * t) * 0.7) * np.exp(-t / 0.014)


def power_down(d=0.22):
    t = tt(d); f = 420 * (1 - t / d) ** 1.5 + 110
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.5 * np.minimum(1, (d - t) / 0.05)


def chuffs(d, rate0=7.0, rate1=11.0, fade=True):
    out = np.zeros(int(d * SR)); t0 = 0.0; i = 0
    while t0 < d - 0.06:
        c = lp(noise(0.07), 9) * env(0.07, 0.004, 0.05)
        j = int(t0 * SR)
        out[j:j + len(c)] += c[:len(out) - j] * ((1 - 0.75 * t0 / d) if fade else 1)
        t0 += 1.0 / (rate0 + (rate1 - rate0) * t0 / d); i += 1
    return out


def whistle(d=0.2, f=1280):
    t = tt(d)
    return (np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * f * 1.5 * t)) * 0.4 * np.minimum(1, t / 0.02) * np.minimum(1, (d - t) / 0.05)


def take(path, rms=0.085):
    a = v3_audio(path)
    idx = np.where(np.abs(a) > 0.01)[0]
    a = a[max(0, idx[0] - 300):idx[-1] + 1200]
    return a / np.sqrt(np.mean(a ** 2)) * rms               # the same level as v3's lines


def v3_audio(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.float32).astype(np.float64)


def build(v3_path):
    v3 = v3_audio(v3_path)
    mid = np.zeros(L); fx = np.zeros(L); voice = np.zeros(L)
    XF = int(0.012 * SR)
    t_film = film.OPEN_N / FPS
    for a, b in film.KEEP:                                  # the middle: v3's mix, cut where the picture is cut
        seg = v3[int(round(a * SR)):int(round(b * SR))].copy()
        n = min(XF, len(seg) // 2)
        seg[:n] *= np.linspace(0, 1, n); seg[-n:] *= np.linspace(1, 0, n)
        i = int(round(t_film * SR))
        mid[i:i + len(seg)] += seg
        t_film += (b - a)
    t_mid_end = film.MID_END / FPS

    f2t = lambda mf: (mf - film.OPEN_F0) / FPS              # a motion-test frame -> film seconds
    # ---- the opening
    FX = 2.0                                                # +6 dB on the new foley
    add(fx, click(), f2t(mt.PRESS_F), 0.36 * FX)
    add(fx, buzz(140, 0.12), f2t(mt.PRESS_F) + 0.03, 0.22 * FX)                 # the lamp: a refusal
    add(fx, clack(), f2t(mt.OPEN_F), 0.36 * FX)
    add(fx, servo((mt.WIND1 - mt.UP0) / FPS, 170, 520), f2t(mt.UP0), 0.16 * FX)  # the arm comes up and cocks
    add(fx, ratchet(5, (mt.ANT1 - mt.WIND1) / FPS), f2t(mt.WIND1), 0.3 * FX)     # ... and trembles
    add(fx, whoosh((mt.HIT - 1 - mt.ANT1) / FPS + 0.03), f2t(mt.ANT1), 0.3 * FX)
    hit = f2t(mt.HIT - 1)
    add(fx, thud(), hit, 0.34 * FX); add(fx, hoop_ring(), hit + 0.004, 0.2 * FX)
    add(voice, take("ob_voices/oh/oh_A.wav"), hit + 0.10)                   # her "Oh"
    add(fx, servo((mt.RET1 - mt.HOLD1) / FPS, 480, 150), f2t(mt.HOLD1), 0.12 * FX)   # back in
    add(fx, clack(210), f2t(mt.RET1), 0.3 * FX)
    # ---- the end
    t_e1, t_ins = t_mid_end, film.E1_END / FPS
    t_e2 = t_ins + film.INS_N / FPS
    e2_len = film.E2W / FPS
    add(fx, fwip(up=True), t_e1 + 0.02, 0.35 * FX)                               # the note flips up
    add(fx, pour(t_e2 + 0.45 * e2_len - t_e1 - 0.12), t_e1 + 0.12, 0.13 * FX)    # it pours until the note comes down
    add(fx, hiss(0.9), t_e1 + 0.15, 0.05 * FX)
    add(fx, chuffs(film.INS_N / FPS + 0.25, 6.5, 12), t_ins + 0.12, 0.3 * FX)    # the approval train leaves with the button
    add(fx, whistle(), t_ins + 0.2, 0.1 * FX)
    t_slam = film.SLAM_F / FPS
    add(fx, fwip(0.05, up=False), t_slam, 0.4 * FX); add(fx, slap(), t_slam + 0.09 * e2_len, 0.36 * FX)
    add(voice, take("fs_voices/film_v7/7.4.wav"), t_slam + 0.09 * e2_len + 0.06)   # "Eww.": over by the time her hand goes out again
    add(fx, power_down(), t_slam + 0.09 * e2_len + 0.02, 0.2 * FX)               # the lamp dies with it

    # the machine's own hum, from the note's drop through the join into the opening: the sound does not stop at the seam
    hd = (film.DURATION - t_slam) + film.OPEN_N / FPS - 0.1      # ... right up to the cut to Don: no dead air after the fist
    th = tt(hd)
    hum = (np.sin(2 * np.pi * 100 * th) + 0.5 * np.sin(2 * np.pi * 200 * th) + 0.25 * np.sin(2 * np.pi * 300 * th) + lp(noise(hd), 30) * 0.6)
    hum *= np.minimum(1, th / 0.25) * np.minimum(1, (hd - th) / 0.3) * (1 + 0.08 * np.sin(2 * np.pi * 6 * th))
    add(fx, hum, t_slam + 0.15, 0.05)
    add(fx, fwip(0.09, up=True), film.DURATION - 0.1, 0.18)                 # her sleeve as the hand goes out again

    # ---- room tone where v3's is not playing: the opening and the end, joined through the seam
    t = np.arange(L) / SR
    room = (lp(rng.standard_normal(L + 480), 240)[240:240 + L] * 0.9 + 0.012 * np.sin(2 * np.pi * 100 * t)) * 0.05 * 0.85
    t_open_end = film.OPEN_N / FPS
    gate = np.clip((t_open_end - t) / 0.03, 0, 1) + np.clip((t - t_mid_end) / 0.03, 0, 1)
    wrapn = int(0.2 * SR)                                   # the noise itself must join: cross-fade its ends
    w = np.linspace(0, 1, wrapn)
    room[:wrapn] = room[:wrapn] * w + room[-wrapn:][::1] * (1 - w) * 0 + room[:wrapn] * 0
    room_loop = room.copy()
    room_loop[-wrapn:] = room[-wrapn:] * (1 - w) + room[:wrapn] * w        # the tail turns into the head's noise
    return mid + voice + fx * 0.75 + room_loop * np.clip(gate, 0, 1)


def write(mix, path):
    x = np.clip(mix, -1, 1)
    pcm = (np.stack([x, x], 1) * 32767).astype("<i2")
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())


if __name__ == "__main__":
    gain = 10 ** (float(sys.argv[2]) / 20) if len(sys.argv) > 2 else 1.0
    mix = build(sys.argv[1]) * gain
    mix = 0.89 * np.tanh(mix / 0.89)                        # memoryless and gentle: pushed harder, AAC overshoots more (0.66 gave +0.2 dBFS)
    write(mix, "day1_mix_v5.wav")
    print(f"samples {len(mix)} = {len(mix) / SR:.3f} s (film {film.DURATION:.3f} s); peak {np.abs(mix).max():.3f}; "
          f"wrap step {abs(mix[0] - mix[-1]):.4f}; last 0.3 s rms {np.sqrt(np.mean(mix[-int(0.3 * SR):] ** 2)):.4f}, film rms {np.sqrt(np.mean(mix ** 2)):.4f}")
