"""Saved to Cloud: the sneeze and the page's flight as motion (review 9 Dec: test the motion, no more sheets).
Frames are counted from the ACHOO (f 0 = the loop's frame 0); negative frames are the last bar's ah… ah….
The page: stuck -> one corner lifts -> torn off still folded -> opens on its fold in the air -> on the lens.
It never opens while it is on the Cloud.
Usage: python3 stc_motion.py OUT.png   (a strip of stills; no video)"""
import math
import sys
import cairo
import kit
from kit import INK
import stc_canon as sc
import pt_canon_sheets as ls

W, H = 540, 960
CX, CY, S = 262, 430, 158                      # the Cloud in the test frame
RELEASE, CLEAR, UNFOLD, IMPACT = 1, 4, 5, 11   # CLEAR: it is off the Cloud's outline, in the sky             # the page: leaves the cheek, starts to open, is on the lens


def ease(t):
    t = max(0.0, min(1.0, t)); return t * t * (3 - 2 * t)


def mix(a, b, t):
    return a + (b - a) * t


def cloud_pose(f):
    """(face, width, height, lift, corner) at frame f. Poses are sc.POSE; each change is drawn in 3-4 frames and held."""
    P = sc.POSE
    if f < -28:
        return "full", *P["full"], 0.0, 0.0
    if f < -14:                                                         # ah…  it rises and narrows
        t = ease((f + 28) / 4.0)
        return "tickle", mix(P["full"][0], P["in1"][0], t), mix(P["full"][1], P["in1"][1], t), 0.0, 0.0
    if f < 0:                                                           # ah…  higher, held: the page's corner comes up
        t = ease((f + 14) / 4.0)
        return "tickle", mix(P["in1"][0], P["in2"][0], t), mix(P["in1"][1], P["in2"][1], t), 0.0, ease((f + 12) / 8.0)
    if f < 3:                                                           # ACHOO: one frame past the pose, then on it
        o = 1.06 if f == 0 else 1.0
        return "sneeze", P["sneeze"][0] * o, P["sneeze"][1] / o, 0.0, 1.0
    t = ease((f - 3) / 7.0)                                             # neutral at once: the face first, the body follows
    return "sniff", mix(P["sneeze"][0], P["rest"][0], t), mix(P["sneeze"][1], P["rest"][1], t), 0.0, 0.0


def cheek(w, h):
    u = S / 200.0
    return CX + 0.46 * S * w, CY + 0.13 * S * h, 40 * u


def draw_cloud(k, f):
    face, w, h, _, corner = cloud_pose(f)
    on = f < RELEASE
    sc.cloud(k, CX, CY - (h - 1) * S * 0.30, S, face, puff=w, squash=h, page=on, lift=corner if on else 0.0)


def draw_page(k, f):
    """The page once it has left the cheek. Folded until UNFOLD; open by IMPACT; it grows as it comes at the lens."""
    if f < RELEASE:
        return
    c = k.c
    face, w, h, _, _ = cloud_pose(0)
    x0, y0, cw = cheek(w, h)
    s0, s1 = cw / 230.0, 1.10                                           # the open sheet's scale: on the cheek, on the lens
    ax, ay, sa = W * 0.80, CY - S * 1.05, s0 * 1.7                      # where the blast throws it: clear sky, up and right
    if f <= CLEAR:                                                      # leg 1: torn off and thrown clear, folded, fast then slowing
        t = (f - RELEASE + 1) / float(CLEAR - RELEASE + 1)
        e = 1 - (1 - t) ** 2
        fx, fy, s = mix(x0, ax, e), mix(y0, ay, e), mix(s0, sa, e)
        rot, op = 0.32 + 1.1 * e, 0.0
    else:                                                               # leg 2: it turns and comes at the lens, opening on its fold
        t = min(1.0, (f - CLEAR) / float(IMPACT - CLEAR))
        g = t * t
        s = sa * (s1 / sa) ** g
        fx, fy = mix(ax, W / 2, ease(t)), mix(ay, H * 0.47, g)
        rot = mix(1.42, -0.07, ease(min(1.0, t * 1.4)))
        op = ease((f - UNFOLD) / float(IMPACT - 1 - UNFOLD))
        if f == IMPACT:
            s *= 1.05                                                   # the slap: one frame big, then it sits
    c.save(); c.translate(fx, fy); c.rotate(rot)
    # closed, the sheet sits right of its fold; as it opens the fold moves to the sheet's middle
    sc.opening(k, -230 * s * (1 - op) * 0.5, 0, s, op)
    c.restore()


def frame(k, f):
    c = k.c
    c.set_source_rgb(*sc.SKY); c.paint()
    draw_cloud(k, f)
    if 0 <= f < 9:
        kit.sfx(k, "ACHOO!", 170, 205, 78 if f < 2 else 70, rot=-0.10)
    elif -26 <= f < -16 or -12 <= f < -2:
        kit.sfx(k, "ah…", 120, 250 - (20 if f > -14 else 0), 40, rot=-0.08, fill=(1, 1, 1))
    draw_page(k, f)


def roll_look(f, at=0):
    """The laptop's one eye-roll: pupils only, up in 3 frames, held 8, back in 4. Returns face3's look."""
    d = f - at
    if d < 0 or d > 15:
        return (0.0, 0.0)
    up = ease(d / 3.0) if d < 3 else (1.0 if d <= 11 else 1 - ease((d - 11) / 4.0))
    return (0.0, -1.25 * up)


def strip(out):
    fs = [-30, -24, -16, -10, -4, -1, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 14, 20]
    tw, th, cols = 270, 480, 10
    rows = (len(fs) + cols - 1) // cols
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, cols * tw, rows * (th + 26) + 150)
    c = cairo.Context(surf); c.set_source_rgb(1, 1, 1); c.paint()
    for i, f in enumerate(fs):
        x, y = (i % cols) * tw, (i // cols) * (th + 26)
        c.save(); c.translate(x, y + 26); c.rectangle(0, 0, tw, th); c.clip(); c.scale(0.5, 0.5)
        frame(kit.Ctx(c, 0), f); c.restore()
        stage = ("STUCK" if f < -12 else "LIFT" if f < 0 else "ACHOO" if f < RELEASE else "RELEASE" if f < UNFOLD else "UNFOLD" if f < IMPACT else "IMPACT")
        ls.t(c, "f %+d · %s" % (f, stage), x + 6, y + 18, 13, bold=True)
        c.set_source_rgb(0.7, 0.7, 0.7); c.set_line_width(1); c.rectangle(x + .5, y + 26.5, tw - 1, th - 1); c.stroke()
    y = rows * (th + 26) + 8
    ls.t(c, "THE EYE-ROLL · pupils only, the outlines do not move: up in 3 frames, held 8, back in 4", 6, y + 14, 13, bold=True)
    for i, d in enumerate((-1, 1, 2, 3, 8, 11, 13, 15, 16)):
        k = kit.Ctx(c, 0)
        c.save(); c.translate(20 + i * 180, y + 24); c.scale(0.62, 0.62)
        r = ls.laptop_body(k, 0, 0, 224)
        sc._status(k, *r, "Storage: full", "warn", look=roll_look(d))
        c.restore()
        ls.t(c, "+%d" % d, 20 + i * 180, y + 136, 12)
    surf.write_to_png(out)


if __name__ == "__main__":
    strip(sys.argv[1])
