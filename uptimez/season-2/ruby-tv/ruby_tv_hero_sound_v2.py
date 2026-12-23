"""HERO SAVES TWO: sound for cut v2 (19 Dec grill). Ruby's four takes (voice C) and Pam's at the times cut v2 writes
(voices/timing_v2.json), dry; the v1 effects moved to v2's shots; a news bed (grill pick A): a morning-show marimba and
pulse in C major at 112 BPM, ~12 dB under the voices, out for the interview, into A minor for SADLY, back to major for
the weather; loudness -15 LUFS, true peak -1.7 dBTP before the AAC; then Whisper on every line inside the mix.
  python3 ruby_tv_hero_sound_v2.py <cut.mp4> <out.mp4>"""
import os
import sys
import json
import subprocess
import numpy as np
import soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ruby_tv_hero_sound_v1 as S1                                 # the v1 effects, synths and checks

V = os.path.join(HERE, "voices")
SR = 48000
T = json.load(open(f"{V}/timing_v2.json"))
VIS = json.load(open(f"{V}/visemes_v2.json"))
DUR = T["total"]
SAD0 = T["voices"]["r3"] - 0.20                                    # the SADLY shot's start
WX = T["voices"]["r3"] + VIS["r3"]["parts"][2][0] - 0.05           # "Now, the weather."
INT0, INT1 = T["pam"] - 0.30, T["pam"] - 0.30 + 4.0                # the interview shot
LINES = [("ruby_r1", T["voices"]["r1"], "Breaking: an explosion at UptimeZ.", "explosion"),
         ("ruby_r2", T["voices"]["r2"], "Office manager Pam saved two lives.", "lives"),
         ("pam_line", T["pam"], "Some blow up. Others put out fires.", "fires"),
         ("ruby_r3", T["voices"]["r3"], "Sadly, our CEO is missing. Rumor has it he's the son of a mafia boss. Now, the weather.",
          "mafia"),
         ("ruby_r4", T["voices"]["r4"], "See you on Good Morning, Ruby!", "ruby")]
BPM = 112
BEAT = 60 / BPM
rng = np.random.default_rng(5)


def tt(d):
    return np.arange(int(d * SR)) / SR


def marimba(f, d=0.5):
    t = tt(d)
    return (np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * f * 4 * t) * np.exp(-t * 30)) * np.exp(-t * 7)


def kick():
    t = tt(0.25); f = 50 + 70 * np.exp(-t * 30)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 12)


def shaker():
    t = tt(0.05); n = rng.standard_normal(len(t))
    return (n - S1.lp(n, 3)) * np.exp(-t * 80) * 0.25


MAJ = [(261.63, 329.63, 392.0), (392.0, 493.88, 587.33), (440.0, 523.25, 659.25), (349.23, 440.0, 523.25)]   # C G Am F
MIN = [(220.0, 261.63, 329.63), (174.61, 220.0, 261.63)]                                                    # Am F


def bed(N):
    b = np.zeros(N)
    nb = int(DUR / BEAT) + 1
    for k in range(nb):
        t0 = k * BEAT
        minor = SAD0 <= t0 < WX
        prog = MIN if minor else MAJ
        ch = prog[(k // 4) % len(prog)]
        S1.add(b, marimba(ch[k % 3] * (1 if k % 2 == 0 else 2)), t0, 0.5)
        if k % 4 == 0:
            S1.add(b, marimba(ch[0] / 2, 0.9), t0, 0.6)
        if not minor:
            S1.add(b, kick(), t0, 0.5 if k % 2 == 0 else 0.0)
            S1.add(b, shaker(), t0 + BEAT / 2, 1.0)
    g = np.ones(N)                                                  # out for the interview (fades 0.25 s)
    i0, i1 = int((INT0 - 0.1) * SR), int((INT1 - 0.2) * SR)
    g[i0:i1] = 0.0
    g = S1.lp(g, int(0.25 * SR))
    return b * g


def mix():
    N = int(DUR * SR)
    voice, fx = np.zeros(N), np.zeros(N)
    for name, t0, *_ in LINES:
        a, _ = sf.read(f"{V}/{name}.wav"); S1.add(voice, S1.norm_db(a, -20), t0, 1.0)
    S1.add(fx, S1.chime(), 0.0, 0.10)
    S1.add(fx, S1.boom(0.5), 0.40, 0.04)          # the blast on the studio screen: short and low, under "an explosion" (lesson 443)
    S1.add(fx, S1.boom(), 4.00, 0.45)             # v1: the coffee machine blows
    S1.add(fx, S1.boom(), 5.30, 0.30)             # v4: the wide
    S1.add(fx, S1.hiss(2.0), 7.70, 0.10)          # v2: the extinguisher
    S1.add(fx, S1.hiss(2.9), 9.85, 0.10)          # the rescue
    S1.add(fx, S1.whoosh(), INT0 - 0.05, 0.25)    # the mic slides in
    S1.add(fx, S1.chime(), WX, 0.06)              # the weather
    S1.add(fx, S1.click(), DUR - 1.2, 0.20)       # LIVE off
    room = S1.norm_db(S1.lp(rng.standard_normal(N), 30), -60)    # at -52 "Breaking" was heard "Braking"
    music = S1.norm_db(bed(N), -28.5)               # ~12 dB under the voices (they sit at -20 dB RMS while speaking)
    g = np.ones(N)
    for name, t0, *_ in LINES:
        a, _ = sf.read(f"{V}/{name}.wav"); i0, i1 = int((t0 - 0.1) * SR), int((t0 + len(a) / SR + 0.15) * SR)
        g[i0:i1] = 10 ** (-8 / 20)
    g = S1.lp(g, int(0.05 * SR))
    gm = S1.lp(np.where(g < 0.99, 0.25, 1.0), int(0.08 * SR))   # the bed ducks 12 dB under every line (lesson 683: at
    out = voice + fx * g + music * gm + room                       # -4 dB it turned "an explosion" into "in explosion")
    sf.write("/tmp/_hero_mix.wav", out.astype(np.float32), SR)
    global STEMS
    STEMS = dict(voice=voice, fx=fx * g, music=music * gm, room=room)
    for nm, x in (("voice", voice), ("fx", fx * g), ("music", music * gm)):   # per-stem level (lesson 202)
        on = np.abs(voice) > 1e-4
        print("  %-6s %6.1f dB RMS over the lines" % (nm, 20 * np.log10(np.sqrt(np.mean(x[on] ** 2)) + 1e-9)))


if __name__ == "__main__":
    cut, out = sys.argv[1], sys.argv[2]
    mix()
    m = S1.loud("/tmp/_hero_mix.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "/tmp/_hero_mix.wav", "-af",
                    "loudnorm=I=-14.6:TP=-1.7:LRA=11:measured_I=%s:measured_TP=%s:measured_LRA=%s:measured_thresh=%s:"
                    "offset=%s:linear=true,aresample=48000" % (m["input_i"], m["input_tp"], m["input_lra"],
                                                               m["input_thresh"], m["target_offset"]),
                    "/tmp/_hero_master.wav"], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", cut, "-i", "/tmp/_hero_master.wav", "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-shortest", out], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", out, "-vn", "/tmp/_hero_final.wav"], check=True)
    f = S1.loud("/tmp/_hero_final.wav")
    print("final: %s LUFS, %s dBTP" % (f["input_i"], f["input_tp"]))
    S1.LINES = LINES
    print("FAIL" if S1.asr_in_mix("/tmp/_hero_final.wav") else "PASS", "(lines in the mix)")
