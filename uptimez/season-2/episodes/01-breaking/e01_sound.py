"""E01 Breaking, stage 8: the sound (Tomas 21 Dec: "HERO SAVES TWO's sound for now; more sounds").
The voices dry at their film times (e01_timing.json; the DOWNTIME -> HQ pan inserted at 2.5 s, +0.8 s after it);
HERO SAVES TWO's news theme A (Tomas's pick, 20 Dec) under everything, ducked under the lines; accents built with
ruby_tv_hero_sound_v1's generators, each on its picture event; a room tone so there is no digital silence;
-15.5 LUFS, -1.7 dBTP before the AAC; Whisper on every line inside the final mix.
  python3 e01_sound.py <cut.mp4> <out.mp4>
"""
import os
import sys
import json
import subprocess
import numpy as np
import soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "../../ruby-tv"))
import ruby_tv_hero_sound_v1 as S1

SR = 48000
V = os.path.join(HERE, "voices")
T = json.load(open(os.path.join(HERE, "e01_timing.json")))
INS, INL = T["insert"]["at"], T["insert"]["len"]
DUR = T["film_length_s"]
MUSIC = "/mnt/user-data/uploads/56f17686-Good_Morning_Ruby___breaking_news_theme_A.mp3"
rng = np.random.default_rng(21)


import e01_scenes as SC_
ft = SC_.ft                                       # every insert (the pan, the going-live studio shot)


KEYS = {"01b_sofia": "ew", "01_ruby": "exploded", "02_ruby": "lives", "03_pam": "way", "04_sofia": "raise",
        "05_ruby": "replace", "06b_father": "photo", "06_don": "chair", "06c_client": "know", "07_don": "welcome",
        "07b_client": "down", "07c_ruby": "going", "08_ruby": "live", "08b_ruby": "control", "08c_client": "now", "09a_don": "dad",
        "09b_father": "now", "09_ruby": "tighter", "10_ruby": "perfect", "10b_client": "keep", "11_father": "better"}
LINES = [(l["id"], ft(l["start"]), l["text"], KEYS[l["id"]]) for l in T["lines"]]
LINES += [(l["id"], SC_.ft(i["at"]) - i["len"] + l["rel"], l["text"], KEYS[l["id"]])    # lines inside an insert
          for i in SC_.INSERTS for l in i.get("lines", [])]
LINES.sort(key=lambda x: x[1])
# lone words Whisper cannot place inside a mix (logged in e01_voices.py): checked alone, allowed by name
KNOWN = {"01b_sofia", "08c_client", "06c_client"}   # 06c: heard "I know" 3/3, repeated by the recognizer; 09b, 10b, 11 now from the voice bank (mix-scored), checked


def static(d):
    """the office TV breaking up: band-passed crackle with dropouts."""
    t = S1.tt(d); n = rng.standard_normal(len(t))
    x = (n - S1.lp(n, 3)) * (0.6 + 0.4 * (np.sin(2 * np.pi * 13 * t) > 0))
    gate = (rng.random(len(t) // 600 + 1) > 0.25).repeat(600)[:len(t)]
    return x * gate * np.minimum(1, t / 0.4)


def stamp():
    """DECEASED lands: a short low thud and a paper slap."""
    t = S1.tt(0.35)
    thud = np.sin(2 * np.pi * (90 + 80 * np.exp(-t * 30)) * t) * np.exp(-t * 14)
    slap = rng.standard_normal(len(t)) * np.exp(-t * 60)
    return thud + 0.5 * slap


def siren(d=0.8):
    """a far siren under the HQ shot: two-tone, distant (low-passed), fading in and out."""
    t = S1.tt(d)
    f = np.where((t * 2.5) % 1 < 0.5, 720, 960)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR)
    return S1.lp(x, 9) * np.sin(np.pi * t / d)


def city(d):
    """street air: traffic rumble."""
    n = rng.standard_normal(int(d * SR))
    return S1.lp(S1.lp(n, 80), 40)


def servo(d):
    """a small camera motor: a whine rising then settling."""
    t = S1.tt(d)
    f = 320 + 180 * np.sin(np.pi * t / d)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / d) ** 0.5 * 0.6


def mix(takes=None, write=True):
    """takes: {line id: array} in place of voices/<id>.wav (the voice bank's in-film probe). Returns the mix."""
    takes = takes or {}
    rd = lambda name: takes[name] if name in takes else sf.read(f"{V}/{name}.wav")[0]
    N = int(DUR * SR)
    voice, fx = np.zeros(N), np.zeros(N)
    for name, t0, *_ in LINES:
        a = rd(name); S1.add(voice, S1.norm_db(a, -20), t0, 1.0)
    add = lambda sig, t, g: S1.add(fx, sig, ft(t), g)            # accents placed in story time
    S1.add(fx, S1.chime(), 0.0, 0.10)                             # the show's sting
    S1.add(fx, S1.hiss(1.3), 1.35, 0.14)                          # the extinguisher fires (P5's spray)
    S1.add(fx, S1.norm_db(city(INL), -30), INS, 1.0)              # the pan: the street
    S1.add(fx, siren(INL), INS, 0.05)
    S1.add(fx, S1.whoosh(0.3), INS - 0.05, 0.12)                  # into the pan
    add(S1.boom(0.8), 3.4, 0.10)                                  # the blast on the studio screen (E17)
    add(stamp(), 13.0, 0.22)                                      # MISSING -> DECEASED on the studio screen
    add(stamp(), 14.15, 0.30)                                     # the obituary card: DECEASED stamps over MISSING
    gl = SC_.ft(23.8) - SC_.INSERTS[1]["len"]                    # v7: the going-live studio insert
    S1.add(fx, S1.chime(), gl + 0.02, 0.07)                       # the show's sting: LIVE · UPTIMEZ HQ
    add(S1.whoosh(0.22), 30.93, 0.09)                             # v7: Don pops into the call
    add(S1.whoosh(0.22), 35.08, 0.09)                             # v11: shoved out of it
    add(S1.norm_db(static(2.4), -26), 24.0, 1.0)                  # the office TV breaks up
    add(S1.click(), 26.4, 0.10)                                   # the remote case opens
    add(S1.click(), 29.37, 0.30)                                  # the click: the light on "Now."
    add(S1.chime(), 30.0, 0.05)                                   # LIVE CALL connects
    add(servo(0.55), 34.9, 0.10)                                  # "a little tighter": the camera's motor (R8)
    add(S1.click(), 39.75, 0.22)                                  # the extinguisher's trigger before the loop (R8)
    room = S1.norm_db(S1.lp(rng.standard_normal(N), 30), -60)
    g = np.ones(N)
    for name, t0, *_ in LINES:
        a = rd(name); i0, i1 = int((t0 - 0.1) * SR), int((t0 + len(a) / SR + 0.15) * SR)
        g[max(0, i0):i1] = 10 ** (-8 / 20)
    g = S1.lp(g, int(0.05 * SR))
    if write or not os.path.exists("/tmp/_e01_mus.wav"):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", MUSIC, "-ac", "1", "-ar", str(SR), "/tmp/_e01_mus.wav"], check=True)
    m, _ = sf.read("/tmp/_e01_mus.wav")
    reps = int(np.ceil(N / len(m))) + 1
    xf = int(0.5 * SR)
    loop = m.copy()
    for _ in range(reps):                                         # loop with a 0.5 s crossfade
        loop = np.concatenate([loop[:-xf], loop[-xf:] * np.linspace(1, 0, xf) + m[:xf] * np.linspace(0, 1, xf), m[xf:]])
    music = S1.norm_db(loop[:N], -27)
    gm = S1.lp(np.where(g < 0.99, 0.20, 1.0), int(0.08 * SR))   # R8: music lower under the lines (-14 dB)
    hold = np.ones(N)                                             # the music drops out for the reveal's silence beat
    hold[int(ft(14.15) * SR):int(ft(15.1) * SR)] = 0.15
    music = music * gm * S1.lp(hold, int(0.1 * SR))
    tail = int(0.3 * SR); music[-tail:] *= np.linspace(1, 0.6, tail)   # through the seam, no dead stop
    out = voice + fx * g + music + room * np.maximum(g, 0.65)
    if write:
        sf.write("/tmp/_e01_mix.wav", out.astype(np.float32), SR)
    return out


_R = []


def in_mix(lid, take):
    """the speech check for one line with `take` in its place, in this film's own mix (window as asr()): (ok/3, heard)."""
    import ruby_tv_voices as RV
    if not _R:
        _R.append(RV.recognizer())
    a = mix({lid: take}, write=False)
    a = a / (np.abs(a).max() + 1e-9) * 0.5
    t0, text, key = next((t, x, k) for n, t, x, k in LINES if n == lid)
    starts = sorted(t for _, t, *_ in LINES)
    nxt = min([t for t in starts if t > t0] + [DUR])
    seg = a[max(0, int((t0 - 0.2) * SR)):int(min(t0 + len(take) / SR + 0.3, nxt - 0.02) * SR)]
    h = RV.heard3(_R[0], seg)
    want = " ".join(RV.sfs._words(text.replace("UptimeZ", "uptime z")))
    return sum(1 for x in h if RV.sfs._match(x, want, key)), h


def asr(path):
    import ruby_tv_voices as RV
    r = RV.recognizer()
    a, sr = sf.read(path)
    if a.ndim > 1:
        a = a.mean(axis=1)
    bad = []
    starts = sorted(t for _, t, *_ in LINES)
    for name, t0, text, key in LINES:
        ln = sf.info(f"{V}/{name}.wav").duration
        nxt = min([t for t in starts if t > t0] + [DUR])
        seg = a[max(0, int((t0 - 0.2) * sr)):int(min(t0 + ln + 0.3, nxt - 0.02) * sr)]   # not into the next line
        seg = np.interp(np.linspace(0, len(seg) - 1, int(len(seg) * SR / sr)), np.arange(len(seg)), seg)
        h = RV.heard3(r, seg)
        ok = sum(1 for x in h if RV.sfs._match(x, " ".join(RV.sfs._words(text.replace("UptimeZ", "uptime z"))), key))
        if ok < 2 and name not in KNOWN:
            bad.append(name)
        print("in the mix %-11s %d/3 %s %s" % (name, ok, "(known)" if name in KNOWN else "", " | ".join(h)))
    return bad


if __name__ == "__main__":
    cut, out = sys.argv[1], sys.argv[2]
    mix()
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "/tmp/_e01_mix.wav", "-af",
                    "volume=6dB,alimiter=limit=0.5:attack=3:release=60:level=false", "/tmp/_e01_lim.wav"], check=True)
    os.replace("/tmp/_e01_lim.wav", "/tmp/_e01_mix.wav")         # peaks held so loudnorm can reach the target linearly
    m = S1.loud("/tmp/_e01_mix.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "/tmp/_e01_mix.wav", "-af",
                    "loudnorm=I=-14.8:TP=-1.9:LRA=11:measured_I=%s:measured_TP=%s:measured_LRA=%s:measured_thresh=%s:"
                    "offset=%s:linear=true,aresample=48000" % (m["input_i"], m["input_tp"], m["input_lra"],
                                                               m["input_thresh"], m["target_offset"]),
                    "/tmp/_e01_master.wav"], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", cut, "-i", "/tmp/_e01_master.wav", "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-shortest", out], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", out, "-vn", "/tmp/_e01_final.wav"], check=True)
    f = S1.loud("/tmp/_e01_final.wav")
    print("final: %s LUFS, %s dBTP" % (f["input_i"], f["input_tp"]))
    b = asr("/tmp/_e01_final.wav")
    print("FAIL " + " ".join(b) if b else "PASS", "(lines in the mix)")
