"""THE BIG BANG (episode 17), P7 segment 3: Don's reading (5.3, 5.4, 7.2) animated the 1.3 way (bb_shot13; Tomas 20
Dec: "proceed").

A still shot's eye keys (bb_talkboard3.EYE_KEYS, EYE_W) glide (0.2 s, the rig draws the looks between; a key with a
face cuts to it), a speaker's mouth opens on his line by the take's loudness (bb_shot13.mouth's way), the bubble as
the board placed it. Everything else is the board's key for that shot (the Gemini hands, the props, the cards).

  python3 bb_shot_keys.py 5.3 5.4 7.2   ->  ../the-big-bang/runway/keys/bb_<sid>_v1.mp4 (540, no sound)
"""
import json
import math
import os
import subprocess
import sys

import cairo
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "the-big-bang", "runway", "keys")
V = 1
VER = {"7.2": 2}           # 21 Dec, P7 seg 1: 7.2's take (bb_talkboard3 V6: proud -> eyes open -> eyes to the machine)
FPS = 30
TWEEN = 0.2
MOUTHS = {"5.3": {"Don": ((245.0, 441.0), 40.0, 12.0)}}   # centre, width, max open at 540 (camera B1 at x3.2)
WHO = {"DON": "Don", "CLIENT": "Client", "FATHER": "Father", "SOFIA": "Sofía"}


def mouth(c, centre, w, h, o):
    if o <= 0:
        return
    x, y = centre
    hh = 1.0 + h * o
    ww = w * (0.85 + 0.1 * o)
    c.save(); c.translate(x, y + hh * 0.35); c.scale(ww / 2, hh / 2); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    c.set_source_rgb(0.16, 0.07, 0.07); c.fill_preserve()
    c.set_source_rgb(0.10, 0.08, 0.08); c.set_line_width(1.2); c.stroke()
    if hh > 5:
        c.save(); c.translate(x, y + hh * 0.62); c.scale(ww * 0.28, hh * 0.22)
        c.arc(0, 0, 1, math.pi, 2 * math.pi); c.restore()
        c.set_source_rgb(0.62, 0.22, 0.22); c.fill()


def build(sid, T, B):
    import bb_shot13 as S13
    tm = json.load(open(os.path.join(HERE, "..", "the-big-bang", "bb_timing_v3.json")))
    sh = [s for s in tm["shots"] if s["shot"] == sid][0]
    L = T.LENS.get(sid, sh["len"])
    n = int(round(L * FPS))
    keys = {w: [k if isinstance(k[0], tuple) else (k, None) for k in ks] for w, ks in T.EYE_KEYS[sid].items()}
    nk = max(len(v) for v in keys.values())
    w_ = T.EYE_W.get(sid, [1.0] * nk)
    bounds = [L * sum(w_[:i]) / sum(w_) for i in range(1, nk)]
    cache = {}

    def state(who, t):
        ks = keys[who]
        i = sum(1 for b in bounds if t >= b)
        look, face = ks[min(i, len(ks) - 1)]
        if i > 0 and face == ks[i - 1][1]:
            u = (t - bounds[i - 1]) / TWEEN
            if u < 1:
                pl = ks[i - 1][0]
                u = 0.5 - 0.5 * math.cos(math.pi * max(0.0, u))
                look = tuple(round(pl[j] + (look[j] - pl[j]) * u, 1) for j in range(2))
        return (tuple(look), face)

    def frame(st):
        if st not in cache:
            T.EYE_KEYS[sid] = {w: [(lk, fc) if fc else lk] for w, (lk, fc) in st}
            B.SPLIT[sid] = ["e0"]; B.PHASE[0] = "e0"
            cache[st] = B.key_image(sid)
        return cache[st]

    def at(t):
        return tuple((w, state(w, t)) for w in sorted(keys))

    B.CUR_SID[0] = sid
    bub, env = [], {}
    for ln in sh["lines"]:
        who = WHO[ln["who"]]
        on = T.LINE_AT.get(ln["id"], ln["at"]); off = min(L, on + max(ln["len"] + 0.4, 1.0))
        img, heads, cam = frame(at(on))
        im_, fb = B.bubble(img, ln["text"], who, heads, cam)
        print(sid, who, "bubble", "ok" if not fb else fb)
        if fb:
            raise SystemExit("bubble fault")
        a = np.ndarray((960, 540, 4), np.uint8, img.get_data(), strides=(img.get_stride(), 4, 1)).copy()
        b = np.ndarray((960, 540, 4), np.uint8, im_.get_data(), strides=(im_.get_stride(), 4, 1)).copy()
        bub.append((on, off, np.abs(b.astype(int) - a.astype(int)).max(axis=2) > 6, b))
        if who in MOUTHS.get(sid, {}):
            env[who] = S13.envelope(os.path.join(HERE, "bb_voices", "takes", "%s_%s.wav" % (ln["id"], ln["take"])), n, on)
    fr = os.path.join(OUT, "_frames_%s" % sid.replace(".", "_")); os.makedirs(fr, exist_ok=True)
    for f in os.listdir(fr):
        os.remove(os.path.join(fr, f))
    for i in range(n):
        t = i / FPS
        img, heads, cam = frame(at(t))
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960)
        c = cairo.Context(s); c.set_source_surface(img, 0, 0); c.paint()
        for who, e in env.items():
            ctr, w, h = MOUTHS[sid][who]
            mouth(c, ctr, w, h, e[i])
        s.flush()
        d = np.ndarray((960, 540, 4), np.uint8, s.get_data(), strides=(s.get_stride(), 4, 1))
        for on, off, m, b in bub:
            if on <= t < off:
                d[m] = b[m]
        s.mark_dirty()
        s.write_to_png(os.path.join(fr, "f%03d.png" % i))
    mp = os.path.join(OUT, "bb_%s_v%d.mp4" % (sid.replace(".", "_"), VER.get(sid, V)))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(fr, "f%03d.png"),
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", mp], check=True)
    print("wrote", mp, n, "frames, %.2f s," % L, len(cache), "keys")
    return mp, L


def main(sids):
    sys.path.insert(0, HERE); os.chdir(HERE)
    import bb_talkboard3 as T
    for s in sids:
        T.CLIPS.pop(s, None)
    T.setup()
    import bb_talkboard as B
    os.makedirs(OUT, exist_ok=True)
    for s in sids:
        build(s, T, B)


if __name__ == "__main__":
    main(sys.argv[1:])
