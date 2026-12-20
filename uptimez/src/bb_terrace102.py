"""THE BIG BANG (episode 17): 10.2, the terrace with the smoke column (20 Dec; Tomas: "tobulinam dūmus").

One smoke for the whole film (process v1.2 §7 V4.4): the column behind the two men is 10.1's own smoke, the same
layers (trunk, mid, top), the same flat lobes (ink rims, then the body, then the upper layers' light), moving, and
seen from the terrace: it rises from below the rail, behind Father, leaning with the wind. It replaces the Gemini
column (`gemini/t0_smoke16_00.png`), whose soft painted grey matched nothing else in the film.

The terrace is the set's own T0 (`tr_set.still`), the two men drawn on their own layer over the smoke; the smoke is
clipped above the rail. Its clock carries on from 10.1 (it has been rising for two seconds already).

  python3 bb_terrace102.py     ->  the-big-bang/runway/terrace102/bb_10_2_v{V}.mp4 (540, 3.09 s) + a strip
"""
import math
import os
import random
import subprocess

import cairo
import numpy as np

import bb_ext101 as X
import bb_smoke4 as S4

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "the-big-bang", "runway", "terrace102")
FPS, DUR = 30, 3.09
T0 = 2.0                         # the smoke's clock at 10.2's first frame (10.1 ran 2.0 s)
ORIGIN = (215.0, 452.0)          # behind the rail, between and behind the two men, so the wind keeps it in frame (540 px)
RAIL_Y = 436                     # the smoke is drawn above this line only (the rail and the deck stay in front)
SC = 1.7                         # 10.1's units to 540 px here (far below, the column ~100 px wide)
V = 5                            # v5: his mouth line up on the cigar (bb_shot13 v3); v4 (20 Dec, Tomas: "Rest in peace sync lūpos?"): Father's mouth on his line and
                                 # the cigar wisp, as 1.3 (bb_shot13); v3 (20 Dec, P7 segment 1): the cast is board 1.3's key (Gemini hands, the Client's
                                 # skin forearms, Father's lit cigar), cut from its still by difference; v1: smoke_v3; v2 (20 Dec): smoke v4 (`bb_smoke4`), rim 1.7 px against the cast's 2.3
RIM = 1.7


HERE_ = os.path.dirname(os.path.abspath(__file__))


def puffs(seed=211):
    rnd = random.Random(seed)
    out = []
    for name, (rate, vy, vx, wind, r0, grow, life, grey, clump) in X.LAYERS.items():
        t = -life
        while t < T0 + DUR:
            subs = [(rnd.uniform(-0.6, 0.6), rnd.uniform(-0.5, 0.5), rnd.uniform(0.55, 1.0)) for _ in range(clump)]
            out.append(dict(layer=name, t0=t, x0=ORIGIN[0] + rnd.uniform(-8, 8), y0=ORIGIN[1] + rnd.uniform(-3, 3),
                            vx=vx * SC * rnd.uniform(0.7, 1.3), vy=vy * SC * rnd.uniform(0.85, 1.15), wind=wind * SC,
                            r0=r0 * SC * rnd.uniform(0.8, 1.2), grow=grow * SC * rnd.uniform(0.75, 1.25), life=life,
                            grey=grey + rnd.uniform(-0.04, 0.04), subs=subs, ph=rnd.uniform(0, 6.28),
                            spin=rnd.uniform(-0.6, 0.6)))
            t += rnd.uniform(0.6, 1.4) / rate
    return out


def layers():
    """the terrace still and the two men on their own layer (540)"""
    import bb_talkboard as B
    import tr_set
    import pt_room as R
    import kit
    import canon_hands
    cam, _ = tr_set.CAMS["T0"]
    base = tr_set.still(cam)
    W, H = base.get_width(), base.get_height()
    cast = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(cast); k = kit.Ctx(c, 0)
    c.save(); R.view(c, *cam)
    heads = {}
    with canon_hands.people():
        for who, fn in tr_set.CAST["T0"]:
            heads[who] = fn(k) or {}
    c.restore()
    return base, cast, heads, cam


def layers3():
    """v3: board 1.3's key (default looks) as the men's layer: the pixels where it differs from the empty terrace"""
    import numpy as np
    import bb_talkboard3 as T
    T.setup()
    import bb_talkboard as B
    import tr_set
    B.PHASE[0] = "x"
    img, heads, cam = B.key_image("1.3")
    base = tr_set.still(cam)
    W, H = base.get_width(), base.get_height()
    a = np.ndarray((H, W, 4), np.uint8, img.get_data(), strides=(img.get_stride(), 4, 1)).astype(np.int16)
    b = np.ndarray((H, W, 4), np.uint8, base.get_data(), strides=(base.get_stride(), 4, 1)).astype(np.int16)
    m = (np.abs(a[..., :3] - b[..., :3]).max(axis=2) > 10).astype(np.uint8)
    import cv2
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    m = cv2.dilate(m, np.ones((3, 3), np.uint8))
    al = cv2.GaussianBlur(m.astype(np.float32), (3, 3), 0)
    cast = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    d = np.ndarray((H, W, 4), np.uint8, cast.get_data(), strides=(cast.get_stride(), 4, 1))
    d[..., :3] = (a[..., :3] * al[..., None]).astype(np.uint8); d[..., 3] = (al * 255).astype(np.uint8)
    cast.mark_dirty()
    return base, cast, heads, cam


def main():
    os.makedirs(OUT, exist_ok=True)
    fr = os.path.join(OUT, "_frames"); os.makedirs(fr, exist_ok=True)
    for f in os.listdir(fr):
        os.remove(os.path.join(fr, f))
    import bb_talkboard3 as _T
    _T.CLIPS.pop("10.2", None)                       # this builder makes that clip
    base, cast, heads, cam = layers3() if V >= 3 else layers()
    W, H = base.get_width(), base.get_height()
    P_ = puffs() if V == 1 else S4.puffs(ORIGIN[0], ORIGIN[1], T0 + DUR, seed=211, sc=SC, spread=4)
    ink = (0.16, 0.12, 0.11)
    n = int(round(DUR * FPS))
    env = None
    if V >= 4:
        import json
        import bb_shot13 as S13
        tm = json.load(open(os.path.join(HERE_, "..", "the-big-bang", "bb_timing_v3.json")))
        ln = [x for x in tm["shots"] if x["shot"] == "10.2"][0]["lines"][0]
        env = S13.envelope(os.path.join(HERE_, "bb_voices", "takes", "%s_%s.wav" % (ln["id"], ln["take"])), n, ln["at"])
    for i in range(n):
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        c = cairo.Context(s)
        c.set_source_surface(base, 0, 0); c.paint()
        c.save(); c.rectangle(0, 0, W, RAIL_Y); c.clip()
        if V == 1:
            X.smoke_v3(c, T0 + i / FPS, P_, ink)
        else:
            S4.draw(c, T0 + i / FPS, P_, ink, rim=RIM)
        c.restore()
        c.set_source_surface(cast, 0, 0); c.paint()
        if env is not None:
            S13.wisp(c, i / FPS)
            S13.mouth(c, "Father", env[i])
        s.write_to_png(os.path.join(fr, "f%03d.png" % i))
    mp = os.path.join(OUT, "bb_10_2_v%d.mp4" % V)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(fr, "f%03d.png"),
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", mp], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", mp, "-vf", "fps=4,scale=180:320,tile=13x1",
                    "-frames:v", "1", os.path.join(OUT, "bb_10_2_v%d_strip.png" % V)], check=True)
    print("wrote", mp, {k: v.get("head") for k, v in heads.items()}, cam)


if __name__ == "__main__":
    main()
