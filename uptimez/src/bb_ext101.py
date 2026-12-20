"""THE BIG BANG (episode 17): 10.1, the establishing shot (2.0 s, EXT wide), in code (Tomas 19 Dec: priority 3 without
Runway, "darom").

The base is our drawn building from above (`the-big-bang/gemini/est_wide_work.png`). Code adds:
  * the blown pane: the second pane of the 6th-floor band on the front (as 10.2's smoke keys, `smoke_keys_sheet.png`),
    black, with glass teeth left in the frame and soot on the band above it;
  * the smoke column: cartoon puffs drawn as one cloud (bb_steam22's method: all rims, then the shade, then the body),
    grey like 10.2's keys, rising straight up and a little left, already up past the roof at frame 0 (this shot comes
    after the bang), new puffs pouring out of the pane, growing as they rise.

  python3 bb_ext101.py            ->  ../the-big-bang/runway/ext101/bb_10_1_v1.mp4 (+ still_10_1.png, strip)
"""
import math
import os
import random
import subprocess
import cairo
import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
EP = os.path.join(HERE, "..", "the-big-bang")
OUT = os.path.join(EP, "runway", "ext101")
BASE = os.path.join(EP, "gemini", "est_wide_work.png")
PANE = [(266, 489), (320, 503), (324, 580), (270, 566)]   # measured on BASE: the 6th floor's second pane, front face
DUR, FPS = 2.0, 30
PRE = 6.0                                                 # seconds of smoke before frame 0 (the column already standing)
OUTL = (0.16, 0.14, 0.13)


def pane_layer(c):
    """the hole, its glass teeth, the soot above"""
    (x0, y0), (x1, y1), (x2, y2), (x3, y3) = PANE
    cx, cy = sum(p[0] for p in PANE) / 4, sum(p[1] for p in PANE) / 4
    g = cairo.RadialGradient(cx, cy - 30, 5, cx, cy - 40, 90)           # soot on the band, above and around
    g.add_color_stop_rgba(0, 0.10, 0.09, 0.09, 0.75); g.add_color_stop_rgba(1, 0.10, 0.09, 0.09, 0)
    c.save(); c.set_source(g); c.arc(cx, cy - 35, 95, 0, 2 * math.pi); c.fill(); c.restore()
    c.move_to(*PANE[0])
    for p in PANE[1:]:
        c.line_to(*p)
    c.close_path()
    c.set_source_rgb(0.11, 0.10, 0.11); c.fill_preserve()
    c.set_source_rgb(*OUTL); c.set_line_width(4); c.stroke()
    teeth = [((x0, y0), (x0 + 22, y0 + 6), (x0 + 6, y0 + 26)),            # glass left in the frame's corners
             ((x1, y1), (x1 - 4, y1 + 30), (x1 - 18, y1 - 2)),
             ((x3, y3), (x3 + 16, y3 + 2), (x3 + 3, y3 - 22)),
             ((x2, y2), (x2 - 24, y2 - 4), (x2 - 2, y2 - 18))]
    for a, b, d in teeth:
        c.move_to(*a); c.line_to(*b); c.line_to(*d); c.close_path()
        c.set_source_rgb(0.56, 0.71, 0.82); c.fill_preserve()
        c.set_source_rgb(*OUTL); c.set_line_width(2.5); c.stroke()


def puffs(seed=101):
    rnd = random.Random(seed)
    cx = sum(p[0] for p in PANE) / 4
    cy = sum(p[1] for p in PANE) / 4
    TOP = min(p[1] for p in PANE)
    out = []
    t = -PRE
    while t < DUR:                                       # a steady pour: eight puffs a second
        out.append(dict(t0=t, x0=cx + rnd.uniform(-14, 14), y0=TOP - 22 + rnd.uniform(-6, 6),   # out of the pane's top:
                        vx=rnd.uniform(-45, -10), vy=-rnd.uniform(150, 200), r0=rnd.uniform(14, 20),   # the hole stays seen
                        rg=rnd.uniform(70, 110), ph=rnd.uniform(0, 6.28), shade=rnd.uniform(-0.05, 0.05)))
        t += 1 / 8.0
    for i in range(14):                                  # the gush out of the pane itself: small, quick, dark
        out.append(dict(t0=-PRE + i * 0.43, x0=cx, y0=cy, vx=rnd.uniform(-60, 30), vy=-rnd.uniform(60, 110),
                        r0=rnd.uniform(5, 8), rg=rnd.uniform(14, 22), ph=rnd.uniform(0, 6.28), shade=-0.15, gush=1))
    return out


def smoke_layer(t, P_):
    live = []
    for p in P_:
        age = t - p["t0"]
        if age < 0:
            continue
        if p.get("gush"):
            age = age % 0.9                              # the gush repeats: it keeps pouring
        x = p["x0"] + p["vx"] * age + 10 * math.sin(age * 1.7 + p["ph"]) + (-6 * age * age if age < 6 else -216)
        y = p["y0"] + p["vy"] * age
        r = p["r0"] + p["rg"] * (1 - math.exp(-0.45 * age))
        if y + r < -40:
            continue
        k = min(1.0, age / 2.5)                          # dark at the pane, lighter as it rises
        body = 0.30 + 0.32 * k + p["shade"]
        live.append((x, y, r, body, p["ph"] + age * 0.6))
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920)
    c = cairo.Context(s)

    def blob(x, y, r, ph):
        c.save(); c.translate(x, y); c.rotate(0.2 * math.sin(ph)); c.scale(1.08, 0.94)
        c.arc(0, 0, max(r, 1), 0, 2 * math.pi); c.restore()
    for x, y, r, b, ph in live:
        c.set_source_rgb(*OUTL); blob(x, y, r + 4, ph); c.fill()
    for x, y, r, b, ph in live:
        c.set_source_rgb(b - 0.10, b - 0.10, b - 0.09); blob(x, y, r, ph); c.fill()
    for x, y, r, b, ph in live:
        c.set_source_rgb(b + 0.06, b + 0.06, b + 0.07); blob(x - r * 0.14, y - r * 0.16, r * 0.80, ph); c.fill()
    s.flush()
    return s


def main():
    os.makedirs(OUT, exist_ok=True)
    fr = os.path.join(OUT, "_frames"); os.makedirs(fr, exist_ok=True)
    for f in os.listdir(fr):
        os.remove(os.path.join(fr, f))
    base = cairo.ImageSurface.create_from_png(BASE)
    P_ = puffs()
    for i in range(int(DUR * FPS)):
        t = i / FPS
        s = cairo.ImageSurface(cairo.FORMAT_RGB24, 1080, 1920)
        c = cairo.Context(s)
        c.set_source_surface(base, 0, 0); c.paint()
        pane_layer(c)
        sm = smoke_layer(t, P_)
        c.set_source_surface(sm, 0, 0); c.paint_with_alpha(0.97)
        s.write_to_png(os.path.join(fr, "f%03d.png" % i))
        if i == 0:
            s.write_to_png(os.path.join(OUT, "still_10_1.png"))
    mp = os.path.join(OUT, "bb_10_1_v1.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(fr, "f%03d.png"),
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", mp], check=True)
    print("wrote", mp)


# ---- v2 (Tomas 19 Dec: "zoom-in ... detaliai planuojam, gražius kadrus"): the building redrawn every frame through a
# camera that pushes in (bb_establish's vector scene, not an upscale), the canon blown pane (bb_establish.blown_pane,
# the same pane the 10.2 smoke keys used), the smoke in the same world coordinates, so it all moves together.
HOLD = 0.4                                   # the wide holds this long: the building, the smoke, DOWNTIME
END_VIEW = (232.0, 232.0, 2.7)               # logical 540x960: between the pane (left) and the two men (right)


def cam_at(t):
    u = min(1.0, max(0.0, (t - HOLD) / (DUR - HOLD)))
    u = u * u * (3 - 2 * u)                  # ease in and out
    cx = 270 + (END_VIEW[0] - 270) * u
    cy = 480 + (END_VIEW[1] - 480) * u
    z = math.exp(math.log(END_VIEW[2]) * u)  # the zoom even in log: a push, not a lurch
    return cx, cy, z


def puffs_w(B, seed=101):
    """puffs in logical (540x960 wide) coordinates, out of the canon pane's top"""
    rnd = random.Random(seed)
    x0, x1, z0, z1 = 6.15, 8.0, 20.8, 23.4
    cx, top = B.P((x0 + x1) / 2, 0, z1)
    _, mid = B.P((x0 + x1) / 2, 0, (z0 + z1) / 2)
    out = []
    t = -PRE
    while t < DUR:
        out.append(dict(t0=t, x0=cx + rnd.uniform(-7, 7), y0=top - 11 + rnd.uniform(-3, 3), vx=rnd.uniform(-22, -5),
                        vy=-rnd.uniform(75, 100), r0=rnd.uniform(7, 10), rg=rnd.uniform(35, 55),
                        ph=rnd.uniform(0, 6.28), shade=rnd.uniform(-0.05, 0.05)))
        t += 1 / 8.0
    for i in range(14):
        out.append(dict(t0=-PRE + i * 0.43, x0=cx, y0=mid, vx=rnd.uniform(-30, 15), vy=-rnd.uniform(30, 55),
                        r0=rnd.uniform(2.5, 4), rg=rnd.uniform(7, 11), ph=rnd.uniform(0, 6.28), shade=-0.15, gush=1))
    return out


def smoke_w(c, t, P_, ink):
    live = []
    for p in P_:
        age = t - p["t0"]
        if age < 0:
            continue
        if p.get("gush"):
            age = age % 0.9
        x = p["x0"] + p["vx"] * age + 5 * math.sin(age * 1.7 + p["ph"]) - 3 * min(age, 6) ** 2
        y = p["y0"] + p["vy"] * age
        r = p["r0"] + p["rg"] * (1 - math.exp(-0.45 * age))
        if y + r < -60:
            continue
        k = min(1.0, age / 2.5)
        live.append((x, y, r, 0.30 + 0.32 * k + p["shade"], p["ph"] + age * 0.6))

    def blob(x, y, r, ph):
        c.save(); c.translate(x, y); c.rotate(0.2 * math.sin(ph)); c.scale(1.08, 0.94)
        c.arc(0, 0, max(r, 0.5), 0, 2 * math.pi); c.restore()
    c.push_group()
    for x, y, r, b, ph in live:
        c.set_source_rgb(*ink); blob(x, y, r + 1.6, ph); c.fill()      # the rim: the building's ink width
    for x, y, r, b, ph in live:
        c.set_source_rgb(b - 0.10, b - 0.10, b - 0.09); blob(x, y, r, ph); c.fill()
    for x, y, r, b, ph in live:
        c.set_source_rgb(b + 0.06, b + 0.06, b + 0.07); blob(x - r * 0.14, y - r * 0.16, r * 0.80, ph); c.fill()
    c.pop_group_to_source(); c.paint()                                 # opaque: no lines through the smoke


def main_v2():
    import bb_establish as E
    B = E.B
    out = os.path.join(OUT, "v2"); os.makedirs(out, exist_ok=True)
    fr = os.path.join(out, "_frames"); os.makedirs(fr, exist_ok=True)
    for f in os.listdir(fr):
        os.remove(os.path.join(fr, f))
    P_ = puffs_w(B)
    for i in range(int(DUR * FPS)):
        t = i / FPS
        cx, cy, z = cam_at(t)
        s = cairo.ImageSurface(cairo.FORMAT_RGB24, 1080, 1920)
        s.set_device_scale(2, 2)
        c = cairo.Context(s)
        c.translate(270, 480); c.scale(z, z); c.translate(-cx, -cy)
        B.scene(c, "day")
        E.blown_pane(c)
        E._person(c, "client", *E.CLIENT)
        E._person(c, "father", *E.FATHER)
        smoke_w(c, t, P_, B.INK)
        s.write_to_png(os.path.join(fr, "f%03d.png" % i))
    mp = os.path.join(out, "bb_10_1_v2.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(fr, "f%03d.png"),
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", mp], check=True)
    print("wrote", mp)


if __name__ == "__main__":
    import sys
    if sys.argv[1:] == ["v2"]:
        main_v2()
    elif sys.argv[1:] == []:
        main()


# ---- v3 (19 Dec, an outside review, Tomas "tvarkom, kaip siūlai"): the camera goes to Father and the Client, not the
# building; a fast push that brakes hard and holds (the disaster goes on, they stand calm); the smoke in three
# layers of irregular clumps, leaning clearly left, away from the men, its top a quarter narrower; wind and a far siren.
V3_END = (240.0, 222.0, 3.9)                 # the men right of centre, the smoke column in the left third
V3_T = (0.3, 1.5)                            # the push: starts, stops (then holds to 2.0)


def cam_v3(t):
    a, b = V3_T
    x = min(1.0, max(0.0, (t - a) / (b - a)))
    ramp = x * x * (3 - 2 * x) if x < 0.12 else 1.0           # no jolt at the start
    u = (1 - (1 - x) ** 3.2) * (ramp if x < 0.12 else 1.0)   # fast, then a hard brake
    cx = 270 + (V3_END[0] - 270) * u
    cy = 480 + (V3_END[1] - 480) * u
    z = math.exp(math.log(V3_END[2]) * u)
    return cx, cy, z


LAYERS = {   # name: (puffs a second, vy, vx, wind, r0, grow, life, body grey, clump size)
    "trunk": (11, -120, -5, -8, 7, 9, 1.2, 0.17, 2),      # a few big dark lobes, not beads
    "mid":   (4, -80, -8, -11, 9, 22, 3.6, 0.36, 3),
    "top":   (2, -58, -10, -13, 13, 28, 7.0, 0.58, 3),
}


def puffs_v3(B, seed=103):
    rnd = random.Random(seed)
    x0, x1, z1 = 6.15, 8.0, 23.4
    cx, top = B.P((x0 + x1) / 2, 0, z1)
    out = []
    for name, (rate, vy, vx, wind, r0, grow, life, grey, clump) in LAYERS.items():
        t = -life
        while t < DUR:
            subs = [(rnd.uniform(-0.6, 0.6), rnd.uniform(-0.5, 0.5), rnd.uniform(0.55, 1.0)) for _ in range(clump)]
            out.append(dict(layer=name, t0=t, x0=cx + rnd.uniform(-5, 5), y0=top - 4 + rnd.uniform(-2, 2),
                            vx=vx * rnd.uniform(0.7, 1.3), vy=vy * rnd.uniform(0.85, 1.15), wind=wind,
                            r0=r0 * rnd.uniform(0.8, 1.2), grow=grow * rnd.uniform(0.75, 1.25), life=life,
                            grey=grey + rnd.uniform(-0.04, 0.04), subs=subs, ph=rnd.uniform(0, 6.28),
                            spin=rnd.uniform(-0.6, 0.6)))
            t += rnd.uniform(0.6, 1.4) / rate                    # an uneven pour, not a metronome
    return out


def smoke_v3(c, t, P_, ink):
    live = []
    for p in P_:
        age = t - p["t0"]
        if age < 0 or age > p["life"]:
            continue
        x = p["x0"] + p["vx"] * age + p["wind"] * age ** 1.5 + 3 * math.sin(age * 1.9 + p["ph"])
        y = p["y0"] + p["vy"] * age
        r = p["r0"] + p["grow"] * (1 - math.exp(-0.9 * age))
        k = age / p["life"]
        grey = min(p["grey"], 0.17 + 0.22 * age) + 0.10 * k     # all born dark at the pane; lighter as they rise
        rot = p["ph"] + p["spin"] * age
        for dx, dy, rr in p["subs"]:
            ca, sa = math.cos(rot), math.sin(rot)
            ox, oy = (dx * ca - dy * sa) * r, (dx * sa + dy * ca) * r
            live.append((p["t0"], x + ox, y + oy, r * rr, grey, p["layer"]))
    live.sort(key=lambda q: q[0])                               # the oldest behind, the fresh dark trunk in front

    def disc(x, y, r):
        c.arc(x, y, max(r, 0.4), 0, 2 * math.pi)
    c.push_group()
    for _, x, y, r, g, L in live:
        c.set_source_rgb(*ink); disc(x, y, r + 1.5); c.fill()
    for _, x, y, r, g, L in live:                            # flat lobes; only the upper layers catch light
        c.set_source_rgb(g - 0.05, g - 0.05, g - 0.04); disc(x, y, r); c.fill()
    for _, x, y, r, g, L in live:
        if L != "trunk":
            c.set_source_rgb(g + 0.04, g + 0.04, g + 0.05); disc(x - r * 0.12, y - r * 0.16, r * 0.82); c.fill()
    c.pop_group_to_source(); c.paint()


def sound_v3(path, sr=48000):
    import wave
    n = int(DUR * sr)
    rng = np.random.default_rng(7)
    w = rng.standard_normal(n)
    for _ in range(3):                                         # a soft, low wind: noise smoothed three times
        w = np.convolve(w, np.ones(60) / 60, mode="same")
    w *= 0.55 + 0.45 * np.sin(np.linspace(0, 2 * math.pi * 0.7, n) + 1.0)   # it swells once
    w /= np.abs(w).max()
    tt = np.arange(n) / sr
    f = 760 + 180 * np.sin(2 * math.pi * 0.9 * tt)              # a far siren: a slow wail, thin and quiet
    ph = 2 * math.pi * np.cumsum(f) / sr
    s = 0.6 * np.sin(ph) + 0.25 * np.sin(2 * ph)
    s = np.convolve(s, np.ones(8) / 8, mode="same")
    s *= np.clip(tt / 0.6, 0, 1)
    mix = 0.30 * w + 0.09 * s
    mix = np.clip(mix, -1, 1)
    st = np.repeat((mix * 32767 * 0.9).astype(np.int16)[:, None], 2, axis=1)
    with wave.open(path, "wb") as f_:
        f_.setnchannels(2); f_.setsampwidth(2); f_.setframerate(sr); f_.writeframes(st.tobytes())


def main_v3():
    import bb_establish as E
    B = E.B
    out = os.path.join(OUT, "v3"); os.makedirs(out, exist_ok=True)
    fr = os.path.join(out, "_frames"); os.makedirs(fr, exist_ok=True)
    for f in os.listdir(fr):
        os.remove(os.path.join(fr, f))
    P_ = puffs_v3(B)
    for i in range(int(DUR * FPS)):
        t = i / FPS
        cx, cy, z = cam_v3(t)
        s = cairo.ImageSurface(cairo.FORMAT_RGB24, 1080, 1920)
        s.set_device_scale(2, 2)
        c = cairo.Context(s)
        c.translate(270, 480); c.scale(z, z); c.translate(-cx, -cy)
        B.scene(c, "day")
        E.blown_pane(c)
        E._person(c, "client", *E.CLIENT)
        E._person(c, "father", *E.FATHER)
        smoke_v3(c, t, P_, B.INK)
        s.write_to_png(os.path.join(fr, "f%03d.png" % i))
    wav = os.path.join(out, "_sound.wav"); sound_v3(wav)
    mp = os.path.join(out, "bb_10_1_v3.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(fr, "f%03d.png"),
                    "-i", wav, "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "160k", "-shortest", mp], check=True)
    print("wrote", mp)


def main_v4():
    """10.1 with smoke v4 (`bb_smoke4`, 20 Dec): v3's camera, set and sound; only the smoke's painting changes"""
    import bb_establish as E
    import bb_smoke4 as S4
    B = E.B
    out = os.path.join(OUT, "v4"); os.makedirs(out, exist_ok=True)
    fr = os.path.join(out, "_frames"); os.makedirs(fr, exist_ok=True)
    for f in os.listdir(fr):
        os.remove(os.path.join(fr, f))
    x0, x1, z1 = 6.15, 8.0, 23.4
    sx, top = B.P((x0 + x1) / 2, 0, z1)
    P_ = S4.puffs(sx, top - 4, DUR)
    for i in range(int(DUR * FPS)):
        t = i / FPS
        cx, cy, z = cam_v3(t)
        s = cairo.ImageSurface(cairo.FORMAT_RGB24, 1080, 1920)
        s.set_device_scale(2, 2)
        c = cairo.Context(s)
        c.translate(270, 480); c.scale(z, z); c.translate(-cx, -cy)
        B.scene(c, "day")
        E.blown_pane(c)
        E._person(c, "client", *E.CLIENT)
        E._person(c, "father", *E.FATHER)
        S4.draw(c, t, P_, B.INK)
        s.write_to_png(os.path.join(fr, "f%03d.png" % i))
    wav = os.path.join(out, "_sound.wav"); sound_v3(wav)
    mp = os.path.join(out, "bb_10_1_v4.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(fr, "f%03d.png"),
                    "-i", wav, "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "160k", "-shortest", mp], check=True)
    print("wrote", mp)


if __name__ == "__main__" and __import__("sys").argv[1:] == ["v3"]:
    main_v3()
if __name__ == "__main__" and __import__("sys").argv[1:] == ["v4"]:
    main_v4()
