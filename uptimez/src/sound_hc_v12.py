"""Happy Compliance v12, stage 7: the sound. The ten lines as dry takes (v11's voices: Don am_onyx, Sofía af_bella,
Pam bf_emma at 0.92 (v11's pick "A"), the robot sound_iwry voice B with its shout/normal treatment), placed by
hc_film.LINES; effects only on things seen; v11's sleigh-bell bed carried through the tail into frame 0 (F4: no
fade into the seam, loop_gate L5). Writes hc_takes/*.wav (cached), hc_mix_v12.wav and hc_lips_v12.json.
  KOKORO_DIR=/home/claude/models python3 sound_hc_v12.py takes   -> the takes and their lengths
  python3 sound_hc_v12.py mix                                     -> the mix (needs hc_film's timings)"""
import json
import os
import sys
import numpy as np
import soundfile as sf

SR = 48000                      # sound_iwry.SR (the takes are made at 48 kHz)
TAKES_DIR = "hc_takes"
LINES = [   # (key, who, text, how)
    ("l1", "DON", "Sorry. Getting ready for the ball.", ("am_onyx", 1.0)),
    ("l2", "SOF", "Eww.", ("af_bella", 0.95)),
    ("l3", "PAM", "Eww.", "pam"),
    ("l4", "DON", "Nice balls. I've got two for you.", ("am_onyx", 0.9)),
    ("l5", "ROB", "Inappropriate balls detected!", "shout"),
    ("l6", "ROB", "Violation resolved.", "normal"),
    ("l7", "SOF", "Get him.", ("af_bella", 0.9)),
    ("l8", "PAM", "Human in the loop.", "pam"),
    ("l9", "SOF", "Merry Christmas, Don.", ("af_bella", 0.95)),
    ("l10", "ROB", "Happy compliance!", "normal"),
]


def takes():
    import sound_xmas as SX
    import sound_iwry as si
    os.makedirs(TAKES_DIR, exist_ok=True)
    out = {}
    for key, who, txt, how in LINES:
        p = os.path.join(TAKES_DIR, key + ".wav")
        if not os.path.exists(p):
            if how == "pam":
                a = SX.pam_line(txt, "A")
            elif who == "ROB":
                a = si.robot_line(txt, "B", how)
            else:
                a = SX.best_take(txt, how[0], how[1], "en-us")
            sf.write(p, np.asarray(a, dtype=np.float32), SR)
        a, sr = sf.read(p)
        out[key] = a
        print(f"{key:4s} {who} {txt:38s} {len(a) / SR:5.2f} s")
    return out


def mix(timing="hc_film_timing.json", out="hc_mix_v12.wav"):
    """The film's sound on a ring: everything is added modulo the film's length, so a sound that runs past the
    last frame (the bar's whoosh on 22) lands at the start, and the bed and the room run through the seam (F4)."""
    import sound_xmas as SX
    import sound_iwry as si
    T = json.load(open(timing))
    fps, nf = T["fps"], T["frames"]
    L = int(round(nf / fps * SR))
    ring = lambda: np.zeros(L)

    def add(buf, a, at, g=1.0):
        i = int(round(at * SR)) % L
        a = np.asarray(a, dtype=np.float64) * g
        while len(a):
            n = min(len(a), L - i)
            buf[i:i + n] += a[:n]
            a = a[n:]; i = 0

    sh = {str(n): (a / fps, b / fps) for n, a, b in T["shots"]}
    t0 = lambda n, f=0: sh[str(n)][0] + f / fps            # a shot's frame in seconds
    tk = takes()
    voice = ring()
    for ln in T["lines"]:
        add(voice, tk[ln["key"]], ln["start"])
    fx = ring()
    # 1: the razor's stroke, the bar in (whoosh, carried over the seam from 22), its slap on the boxers, the robe
    add(fx, SX.scrape(0.25, 22), t0(1, 0), 0.10)
    add(fx, SX.thunk(0.12, 220), t0(1, 12), 0.30)
    add(fx, SX.rustle(0.18), t0(1, 17), 0.30)
    add(fx, si.tick(1800), t0(1, 28), 0.15)
    # 9-11: the robot rolls in (squeak, rattle, the alarm), locks, the scan's hum (two sweeps), the tick's ping
    add(fx, si.squeak(0.8), t0(9, 0), 0.12); add(fx, si.rattle(0.8), t0(9, 0), 0.08)
    for f in (2, 16):
        add(fx, SX.chirp(), t0(9, f), 0.22)
    add(fx, si.lock(), t0(10, 6), 0.40)
    d = 48 / fps
    t_ = np.arange(int(d * SR)) / SR
    ph = (t_ / d * 2) % 1.0
    fr_ = 520 + 260 * (0.5 - 0.5 * np.cos(2 * np.pi * ph))
    add(fx, np.sin(2 * np.pi * np.cumsum(fr_) / SR) * np.minimum(1, np.minimum(t_, d - t_) / 0.05), t0(10, 12), 0.035)
    add(fx, SX.glock(1568, 0.35), t0(11, 0), 0.12); add(fx, SX.glock(2093, 0.3), t0(11, 0) + 0.07, 0.08)
    # 12: the tree's eight bars, one every 6 frames
    for j in range(8):
        add(fx, SX.thunk(0.14, 130 + 6 * j), t0(12, 6 * (j + 1)), 0.32)
    # 13: the arm in, the slap on her baubles (the loudest), the gripper's click, the arm out
    add(fx, SX.whoosh(0.22), t0(13, 0), 0.25); add(fx, si.servo(0.25, 260, 180), t0(13, 0), 0.05)
    add(fx, SX.thunk(0.3, 80), t0(13, 18), 0.85)
    add(fx, si.tick(2600), t0(13, 20), 0.15)
    add(fx, SX.whoosh(0.3), t0(13, 24), 0.2); add(fx, si.servo(0.3, 180, 260), t0(13, 24), 0.05)
    # 15: the thumbs-up's ting; 17: the handover; 18: the mask snaps down
    add(fx, si.ting(), t0(15, 6), 0.12)
    add(fx, SX.rustle(0.2), t0(17, 2), 0.25); add(fx, si.clink(), t0(17, 18), 0.10)
    add(fx, SX.twang(), t0(18, 5), 0.35); add(fx, SX.rustle(0.25), t0(18, 0), 0.3)
    # 20-20b: the wind-up's rustle, the throw's whoosh on the release, the hit (thud on 17 of the motion), the topple
    th0 = t0(20, 0)
    add(fx, SX.rustle(0.2), th0 + 4 / fps, 0.2)
    add(fx, SX.whoosh(0.18), th0 + 11 / fps, 0.35)
    add(fx, SX.boom(), th0 + 17 / fps, 0.75); add(fx, si.clink(), th0 + 17 / fps, 0.25)
    add(fx, si.squeak(0.4, 4), th0 + 38 / fps, 0.06)
    # 22: the bar peels off the tree, its whoosh runs through the seam into shot 1's F07-11
    add(fx, si.tick(2100), t0(22, 3), 0.12)
    add(fx, SX.whoosh(0.5), t0(22, 8), 0.32)
    add(fx, SX.whoosh(0.2), t0(1, 6), 0.28)
    # the bed: v11's sleigh bells, stopping dead on "Nice balls" and back with "Happy compliance!", carried round the
    # seam into shot 1 (no fade at the wrap: F4, loop_gate L5)
    music = ring()
    l4 = [ln for ln in T["lines"] if ln["key"] == "l4"][0]["start"]
    back = t0(21, 0)
    run = (L / SR - back) + l4                          # from shot 21 round the seam to "Nice balls"
    b = SX.bed(0.0, run)
    add(music, b, back, 1.0)
    rng = np.random.default_rng(31)
    room = SX.lp(rng.standard_normal(L), 160) * 0.05
    venv = SX.lp(np.abs(voice), 4800)
    duck = 1 - 0.55 * np.clip(venv / 0.05, 0, 1)
    out_ = voice + fx * duck + music * 0.16 * duck + room * duck
    out_ = np.tanh(out_ * 1.6) / 1.6
    out_ /= max(1.0, np.max(np.abs(out_)) / 0.85)
    sf.write(out, np.stack([out_, out_], 1).astype(np.float32), SR)
    print(out, round(L / SR, 3), "s")


if __name__ == "__main__":
    if sys.argv[1:] == ["takes"]:
        takes()
    elif sys.argv[1:] == ["mix"]:
        mix()
