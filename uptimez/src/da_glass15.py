"""The Double Agent 15a, 2.2 (30 Dec, Tomas: "ir Don gali atvaidinti antram plane", "robotas gali stumti sosta"): what goes on
behind the glass while Father and Sofia talk about Don's photo. Don runs up to the glass ("that's me!"), sees the photo go
down, sinks at "An expense."; behind his back the robot rolls the throne with REVIEW TOMORROW over the yellow line, to him.
The robot's push is the bloopers' (blp_board.ride). The cast is drawn straight into the glass, in S8r's frame units, so it
may stand outside S8r's own frame. Opt-in: ON[0], and only in da_frame15's segment "2.2"."""
import math
import os

import cairo

ON = [False]
FPS = 30.0
THRONE = (232, 539, 0.40, 2.35)                             # from, to (S8r units), its start and stop in the shot's seconds
DON = ((400, 712, 1.15), (771, 1366, 2.37), 0.34)           # from his line up to the glass: (x, feet, scale), how long
TURN, RUN = 78 / FPS, 90 / FPS                              # part 1's loop (LOOP[0]): he hears the throne, sees the robot at it,
LOOP, BACK = [False], ((707, 712, 1.15), 0.34)              # runs back to it: the next picture is "Robots are not allowed."
SHOCK, SINK = 42 / FPS, 59 / FPS                            # as da_faces15.DON["2.2"]


RIDE = [False]                                              # (30 Dec, Tomas: the bloopers' "Window" gag) Pam pushes the throne with the
RIDE_X = ((0.0, 1190), (2.45, 372), (2.80, 300), (9, 300))  # robot in it past Don's back, right to left, to the line (s, throne's x)
RIDE_BACK = (655, 712, 1.15)                                # Don runs back to it: beside it, as the next picture has him
TAKE = os.path.join(os.environ.get("UPTIMEZ", "/home/claude/uptimez"), "the-blueprint/rough_work/gags/library_v1/throne_ride_robot/take.mp4")      # the canon's gag, on green
_T = []


def _take():
    """its frames keyed (premultiplied), the robot as before the blast: the soot off, its HR card back on"""
    if not _T:
        import cv2
        import numpy as np
        v = cv2.VideoCapture(TAKE)
        while True:
            ok, im = v.read()
            if not ok:
                break
            f = im.astype(np.float32); bg = np.median(f[:, :200].reshape(-1, 3), 0)
            d = f[..., 1] - np.maximum(f[..., 0], f[..., 2]); D = bg[1] - max(bg[0], bg[2])
            m = np.clip((d - 72) / (D - 86), 0, 1)[..., None]
            f = np.clip(f - m * bg, 0, 255); a = 1 - m
            e = cv2.dilate((a[..., 0] < .97).astype(np.uint8), np.ones((9, 9), np.uint8)) > 0
            e[360:500, 795:870] = False                       # Pam's green lanyard stays
            f[..., 1] = np.where(e, np.minimum(f[..., 1], np.maximum(f[..., 0], f[..., 2])), f[..., 1])
            R = (slice(395, 560), slice(480, 610)); q = f[R]; lum = q.mean(2)
            body = ((lum > 215) & (q.max(2) - q.min(2) < 40)).astype(np.uint8)
            n, l, st, ce = cv2.connectedComponentsWithStats(body)
            i = 1 + int(np.argmax(st[1:, 4])); hull = np.zeros_like(body)
            cs, _ = cv2.findContours((l == i).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
            cv2.fillPoly(hull, [cv2.convexHull(np.vstack(cs))], 1)
            cream = np.median(q[l == i], 0); hull = cv2.erode(hull, np.ones((5, 5), np.uint8)) > 0
            red = q[..., 2] - q[..., 0] > 40
            q[hull & ~red & (lum > 60)] = cream
            x, y, w, h = st[i][:4]; cx, cy = 480 + x + w / 2.0, 395 + y + h * .56
            out = np.ascontiguousarray(np.dstack([np.minimum(f, a * 255), a * 255]).astype(np.uint8))
            s = cairo.ImageSurface.create_for_data(out, cairo.FORMAT_ARGB32, out.shape[1], out.shape[0]); c = cairo.Context(s)
            c.translate(cx, cy); c.rotate(-.06); c.rectangle(-31, -20, 62, 44); c.set_source_rgb(1, 1, 1); c.fill_preserve()
            c.set_source_rgb(.15, .11, .09); c.set_line_width(4); c.stroke(); c.rectangle(-29, -18, 58, 9); c.set_source_rgb(.17, .71, .45); c.fill()
            import kit
            c.select_font_face(kit.FONT, 0, 1); c.set_font_size(27); e_ = c.text_extents("HR"); c.move_to(-e_.x_advance / 2, 17)
            c.set_source_rgb(.15, .11, .09); c.show_text("HR"); s.flush(); _T.append((s, out))
    return _T


def ride(k, t, tf):
    import da_layouts as dl
    x = RIDE_X[0][1]
    for (t0, x0), (t1, x1) in zip(RIDE_X, RIDE_X[1:]):
        if t >= t0:
            x = x0 + (x1 - x0) * min(1.0, (t - t0) / (t1 - t0))
    c = k.c; f = 1 / .60; z = 3.35 * 1280 / 1920
    fr = _take(); stop = RIDE_X[2][0]; s = fr[int(max(0, 87 - max(0.0, stop - t) * 27))][0]   # her last step ends on the stop
    dl.shadow(k, x, tf + 2, 120); dl.shadow(k, x + 116 * f, tf + 6, 45)
    c.save(); c.translate(x, tf - (abs(math.sin(t * 19.5)) * 1.2 if t < stop else 0)); c.scale(f / z, f / z); c.translate(-(960 / 3.35 - 42) * z, -1015 / 3.35 * z)
    c.set_source_surface(s, 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()


def on():
    import da_frame15 as FR
    return ON[0] and FR.AT[0] == "2.2"


def _s(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


def _t():
    import da_frame15 as FR
    return (FR.AT[1] // 2) * 2 / FPS                         # on twos, as the film


def floor():
    """the room and the clips alone (the throne and the cast are drawn live)"""
    import random

    import da_layouts as dl
    import da_s8r as r8
    r8.use("v4")
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, dl.W * 2, dl.H * 2)
    c = cairo.Context(s); c.scale(2, 2); k = dl.Ctx(c, 0)
    r8.room(k)
    old = dl.sd.CLIPS_V2[0]; dl.sd.CLIPS_V2[0] = True; r = random.Random(4750)
    for _ in range(18):
        dl.sd.paperclip(k, r.uniform(20, 200), r8.FEET + r.uniform(-6, 40), dl.CLIP_S * 1.15 / 0.6, r.uniform(-3, 3))
    dl.sd.CLIPS_V2[0] = old
    s.flush()
    return s


def cast(k):
    import da_anim_s1 as A
    import da_layouts as dl
    import da_s8r as r8
    import dh_props as dhp
    import robot_ps as rp
    t = _t(); c = k.c; x0, x1, a, b = THRONE
    u = _s((t - a) / (b - a)); go = 0 < u < 1
    tx = x0 + (x1 - x0) * u; tf = r8.FEET + 4
    if RIDE[0]:
        ride(k, t, tf)
    else:
        dl.shadow(k, tx, tf + 2, 120)
        old = dhp.TAG[0], dhp.TAG_FONT[0]; dhp.TAG[0] = True; dhp.TAG_FONT[0] = r8.TAG_FONT
        try:
            dhp.ceo_chair(k, tx, tf, 1.0)
        finally:
            dhp.TAG[0], dhp.TAG_FONT[0] = old
        rx = tx - 168; n = int(round(t * 15))
        push = 0.20 + (0.05 if n % 4 < 2 else 0.0) if go else (0.10 if u >= 1 else 0.14)
        dl.shadow(k, rx, tf + 12, 50)
        rp.robot(k, rx, tf + 10, 0.90, arms=((-34, -14), (66, 110)) if go else ((-18, -6), (66, 112)), tilt=push,
                 look=(1, 0) if u < 1 else (1, -0.6))
    (xa, fa, sa), (xb, fb, sb), d = DON
    v = _s(t / d); x, f, s = xa + (xb - xa) * v, fa + (fb - fa) * v, sa * (sb / sa) ** v
    if v < 1:
        f -= 26 * s / 2 * abs(math.sin(math.pi * 2 * t / d))  # two running steps
    elif t < SHOCK:
        f -= 12 * abs(math.sin(math.pi * (t - d) / 0.4))      # he hops: it is him in the photo
    sink = _s((t - SINK) / 0.3)
    if LOOP[0] and t >= TURN:                                 # up again; then two running steps back to his throne
        sink = 1 - _s((t - TURN) / 0.14); (xc, fc, sc), d = (RIDE_BACK, BACK[1]) if RIDE[0] else BACK
        v = _s((t - RUN) / d)
        x, f, s = xb + (xc - xb) * v, fb + (fc - fb) * v, sb * (sc / sb) ** v
        if 0 < v < 1:
            f -= 26 * s / 2 * abs(math.sin(math.pi * 2 * (t - RUN) / d))
    f += 46 * sink - (14 if SHOCK <= t < SHOCK + 0.09 else 0)
    if sink >= 1 and not (LOOP[0] and t >= TURN):
        f += 9 * abs(math.sin(math.pi * 2.5 * (t - SINK)))         # he sobs, small
    lean = -0.035 * sink
    c.save(); c.translate(x, f); c.rotate(lean); c.translate(-x, -f)
    dl.shadow(k, x, f + 2, 60 * s)
    knee = 0.55 * abs(math.sin(math.pi * 2 * t / d)) if v < 1 else 0.0
    if LOOP[0] and t >= RUN:
        knee = 0.55 * abs(math.sin(math.pi * 2 * (t - RUN) / d)) if v < 1 else 0.0
    A.don_lib(k, x, f, "neutral", (0, 0.4), knee=knee, s_=s)
    if knee <= 0.02 and (v < 1 or (LOOP[0] and t >= RUN)):
        dl.don_shoes(k, x, f, s)
    c.restore()


def plate(k):
    """FATHER on the desk (30 Dec: a reviewer took him for the Client): Mom's counter sign, in his gold"""
    import kit
    c = k.c; x, y, w, h = 376, 686, 72, 25
    c.set_source_rgba(0, 0, 0, 0.22); c.rectangle(x - w / 2 + 3, y - h + 5, w, h); c.fill()
    kit.cut(k, [(x - w / 2, y - h), (x + w / 2, y - h + 1), (x + w / 2 + 3, y), (x - w / 2 - 3, y)], (0.13, 0.12, 0.16), shadow=False, lw=1.8)
    c.set_source_rgb(0.83, 0.66, 0.24); c.set_line_width(1.0); c.rectangle(x - w / 2 + 3.5, y - h + 3.5, w - 7, h - 7); c.stroke()
    c.select_font_face(kit.FONT); c.set_font_size(14); c.set_source_rgb(0.98, 0.94, 0.82)
    e = c.text_extents("FATHER"); c.move_to(x - e.x_advance / 2, y - 7.5); c.show_text("FATHER")


def install():
    import da_layouts as dl
    import fs_set3 as s3
    if not getattr(s3.monitor, "_g15", False):
        m0 = s3.monitor

        def monitor(k, *a, **kw):                            # 3.2: its back lay over Pam as she pours
            import da_frame15 as FR
            if ON[0] and FR.AT[0] == "s3 3.2-3.2":
                return None
            return m0(k, *a, **kw)
        monitor._g15 = True; s3.monitor = monitor
    import da_s8 as s8
    if getattr(s8.s8r_world, "_g15", False):
        return
    fl0, w0 = dl.s8r_floor, s8.s8r_world

    def s8r_floor(cast_):
        return floor() if on() else fl0(cast_)

    def s8r_world(k, img=None):
        w0(k, img)
        if on():
            V = s8.S8R_IN_GLASS; c = k.c
            c.save(); c.translate(V[0], V[1]); c.scale(V[2] / float(dl.W), V[2] / float(dl.W))
            cast(k); c.restore()
    ph0 = dl.photo22

    def photo22(k, tip):
        r = ph0(k, tip)
        if on():
            plate(k)
        return r
    dl.photo22 = photo22
    s8r_world._g15 = True
    dl.s8r_floor, s8.s8r_world = s8r_floor, s8r_world
