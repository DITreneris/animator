"""One Star v32, 3.5 -> 3.5b (Tomas 21 Dec 18:33, "darom is sito"): 3.5 is cut from his Runway take
(rw_os32_3.5_throw.mp4, made from our K1 = OS-C3 frame: 9:16, locked, 24 fps, 5.04 s), span 1.60-2.45 s: the
wind-up behind the ear, the release, the arm out toward Don. Its hands are Runway's (a named exception to the canon's
Gemini cut-outs, this shot only). 3.5b is ours: the DON shot, the rest cast with canon hands, our B+ ball flying in
from the left (where the Client stands) and bouncing off Don's head.

  python3 os32_throw_cut.py stills   ->  customer-success/gemini32/throw/os32_3.5_stills.png, os32_3.5b_stills.png
"""
import math
import os
import subprocess
import sys

import cairo
import kit
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "customer-success", "gemini32", "throw")
TAKE = os.path.join(OUT, "rw_os32_3.5_throw.mp4")
IN, OUT_T = 1.60, 2.45                              # the span of the take that is 3.5

BALL_R = 7.5 * 1.5                                  # world units: the fist's ball x1.5, to read at 270 px in a FS (Tomas 21 Dec 18:41)
DON_FACE = ["neutral"]                              # 3.5b: "shock" from the hit on


def take_frame(t, path):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "%.3f" % t, "-i", TAKE, "-frames:v", "1", path], check=True)
    return path


def recolor_ball(path, out=None):
    """stop 3 (Tomas 21 Dec 21:10 "proceed"): the take's ball was painted white; make it the site plan's ball
    (os32_siteplan: blue drawing, light back). Found by its blue label; only above the watch (the cuff stays white).
    White paper -> blue (its shading kept), the blue label -> the light back. Frames with no ball are left alone."""
    import numpy as np
    from scipy import ndimage
    import os32_siteplan as SP
    im = np.asarray(Image.open(path).convert("RGB")).astype(np.int16)
    H, W = im.shape[:2]
    r, g, b = im[..., 0], im[..., 1], im[..., 2]
    blue = (b > 170) & (b - r > 70) & (b - g > 30)
    gold = (r > 190) & (g > 140) & (g < 205) & (b < 90)
    blue[:, :W // 3] = False; gold[:, :W // 3] = False
    blue[int(H * 0.55):] = False
    lab, n = ndimage.label(blue)
    if n == 0:
        if out:
            Image.fromarray(im.astype(np.uint8)).save(out)
        return False
    k = np.argmax(ndimage.sum(blue, lab, range(1, n + 1))) + 1
    ys, xs = np.nonzero(lab == k); bx, by = xs.mean(), ys.mean()
    wy = H
    if gold.any():
        gy, gx = np.nonzero(gold)
        near = (gx - bx) ** 2 + (gy - by) ** 2 < 220 ** 2
        if near.any():
            wy = gy[near].mean()
    yy, xx = np.mgrid[0:H, 0:W]
    zone = ((xx - bx) ** 2 + (yy - by) ** 2 < 70 ** 2) & (yy < wy - 22)
    mx, mn = im.max(axis=2), im.min(axis=2)
    paper = zone & (mn > 150) & (mx - mn < 45)
    label = zone & blue
    o = im.copy()
    shade = (mx[paper] / 255.0)[:, None]
    o[paper] = (np.array(SP.BLUE) * 255 * shade).astype(np.int16)
    o[label] = (np.array(SP.BACK) * 255).astype(np.int16)
    Image.fromarray(o.astype(np.uint8)).save(out or path)
    return True


def ball_path(u, head):
    """u 0..1: in from the left, a flat arc, the hit at u=0.6 on the upper left of the head, then up and back"""
    hx, hy, hr = head
    x0, y0 = hx - 150, hy - 10                      # the left edge of the shot, about head height
    x1, y1 = hx - hr * 0.55, hy - hr * 0.75         # the hit
    if u <= 0.6:
        v = u / 0.6
        return x0 + (x1 - x0) * v, y0 + (y1 - y0) * v - 26 * math.sin(math.pi * v), 1.0
    v = (u - 0.6) / 0.4                             # the bounce: up and back the way it came, slower
    return x1 - 34 * v, y1 - 40 * v + 30 * v * v, 1.0


def _don_face(face):
    """os32_cams draws Don "neutral"; 3.5b needs his shock: the same rig and hands, only the face"""
    import os32_cams as OC
    raw = OC._raw

    def r(who, k, x, feet, s):
        if who == "don":
            import don_ps
            if isinstance(face, int):                # stop 3: a Gemini face (os32_don_faces), 103 squint, 95 up
                import os32_don_faces as DF
                with DF.face(face):
                    return don_ps.don(k, x, feet, s, "stand", "neutral", (0, 0))
            return don_ps.don(k, x, feet, s, "stand", face, (0, 0))
        return raw(who, k, x, feet, s)
    return raw, r


def don_frame(u, path, hi=2, squash=False, face="neutral"):
    import os32_cams as OC, os32_set as O, os32_printout as PO, pt_room as R, os32_siteplan as SP
    OC._measure(); OC.hands_setup()
    keep, OC._raw = _don_face(face)
    cam, _ = OC.solve("DON")
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540 * hi, 960 * hi)
    c = cairo.Context(s); c.scale(hi, hi)
    k = kit.Ctx(c, 0)
    people = sorted((OC.subject(m)["feet"], m) for m in OC.SPECS["DON"]["who"])
    behind, front = [], []
    for feet, m in people:
        sub = OC.subject(m)
        fn = (lambda k_, sub=sub: (R.contact(k_, sub["x"], sub["feet"], 26 * sub["s"] / 0.5),
                                   OC._draw(sub["who"], k_, sub["x"], sub["feet"], sub["s"])))
        (behind if feet <= 418 else front).append(fn)
    c.save(); R.view(c, *cam); O.room(k, behind=behind, front=front)
    head = OC.subject("don")["head"]
    if u is not None:
        bx, by, _ = ball_path(u, head)
        if squash:                                  # the impact frame: flattened against the head, and a star of lines
            c.save(); c.translate(bx, by); c.scale(1.25, 0.8); SP.ball(k.c, 0, 0, BALL_R); c.restore()
            c.set_source_rgb(*kit.INK); c.set_line_width(1.4); c.set_line_cap(1)
            for a in (-2.6, -2.0, -1.3, -0.7):
                c.move_to(bx + math.cos(a) * 12, by + math.sin(a) * 12)
                c.line_to(bx + math.cos(a) * 18, by + math.sin(a) * 18)
            c.stroke()
        else:
            SP.ball(k.c, bx, by, BALL_R)
    c.restore()
    OC._raw = keep
    s.write_to_png(path)
    return path


def stills():
    import canon_enforce
    canon_enforce.setup(edition="2026-12-13")
    os.makedirs(OUT, exist_ok=True)
    ts = [1.60, 1.75, 1.90, 2.05, 2.15, 2.30, 2.45]
    fr = [Image.open(take_frame(t, os.path.join(OUT, "t35_%.2f.png" % t))).convert("RGB") for t in ts]
    W = 300
    sh = Image.new("RGB", (W * len(ts), 533 + 30 + W), "white"); d = ImageDraw.Draw(sh)
    for i, (t, im) in enumerate(zip(ts, fr)):
        sh.paste(im.resize((W, 533)), (W * i, 0)); d.text((W * i + 6, 6), "%.2f s" % t, fill=(200, 0, 0))
        hand = im.crop((560, 150, 1080, 670)).resize((W, W))          # the raised hand at 4x of the 270 px view
        sh.paste(hand, (W * i, 563))
    d.text((6, 538), "3.5 from Tomas's Runway take, 1.60-2.45 s; below: the raised hand, full size", fill=(0, 0, 0))
    sh.save(os.path.join(OUT, "os32_3.5_stills.png"))
    us = [(0.2, False), (0.45, False), (0.6, True), (0.8, False), (None, False)]
    ims = [Image.open(don_frame(u, os.path.join(OUT, "t35b_%d.png" % i), squash=q,
                                face=("neutral" if u == 0.6 else 103 if (u is not None and u < 0.75) else 95)
                                if (u is None or u >= 0.6) else "neutral")).convert("RGB")
           for i, (u, q) in enumerate(us)]
    sh2 = Image.new("RGB", (W * len(ims), 533 + 30), "white"); d2 = ImageDraw.Draw(sh2)
    for i, im in enumerate(ims):
        sh2.paste(im.resize((W, 533)), (W * i, 0))
    d2.text((6, 538), "3.5b DON: the ball in from the left, the hit (squash), the bounce; the last tile: after", fill=(0, 0, 0))
    sh2.save(os.path.join(OUT, "os32_3.5b_stills.png"))
    return sh, sh2


# ------------------------------------------------------------------- the clip (30 fps): 3.5 from the take, 3.5b ours
B_FRAMES = ([(i / 6 * 0.6, False, "neutral") for i in range(6)]          # 0.2 s in
            + [(0.6, True, "neutral")] * 2                                 # the hit: squash, 2 frames; his eyes
            # still open (Tomas 21 Dec 21:16: shut on the contact frame they read as shutting before the ball came)
            + [(0.6 + (i + 1) / 6 * 0.4, False, 103 if i < 3 else 95) for i in range(6)]  # then shut; he looks up
            + [(None, False, 95)] * 9)                                    # hold 0.3 s (stop 3: faces 103 > 95, was shock)


def clip():
    import canon_enforce
    canon_enforce.setup(edition="2026-12-13")
    fd = os.path.join(OUT, "clip35"); os.makedirs(fd, exist_ok=True)
    for f in os.listdir(fd):
        os.remove(os.path.join(fd, f))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "%.3f" % IN, "-t", "%.3f" % (OUT_T - IN), "-i", TAKE,
                    "-vf", "fps=30,scale=1080:1920", os.path.join(fd, "a%03d.png")], check=True)
    n = len([f for f in os.listdir(fd) if f.startswith("a")])
    for f in sorted(os.listdir(fd)):                 # stop 3: the take's white ball made the site plan's
        if f.startswith("a"):
            recolor_ball(os.path.join(fd, f))
    for i, (u, q, face) in enumerate(B_FRAMES):
        don_frame(u, os.path.join(fd, "b%03d.png" % (i + 1)), squash=q, face=face)
    lst = os.path.join(fd, "list.txt")
    with open(lst, "w") as f:
        for name in sorted(os.listdir(fd)):
            if name.endswith(".png"):
                f.write("file '%s'\nduration %f\n" % (name, 1 / 30))
    out = os.path.join(OUT, "os32_3.5_3.5b_v2.mp4")   # v2: the site-plan ball, faces 103 > 95
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-r", "30",
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-preset", "veryfast", "-crf", "18",
                    "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", out], check=True)
    return out, n, len(B_FRAMES)


if __name__ == "__main__":
    if sys.argv[1:] == ["clip"]:
        print(clip())
    if sys.argv[1:] == ["stills"]:
        stills(); print("ok")
