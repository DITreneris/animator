"""Cover for "I Will Replace You" v3 (1080x1920; Tomas approved the film 11 Dec, "/cover"; review fixes 11 Dec).
Rules: docs/rules-covers.md (§0 one emotion / conflict / object / 2-4 words, §1 faces a quarter of the width, one
ensemble, contrasting reactions, nothing behind the title, no bands, brand at most once), lessons 45-48, 284.
  emotion   Sofia: panic (the robot is coming for her job); the robot: aggressive resolve; Don: absurdly pleased
  conflict  the robot vs Sofia: it points at her face
  object    the robot's red screen (the shout is its own line, the title)
  words     I WILL REPLACE YOU! (the film's shout)
Review fixes (Tomas "tvarkom", 11 Dec): the text inside its bubble with a measured margin (the cover's own bubble: a
spiky rounded rectangle; ck.shout's ellipse let the R cross its edge), the tail 25 % shorter, no lamp stubs at the
top, Sofia whole in frame, Don's face out of the right-hand button rail, his canon thumbs-up (the film's shot 11 pose
and hand: uptimez row `thumb`), the robot's point raised at her face and stopping short, less table front.
Drawn with the film's v3 module, so every human hand is the canon's (uptimez, through the overlay).
Usage: PYTHONPATH=<canon overlay>:. python3 thumb_iwry_v3.py out.png"""
import sys
import math
import cairo
import kit
import iwry_v3 as v3                              # the film's v3 patches: canon hands for Sofia and Don
import waiter_kit as w
import cafe_kit as ck
import sofia_v4 as sf
import don_v4 as dv
from kit import Ctx, grain, rect, cut, INK

SOF_FACE, DON_FACE = "horrified", "grin"
TITLE = ("I WILL", "REPLACE YOU!")
SIZE = 62                                         # was 66 (-6 %)
MARGIN = 14                                       # text to the bubble's inner edge, at 540 scale (28 px in the file)
LOG = {}


def room_no_lamps(k):
    """ck.room without its pendant lamps (their stubs were cut by the frame and sat in the app's top bar)."""
    c = k.c
    rect(k, -600, -400, 2400, ck.HORIZON + 400, ck.WALL, 1200, shadow=False, outline=False)
    rect(k, -600, 540, 2400, ck.HORIZON - 540, ck.WAINSCOT, 1201, shadow=False, outline=False)
    rect(k, -600, 534, 2400, 12, (0.62, 0.47, 0.32), 1202, shadow=False, lw=2)
    rect(k, -600, ck.HORIZON, 2400, 700, ck.FLOOR_COL, 1203, shadow=False, lw=2)
    c.set_source_rgb(*ck.TILE_LINE); c.set_line_width(1.5)
    for i in range(-16, 30):
        x0 = 270 + i * 60
        c.move_to(270 + (x0 - 270) * 0.6, ck.HORIZON); c.line_to(270 + (x0 - 270) * 1.6, ck.HORIZON + 500); c.stroke()
    for y in (ck.HORIZON + 20, ck.HORIZON + 48, ck.HORIZON + 86, ck.HORIZON + 136, ck.HORIZON + 200):
        c.move_to(-600, y); c.line_to(1800, y); c.stroke()


def shout(k, lines, tail, cx, cy, size):
    """The film's shout look (spiky yellow, ink text, the tail to the speaker), its edge a rounded rectangle round the
    text so every letter is MARGIN inside the spikes' inner points."""
    c = k.c
    c.select_font_face(kit.FONT); c.set_font_size(size)
    ext = [c.text_extents(l) for l in lines]
    lh = size * 1.08
    a = max(e.width for e in ext) / 2 + MARGIN          # half-sizes of the text box plus the margin
    b = lh * len(lines) / 2 + MARGIN
    n, p = 26, 8.0                                     # spikes; superellipse power (8: a rounded rectangle)
    inner = 2 ** (1 / p)                               # the superellipse through the box's corners
    pts = []
    for i in range(n):
        t = 2 * math.pi * i / n
        ct, st = math.cos(t), math.sin(t)
        r = (1.10 if i % 2 == 0 else 1.0) * inner
        pts.append((cx + a * r * math.copysign(abs(ct) ** (2 / p), ct), cy + b * r * math.copysign(abs(st) ** (2 / p), st)))
    tx, ty = tail
    base = cy + b * inner * 0.92
    cut(k, [(cx + (tx - cx) * 0.25 - 16, base), (tx, ty), (cx + (tx - cx) * 0.25 + 16, base + 6)],
        (1.0, 0.95, 0.55), shadow=False, lw=3)
    cut(k, pts, (1.0, 0.95, 0.55), lw=3)
    c.set_source_rgb(*INK)
    boxes = []
    for i, (l, e) in enumerate(zip(lines, ext)):
        x0 = cx - e.x_advance / 2
        y0 = cy - lh * len(lines) / 2 + lh * i + size * 0.88
        c.move_to(x0, y0); c.show_text(l)
        boxes.append((x0 + e.x_bearing, y0 + e.y_bearing, e.width, e.height))
    LOG["text"] = boxes
    LOG["bubble"] = pts


def main(out):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920)
    c = cairo.Context(surf); c.scale(2, 2)
    k = Ctx(c, 0)
    v3.W_T[0] = 23.2                                  # shot 11 of the film: Don's "Approved." thumb (canon routing)
    v3.DON11[0] = v3.don11(23.2)
    v3.FLICK_ARM[0] = None
    c.save(); c.translate(270, 480); c.scale(1.5, 1.5); c.translate(-250, -560)
    room_no_lamps(k)
    c.restore()
    c.set_source_rgba(1, 0.97, 0.9, 0.30); c.paint()

    # Don, back right behind the robot, his face left of the button rail: the strategy works, thumbs up
    dv.don(k, 442, 910, 1.2, "stand", DON_FACE, look=(-1, 0))
    v3.DON11[0] = None
    v3.W_T[0] = 9.0                                   # a quiet-hands shot (4) for Sofia's canon routing
    # Sofia, front left, whole: panic, eyes on the robot
    sf.sofia(k, 72, 965, 1.5, "stand", SOF_FACE, look=(0.8, 0), lag=(-12, 0), folder="none")   # hair swung away: recoil
    # the robot: locked, its point raised at her face and stopping short
    lock = w.POSES["lock"]
    pose = (lock[0], lock[1], lock[2], (-98, 0), lock[4])
    rb = w.robot(k, 346, 910, 1.35, pose, "stern", look=(-1.6, -0.2), talk=0.9, locked=True)

    rect(k, -20, 802, 600, 30, ck.TABLE_TOP_COL, 1801, lw=2.6)
    rect(k, -10, 826, 580, 200, ck.TABLE_FRONT, 1802, lw=2.6)
    ck.bolt(k, 252, 802 - 16, 1.2, v3.LYING_ROT, 1803)   # the film's one bolt, on its side

    hx, hy = rb["head"]
    shout(k, TITLE, (hx - 16, hy - 112), 270, 250, SIZE)
    grain(k, 0.05)
    surf.write_to_png(out)
    LOG["robot"] = rb
    return LOG


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "iwry_thumbnail_v3.png")
