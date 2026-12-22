"""Approved. (E16): Act I acted, 0:00-0:10.2 (acting sheet v1, Tomas "A" 20 Dec). Code; 1.4a's walk-in in code
too (v4, Tomas "A" after two Runway takes copied the rig's floor-length coat: rules-legs `toward` legs).

Each drawing = a board v4 still with this instant's beats: the shot spec's moving parts (rv_film4_seg1's drawing()
for 1.1-1.2), the rigs' look / pose overrides for the instant (force()), the lip-sync mouths (rv_film4_life.speaking,
Rhubarb cues from rv_visemes), and the life layer (drift, breathing, blinks).

  python3 rv_film4_act1.py strip   -> ../the-review/rv_film4_act1_v1_strip.png (10 fps contact sheet, no video)
  python3 rv_film4_act1.py video   -> ../the-review/rv_film4_act1_v1.mp4 (with the voices)  [only on Tomas's word]
"""
import contextlib
import json
import math

import numpy as np

import kit
import os
import shutil
import subprocess
import sys

from PIL import Image, ImageDraw

import rv_board4  # noqa: F401
import rv_board4_all as ALL
import rv_board4_act1 as A1
import rv_film4_life as L
import rv_night_bp as _N
_N.PAM_VISIBLE[0] = True         # 21 Dec (outside review 2): Pam's lift only where she is seen (the desk opaque)
import rv_film4_seg1 as S1
import rv_talkboard2 as T

A6 = ALL.A6
EP = S1.EP
FPS, DRAW = 30, 15
V = "v5"
ease, seg, lerp = S1.ease, S1.seg, S1.lerp

# (sid, length, lines: [(take key, at s, who)])
SHOTS = [("1.1a", 0.40, []), ("1.1c", 0.55, []), ("1.1b1", 0.30, []), ("1.1b2", 0.36, []),   # v11: 0.20 / 0.28
         ("1.2", 1.86, [("1.2", 0.60, "don")]),
         ("1.4a", 2.90, [("1.4a_don", 0.15, "don"), ("1.4a_father", 1.53, "father")]),
         ("1.4b", 3.19, [("1.4b_don", 0.15, "don"), ("1.4b_father", 1.18, "father")]),
         ("1.7h", 0.25, []), ("1.7a", 0.25, []), ("1.7b", 0.30, [])]
PICK = {}


def _picks():
    tim = json.load(open(os.path.join(EP, "rv_timing_v5.json")))
    for s in tim["shots"]:
        for k, p in zip(s["takes"], s["picks"]):
            PICK[k] = p


@contextlib.contextmanager
def force(mod, name, **over):
    """the rig function called with these keyword values for this drawing"""
    fn = getattr(mod, name)

    def f(*a, **kw):
        kw.update({k: (v(kw) if callable(v) else v) for k, v in over.items()})
        return fn(*a, **kw)
    setattr(mod, name, f)
    try:
        yield
    finally:
        setattr(mod, name, fn)


def robot_peek_look(look):
    def peek(k):
        import robot_ps as rp
        x, f, s, tilt = A1.ROBOT_PEEK
        c = k.c
        c.save(); c.rectangle(0, 0, 2000, 376); c.clip()
        rp.robot(k, x, f, s, arms=((-8, 0), (-8, 0)), tilt=tilt, look=look)
        c.restore()
    return peek


def beats(sid, t, dur):
    """-> (spec or None, [context managers], key) for this instant"""
    import rv_poses as rpo
    import dh_cast as dc
    ctx = []
    if sid == "1.1c":                                         # out, looks at Don (0.2 s), then to the lever, presses
        look = lerp((0.0, 0.0), (-1.0, 0.6), ease(seg(t, 0.10, 0.22)))
        if t > 0.40:
            look = lerp(look, (-0.3, 1.0), ease(seg(t, 0.40, 0.46)))
        keep = A1.robot_peek
        A1.robot_peek = robot_peek_look(look)
        sp = S1.spec_11c(t / dur)
        A1.robot_peek = keep
        b = sp["behind"][0]

        def behind(k, b=b, look=look):
            k0 = A1.robot_peek
            A1.robot_peek = robot_peek_look(look)
            try:
                b(k)
            finally:
                A1.robot_peek = k0
        sp["behind"] = [behind]
        return sp, ctx
    if sid == "1.1b1" and FALL_V11[0]:                      # v11 (outside review A, "falls as one solid object"):
        return S1.spec_11b1(t / dur, v_fn=throw_v), ctx       # 2 frames he lags the seat, then the throw speeds up
    if sid == "1.1b2" and FALL_V11[0]:                        # the landing: the body hits, the head and the legs land late
        return S1.spec_11b2(t / dur, warp=lambda k, fn: landing(k, fn, t)), ctx   # and bounce, then settle
    if sid in ("1.1b1", "1.1b2"):
        return S1.drawing(sid, t / dur, dur), ctx
    if sid == "1.2":                                          # v3: a small chin lift on "Coffee" (0.95 s), eyes shut
        # chin lift: try 1 (look) and try 2 (don_ps chin=1) changed nothing on the frame: stopped, reported 20 Dec
        return S1.drawing(sid, t / dur, dur), ctx
    if sid == "1.4a":                                         # the mug up until he stops, then down by his hand (2 keys)
        import rv_runway_14a_keys as RK                       # v3 (Tomas "A", 20 Dec): his walk in code, not Runway:
        u = min(1.0, t / WALK_14A)                            # rules-legs `toward` + `onto a mark`, three steps in from
        dx = (200.0 - STOP_14A) * (1.0 - (1.5 * u - 0.5 * u ** 3))  # the right edge, slowing into the stop over Don
        RK.WALK_X0 = 470.0 + STOP_14A; RK.WALK_FROM = 200.0 - STOP_14A   # he enters where v4 entered (670)                         # 21 Dec (camera audit): the walk ends on 1.4b's mark (536),
        ctx.append(RK.walking(dx))                            # not in front of the throne (470): v1 jumped 66 on the cut
        ctx.append(RK.father_dx(dx + STOP_14A))
        if t < WALK_14A:
            ctx.append(force(rpo, "don_on_back", arm=(-8, 0, 100, -45)))
        ctx.append(force(dc, "father", look=lambda kw: (-0.4, 0.9) if t > 1.4 else kw.get("look", (0, 0))))
        return None, ctx
    if sid == "1.4b":                                         # Don looks up at Father; Father's head down to him
        ctx.append(force(rpo, "don_on_back", look=(0.9, -0.8)))
        ctx.append(force(dc, "father", look=lambda kw: (-0.5, 0.9) if t > 1.0 else kw.get("look", (0, 0))))
        # (v2 test: F1 before the clack withdrawn, Tomas "A": the chair opens on the 1.4a/1.4b cut, as the board)
        ctx.append(chair_rock(rock_angle(t)))                 # v2: it rocks on its short leg, his hand rides it
        return None, ctx
    if sid == "1.7h":                                         # v2: the hop, an arc up to the board's top (then the cut)
        ctx.append(hop(min(1.0, math.sin(math.pi * 0.5 * min(1.0, t / 0.14)))))
        return None, ctx
    if sid in ("1.7a", "1.7b"):                               # v2: the tag swings under his pinch; the flip (1.7b)
        a0 = 0.20 if sid == "1.7b" else 0.12                  # swings it harder, both settle
        ctx.append(tag_swing(a0 * math.exp(-5.0 * t) * math.cos(2 * math.pi * 3.2 * t)))
        return None, ctx
    return None, ctx


FALL_V11 = [True]                   # v11 (21 Dec): the fall on ones, 1.1b1 0.30 s, 1.1b2 0.36 s; False = v10
V10_LEN = {"1.1b1": 0.20, "1.1b2": 0.28}
if FALL_V11[0]:
    import rv_cams as _rc11
    _rc11.RUN_LEN.update(V10_LEN)       # the W run (1.1b1 ... 1.4b) drifts as in v10
ONES = {"1.1b1", "1.1b2"}           # v11: shots drawn on every frame (a fast fall; all others on twos as before)


def throw_v(u):
    """1.1b1's throw: from mid-throw (0.56), two frames late behind the tipping seat, then speeding up"""
    if u < 0.2:
        return 0.56 + 0.03 * (u / 0.2)
    return 0.59 + 0.41 * min(1.0, (u - 0.2) / (8.0 / 9.0 - 0.2)) ** 2   # the last drawing (u 8/9) at the floor


def _smooth(a, b, x):
    q = np.clip((x - a) / (b - a), 0.0, 1.0)
    return q * q * (3 - 2 * q)


def landing_dy(x, t):
    """world units down at world x, t s after the impact: the body's hop (v10's), the head and the legs late"""
    import rv_board4 as B_
    hip = B_.DON_FLOOR[0]
    body = -7.0 * math.sin(math.pi * seg(t / 0.28, 0.0, 0.45))
    head = -8.0 * math.sin(math.pi * seg(t, 0.06, 0.20)) + 2.0 * math.sin(math.pi * seg(t, 0.20, 0.30))
    legs = -12.0 * math.sin(math.pi * seg(t, 0.03, 0.17)) + 3.0 * math.sin(math.pi * seg(t, 0.17, 0.27))
    return body + (1.0 - _smooth(hip - 90, hip - 40, x)) * head + _smooth(hip + 30, hip + 110, x) * legs


def landing(k, fn, t):
    """Don drawn on his own layer with this frame's matrix, warped down by landing_dy (smooth: no seams), laid back"""
    import cairo
    import cv2
    c = k.c
    tgt = c.get_target()
    W, H = tgt.get_width(), tgt.get_height()
    ds = tgt.get_device_scale()
    s2 = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    s2.set_device_scale(*ds)
    c2 = cairo.Context(s2); c2.set_matrix(c.get_matrix())
    out = fn(kit.Ctx(c2, k.boil))
    s2.flush()
    a = np.ndarray((H, s2.get_stride() // 4, 4), np.uint8, s2.get_data())[:, :W]
    m = c.get_matrix()
    xx = (np.arange(W, dtype=np.float64) / ds[0] - m.x0) / m.xx          # world x of each column (no rotation here)
    dy = np.array([landing_dy(x, t) for x in xx]) * m.yy * ds[1]         # in device pixels
    mx = np.tile(np.arange(W, dtype=np.float32), (H, 1))
    my = (np.arange(H, dtype=np.float32)[:, None] - dy[None, :].astype(np.float32))
    w = cv2.remap(np.ascontiguousarray(a), mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)
    s3 = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    s3.set_device_scale(*ds)
    np.ndarray((H, s3.get_stride() // 4, 4), np.uint8, s3.get_data())[:, :W] = w
    s3.mark_dirty()
    c.save(); c.identity_matrix(); c.set_source_surface(s3, 0, 0); c.paint(); c.restore()
    hx, hy = out["don"]
    return {"don": (hx, hy + landing_dy(hx, t))}


def folded_14b():
    """1.4b before the clack: Father on his 1.4b mark, standing, the folded chair in his clutch (1.4a's F1, no step)."""
    import rv_board4 as B
    import rv_gemini_hands as gh
    import rv_hands as rh
    import rv_poses as rpo
    import rv_props as pr
    import dh_cast as dc
    sp = A1.SHOTS["1.4b"]()
    fx, fy = A1.FATHER_14B

    def draw(k):
        h = {}
        B.contact(k, fx, fy, 34)
        gem = "F1" in gh.POSES_ON
        o_f, held = rh.without_hands(k, lambda: dc.father(k, fx, fy, B.F_S, pose=(-30, -40, 20, 0), look=(0.8, 0.6)),
                                     (0, 1) if gem else (0,))
        h0 = held[0]
        P = rh.clutch(k, h0)
        pr.folding_chair(k, P[0], P[1] + 150 * A1.CS - 2, A1.CS, "folded")
        if gem:
            gh.lay(k, "F1", fx, fy, B.F_S)
        h["father"] = o_f["head"]
        o_d = rpo.don_on_back(k, *B.DON_FLOOR, 0.60, "B", cup=False, arm=(-8, 0, 8, 0), face="neutral",
                              look=(1.0, 0.6))
        h["don"] = o_d["head"]
        return h
    sp["draw"] = draw
    sp["hands"] = "father: clutch, quiet; don: quiet, quiet; " + B.PAM
    return sp


SETTLE_14B = [4.0]                  # v11 (21 Dec): 1.4b, the chair set down tipped this many degrees; 0 = v10
WALK_14A = 1.2
STOP_14A = 66.0                     # 1.4b's Father (536) - the board 1.4a key's (470)                                                # the walk-in, then he stands (script: "the shoes stop")


def rock_angle(t):
    """the chair on its short leg: still until it snaps open (0.9), then 3 deg, damped"""
    if t < 0.95:
        if not SETTLE_14B[0] or t >= 0.30:
            return 0.0
        if t < 0.10:                                          # v11 (outside review B, "the stool snaps"): set down on one
            return math.radians(SETTLE_14B[0]) * (1.0 - ease(t / 0.10))   # leg (the clack lands at 0.10), a rebound,
        u = t - 0.10                                          # settled by 0.30; his hand rides it (F2 nudge)
        return -math.radians(0.4 * SETTLE_14B[0]) * math.exp(-6.0 * u) * math.sin(math.pi * u / 0.10)
    u = t - 0.95
    return math.radians(3.0) * math.exp(-3.0 * u) * math.sin(2 * math.pi * 1.6 * u)


@contextlib.contextmanager
def chair_rock(ang):
    import rv_props2 as p2
    import rv_gemini_hands as gh
    keep = p2.chair
    px, py = A1.CHAIR[0] + 38 * A1.CS, A1.CHAIR[1]           # the short leg's foot: the pivot
    gx, gy = A1._corner()                                   # his grip on the back
    ca, sa = math.cos(ang), math.sin(ang)
    dx, dy = gx - px, gy - py
    gh.NUDGE["F2"] = (px + dx * ca - dy * sa - gx, py + dx * sa + dy * ca - gy)

    def chair(k, x, feet, s=1.0, state="neutral"):
        c = k.c
        c.save(); c.translate(px, py); c.rotate(ang); c.translate(-px, -py)
        try:
            return keep(k, x, feet, s, state)
        finally:
            c.restore()
    p2.chair = chair
    try:
        yield
    finally:
        p2.chair = keep
        gh.NUDGE.pop("F2", None)


@contextlib.contextmanager
def hop(a):
    keep = A1._hop_fit
    fx, lift, pose = keep()
    A1._hop_fit = lambda: (fx, lift * a, pose)
    try:
        yield
    finally:
        A1._hop_fit = keep


@contextlib.contextmanager
def tag_swing(ang):
    import rv_props as pr
    keep = pr.review_tag

    def tag(k, x, y, s=1.0, word="TOMORROW"):
        c = k.c
        c.save(); c.translate(x, y); c.rotate(ang); c.translate(-x, -y)
        try:
            return keep(k, x, y, s, word)
        finally:
            c.restore()
    pr.review_tag = tag
    try:
        yield
    finally:
        pr.review_tag = keep


def mouths(lines, t):
    m = {}
    for key, at, who in lines:
        code = L.mouth_at(key, t - at)
        if code is not None:
            m[who] = code
    return m


def render(sid, t, dur, lines, t_film):
    import rv_don_faces as _DF                                # v11 (opt-in): Don's Gemini faces by shot and time
    if _DF.SCHEDULE:
        _DF.install(); _DF.CUR[0] = (sid, t)
    sp, ctx = beats(sid, t, dur)
    keep_fn = A1.SHOTS[sid]
    if sp is None:
        sp = keep_fn()
    restore = sp.pop("_restore", None) if isinstance(sp, dict) else None
    import rv_cams
    sp = rv_cams.apply(sid, sp)                               # 21 Dec: the camera map (one set of numbers per setup)
    sp = L.shake(rv_cams.drift(L, sp, sid, t, dur), sid, t)
    A1.SHOTS[sid] = lambda sp=sp: sp
    try:
        with contextlib.ExitStack() as st:
            for c in ctx:
                st.enter_context(c)
            mo = mouths(lines, t)
            if _DF.SCHEDULE and _DF.talking(mo.get("don")):        # v11: a Gemini talking face carries the mouth
                mo.pop("don", None)
            st.enter_context(L.speaking(mo))
            st.enter_context(L.alive(t_film))
            im, faults, _ = A6.still(sid)
    finally:
        A1.SHOTS[sid] = keep_fn
        if restore is not None:
            A1.ARM_UP = restore
    return im.convert("RGB"), faults


def frames(out_dir):
    shutil.rmtree(out_dir, ignore_errors=True); os.makedirs(out_dir)
    n, log, t0, marks = 0, [], 0.0, []
    for sid, dur, lines in SHOTS:
        L.choose_sign(sid, lambda: render(sid, dur, dur, lines, t0 + dur)[1])
        nfr = int(round(dur * FPS))
        last = None
        for i in range(nfr):
            if i % (FPS // DRAW) == 0 or (sid in ONES and FALL_V11[0]):
                last, faults = render(sid, i / FPS, dur, lines, t0 + i / FPS)
                if faults:
                    log.append((sid, round(i / FPS, 2), faults))
            last.save(os.path.join(out_dir, "f%04d.png" % n)); marks.append(sid); n += 1
        t0 += V10_LEN.get(sid, dur) if FALL_V11[0] else dur   # v11: the life clock (breath, blinks) of every later shot
                                                               # as in v10, so only the fall itself changes
    return n, log, marks


def strip(out_dir, marks):
    tiles = []
    files = sorted(os.listdir(out_dir))
    for i in range(0, len(files), FPS // 10):
        im = Image.open(os.path.join(out_dir, files[i])).resize((180, 320))
        d = ImageDraw.Draw(im)
        tag = "%s %.1fs%s" % (marks[i], i / FPS, "")
        d.rectangle((0, 0, 180, 14), fill=(0, 0, 0)); d.text((3, 1), tag, fill=(255, 255, 255))
        tiles.append(im)
    cols = 12
    rows = (len(tiles) + cols - 1) // cols
    S = Image.new("RGB", (cols * 182, rows * 322), "white")
    for i, t in enumerate(tiles):
        S.paste(t, ((i % cols) * 182, (i // cols) * 322))
    p = os.path.join(EP, "rv_film4_act1_%s_strip.png" % V)
    S.save(p)
    return p


def main(mode):
    _picks()
    out = "/tmp/rv_act1"
    n, log, marks = frames(out)
    print(n, "frames; faults:", log)
    if mode == "strip":
        print(strip(out, marks))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "strip")


FACES_V11 = [True]                  # v11 (21 Dec): Don's Gemini face map (rv_film4_faces); False = the rig's faces as v10
if FACES_V11[0]:
    import rv_film4_faces  # noqa: F401,E402
