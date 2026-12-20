"""HERO SAVES TWO: sound for rough cut v1 (23.9 s). The two takes from ruby_tv_voices.py (Ruby voice C, af_sarah, Tomas
19 Dec; Pam voice A), dry; effects synthesised in NumPy (the series way); a quiet room tone; loudness to -15 LUFS with
the true peak at -1.7 dBTP before the AAC (it overshoots, lesson 1742), then Whisper on each line inside the mix
(lesson 387). Cut times are cut v1's shot table.
  python3 ruby_tv_hero_sound_v1.py <cut.mp4> <out.mp4>"""
import os
import sys
import json
import subprocess
import numpy as np
import soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
V = os.path.join(HERE, "voices")
SR = 48000
DUR = 717 / 30
rng = np.random.default_rng(7)
LINES = [("pam_line", 14.20, "Some blow up. Others put out fires.", "fires"),     # shot 6 (13.9-17.9): her mouth moves
         ("ruby_C", 20.85, "See you on Good Morning, Ruby!", "ruby")]              # shot 8a (20.7-22.7): the wave


def tt(d):
    return np.arange(int(d * SR)) / SR


def lp(x, k):
    return np.convolve(x, np.ones(k) / k, mode="same")


def boom(d=1.6):
    t = tt(d); n = rng.standard_normal(len(t))
    low = lp(lp(n, 60), 60) * 6
    f = 55 + 60 * np.exp(-t * 12)
    thump = np.sin(2 * np.pi * np.cumsum(f) / SR)
    return (low * 0.7 + thump) * np.exp(-t * 2.2) * np.minimum(1, t / 0.005)


def hiss(d):
    t = tt(d); n = rng.standard_normal(len(t))
    h = n - lp(n, 4)
    env = np.minimum(1, t / 0.05) * np.minimum(1, (d - t) / 0.15)
    return h * env * (0.8 + 0.2 * np.sin(2 * np.pi * 7 * t))


def chime():
    """the GOOD MORNING, RUBY! sunrise sting: three rising bell notes and a bright pad."""
    out = np.zeros(int(1.6 * SR))
    for i, f in enumerate((523.25, 659.25, 783.99)):
        t = tt(1.6 - i * 0.12); s = (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * f * 2.01 * t)) * np.exp(-t * 3)
        j = int(i * 0.12 * SR); out[j:j + len(s)] += s * 0.5
    t = tt(1.6); out += 0.15 * np.sin(2 * np.pi * 1046.5 * t) * np.exp(-t * 2) * np.minimum(1, t / 0.2)
    return out


def click():
    t = tt(0.06)
    return np.sin(2 * np.pi * 1800 * t) * np.exp(-t * 120) + 0.5 * (rng.standard_normal(len(t)) * np.exp(-t * 200))


def whoosh(d=0.35):
    t = tt(d); n = rng.standard_normal(len(t)); x = n - lp(n, 12)
    return lp(x, 3) * np.sin(np.pi * t / d) ** 2


def add(buf, sig, t, g):
    i = int(t * SR); n = min(len(sig), len(buf) - i)
    if n > 0:
        buf[i:i + n] += sig[:n] * g


def norm_db(x, db):
    return x / (np.sqrt(np.mean(x ** 2)) + 1e-9) * 10 ** (db / 20)


def mix():
    N = int(DUR * SR)
    voice, fx = np.zeros(N), np.zeros(N)
    for name, t0, *_ in LINES:
        a, sr = sf.read(f"{V}/{name}.wav"); add(voice, norm_db(a, -20), t0, 1.0)
    add(fx, chime(), 0.0, 0.10)
    add(fx, boom(1.2), 0.40, 0.10)            # the blast on the studio screen (small, from the set)
    add(fx, boom(), 2.20, 0.45)               # v1: the coffee machine blows (src 2.0 s)
    add(fx, boom(), 4.00, 0.30)               # v4: the wide (src 0.8 s)
    add(fx, hiss(2.0), 6.40, 0.10)            # v2: the extinguisher
    add(fx, hiss(2.9), 8.55, 0.10)            # the rescue
    add(fx, whoosh(), 13.85, 0.25)            # into the interview: the mic slides in
    add(fx, chime(), 19.05, 0.05)             # the weather: the smile is back
    add(fx, click(), 22.70, 0.20)             # LIVE off
    room = lp(rng.standard_normal(N), 30); room = norm_db(room, -52)
    # duck the effects 8 dB under each line
    g = np.ones(N)
    for name, t0, *_ in LINES:
        a, _ = sf.read(f"{V}/{name}.wav"); i0, i1 = int((t0 - 0.1) * SR), int((t0 + len(a) / SR + 0.15) * SR)
        g[i0:i1] = 10 ** (-8 / 20)
    g = lp(g, int(0.05 * SR))
    out = voice + fx * g + room
    sf.write("/tmp/_hero_mix.wav", out.astype(np.float32), SR)
    return out


def loud(path):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", path, "-af", "loudnorm=I=-15:TP=-1.7:LRA=11:print_format=json",
                        "-f", "null", "-"], capture_output=True, text=True).stderr
    return json.loads(r[r.rindex("{"):])


def asr_in_mix(path):
    sys.path.insert(0, HERE)
    import ruby_tv_voices as RV
    r = RV.recognizer()
    a, sr = sf.read(path)
    if a.ndim > 1: a = a.mean(axis=1)
    bad = 0
    for name, t0, text, key in LINES:
        ln = sf.info(f"{V}/{name}.wav").duration
        seg = a[max(0, int((t0 - 0.2) * sr)):int((t0 + ln + 0.3) * sr)]          # a line at 0:00.15 starts the window at 0
        seg = np.interp(np.linspace(0, len(seg) - 1, int(len(seg) * SR / sr)), np.arange(len(seg)), seg)
        h = RV.heard3(r, seg)
        ok = sum(1 for x in h if RV.sfs._match(x, " ".join(RV.sfs._words(text)), key))
        bad += ok < 2
        print("in the mix %-9s %d/3  %s" % (name, ok, " | ".join(h)))
    return bad


if __name__ == "__main__":
    cut, out = sys.argv[1], sys.argv[2]
    mix()
    m = loud("/tmp/_hero_mix.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "/tmp/_hero_mix.wav", "-af",
                    "loudnorm=I=-15:TP=-1.7:LRA=11:measured_I=%s:measured_TP=%s:measured_LRA=%s:measured_thresh=%s:"
                    "offset=%s:linear=true,aresample=48000" % (m["input_i"], m["input_tp"], m["input_lra"],
                                                               m["input_thresh"], m["target_offset"]),
                    "/tmp/_hero_master.wav"], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", cut, "-i", "/tmp/_hero_master.wav", "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-shortest", out], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", out, "-vn", "/tmp/_hero_final.wav"], check=True)
    f = loud("/tmp/_hero_final.wav")
    print("final: %s LUFS, %s dBTP" % (f["input_i"], f["input_tp"]))
    print("FAIL" if asr_in_mix("/tmp/_hero_final.wav") else "PASS", "(lines in the mix)")
