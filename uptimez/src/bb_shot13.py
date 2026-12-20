"""THE BIG BANG (episode 17), P7 segment 1: shot 1.3 animated (Tomas 20 Dec: "Animate segment 1 now", "taip").

The board's 1.3 was three still keys (the eyes, V4.5). Here the same keys move:
- the eyes glide between the keys (0.2 s, the looks in between drawn by the rig: no new face);
- the mouths open on their own lines, by the takes' loudness (an ink opening drawn on the rig's mouth line);
- Father's cigar smokes: a thin wisp from the ember, always (as the Runway takes before it);
- the bubbles as the board placed them (speech.draw through bb_talkboard.bubble, checked by speech_gate).
Everything else is the board's 1.3 key: the terrace, the Client's skin forearms, the Gemini hands.

  python3 bb_shot13.py   ->  ../the-big-bang/runway/shot13/bb_1_3_v1.mp4 (540, no sound: the board mixes the takes)
"""
import math
import os
import subprocess
import sys

import cairo
import numpy as np
import soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "the-big-bang", "runway", "shot13")
V = 3                                # v3: his mouth on the cigar; v2: Father's take D (faster)
FPS = 30
TAKES = os.path.join(HERE, "bb_voices", "takes")
MOUTH = {"Client": ((362.0, 441.0), 30.0, 10.0), "Father": ((107.0, 467.0), 22.0, 8.0)}
# Father's mouth up to the cigar, as opening v2 did in the takes (bb_lips, Tomas 19 Dec; lost and found again 20 Dec,
# Tomas: "jis vėl nerūko?"): the rig's line (94-122, 471-477) covered with his skin, drawn again at y 467 into the cigar
FATHER_LINE = ((93, 470, 124, 479), (96.0, 467.0, 118.0), (166 / 255.0, 194 / 255.0, 238 / 255.0)[::-1])   # centre, width, max open (540)
EMBER = (154.0, 466.0)
TWEEN = 0.2


def envelope(path, n, at):
    """the take's loudness per frame, 0..1, placed at `at` s in a shot of n frames"""
    a, sr = sf.read(path)
    a = a if a.ndim == 1 else a.mean(axis=1)
    out = np.zeros(n)
    hop = sr // FPS
    rms = np.array([np.sqrt(np.mean(a[i:i + hop] ** 2)) for i in range(0, len(a), hop)])
    rms = rms / (np.percentile(rms, 95) + 1e-9)
    i0 = int(round(at * FPS))
    for j, v in enumerate(rms):
        if 0 <= i0 + j < n:
            out[i0 + j] = min(1.0, 1.3 * v) ** 0.6
    sm = np.convolve(out, [0.25, 0.5, 0.25], "same")
    return np.where(sm > 0.12, sm, 0.0)


def mouth(c, who, o):
    if who == "Father":
        (x0, y0, x1, y1), (lx0, ly, lx1), skin = FATHER_LINE
        c.set_source_rgb(*skin); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.fill()
        if o <= 0:
            c.set_source_rgb(0.13, 0.10, 0.10); c.set_line_width(4.4); c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.move_to(lx0, ly); c.line_to(lx1, ly); c.stroke()
            return
    if o <= 0:
        return
    (x, y), w, h = MOUTH[who]
    hh = 1.0 + h * o
    ww = w * (0.85 + 0.1 * o)
    c.save(); c.translate(x, y + hh * 0.35); c.scale(ww / 2, hh / 2)
    c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    c.set_source_rgb(0.16, 0.07, 0.07); c.fill_preserve()
    c.set_source_rgb(0.10, 0.08, 0.08); c.set_line_width(1.0); c.stroke()
    if hh > 4:                                                    # the tongue's top, low in the opening
        c.save(); c.translate(x, y + hh * 0.62); c.scale(ww * 0.28, hh * 0.22)
        c.arc(0, 0, 1, math.pi, 2 * math.pi); c.restore()
        c.set_source_rgb(0.62, 0.22, 0.22); c.fill()


def wisp(c, t):
    """a thin wisp off the ember: three strands rising and leaning right, fading up"""
    x0, y0 = EMBER
    for k in range(3):
        ph = t * 1.3 + k * 2.1
        c.move_to(x0, y0)
        pts = []
        for i in range(1, 13):
            u = i / 12.0
            pts.append((x0 + 20 * u + 4.0 * math.sin(ph * 2.2 + u * 5.0) * u, y0 - 40 * u))
        for i, (px, py) in enumerate(pts):
            c.line_to(px, py)
        g = cairo.LinearGradient(x0, y0, x0, y0 - 46)
        g.add_color_stop_rgba(0, 0.55, 0.55, 0.58, 0.85 - 0.15 * k)
        g.add_color_stop_rgba(1, 0.62, 0.62, 0.66, 0.0)
        c.set_source(g); c.set_line_width(2.4 - 0.5 * k); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()


def main():
    sys.path.insert(0, HERE); os.chdir(HERE)
    import bb_talkboard3 as T
    T.CLIPS.pop("1.3", None)                                     # this builder makes that clip: the still key here
    T.setup()
    import bb_talkboard as B
    import json
    tm = json.load(open(os.path.join(HERE, "..", "the-big-bang", "bb_timing_v3.json")))
    sh = [s for s in tm["shots"] if s["shot"] == "1.3"][0]
    L = T.LENS["1.3"]
    n = int(round(L * FPS))
    keys = T.EYE_KEYS["1.3"]
    w = T.EYE_W["1.3"]
    bounds = [L * sum(w[:i]) / sum(w) for i in range(1, len(w))]
    cache = {}

    def look_at(who, t):
        ks = keys[who]
        i = sum(1 for b in bounds if t >= b)
        cur = ks[min(i, len(ks) - 1)]
        if i > 0:
            u = (t - bounds[i - 1]) / TWEEN
            if u < 1:
                prev = ks[i - 1]
                u = 0.5 - 0.5 * math.cos(math.pi * max(0.0, u))
                cur = tuple(round(prev[j] + (cur[j] - prev[j]) * u, 1) for j in range(2))
        return tuple(cur)

    def frame(lc, lf):
        if (lc, lf) not in cache:
            T.EYE_KEYS["1.3"] = {"Client": [lc], "Father": [lf]}
            B.SPLIT["1.3"] = ["e0"]; B.PHASE[0] = "e0"
            img, heads, cam = B.key_image("1.3")
            cache[(lc, lf)] = (img, heads, cam)
        return cache[(lc, lf)]

    lines = {ln["who"]: ln for ln in sh["lines"]}
    at = {"CLIENT": lines["CLIENT"]["at"], "FATHER": T.LINE_AT.get("1.3_father", lines["FATHER"]["at"])}
    env = {"Client": envelope(os.path.join(TAKES, "1.3_client_%s.wav" % lines["CLIENT"]["take"]), n, at["CLIENT"]),
           "Father": envelope(os.path.join(TAKES, "1.3_father_%s.wav" % lines["FATHER"]["take"]), n, at["FATHER"])}
    # the bubbles: placed once each (on the line's first frame), as the board does
    bub = []
    for key, who in (("CLIENT", "Client"), ("FATHER", "Father")):
        on = at[key]; off = min(L, on + max(lines[key]["len"] + 0.4, 1.0))
        if key == "CLIENT":
            off = min(off, at["FATHER"])                       # one bubble at a time
        img, heads, cam = frame(look_at("Client", on), look_at("Father", on))
        im_, fb = B.bubble(img, lines[key]["text"], who, heads, cam)
        print(who, "bubble", "ok" if not fb else fb)
        if fb:
            raise SystemExit("bubble fault")
        a = np.ndarray((960, 540, 4), np.uint8, img.get_data(), strides=(img.get_stride(), 4, 1)).copy()
        b = np.ndarray((960, 540, 4), np.uint8, im_.get_data(), strides=(im_.get_stride(), 4, 1)).copy()
        m = np.abs(b.astype(int) - a.astype(int)).max(axis=2) > 6
        bub.append((on, off, m, b))
    os.makedirs(OUT, exist_ok=True)
    fr = os.path.join(OUT, "_frames"); os.makedirs(fr, exist_ok=True)
    for f in os.listdir(fr):
        os.remove(os.path.join(fr, f))
    for i in range(n):
        t = i / FPS
        img, heads, cam = frame(look_at("Client", t), look_at("Father", t))
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960)
        c = cairo.Context(s); c.set_source_surface(img, 0, 0); c.paint()
        wisp(c, t)
        for who in ("Client", "Father"):
            mouth(c, who, env[who][i])                              # Father: always (his line up on the cigar)
        s.flush()
        d = np.ndarray((960, 540, 4), np.uint8, s.get_data(), strides=(s.get_stride(), 4, 1))
        for on, off, m, b in bub:
            if on <= t < off:
                d[m] = b[m]
        s.mark_dirty()
        s.write_to_png(os.path.join(fr, "f%03d.png" % i))
    mp = os.path.join(OUT, "bb_1_3_v%d.mp4" % V)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(fr, "f%03d.png"),
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", mp], check=True)
    print("wrote", mp, n, "frames,", len(cache), "rig looks")
    return mp


if __name__ == "__main__":
    main()
