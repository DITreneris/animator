"""One Star v32 stage 7: the sound for the rough cut (plan stage 7.1: "the v31 mix rebuilt to the new holds (voices
untouched, dry; music cut at story points; the sound runs through the seam, no dead stop)").

Voices: v31's takes (cs_voices/film_v11, the robot's already filtered), dry, each at its shot's start in the v32 cut
plus the offset its strip gave the bubble. Music: episode 9's office bed A (sound_ob_music), ducked under the lines and
cut three times as v31 (from the cold open to Approved., from Is this a joke? to the 7 going in, under Still one star.);
one warm chord when the 7 goes in. Room tone under all of it. A few of v31's effects at their v32 shots.
Loudness -15 LUFS, limiter; checked on the AAC (-14 to -16 LUFS, true peak <= -1 dBTP)."""
import json
import os
import re
import subprocess
import numpy as np
import soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
TAKES = os.path.join(HERE, "cs_voices", "film_v11")
SR = 48000
TONE = 0.3

# line -> (shot, seconds into the shot)
LINES = {
    "1.2": ("1.1", 1.42 + 5 / 30.0),   # V33g: the gag +5 frames (os32_gag.DELAY)
    "1.4r": ("1.4", 0.25), "1.4d": ("1.4", 2.82), "1.4b": ("1.4b-a", 0.42),
    "2.1": ("2.1", 0.25), "2.2": ("2.2a", 0.10),
    "3.1r": ("3.1p", 0.10), "3.1d": ("3.1", 0.15), "3.3": ("3.3", 0.10), "3.5": ("3.5", 0.10),
    "4.1p": ("4.1", 0.30), "4.2p": ("4.2b", 0.10), "4.4": ("4.4", 0.40),
    "5.1": ("5.1", 0.30), "5.4d": ("5.4d", 0.00),
    "6.3p": ("6.3b-a", 0.38), "6.5": ("6.5", 0.10),
}
SHOTS = ["1.1", "1.2a", "1.2b", "1.4b-a", "1.4b-b", "1.4", "2.1a", "2.1", "2.2a", "2.2b", "3.1b", "3.1p", "3.1", "3.2a", "3.2w",
         "3.2", "3.3", "3.4b", "3.4", "3.5b", "3.5", "4.1", "4.2b", "4.2", "4.3a", "4.3s", "4.3w", "4.4", "5.1", "5.2a",
         "5.2", "5.3", "5.4c", "5.4d", "5.4s", "6.1", "6.2", "6.3i", "6.3b-a", "6.3b-b", "6.3", "6.3s", "6.3k", "6.5", "6.5g", "6.6a"]


def shot_of(label):
    """the shot a strip label belongs to (labels: '0.3 1.4 f75 talk', '0.2s K1 P', '1.1 3.5 K2 follow' ...)"""
    if "gag" in label or "horror" in label:
        return "1.1"
    if "K1 release" in label or "K2 follow" in label or "K0 line" in label:
        return "3.5"
    if "3.5b" in label:
        return "3.5b"
    toks = label.split()
    for t in toks[1:]:
        if t == "s":
            continue
        for s in sorted(SHOTS, key=len, reverse=True):
            if t == s:
                return s
    if re.search(r"\bf\d\d\b", label) and len(toks) <= 3:
        return "3.3"
    if "4.3a" in label:
        return "4.3a"
    return None


def starts(order):
    st, last = {}, None
    for i, l in enumerate(order):
        s = shot_of(l) or last
        if s not in st:
            st[s] = i / 10.0
        last = s
    return st


def _put(a, x, t, g=1.0):
    p = int(t * SR)
    if 0 <= p < len(a):
        a[p:p + len(x)] += g * x[:len(a) - p]


OPEN_BED = [os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "customer-success", "sound", "E17_bed_3.mp3")]
OPEN_REL = 1.0      # its RMS against bed A's playing level; None turns it off (opening silent as v31)


def _open_bed(L, rms_a):
    """Tomas's Runway bed 3 (grill 22 Dec) under the cold open, where bed A is cut: stereo, scaled to bed A's level"""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", OPEN_BED[0], "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32).reshape(-1, 2).astype(float)
    x = x[:L] if len(x) >= L else np.concatenate([x, np.zeros((L - len(x), 2))])
    r = np.sqrt((x[:int(8 * SR)] ** 2).mean()) + 1e-9
    return x * (rms_a * OPEN_REL / r)


# Tomas 22 Dec 17:19 ("just the result was obtained by a human"): the robot's 4.4 take without the stutter that
# Kokoro read as "aitch" (Whisper on the old take: "obtained by a H, human")
T7 = [0.6]          # where in 4.3w the 7 goes in (the chord, the tape); os32_anim's snap-in: 0.6 + 0.63
TAKE_OVERRIDE = {"4.4": os.path.join(os.path.dirname(os.path.abspath(__file__)), "cs_voices", "v32_44", "4.4_plain.wav")}


def mix(total, out_wav, order=None):
    import cs_sfx as fx
    import sound_ob_music as om
    import sound_iwry as si
    order = order or json.load(open("/tmp/os32_rough/order.json"))
    st = starts(order)
    L = int((total + 0.05) * SR)
    voice = np.zeros(L)
    at = {}
    for key, (shot, off) in LINES.items():
        x, sr = sf.read(TAKE_OVERRIDE.get(key) or os.path.join(TAKES, key + ".wav"))
        if x.ndim > 1:
            x = x.mean(1)
        assert sr == SR, sr
        at[key] = st[shot] + off
        _put(voice, x, at[key])
    vox = voice / max(1e-9, np.abs(voice).max()) * 0.7
    a = vox.copy()
    rs = np.random.RandomState(5)
    tone = rs.standard_normal(L)
    for k_ in (400, 200, 100):
        tone = np.convolve(tone, np.ones(k_) / k_, mode="same")
    tt = np.arange(L) / float(SR)
    a += (tone / np.abs(tone).max() * 0.006 * (1 + 0.15 * np.sin(2 * np.pi * 0.21 * tt))
          + 0.0012 * np.sin(2 * np.pi * 100 * tt)) * TONE
    FX = [("2.1a", 0.0, fx.ring(), 0.14), ("3.2", 0.0, fx.door(0.5), 0.20), ("3.3", 0.0, fx.rustle(0.45), 0.30),
          ("3.5b", 0.1, fx.tap(260), 0.25), ("4.2", 0.1, fx.rustle(0.25), 0.22), ("4.3w", T7[0], fx.tape(0.35), 0.18),
          ("4.4", 0.0, fx.whoosh(0.3), 0.22), ("4.4", 0.9, fx.tap(420), 0.20), ("5.2", 0.1, fx.scratch(0.36), 0.22),
          ("5.2", 0.5, fx.scratch(0.6), 0.22), ("5.3", 1.0, fx.tap(420), 0.22), ("5.3", 1.05, fx.chime(), 0.16),
          ("6.3", 0.45, fx.tap(), 0.26), ("6.5", 0.0, fx.whoosh(0.25), 0.18)]
    FX += [("1.2a", d, fx.pop(520 + 40 * i), 0.10) for i, d in enumerate((0.3, 0.75, 1.2, 1.65, 2.1))]   # 1.2a held 3 s (22 Dec)
    FX += [("1.4b-a", d, fx.pop(700 + 60 * i), 0.10) for i, d in enumerate((0.2, 0.4, 0.6, 0.7))]
    FX += [("3.2", d, fx.step(), 0.22) for d in (0.5, 0.85, 1.2)]   # V33: the Runway walk-in's contacts
    import os32_gag as GG                                              # V33g: the gag's own sounds: the buzz, the
    d_ = GG.DELAY / 30.0                                               # throw, the bonk, the claw's catch
    FX += [("1.1", 0.07 + 0.1 * i, fx.beep(150, 0.07), 0.10) for i in range(3)]
    FX += [("1.1", (8 + GG.DELAY) / 30.0, fx.whoosh(0.25), 0.16), ("1.1", (GG.BONK + GG.DELAY) / 30.0, fx.tap(150), 0.40),
           ("1.1", (GG.BONK + GG.DELAY) / 30.0, fx.pop(330), 0.14), ("1.1", (GG.CATCH + GG.DELAY) / 30.0, fx.tap(420), 0.20)]
    FX += [("6.5", d, fx.tap(900), 0.12) for d in (0.48, 0.70)]                 # V33j: Sofía's pen on the 1/5
    FX += [("6.2", 0.02, fx.scratch(0.3), 0.14)] + [("6.2", (13 + 4 * i) / 30.0, fx.key(), 0.16) for i in range(3)]
    FX += [("6.3b-a", (2 + 2.2 * i) / 30.0, fx.key(), 0.14) for i in range(9)] + [("6.3b-a", 22 / 30.0, fx.pop(880), 0.12)]
    FX += [("6.1", d, fx.key(), 0.10) for d in (0.12, 0.24, 0.33, 0.47, 0.58, 0.70, 0.79)]   # V33k: his thumbs
    import os32_stars63 as STK                                          # V33j: a tap and a note a sticker, the pen
    FX += [("6.3s", f / 30.0, fx.tap(700), 0.16) for f, _ in STK.PRESS]
    FX += [("6.3s", (f + 1) / 30.0, fx.pop(660 + 120 * k), 0.10) for f, k in STK.PRESS]
    FX += [("6.3s", STK.DRAW0 / 30.0, fx.scratch((STK.DRAW1 - STK.DRAW0) / 30.0), 0.16)]
    import os32_letters as LT                                          # V33: a note a letter, UPTIMEZ on the wall
    FX += [("3.2w", d, fx.pop(f), 0.10) for d, f in LT.pops()]
    for shot, off, x, g in FX:
        if shot in st:
            _put(a, x, st[shot] + off, g * 0.6)
    bars = 8 * max(1, int(round(total / 2.6 / 8)))
    bl, br, bar = om.bed(L / float(SR), bars, "A")
    env = si.lp(np.abs(vox), int(0.06 * SR))
    duck = si.lp(1 - 0.6 * np.clip(env / 0.05, 0, 1), int(0.08 * SR))
    la = int(0.25 * SR)
    duck = si.lp(np.minimum(duck, np.concatenate([duck[la:], np.ones(la)])), int(0.05 * SR))
    t7 = st["4.3w"] + T7[0]
    cuts = [(0.05, at["1.4d"] + 0.05), (at["3.5"] - 0.04, t7), (st["6.5"], total + 0.1)]   # V33: silence from the punchline to
    # the end, as the film opens (music off until 1.4d): the loop's seam is silent on both sides
    gate = np.ones(L)
    for t0, t1 in cuts:
        i0, i1 = int(t0 * SR), int(t1 * SR)
        gate[i0:i1] = 0.0
        m_ = int(0.35 * SR)
        gate[i1:i1 + m_] = np.linspace(0, 1, m_)[:max(0, min(m_, L - i1))]
    g = om.GAIN["A"] * 1.15
    ml, mr = bl[:L] * duck * gate * g, br[:L] * duck * gate * g
    if OPEN_REL:
        i1 = int((at["1.4d"] + 0.05) * SR); fo = int(0.47 * SR)
        og = np.zeros(L); og[:i1 - fo] = 1.0; og[i1 - fo:i1] = np.linspace(1, 0, fo)
        fi = int(0.25 * SR); og[:fi] = np.linspace(0, 1, fi)   # V33: the loop comes in from the silent end: a soft rise
        rms_a = np.sqrt(((bl[:L] * g)[i1 + fo:i1 + fo + int(8 * SR)] ** 2).mean())
        ob = _open_bed(L, rms_a)
        ml = ml + ob[:, 0] * duck * og; mr = mr + ob[:, 1] * duck * og
    for i, m in enumerate((60, 64, 67, 71, 74)):                                  # the 7 goes in: one warm chord
        x = om.vibe(m, 2.6) * (0.9 - 0.08 * i) * 0.085
        p = int((t7 + i * 0.045) * SR); pan = 0.34 + 0.08 * i
        ml[p:p + len(x)] += x[:L - p] * (1 - pan); mr[p:p + len(x)] += x[:L - p] * pan
    s = np.stack([a + ml, a + mr], axis=1)
    sf.write(out_wav, (s / max(1.0, np.abs(s).max() / 0.9)).astype(np.float32), SR)
    json.dump({k: round(v, 3) for k, v in at.items()}, open(out_wav + ".lines.json", "w"), indent=1)
    print("lines:", {k: round(v, 2) for k, v in at.items()})
    print("music cuts:", [(round(x, 2), round(y, 2)) for x, y in cuts])
    return out_wav


def _lufs(path):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    i = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1])
    tp = float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", r)[-1])
    return i, tp


def mux(v, a, out, target=-15.0):
    cur, _ = _lufs(a)
    gain = target - cur
    for lim in (0.60, 0.60, 0.55, 0.50):
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", v, "-i", a, "-map", "0:v", "-map", "1:a",
                        "-af", "volume=%.2fdB,alimiter=limit=%.2f:attack=1:release=60:level=disabled" % (gain, lim),
                        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", "-movflags", "+faststart",
                        out + ".part.mp4"], check=True)
        i, tp = _lufs(out + ".part.mp4")
        if tp <= -1.0 and -16.0 <= i <= -14.0:
            break
        gain += target - i                               # the limiter and the AAC move it: correct once and again
    else:                                                # V33g: the AAC's overshoot jumps from one gain to the next
        lim, gain = 0.60, gain - 0.6                     # (+0.5 dBTP at 0.50): step the gain at the usual limit
        for _ in range(8):
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", v, "-i", a, "-map", "0:v", "-map", "1:a",
                            "-af", "volume=%.2fdB,alimiter=limit=%.2f:attack=1:release=60:level=disabled" % (gain, lim),
                            "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest",
                            "-movflags", "+faststart", out + ".part.mp4"], check=True)
            i, tp = _lufs(out + ".part.mp4")
            if tp <= -1.0 and -16.0 <= i <= -14.0:
                break
            gain += 0.3
    os.replace(out + ".part.mp4", out)
    print("loudness %.1f LUFS, true peak %.1f dBTP (limit %.2f)" % (i, tp, lim))
