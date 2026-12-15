"""Coming to the Meeting: the silent animatic of the building's part (15 Dec, Tomas: "proceed next").

Blocking v4 (the canon's hands at rest, Sofía's invitation, the Client without the tube) set in time: hard cuts at the
board's times; the doors, the leaf and the display move; people slide between marks where they walk (an animatic: no
walk cycles); the Gemini hand patches lie over the live frames.

  python3 bld_animatic.py -> ../coming-to-the-meeting/animatic/ctm_animatic_v1.mp4 (not committed) and
                             ../series/ctm_animatic_v1_strip.png (10 fps, the door and hand shots)
"""
import copy
import os
import subprocess

import cairo
import numpy as np
from PIL import Image

import bld_blocking as B
import bld_rooms as R
import bld_staging as ST
import kit

FPS = 30
HERE = os.path.dirname(os.path.abspath(__file__))
GEM = os.path.join(HERE, "..", "coming-to-the-meeting", "gemini")


def ease(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def keys(t, ks):
    """piecewise ease between (time, value) keys."""
    if t <= ks[0][0]:
        return ks[0][1]
    for (t0, v0), (t1, v1) in zip(ks, ks[1:]):
        if t <= t1:
            return v0 + (v1 - v0) * ease((t - t0) / (t1 - t0))
    return ks[-1][1]


# what moves in each shot: door keys, leaf keys, display keys, walkers {who: (from_xy, t0, t1)}, patch (file, from t)
MOTION = {
    "1.1": dict(leaf=[(0.0, 0.0), (0.8, 0.0), (1.0, 150.0)], patch=("hands_1_1_patch.png", 1.0),
                walk={"father": ((1.7, -1.7), 0.0, 1.2), "guard": ((2.2, -1.2), 0.0, 0.8)}),
    "1.2": dict(walk={"father": ((3.6, 1.0), 0.0, 1.6), "guard": ((4.6, 0.4), 0.0, 1.2)}),
    "1.3": dict(open=[(0.0, 0.2), (0.6, 1.0)], walk={"guard": ((3.75, 7.3), 0.3, 1.4)}),
    "1.4a": dict(open=[(0.0, 1.0), (0.8, 0.3), (1.15, 1.0)]),
    "1.4b": dict(open=[(0.0, 1.0), (1.5, 1.0), (2.3, 0.0)]),
    "1.5": dict(lit=[(0.0, 3), (0.6, 4), (1.2, 5), (1.8, 6)], patch=("hands_1_5_patch.png", 0.0)),
    "1.6": dict(open=[(0.0, 0.0), (0.5, 1.0)],
                walk={"guard": ((0.35, 2.6), 0.4, 1.2), "guard_f": ((0.35, 3.2), 0.5, 1.3), "father": ((-0.4, 2.9), 0.9, 1.6)}),
    "1.7": dict(walk={"father": ((2.6, 4.4), 0.0, 0.8)}),
    "2.1": dict(walk={"client": ((3.5, 0.6), 0.0, 1.4)}),
    "2.2": dict(open=[(0.0, 0.0), (0.5, 1.0)]),
    "2.4": dict(open=[(0.0, 0.0), (0.4, 1.0)],
                walk={"sofia": ((-0.25, 2.62), 0.4, 1.1), "client": ((-0.2, 3.25), 0.4, 1.1)}),
    "2.5": dict(walk={"client": ((2.6, 4.6), 0.0, 0.8)}),
}

_PATCH = {}


def patch540(name):
    if name not in _PATCH:
        im = Image.open(os.path.join(GEM, name)).convert("RGBA").resize((540, 960), Image.LANCZOS)
        a = np.asarray(im).astype(np.float32)
        pre = a.copy(); pre[..., :3] *= a[..., 3:4] / 255.0                  # cairo wants premultiplied BGRA
        bgra = pre[..., [2, 1, 0, 3]].astype(np.uint8).copy()
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960)
        np.ndarray((960, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :540] = bgra
        s.mark_dirty()
        _PATCH[name] = s
    return _PATCH[name]


def still(name):
    im = Image.open(os.path.join(GEM, name)).convert("RGB").resize((540, 960), Image.LANCZOS)
    a = np.dstack([np.asarray(im)[..., ::-1], np.full((960, 540), 255, np.uint8)]).copy()
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, 540, 960)
    np.ndarray((960, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :540] = a
    s.mark_dirty()
    return s


def frame(sh, t):
    m = MOTION.get(sh["id"], {})
    if sh.get("patch"):
        return still(sh["patch"])
    s2 = copy.deepcopy(sh)
    s2.pop("patch_v4", None)
    s2["doors_hide"] = True                 # the closing doors hide whoever is in the car
    if "open" in m:
        s2["open"] = keys(t, m["open"])
    if "lit" in m:
        s2["lit"] = int(round(keys(t, m["lit"])))
    if "leaf" in m:
        s2["leaf"] = keys(t, m["leaf"])
        s2["street_open"] = s2["leaf"] > 1.0
    who = []
    for p in s2["who"]:
        p = list(p)
        if p[0] in m.get("walk", {}):
            (fx, fy), t0, t1 = m["walk"][p[0]]
            u = ease((t - t0) / (t1 - t0)) if t1 > t0 else 1.0
            p[1] = (fx + (p[1][0] - fx) * u, fy + (p[1][1] - fy) * u)
        who.append(tuple(p))
    s2["who"] = who
    place = B.CAMS3[s2["cam"]][0]
    surf = R.render(B.shot3_fn(s2), B.MOOD[place])
    if "patch" in m and t >= m["patch"][1]:
        c = cairo.Context(surf)
        c.set_source_surface(patch540(m["patch"][0]), 0, 0); c.paint()
    c = cairo.Context(surf)
    c.set_source_rgba(0, 0, 0, 0.45); c.rectangle(0, 0, 150, 26); c.fill()
    c.select_font_face("DejaVu Sans", 0, 1); c.set_font_size(14); c.set_source_rgb(1, 1, 1)
    c.move_to(8, 18); c.show_text(f"{sh['id']} {sh['cam']}")
    return surf


def main():
    out_dir = os.path.join(HERE, "..", "coming-to-the-meeting", "animatic")
    os.makedirs(out_dir, exist_ok=True)
    mp4 = os.path.join(out_dir, "ctm_animatic_v1.mp4")
    ST.CANON_PEOPLE[0] = True; ST.CLIENT_POSE[0] = "stand"; ST.SOFIA_TABLET[0] = "none"
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", "540x960",
                           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                           "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709",
                           "-colorspace", "bt709", mp4], stdin=subprocess.PIPE)
    strip = []
    n = 0
    for sh in B.SHOTS3:
        nf = int(round(sh["t"] * FPS))
        for i in range(nf):
            t = i / FPS
            s = frame(sh, t)
            buf = np.ndarray((960, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :540].copy()
            ff.stdin.write(buf.tobytes())
            if sh["id"] in ("1.1", "1.4a", "1.4b", "1.5", "2.4") and i % 3 == 0:
                strip.append((f"{sh['id']} {t:.1f}", Image.fromarray(buf[..., [2, 1, 0]]).resize((135, 240))))
            n += 1
    ff.stdin.close(); ff.wait()
    ST.CANON_PEOPLE[0] = False; ST.CLIENT_POSE[0] = "arrive"; ST.SOFIA_TABLET[0] = "auto"
    cols = 15
    rows = (len(strip) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * 140, rows * 258), (240, 238, 232))
    from PIL import ImageDraw
    d = ImageDraw.Draw(sheet)
    for i, (lab, im) in enumerate(strip):
        x, y = (i % cols) * 140, (i // cols) * 258
        sheet.paste(im, (x + 2, y + 16)); d.text((x + 4, y + 2), lab, fill=(40, 30, 25))
    sheet.save(os.path.join(HERE, "..", "series", "ctm_animatic_v1_strip.png"))
    print(n, "frames", n / FPS, "s ->", mp4)


if __name__ == "__main__":
    main()
