"""R1 · 14 February at Flora's: the four key stills, board v4 (Tomas 22 Dec: the sign hung on the window, the bucket
about to fall off Flora's counter, Vale's rose on his stomach instead of his lapel; v1-v3 kept). v4: the window lower,
the FLOWERS sign on the wall above it; the bucket stands on the counter; the rose pinned on his left lapel.
Was: board v3 (the v2 audit, Tomas 22 Dec: "improve"; v1, v2 kept).
v3: clean green round Ruby (no rose behind her head or arms); Vale's lapel rose bigger; the rose at her heart in the
same place on the TV and in the room; the LIVE lamp +25 % and the camera turned to us; stems go into the buckets;
Flora at the end clear of the shelf flowers, face 46 (satisfied); Vale a little further left. Refused from the audit:
the Client walking through unimpressed, Ruby dropping the rose, Vale holding his smile, a wilted flower.
Was: board v2 (the outside audit of 22 Dec, Tomas: "update"; v1 kept).
v2: the TV 2.5x with Ruby's face filling it and the rose readable; the Client looks up at it (stare, look up-right);
the heap half the roses at twice the size; the LIVE lamp 1.5x; Flora at the end standing behind the counter, bigger;
tulips and daisies beside the roses, the back wall's flowers 20 % paler; the shop sign: a rose and FLOWERS, crooked
(Tomas: "A"). The ending stays Tomas's (the rose back to Vale, the curl); the audit's K5 was not picked.
Was: board v1 (Tomas 22 Dec, /grill-me, then "proceed").
Board stand-ins: the new faces are our rigs with their picked library heads laid on (new_faces_s2.lay_head); Ruby is
host_s2.ruby (v7 B, star smile on air); the Client of_cast.client. Hands are the rigs' own quiet hands: every hold
in these keys is a canon row to be painted later (the rose by its stem: pinch v9.1 grip; the hand-back: hand-off row;
the Client's sweep: palm). Nothing is held by code here; the roses lie against the body or in the crook of the arm.
Shop plate: drawn here (Flora's shop, also E06 plate 3 and R1b), 540 x 960, dead zones kept (faces and story props
out of y > 720 and of x > 470 between y 380 and 860).
  python3 r1_board_v1.py <out dir>"""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "characters"))
OUT = sys.argv[1] if len(sys.argv) > 1 else HERE
import new_faces_s2 as N            # sets up the canon and the rigs
import cairo, kit
from kit import Ctx, INK, cut, ellipse, rect
import host_s2 as hs
import of_cast as oc

W, H = 540, 960
WALL = (0.88, 0.91, 0.82)
WALL_D = (0.78, 0.83, 0.72)
FLOOR = (0.74, 0.66, 0.56)
WOOD = (0.62, 0.44, 0.28)
WOOD_D = (0.48, 0.33, 0.20)
ROSE = (0.86, 0.14, 0.24)
ROSE_D = (0.62, 0.08, 0.16)
LEAF = (0.27, 0.55, 0.27)
LIVE_RED = (0.95, 0.12, 0.12)
CAM = 1.12


def rose(k, x, y, r=7.0, seed=0, stem=0.0, ang=0.0):
    c = k.c
    if stem:
        c.set_source_rgb(*LEAF); c.set_line_width(max(1.5, r * 0.28)); c.set_line_cap(1)
        c.move_to(x, y); c.line_to(x + stem * math.sin(ang), y + stem * math.cos(ang)); c.stroke()
        ellipse(k, x + stem * 0.5 * math.sin(ang) + r * 0.5, y + stem * 0.5 * math.cos(ang), r * 0.7, r * 0.35, LEAF,
                seed + 1, shadow=False, lw=1.0)
    ellipse(k, x, y, r, r * 0.9, ROSE, seed, shadow=False, lw=1.4)
    c.set_source_rgb(*ROSE_D); c.set_line_width(max(1.0, r * 0.18))
    c.arc(x - r * 0.1, y - r * 0.05, r * 0.45, 0.4, 4.6); c.stroke()


def bucket(k, x, y, n=7, seed=0, crooked=None):
    """a zinc bucket of roses, (x, y) the middle of its rim."""
    for i in range(n):
        a = -0.35 + 0.7 * i / max(1, n - 1)
        if crooked == i:
            a += 0.55
        sx = x + math.sin(a) * 40
        rose(k, sx * 0.0 + x + math.sin(a) * 30, y - 44 - abs(math.cos(a * 3)) * 6, 7.5, seed + i * 3, stem=56, ang=-a * 0.9)
    cut(k, [(x - 26, y), (x + 26, y), (x + 20, y + 44), (x - 20, y + 44)], (0.70, 0.73, 0.76), lw=2.0)
    k.c.set_source_rgb(0.55, 0.58, 0.62); k.c.set_line_width(1.6)
    k.c.move_to(x - 24, y + 10); k.c.line_to(x + 24, y + 10); k.c.stroke()


def tulips(k, x, y, n=5, seed=0):
    for i in range(n):
        a = -0.35 + 0.7 * i / max(1, n - 1)
        tx, ty = x + math.sin(a) * 30, y - 48
        k.c.set_source_rgb(*LEAF); k.c.set_line_width(2.4); k.c.move_to(tx, ty); k.c.line_to(x + math.sin(a) * 6, y + 12); k.c.stroke()
        cut(k, [(tx - 6, ty + 4), (tx - 7, ty - 8), (tx - 2, ty - 3), (tx, ty - 10), (tx + 2, ty - 3), (tx + 7, ty - 8),
                (tx + 6, ty + 4)], (0.98, 0.78, 0.20), shadow=False, lw=1.2)
    cut(k, [(x - 26, y), (x + 26, y), (x + 20, y + 44), (x - 20, y + 44)], (0.70, 0.73, 0.76), lw=2.0)


def daisies(k, x, y, n=5, seed=0):
    for i in range(n):
        a = -0.35 + 0.7 * i / max(1, n - 1)
        tx, ty = x + math.sin(a) * 30, y - 46
        k.c.set_source_rgb(*LEAF); k.c.set_line_width(2.2); k.c.move_to(tx, ty); k.c.line_to(x + math.sin(a) * 6, y + 12); k.c.stroke()
        for j in range(8):
            b = j * math.pi / 4
            ellipse(k, tx + 6 * math.cos(b), ty + 6 * math.sin(b), 3.4, 3.4, (0.99, 0.99, 0.97), seed + i * 9 + j,
                    shadow=False, lw=0.8)
        ellipse(k, tx, ty, 3.2, 3.2, (0.98, 0.80, 0.18), seed + i, shadow=False, lw=0.8)
    cut(k, [(x - 26, y), (x + 26, y), (x + 20, y + 44), (x - 20, y + 44)], (0.70, 0.73, 0.76), lw=2.0)


def sign(k, x, y, crooked=0.08, sticker=None):
    """the shop's sign (Tomas 22 Dec, "A"): a big rose and one word, FLOWERS; it hangs a little crooked (her tic's
    target, E06) and leaves room for one sticker (FIND in E06, PREMIUM in R1b)."""
    c = k.c
    c.save(); c.translate(x, y); c.rotate(crooked)
    c.set_source_rgb(*INK); c.set_line_width(2.2)
    for sx in (-70, 70):
        c.move_to(sx, -58); c.line_to(sx, -38); c.stroke()
    rect(k, -96, -38, 192, 76, (0.97, 0.95, 0.88), 9060, lw=2.6)
    rose(k, -70, 0, 17, 9061, stem=0)
    kit.text(k, "FLOWERS", 20, 2, 27, (0.30, 0.46, 0.28))
    c.restore()


def shop(k, live=None, tv=None, skip=()):
    """Flora's shop. live: None (no camera), False (the crew's lamp dark), True (red). tv: None or 'ruby'."""
    c = k.c
    c.set_source_rgb(*WALL); c.paint()
    c.set_source_rgb(*WALL_D); c.rectangle(0, 600, W, 40); c.fill()
    c.set_source_rgb(*FLOOR); c.rectangle(-200, 640, W + 400, H); c.fill()
    c.set_source_rgb(0.68, 0.60, 0.50); c.set_line_width(1.2)
    for i in range(1, 8):
        y = 640 + i * i * 6.5
        c.move_to(0, y); c.line_to(W, y); c.stroke()
    rect(k, 18, 350, 170, 220, (0.80, 0.90, 0.96), 9001, lw=2.6)                       # the window: the street
    c.set_source_rgb(0.70, 0.78, 0.84); c.rectangle(22, 500, 162, 66); c.fill()
    c.set_source_rgb(*INK); c.set_line_width(2.2); c.move_to(103, 350); c.line_to(103, 570); c.stroke()
    cut(k, [(10, 338), (196, 338), (186, 360), (20, 360)], (0.42, 0.58, 0.40), lw=2.0)  # the awning, inside
    rect(k, 230, 470, 300, 14, WOOD, 9002, lw=2.0)                                    # the shelf of buckets
    kinds = (bucket, tulips, bucket, daisies)
    for i, bx in enumerate((270, 345, 420, 495)):
        if i not in skip:
            kinds[i](k, bx, 430, 5, 9010 + i * 20)
    c.set_source_rgba(*WALL, 0.20); c.rectangle(225, 360, 320, 125); c.fill()      # the back flowers, 20 % paler
    sign(k, 152, 286)                                                                 # v4: on the wall, not the window
    if tv:                                                                            # the TV on its arm, ~2.5x v1
        c.set_source_rgb(*INK); c.set_line_width(5); c.move_to(360, 236); c.line_to(360, 262); c.stroke()
        rect(k, 250, 262, 220, 140, (0.12, 0.12, 0.14), 9030, lw=3)
        rect(k, 260, 272, 200, 120, (0.96, 0.86, 0.80), 9031, shadow=False, lw=1.4)
        if tv == "ruby":
            c.save(); c.rectangle(260, 272, 200, 120); c.clip()
            hs.ruby(k, 360, 499, 0.65, face_kind="onair")                          # her face fills the screen
            rose(k, 364, 383, 10, 9032, stem=0)                                      # the rose where it is in the room
            c.restore()
            ellipse(k, 446, 284, 6, 6, LIVE_RED, 9033, shadow=False, lw=1.2)
    if live is not None:                                                              # the crew's camera lamp
        rect(k, 66, 428, 78, 58, (0.18, 0.18, 0.20), 9040, lw=2.2)                  # v3: the camera turned to us
        ellipse(k, 105, 458, 20, 20, (0.30, 0.30, 0.34), 9041, lw=2.2)
        ellipse(k, 105, 458, 11, 11, (0.10, 0.10, 0.12), 9043, shadow=False, lw=1.4)
        k.c.set_source_rgba(1, 1, 1, 0.7); k.c.arc(99, 452, 3.5, 0, 2 * math.pi); k.c.fill()
        ellipse(k, 92, 418, 17, 17, LIVE_RED if live else (0.35, 0.10, 0.10), 9042, lw=2.4)
        if live:
            c.set_source_rgba(1, 0.3, 0.3, 0.40); c.arc(92, 418, 35, 0, 2 * math.pi); c.fill()
        c.set_source_rgb(*INK); c.set_line_width(3)
        for dx in (-14, 0, 14):
            c.move_to(105, 476); c.line_to(105 + dx * 2.2, 640); c.stroke()


def counter(k, y=690):
    rect(k, 250, y, 290, 270, WOOD, 9050, lw=2.4)
    rect(k, 246, y - 12, 298, 16, WOOD_D, 9051, shadow=False, lw=2.0)
    rect(k, 440, y - 56, 60, 44, (0.30, 0.30, 0.34), 9052, lw=2.0)                    # the till


def mountain(k, x, y, w, h, seed=0, hole=None):
    """the Client's purchase: a heap of roses, (x, y) the middle of its base."""
    cut(k, [(x - w / 2, y), (x - w * 0.42, y - h * 0.6), (x - w * 0.2, y - h), (x + w * 0.2, y - h),
            (x + w * 0.42, y - h * 0.6), (x + w / 2, y)], (0.30, 0.52, 0.30), lw=2.4)
    import random
    r = random.Random(seed)
    for i in range(int(w * h / 1040)):
        px = x + r.uniform(-0.46, 0.46) * w
        frac = 1 - abs(px - x) / (w / 2)
        py = y - r.uniform(0.02, 0.95) * h * (0.55 + 0.45 * frac)
        rr = r.uniform(12, 17)
        if hole and ((px - hole[0]) / (hole[2] + rr)) ** 2 + ((py - hole[1]) / (hole[3] + rr)) ** 2 < 1:
            continue                                                                  # v3: clean green round Ruby
        rose(k, px, py, rr, seed + i)


def frame(name, draw):
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    c = cairo.Context(surf); k = Ctx(c, 0)
    c.translate(W / 2, 470); c.scale(CAM, CAM); c.translate(-W / 2, -590)    # the camera: in and up, faces in the band
    draw(k)
    p = os.path.join(OUT, name); surf.write_to_png(p)
    return p


def ruby_in_roses(k, x, s, face, seed=9200):
    """Ruby sitting in the Client's heap: the back of the heap, Ruby, then the front of the heap up to her waist."""
    mountain(k, x, 880, 420, 360, seed, hole=(x, 690, 84, 104))
    hs.ruby(k, x, 960, s, face_kind=face)
    mountain(k, x, 980, 460, 210, seed + 50)


def lapel(k, o, s=1.0):
    """Vale's rose pinned on his left lapel (screen left of his tie), the stem short and down along the lapel."""
    hx, hy = o["head"]
    sc = s * N.VALE_TALL
    x, y = hx - 24 * sc * N.VALE_THIN, hy + 92 * sc
    rose(k, x, y, 11, 9210, stem=18, ang=0.35)


def k1(k):
    """0:01. Flora straightens the roses one by one; the last is crooked; her curl springs loose."""
    shop(k)
    N.figure(k, "flora", 35, 320, 990, 1.35)
    counter(k, 820)
    bucket(k, 310, 776, 7, 9100, crooked=6)                                           # v4: standing on the counter


def k2(k):
    """The next shot: Ruby sits in a mountain of roses, LIVE off, bored; Vale comes in with ONE rose (in his lapel)."""
    shop(k, live=False)
    ruby_in_roses(k, 170, 1.15, "offair")
    o = N.figure(k, "vale", 25, 350, 990, 1.0)
    lapel(k, o)                                                                       # v4: the rose pinned on his lapel


def k3(k):
    """LIVE on: Ruby picks Vale's rose out of the mountain, to her heart; the Client sees it on the TV, wallet out."""
    shop(k, live=True, tv="ruby")
    ruby_in_roses(k, 200, 1.15, "onair")
    rose(k, 206, 735, 13, 9300, stem=44, ang=0.25)                                    # at her heart (hold: a row, later)
    N.figure(k, "vale", 1, 350, 990, 1.0)
    oc.client(k, 70, 1040, 0.95, look=(1.0, -1.0), face="stare")                     # foreground left, up at the TV


def k4(k):
    """LIVE off: Ruby hands the rose back to Vale; they nod. Flora behind the counter at the back; the curl springs."""
    shop(k, live=False, skip=(0,))                                                    # the first bucket off: her bow clear
    N.figure(k, "flora", 46, 250, 720, 0.95)
    rect(k, 150, 560, 200, 250, WOOD, 9070, lw=2.2)                                   # the counter in front of her
    rect(k, 146, 550, 208, 14, WOOD_D, 9071, shadow=False, lw=1.8)
    ruby_in_roses(k, 140, 1.15, "offair")
    o = N.figure(k, "vale", 32, 350, 990, 1.0)
    lapel(k, o)                                                                       # v4: back on his lapel (the last image)                                     # against his dark suit, coming back (hand-off: a row)


def overlay(p):
    """the board under a plain mock of the app: top bar, the button column, the caption block (G3)."""
    import cv2, numpy as np
    im = cv2.imread(p); ov = im.copy()
    cv2.rectangle(ov, (0, 0), (540, 96), (40, 40, 40), -1)
    cv2.rectangle(ov, (470, 380), (540, 860), (40, 40, 40), -1)
    cv2.rectangle(ov, (0, 720), (470, 960), (40, 40, 40), -1)
    return cv2.addWeighted(ov, 0.35, im, 0.65, 0)


if __name__ == "__main__":
    import cv2, numpy as np
    ps = [frame("r1v4_k%d.png" % i, f) for i, f in enumerate((k1, k2, k3, k4), 1)]
    ims = [cv2.imread(p) for p in ps]
    cv2.imwrite(os.path.join(OUT, "r1_board_v4.png"), np.hstack(ims))
    cv2.imwrite(os.path.join(OUT, "r1_board_v4_app.png"), np.hstack([overlay(p) for p in ps]))
    feed = np.hstack([cv2.resize(i, (270, 480), interpolation=cv2.INTER_AREA) for i in ims])
    cv2.imwrite(os.path.join(OUT, "r1_board_v4_feed.png"), feed)
    print("wrote", OUT)
