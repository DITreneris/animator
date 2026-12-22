"""HERO SAVES TWO v2.2 sound: the fast takes at cut v3's times (voices/timing_v3.json), dry; accents only where the
grill and the review put them (the blast, a whoosh on each wipe, the drop before Pam, the weather jingle, OFF AIR); a
music file if given (Tomas's Runway pick), placed from 0 and ducked 12 dB under the lines, out for the interview;
-15 LUFS, -1.7 dBTP before the AAC; Whisper on every line inside the mix.
  python3 ruby_tv_hero_sound_v3.py <cut.mp4> <out.mp4> [music.mp3 [offset_s]]"""
import os
import sys
import json
import subprocess
import numpy as np
import soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ruby_tv_hero_sound_v1 as S1

V = os.path.join(HERE, "voices")
SR = 48000
T = json.load(open(os.environ.get("HERO_TIMING", f"{V}/timing_v3.json")))   # v2.4: cut v4 writes its own
DUR = T["total"]
LINES = [("ruby_r1", T["voices"]["r1"], "Breaking: an explosion at UptimeZ.", "explosion"),
         ("ruby_r2", T["voices"]["r2"], "Office manager Pam saved two lives.", "lives"),
         ("pam_line", T["pam"], "Some blow up. Others put out fires.", "fires"),
         ("ruby_r3", T["voices"]["r3"], "Sadly, our CEO is missing. Rumor has it he's the son of a mafia boss. Now, the weather.",
          "mafia"),
         ("ruby_r4", T["voices"]["r4"], "See you on Good Morning, Ruby!", "ruby")]
if "vo" in T:                                         # v2.4: Ruby's voice-over across the report (opt-in by the timing)
    LINES += [("ruby_vo1", T["vo"]["vo1"], "The coffee machine on the sixth floor exploded.", "exploded"),
              ("ruby_vo2", T["vo"]["vo2"], "Our investor and a client, trapped in the smoke.", "smoke")]
INT0, INT1 = T["cuts"][6], T["cuts"][7]
rng = np.random.default_rng(9)


def load_music(path, offset, N):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(offset), "-i", path, "-ac", "1", "-ar", str(SR), "/tmp/_mus.wav"],
                   check=True)
    m, _ = sf.read("/tmp/_mus.wav")
    out = np.zeros(N); out[:min(N, len(m))] = m[:N]
    n = int(0.6 * SR); out[N - n:] *= np.linspace(1, 0, n) ** 2          # the button rings out under OFF AIR
    return out


def load_music_loop(path, offset, N):
    """v2.5 loop (rules-loops 2: the sound loops too, no fade over 0.3 s at the seam): the track from `offset` at 0, and
    the intro it skips (the sting's first `offset` s) at the very end, so frame 0 carries straight on in the music."""
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", path, "-ac", "1", "-ar", str(SR), "/tmp/_mus.wav"], check=True)
    m, _ = sf.read("/tmp/_mus.wav")
    k = int(round(offset * SR)); out = np.zeros(N)
    body = m[k:k + N - k]; out[:len(body)] = body
    n = int(0.25 * SR); out[len(body) - n:len(body)] *= np.linspace(1, 0, n) ** 2     # the button's own tail
    out[N - k:] = m[:k]
    return out


def mix(music_path=None, offset=0.0):
    N = int(DUR * SR)
    voice, fx = np.zeros(N), np.zeros(N)
    for name, t0, *_ in LINES:
        a, _ = sf.read(f"{V}/{name}.wav"); S1.add(voice, S1.norm_db(a, -20), t0, 1.0)
    S1.add(fx, S1.chime(), 0.0, 0.10)
    S1.add(fx, S1.boom(0.5), 0.40, 0.04)                 # the blast on the studio screen
    for w in T["wipes"]:
        S1.add(fx, S1.whoosh(0.25), w + 0.02, 0.18)          # short and low: at 0.35 from -0.15 s it rode the lines' tails ("up IT")
    S1.add(fx, S1.boom(), T["cuts"][1] + 0.40, 0.50)     # v1: the machine blows
    S1.add(fx, S1.boom(2.0), T["cuts"][3] + 0.20, 0.18)  # v3: the smoke rolls over the two (a low rumble)
    S1.add(fx, S1.hiss(1.1), T["cuts"][4] + 0.10, 0.10)  # v2: the extinguisher
    S1.add(fx, S1.hiss(2.6), T["cuts"][5] + 0.10, 0.08)  # the rescue
    S1.add(fx, S1.chime(), T["weather"], 0.08)           # the weather jingle
    S1.add(fx, S1.click(), T["cuts"][9], 0.25)           # LIVE off
    if "loop" in T:
        S1.add(fx, S1.click(), T["loop"]["on"], 0.25)    # v2.5: LIVE on again
    room = S1.norm_db(S1.lp(rng.standard_normal(N), 30), -60)
    g = np.ones(N)
    for name, t0, *_ in LINES:
        a, _ = sf.read(f"{V}/{name}.wav"); i0, i1 = int((t0 - 0.1) * SR), int((t0 + len(a) / SR + 0.15) * SR)
        g[i0:i1] = 10 ** (-8 / 20)
    g = S1.lp(g, int(0.05 * SR))
    music = np.zeros(N)
    if music_path:
        music = S1.norm_db((load_music_loop if "loop" in T else load_music)(music_path, offset, N), -27)
        gm = S1.lp(np.where(g < 0.99, 0.25, 1.0), int(0.08 * SR))
        drop = np.ones(N); drop[int((INT0 - 0.15) * SR):int((INT1 - 0.1) * SR)] = 0.0     # the drop before Pam
        music = music * gm * S1.lp(drop, int(0.12 * SR))
    out = voice + fx * g + music + room * np.maximum(g, 0.65)                   # the room tone ducks too: at -60 dB under the lines the
    # recognizer still turned its noise into words ("blow up it"); in the gaps it stays (M2: no digital silence)
    sf.write("/tmp/_hero_mix.wav", out.astype(np.float32), SR)
    on = np.abs(voice) > 1e-4
    for nm, x in (("voice", voice), ("fx", fx * g), ("music", music)):
        print("  %-6s %6.1f dB RMS over the lines" % (nm, 20 * np.log10(np.sqrt(np.mean(x[on] ** 2)) + 1e-9)))


if __name__ == "__main__":
    cut, out = sys.argv[1], sys.argv[2]
    mp = sys.argv[3] if len(sys.argv) > 3 else None
    off = float(sys.argv[4]) if len(sys.argv) > 4 else 0.0
    mix(mp, off)
    m = S1.loud("/tmp/_hero_mix.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "/tmp/_hero_mix.wav", "-af",
                    "loudnorm=I=-15.5:TP=-1.7:LRA=11:measured_I=%s:measured_TP=%s:measured_LRA=%s:measured_thresh=%s:"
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
