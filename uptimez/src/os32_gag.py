"""One Star v32, stage 4: the 0:01 joke in the room (Tomas 22 Dec: "DON vidutinis nuo 0.0", "šokas > 105 > 114 > 115 >
siaubas", frame 0 = the last frame (05:39), the review of 05:41 taken as proposed (05:43 "daryk")). DON camera, 30 fps.

  f 0-5    frame 0 = 6.6a: the phone clutched at his chest (OS-D8), face 119; from f2 it buzzes
  f 6-7    the jolt: his hands jerk up with it (anticipation)
  f 8-18   one arc: out to the left at chest height, up between them (slower at the top), down on the dome; even spin
  f 18-19  BONK: the robot's head knocked, a burst; its screen-left arm already coming up
  f 19-24  off the dome into the claw that meets it; caught at f24 (0.80 s), the claw dips and comes back (f25-27)
  f 24-27  his hands rise to his head; f28-29 the visor goes dark; f30 (1.00 s) the 1/5, big, at once
  f 28-39  relief 105 (eyes shut, soft smile); f40-45 the peek (one eye at the robot, still smiling; stand-in for 120)
  f 46-48  114 SMILE FADES; f49-51 115 DOUBLE TAKE; f52-57 horror: the grip, the rig's "shock" (ends 1.90 s)
  Don's look to camera stays only on "Customer success." (117, 5.4d).

  python3 os32_gag.py        -> customer-success/stage4/gag_strip_10fps.png (0.0-1.9 s), gag_frames/
"""
import math
import os
import cairo
import kit
from PIL import Image, ImageDraw, ImageFont

import pt_room as R
import os32_set as O
import os32_cams as OC
import os32_gemini_work as G
import os32_gemini_batch2 as B
import os32_stop3 as S
import os32_don_faces as DF

HERE = os.path.dirname(__file__)
OUT = os.path.join(HERE, "..", "customer-success", "stage4")
GEM = os.path.join(HERE, "..", "customer-success", "gemini32")
HI = 2
W, H = 540 * HI, 960 * HI
CAM = O.CAMS["DON"][0]
FPS = 30
STAND = (-8, 0, 8, 0)
D4 = (-120, -100, 120, 100)
CATCH = 24
STAR = 30
DARK = (28, 29)
BONK = 18
END = 57


def ease(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def don_at(f):
    """(mode, face, pose) of Don at frame f"""
    if f <= 7:
        return "phone", 119, None
    if f < CATCH:                                        # V33 (Tomas 23 Dec "0:01 akys"): Gemini, not the rig's eyes:
        return "stand", -99, None                        # 99 SHOCK mirrored: eyes up and LEFT, after the phone
    if f <= 27:
        return "rise", 105, ease((f - CATCH + 1) / 4.0)
    if f <= 39:
        return "relief", 105, None
    if f <= 45:                                          # 118 PLEASED GLANCE LEFT: still smiling, eyes to the robot
        return "relief", 118, None
    if f <= 48:
        return "relief", 114, None
    if f <= 51:
        return "relief", 115, None
    return "grip", 93, None                              # 93 BUSTED LEFT: teeth, eyes on the robot's 1/5


def _surf():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s); c.scale(HI, HI)
    return s, c, kit.Ctx(c, 0)


def _img(s):
    s.flush()
    return Image.frombuffer("RGBA", (W, H), bytes(s.get_data()), "raw", "BGRA", 0, 1).convert("RGBA")


GEO = {}
KNOCK = {}          # V33 opt-in: a harder knock table for robot_layer (frame33 fills it)


def geo():
    """the phone's path: Don's hand (OS-D1), the robot's dome, its raised claw"""
    if GEO:
        return GEO
    import robot_ps
    ds = cairo.ImageSurface(cairo.FORMAT_ARGB32, 4, 4); k = kit.Ctx(cairo.Context(ds), 0)
    p = G.POSES["OS-D8"]; x, feet, _ = O.MARKS["don"]; sc = S._scale("don")
    o = G._rig("don", k, x, feet, sc, p)
    (ax, ay), (bx, by) = o["hands"]
    GEO["hand"] = ((ax + bx) / 2, (ay + by) / 2)          # the phone between his two hands at his chest
    rx, rf, _ = O.MARKS["robot"]; rs = S._scale("robot")
    ro = robot_ps.robot(k, rx, rf, rs)
    GEO["screen"] = ro["screen"]; GEO["r"] = 50 * rs
    GEO["dome"] = (ro["screen"][0] + 2, ro["screen"][1] - 50 * rs * 1.25)
    rc = robot_ps.robot(k, rx, rf, rs, arms=((-35, -160), (8, 0)))     # the screen-left claw: away from Don
    GEO["claw"] = (rc["hands"][0][0], rc["hands"][0][1] - 6)
    return GEO


def _arc(p0, p1, t, lift):
    return (p0[0] + (p1[0] - p0[0]) * t, p0[1] + (p1[1] - p0[1]) * t - lift * 4 * t * (1 - t))


def _bez(p0, p1, p2, p3, t):
    u = 1 - t
    return (u ** 3 * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t ** 3 * p3[0],
            u ** 3 * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t ** 3 * p3[1])


def phone_at(f):
    """(x, y, angle) of the flying phone, or None while it is in Don's hands"""
    g = geo()
    if f <= 7:
        return None
    hand = g["hand"]
    if f <= BONK:                                        # one arc: left at chest height first (never across his face),
        t = (f - 7) / float(BONK - 7)                    # up between them, slower at the top, down on the dome
        t = t - 0.10 * math.sin(2 * math.pi * t) / (2 * math.pi) * 2
        x, y = _bez(hand, (hand[0] - 75, hand[1] + 2), (g["dome"][0] + 4, g["dome"][1] - 95), g["dome"], t)
        return x, y, -0.3 - 2 * math.pi * 0.85 * t     # an even turn, about 300 degrees
    if f <= CATCH:                                       # off the dome, up, into the claw that meets it
        t = (f - BONK) / float(CATCH - BONK)
        x, y = _arc(g["dome"], g["claw"], ease(t), 20)
        return x, y, -0.3 * (1 - t) + 0.15
    dip = {25: 1.4, 26: 0.8, 27: 0.3}.get(f, 0.0)       # the claw gives a little under it and comes back
    return g["claw"][0], g["claw"][1] + dip, 0.15


def robot_layer(f, cam):
    import robot_ps
    s, c, k = _surf()
    c.save(); R.view(c, *cam)
    rx, rf, _ = O.MARKS["robot"]; rs = S._scale("robot")
    knock = (KNOCK or {BONK: -0.20, BONK + 1: -0.16, BONK + 2: 0.08, BONK + 3: 0.04, BONK + 4: -0.02}).get(f, 0.0)
    up = 0.0 if f < 15 else ease((f - 15) / 7.0)     # the claw on its way before the phone comes off the dome
    arms = ((-8 - 27 * up, -160 * up), (8, 0))
    keep = robot_ps.HEAD_ROT[0]; robot_ps.HEAD_ROT[0] = knock if knock else None
    try:
        o = robot_ps.robot(k, rx, rf, rs, arms=arms, tilt=knock * 0.25)
    finally:
        robot_ps.HEAD_ROT[0] = keep
    if f >= DARK[0]:                                     # the visor goes dark 2 drawings, then the 1/5 at once, big
        sx, sy = o["screen"]; r = 50 * rs
        c.set_source_rgb(0.06, 0.08, 0.12); c.arc(sx, sy, 0.84 * r, 0, 2 * math.pi); c.fill()
        if f >= STAR:
            _star(c, sx - 0.38 * r, sy - 0.02 * r, 0.50 * r, (1.0, 0.78, 0.0))
            kit.text(k, "1/5", sx + 0.30 * r, sy + 0.05 * r, 0.64 * r, (1.0, 1.0, 1.0), bold=True)
    c.restore()
    return _img(s)


def _star(c, x, y, r, col):
    c.new_path()
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        c.line_to(x + math.cos(a) * rr, y + math.sin(a) * rr)
    c.close_path(); c.set_source_rgb(*col); c.fill_preserve()
    c.set_source_rgb(*kit.INK); c.set_line_width(r * 0.12); c.stroke()


def _buzz(c, x, y, r):
    c.set_source_rgb(*kit.INK); c.set_line_width(1.0); c.set_line_cap(1)
    for sgn in (-1, 1):
        for i in range(2):
            c.new_path(); c.arc(x, y, r + 4 * i, (-0.45 if sgn > 0 else math.pi - 0.45), (0.45 if sgn > 0 else math.pi + 0.45))
            c.stroke()


def _burst(c, x, y, r):
    c.set_source_rgb(*kit.INK); c.set_line_width(1.4); c.set_line_cap(1)
    for i in range(7):
        a = -math.pi * (0.1 + 0.8 * i / 6)
        c.move_to(x + math.cos(a) * r, y + math.sin(a) * r); c.line_to(x + math.cos(a) * r * 1.8, y + math.sin(a) * r * 1.8)
        c.stroke()


def _d4_cut(name, cam):
    cut = Image.open(os.path.join(GEM, "OS-D4_cut_%s.png" % name)).convert("RGBA")
    c1x, c1y, z1 = G.POSES["OS-D4"]["cam"]
    c2x, c2y, z2 = cam
    k = z2 / z1
    bx = HI * (270 + (c1x - c2x) * z2) - 270 * HI * k
    by = HI * (480 + (c1y - c2y) * z2) - 480 * HI * k
    return cut.transform((W, H), Image.AFFINE, (1 / k, 0, -bx / k, 0, 1 / k, -by / k), Image.BICUBIC)


def don_layers(f, cam):
    import don_ps, contextlib
    import ctm_big_hands as BH
    mode, face, u = don_at(f)
    x, feet, _ = O.MARKS["don"]; sc = S._scale("don")
    if mode == "phone":
        lays = S.person("don", "OS-D8", cam, face)
        if f >= 2:                                       # the buzz: the phone and hand shake, lines round it
            j = 1.6 if f % 2 else -1.6
            up = {6: 3.0, 7: 5.0}.get(f, 0.0) * CAM[2] * HI / 3.188     # f6-7 the jolt: hands and phone jerk up
            lays = [l.transform(l.size, Image.AFFINE, (1, 0, -j * HI, 0, 1, up)) for l in lays]
            s, c, k = _surf(); c.save(); R.view(c, *cam)
            hx, hy = geo()["hand"]; _buzz(c, hx + j, hy - 4, 13); c.restore()
            lays.append(_img(s))
        return lays
    s, c, k = _surf()
    c.save(); R.view(c, *cam)
    OC._shadow(k, "don", x, feet, sc)
    gem = isinstance(face, int) or face == "peek"
    ctx = (DF.face(abs(face), mirror=face < 0) if isinstance(face, int) else DF.face(face)) if gem \
        else contextlib.nullcontext()                    # a negative id: that face mirrored (V33)
    rig_face = "neutral" if gem else face
    with ctx:
        if mode == "stand":
            don_ps.don(k, x, feet, sc, "stand", rig_face, (0, 0))
        elif mode == "rise":
            pose = tuple(a + (b - a) * u for a, b in zip(STAND, D4))
            don_ps.don(k, x, feet, sc, pose=pose, face=rig_face, hands=("palm", "palm"))
        else:
            with BH.no_hands():
                don_ps.don(k, x, feet, sc, pose=D4, face=rig_face, hands=("palm", "palm"))
    c.restore()
    lays = [_img(s)]
    if mode in ("relief", "grip"):
        lays.append(_d4_cut("relief" if mode == "relief" else "grip", cam))
    return lays


def frame(f, cam=CAM):
    s, c, k = _surf()
    c.save(); R.view(c, *cam); O.room(k); c.restore()
    im = _img(s)
    im.alpha_composite(robot_layer(f, cam))
    for l in don_layers(f, cam):
        im.alpha_composite(l)
    ph = phone_at(f)
    if ph:
        s, c, k = _surf(); c.save(); R.view(c, *cam)
        x, y, a = ph
        if f in (BONK, BONK + 1):
            _burst(c, x, y - 4, 9)
        if 8 <= f <= 10:
            _buzz(c, x, y, 9)
        B.phone(c, x, y, a, h=26)
        c.restore(); im.alpha_composite(_img(s))
    return im


def strip(t0=0.0, t1=1.9, fps=10):
    os.makedirs(os.path.join(OUT, "gag_frames"), exist_ok=True)
    picks = [round(t * FPS) for t in [t0 + i / fps for i in range(int((t1 - t0) * fps) + 1)]]
    w, h, cap = 216, 384, 24
    cols = 9
    rows = (len(picks) + cols - 1) // cols
    sh = Image.new("RGB", (w * cols, (h + cap) * rows), "white"); d = ImageDraw.Draw(sh)
    try:
        fnt = ImageFont.truetype("DejaVuSans.ttf", 13)
    except OSError:
        fnt = ImageFont.load_default()
    for i, f in enumerate(picks):
        im = frame(f).convert("RGB")
        im.save(os.path.join(OUT, "gag_frames", "f%02d.png" % f))
        x, y = (i % cols) * w, (i // cols) * (h + cap)
        sh.paste(im.resize((w, h)), (x, y + cap))
        mode, face, _ = don_at(f)
        d.text((x + 4, y + 4), "%.1f s f%d %s %s" % (f / FPS, f, mode, face), fill=(0, 0, 0), font=fnt)
    p = os.path.join(OUT, "gag_strip_10fps.png")
    sh.save(p)
    return p


if __name__ == "__main__":
    OC._measure(); OC.hands_setup(); B.install()
    print(strip())


# ---- V33 opening (Tomas 23 Dec /grill-me, all "Rekomenduoju"): the cause shown (a review pop-up "★ 1/5" springs
# out of the buzzing phone and goes when he throws), the camera pushes in from 0.4 s, a harder bonk, all +5 frames.
# Opt-in: os32_anim.s1 calls frame33(); frame() draws exactly as before.
DELAY = 5                        # +0.167 s: the pop-up reads 0.35 s; bonk 0.77 s, catch 0.97 s (by 0:01)
N33 = 58 + DELAY
PUSH = (12, 26, 1.05)            # the push: from f12 (0.4 s, frame 0 held) to f26; x1.10 is the most the 9:16 width
                                 # takes with the robot and Don's raised elbows both whole (x1.42 cut the robot in half)


def cam33(f):
    """the camera at frame f: CAM, then eased in toward the robot's dome and Don's head"""
    u = ease((f - PUSH[0]) / float(PUSH[1] - PUSH[0]))
    g = geo()
    cx0, cy0, z0 = CAM
    tx = 441.0                                               # the middle of the robot's left claw .. Don's right elbow
    ty = cy0 + 6                                             # a touch lower: the heads stay clear of the top bar
    return (cx0 + (tx - cx0) * u, cy0 + (ty - cy0) * u, z0 * (1 + (PUSH[2] - 1) * u))


def _src(f):
    """the old gag's frame for f (its buzz held DELAY drawings longer)"""
    if f < 2:
        return f
    if f < 6 + DELAY:
        return 2 + (f - 2) % 4                               # buzz, buzz: the shake keeps going (it alternates)
    return f - DELAY


def _review_pop(c, x, y, u, r=19.0):
    """the pop-up out of the phone: a white card, a gold star and 1/5 (no words: reads in 0.3 s), a tail to the phone"""
    if u <= 0.01:
        return
    w, h = 2.25 * r * u, 1.05 * r * u
    bx, by = x - 1.95 * r * u - w / 2, y - 0.75 * r * u - h / 2     # left of his hands, under his chin, never on it
    c.save()
    c.set_source_rgb(*kit.INK); c.set_line_width(1.6)
    c.move_to(bx + w - 0.5, by + h * 0.45); c.line_to(x - 6, y - 4); c.line_to(bx + w - 0.5, by + h * 0.75)
    c.close_path(); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*kit.INK); c.stroke()
    rr = 0.28 * h
    c.new_path(); c.arc(bx + rr, by + rr, rr, math.pi, 1.5 * math.pi); c.arc(bx + w - rr, by + rr, rr, 1.5 * math.pi, 0)
    c.arc(bx + w - rr, by + h - rr, rr, 0, 0.5 * math.pi); c.arc(bx + rr, by + h - rr, rr, 0.5 * math.pi, math.pi)
    c.close_path(); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*kit.INK); c.set_line_width(1.6); c.stroke()
    _star(c, bx + 0.27 * w, by + 0.52 * h, 0.36 * h, (1.0, 0.78, 0.0))
    k = kit.Ctx(c, 0)
    kit.text(k, "1/5", bx + 0.66 * w, by + 0.55 * h, 0.62 * h, kit.INK, bold=True)
    c.restore()


def _impact(c, x, y, r):
    """the bonk: a white jagged star with ink round it, under the phone"""
    c.new_path()
    for i in range(16):
        a = i * math.pi / 8 + 0.2
        rr = r if i % 2 == 0 else r * 0.5
        c.line_to(x + math.cos(a) * rr, y + math.sin(a) * rr)
    c.close_path(); c.set_source_rgb(1, 0.97, 0.80); c.fill_preserve()
    c.set_source_rgb(*kit.INK); c.set_line_width(1.5); c.stroke()


def frame33(f):
    g_ = _src(f)
    cam = cam33(f)
    s, c, k = _surf()
    c.save(); R.view(c, *cam); O.room(k); c.restore()
    im = _img(s)
    KNOCK.update({BONK: -0.34, BONK + 1: -0.26, BONK + 2: 0.14, BONK + 3: 0.06, BONK + 4: -0.03})   # V33: harder
    try:
        im.alpha_composite(robot_layer(g_, cam))
    finally:
        KNOCK.clear()
    for l in don_layers(g_, cam):
        im.alpha_composite(l)
    s, c, k = _surf(); c.save(); R.view(c, *cam)
    ph = phone_at(g_)
    if 2 <= f < 8 + DELAY:                                    # the pop-up: springs out at f2, gone when he throws
        hx, hy = geo()["hand"]
        _review_pop(c, hx, hy, 1.0 if f >= 5 else 1 + 2.9 * ((f - 1) / 4.0 - 1) ** 3 + 1.9 * ((f - 1) / 4.0 - 1) ** 2)
    if ph:
        x, y, a = ph
        if g_ in (BONK, BONK + 1):
            _impact(c, x, y - 4, 17 if g_ == BONK else 12)
        if 8 <= g_ <= 10:
            _buzz(c, x, y, 9)
        if g_ == BONK:                                        # squash on the hit
            c.save(); c.translate(x, y); c.scale(1.25, 0.78); B.phone(c, 0, 0, a, h=26); c.restore()
        else:
            B.phone(c, x, y, a, h=26)
    c.restore(); im.alpha_composite(_img(s))
    return im

