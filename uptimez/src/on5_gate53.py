"""Office Noir 5, 5.3 (v7): the canon's hand gates on every drawing of the shot (Tomas 30 Nov: "tvarkom ir tobulinam
pagal kanona"). The canon (DITreneris/uptimez docs/rules-hands-and-phones.md, "Jobs"):

  0 / 6b  JOBS     each drawing declares its rows (office-noir-5-hand-jobs-v1.md, 5.3); a hand drawn with another
                   row, or by another function, fails. Read from what was drawn: hands_ps.DRAWN (the rig's hands, with
                   their shapes) and the calls to hands_v4.handle_grip_v5b (the canon's handle row).
  5       PICTURE  episode 16's rv_layouts.picture_pass (branch uptimez-the-review), for this shot: the frame drawn again
                   with every canon hand function painted in a flag colour and the grey pass off; every skin-coloured
                   shape of a hand's size near Pam that touches no flagged hand is a hand the canon did not draw.
  6c      GESTURE  rv_hands.gesture_faults reads `point` and fists on the hips: this shot has neither (said, not run).
Plants first (both must fail): Pam on kit's old hand (a skin ball at the wrist) for PICTURE; the v7 drawing (a `pinch`
and handle_grip v5b: two hand families) against v8's rows for JOBS. v8 (Tomas 30 Nov): hands_ps only for people.

  python3 on5_gate53.py            the gates on all 48 drawings of v7, then the plants
"""
import math
import sys
import cairo
import kit

FLAG = (1.0, 0.0, 1.0)
LOG = []          # (part, x, y) device: handle_grip_v5b calls in the drawing


V = [11]


def jobs53(f):
    """The rows each drawing of 5.3 v7 declares: (Pam's screen-left, Pam's screen-right). 'handle_grip' means the rig draws
    no hand there (tuck) and the canon's handle row is drawn round the fork."""
    import on5_board_b05 as b
    if V[0] >= 8:                                                   # v8: the left hand quiet on the board; the right rises
        return ("quiet", "grab" if f >= b.B53_CATCH else "quiet")   # quiet and grabs the fork (hands_ps only)
    if f < 9:
        return ("quiet", "quiet")
    if f < b.B53_CATCH:
        return ("grab", "grab")                                     # open on arrival (reach, grip)
    return ("grab" if f < b.A53_CUT else "pinch", "handle_grip")


def _wrap_grip():
    import hands_v4 as h4
    orig = h4.handle_grip_v5b

    def g(c, x, y, w, ang, skin, arm=1, handle=None, part="all", ink=None):
        LOG.append((part,) + c.user_to_device(x, y))
        return orig(c, x, y, w, ang, skin, arm, handle, part, ink)
    h4.handle_grip_v5b = g
    return orig


def jobs_faults(f):
    import hands_ps as hp
    want = jobs53(f)
    out_size = []
    seen, got = set(), []                                           # the rig draws each arm twice at one place (kit.person,
    for m, a in hp.DRAWN:                                           # then pam_mf over the costume): one hand, as the canon's
        key = (a[0], round(a[1], 1), round(a[2], 1), tuple(round(v, 2) for v in m))   # rv_hands._dedupe counts it
        if key not in seen:
            seen.add(key); got.append(a[0])
            if V[0] >= 9 and abs(a[3] - 17 * 1.15 * 1.25 * 15 / 17.0) > 0.05:   # SIZE: the class sheet's female hand
                out_size.append("SIZE f%d: a hand %.1f wide, the canon's female hand is %.1f (male 17, female 15)"
                                % (f, a[3], 17 * 1.15 * 1.25 * 15 / 17.0))
    out = list(out_size)
    if len(got) != 2:
        out.append("JOBS f%d: %d hands drawn by the rig, the shot has 2" % (f, len(got)))
        return out
    for side, (w_, g_) in enumerate(zip(want, got)):
        if w_ == "handle_grip":
            if g_ != "tuck":
                out.append("JOBS f%d %s: a %s drawn where the row is handle_grip" % (f, "LR"[side], g_))
            if not {"back", "front"} <= {p for p, _x, _y in LOG}:
                out.append("JOBS f%d %s: handle_grip row declared, hands_v4.handle_grip_v5b back+front not drawn" % (f, "LR"[side]))
        elif g_ != w_:
            out.append("JOBS f%d %s: drew %s, the row is %s" % (f, "LR"[side], g_, w_))
    pam_parts = {p for p, _x, _y in LOG if p in ("back", "front")}
    if want[1] != "handle_grip" and pam_parts:
        out.append("JOBS f%d: Pam's handle_grip_v5b drawn with no handle row declared" % f)
    robot = any(p == "all" for p, _x, _y in LOG)                    # the robot's fork: the same row (of_cast.handle_grip,
    if robot != (f < 4):                                            # v5b) while it holds it, cocked (f 0-3)
        out.append("JOBS f%d: the robot's handle_grip %s" % (f, "drawn after the throw" if robot else "missing while it holds the fork"))
    return out


def picture_faults(f, plant=False):
    """Draw frame f with the canon's hands in the flag colour; skin-coloured hand-sized shapes near Pam that touch no
    flag are faults."""
    import numpy as np
    from scipy import ndimage
    import hands_ps as hp
    import hands_v4 as h4
    import pam_mf as pmf
    import pam_on5 as pm5
    import on5_board as ob
    import cabaret_on5 as cb
    import on5_hands
    import on5_board_b05 as b
    import contextlib
    saved = {}

    def wrap(mod, name, pos):
        fn = getattr(mod, name); saved[(mod, name)] = fn

        def g(*a, **kw):
            a = list(a)
            if len(a) > pos:
                a[pos] = FLAG
            else:
                kw["skin"] = FLAG
            return fn(*a, **kw)
        setattr(mod, name, g)
    wrap(hp, "draw", 5)
    wrap(h4, "handle_grip_v5b", 5)
    head = []
    pier = pm5.pierrot

    def pierrot(k, x, feet, s, *a, **kw):
        o = pier(k, x, feet, s, *a, **kw)
        hx, hy = o["head"]
        head[:] = [k.c.user_to_device(hx, hy), k.c.user_to_device_distance(40 * s, 0)[0], k.c.user_to_device_distance(17 * s, 0)[0]]
        return o
    pm5.pierrot = pierrot
    gl, vg = ob.grey_layer, cb.vignette
    ob.grey_layer = lambda *a, **kw: None
    cb.vignette = lambda *a, **kw: None
    pe = on5_hands.people
    if plant:                                                       # the plant: Pam on kit's old hand (a ball)
        on5_hands.people = lambda *a, **kw: contextlib.nullcontext()
    try:
        b.frame53b(f, "/tmp/_on5_gate53.png", 1, v=V[0])
    finally:
        for (mod, name), fn in saved.items():
            setattr(mod, name, fn)
        pm5.pierrot = pier; ob.grey_layer = gl; cb.vignette = vg; on5_hands.people = pe
    s = cairo.ImageSurface.create_from_png("/tmp/_on5_gate53.png")
    W, H = s.get_width(), s.get_height()
    a = np.frombuffer(s.get_data(), np.uint8).reshape(H, s.get_stride() // 4, 4)[:, :W, :3][:, :, ::-1] / 255.0
    flag = (a[:, :, 0] > 0.9) & (a[:, :, 1] < 0.15) & (a[:, :, 2] > 0.9)
    dist = ndimage.distance_transform_edt(~flag)
    (bx, by), r, hand_w = head
    skin = np.array(pmf.SKIN)
    m = np.abs(a - skin).max(2) < 0.05
    lab, n = ndimage.label(m)
    out = []
    for i, sl in enumerate(ndimage.find_objects(lab), 1):
        comp = lab[sl] == i
        area = comp.sum()
        if area < 0.20 * hand_w ** 2:
            continue
        cy, cx = ndimage.center_of_mass(comp)
        px, py = sl[1].start + cx, sl[0].start + cy
        if not (abs(px - bx) < 4.0 * r and by - 3.0 * r < py < by + 5.0 * r):
            continue                                                # only within her reach
        if (px - bx) ** 2 + (py - by) ** 2 < (1.25 * r) ** 2:
            continue                                                # her face (the skin round the painted mouth)
        if dist[sl][comp].min() <= 0.85 * hand_w:
            continue                                                # a canon hand's wrist or forearm
        out.append("PICTURE f%d: a skin shape at (%d, %d), %d px, that no canon hand function drew" % (f, px, py, area))
    return out


# ---- GAP (review 30 Nov, "grėsmė: dalinis FAIL"): each fork's tines a hair from her outline, measured on the drawing
# (her silhouette drawn alone with the same matrix), in pixels at 270 px wide. Head and hand 2-3, the side 3-5; the
# fork in her hand: a grey band (1.5-4) between its tines and her cap.
import math, cairo, numpy as np
import on5_board_b05 as b, pam_on5 as pm5, on5_hands, hands_v4, hands_lr
from kit import Ctx
REC = {}
def mask_for(f, scale=1, v=10):
    import on5_board_b05 as b, pam_on5 as pm5, on5_hands, hands_v4, hands_lr
    from kit import Ctx
    pier = pm5.pierrot
    def pierrot(k, x, feet, s, *a, **kw):
        o = pier(k, x, feet, s, *a, **kw)
        m = k.c.get_matrix()
        W, H = 540 * scale, 960 * scale
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c2 = cairo.Context(surf); c2.set_matrix(m)
        pier(Ctx(c2, 0), x, feet, s, *a, **kw)
        REC['mask'] = np.frombuffer(surf.get_data(), np.uint8).reshape(H, surf.get_stride() // 4, 4)[:, :W, 3] > 0
        REC['m'] = m; REC['o'] = o; REC['s'] = s
        return o
    pm5.pierrot = pierrot
    tips = []
    fs = pm5.fork_stuck3
    def fork_stuck3(k, x, y, s, ang=0.42):
        tips.append((k.c.user_to_device(x, y), ang)); return fs(k, x, y, s, ang)
    pm5.fork_stuck3 = fork_stuck3
    try:
        on5_hands.setup(); hands_v4.enable(phone='v4c', handle='v5b'); on5_hands.begin()
        with hands_lr.shot():
            b.frame53b(f, '/tmp/_mask_frame.png', scale, v=v)
        hands_v4.disable()
    finally:
        pm5.pierrot = pier; pm5.fork_stuck3 = fs
    return REC['mask'], tips, REC
def gaps(f, scale=1, v=10):
    from scipy import ndimage
    mask, tips, rec = mask_for(f, scale, v)
    dist = ndimage.distance_transform_edt(~mask)
    out = []
    H, W = mask.shape
    for (x, y), ang in tips:
        xi, yi = int(round(x)), int(round(y))
        if 0 <= xi < W and 0 <= yi < H:
            out.append(((round(x), round(y)), round(dist[yi, xi], 1), round(dist[yi, xi] * 270 / (540 * scale), 1)))
        else:
            out.append(((round(x), round(y)), None, None))
    return out

def held_gap(f, v=10, scale=1):
    from scipy import ndimage
    import pam_on5 as pm5
    tipsH = []
    fk = pm5.fork
    def fork(k, x, y, ang, s=1.0, stuck=True):
        if not stuck:
            tx, ty = x + math.cos(ang) * 60 * s, y + math.sin(ang) * 60 * s
            tipsH.append(k.c.user_to_device(tx, ty))
        return fk(k, x, y, ang, s, stuck)
    pm5.fork = fork
    try:
        mask, tips, rec = mask_for(f, scale, v)
    finally:
        pm5.fork = fk
    dist = ndimage.distance_transform_edt(~mask)
    return [(round(x), round(y), round(dist[int(y), int(x)] * 270 / (540 * scale), 1)) for x, y in tipsH]


GAP_WANT = [(2.0, 3.0), (3.0, 5.0), (2.0, 3.0)]     # FORKS10 order: the cap, the side, the hand
HELD_WANT = (1.5, 4.0)


def gap_faults(f, v):
    out = []
    g = gaps(f, 1, v)
    if len(g) != 3:
        return ["GAP f%d: %d stuck forks, the shot has 3 aimed ones" % (f, len(g))]
    for (pt, _px, g270), (lo, hi), name in zip(g, GAP_WANT, ("cap", "side", "hand")):
        if g270 is None or not lo <= g270 <= hi:
            out.append("GAP f%d %s fork: tines %s px from her at 270 (want %.0f-%.0f)" % (f, name, g270, lo, hi))
    if f >= 11:
        for x, y, g270 in held_gap(f, v):
            if not HELD_WANT[0] <= g270 <= HELD_WANT[1]:
                out.append("GAP f%d held fork: tines %.1f px from her cap at 270 (want %.1f-%.1f)" % (f, g270, HELD_WANT[0], HELD_WANT[1]))
    return out


def run(v=11, frames=None):
    import on5_board_b05 as b
    import on5_hands
    import hands_v4
    import hands_lr
    import hands_ps as hp
    frames = list(frames if frames is not None else range(b.A53_N))
    faults = []
    on5_hands.setup(); hands_v4.enable(phone="v4c", handle="v5b"); on5_hands.begin()
    orig = _wrap_grip()
    try:
        with hands_lr.shot():
            for f in frames:
                del LOG[:]
                b.frame53b(f, "/tmp/_on5_gate53_j.png", 1, v=v)
                faults += jobs_faults(f)
        try:
            on5_hands.check("5.3 v%d" % v, 2)
        except AssertionError as e:
            faults.append("LR %s" % e)
    finally:
        import hands_v4 as h4
        h4.handle_grip_v5b = orig
    if v == V[0]:
        with hands_lr.shot():
            for f in frames:
                faults += picture_faults(f)
    hands_v4.disable()
    return faults


def selftest():
    """Plants first: both must fail."""
    import on5_hands
    import hands_v4
    import hands_lr
    j = run(v=7, frames=[32])                                       # the plant: v7's pinch and handle_grip against v9's rows
    jz = run(v=8, frames=[32])                                      # the plant: v8's male-size hands
    gp = gap_faults(14, 9)
    print("plant GAP (v9: the forks not aimed):", "FAIL (as it must)" if gp else "PASS (the gate is blind)")
    j = j if gp else []
    print("plant SIZE (v8: male-size hands):", "FAIL (as it must)" if any(x.startswith("SIZE") for x in jz) else "PASS (the gate is blind)")
    j = j if any(x.startswith("SIZE") for x in jz) else []
    on5_hands.setup(); hands_v4.enable(phone="v4c", handle="v5b"); on5_hands.begin()
    with hands_lr.shot():
        p = picture_faults(32, plant=True)
    hands_v4.disable()
    print("plant JOBS (v7: pinch + handle_grip v5b, two hand families):", "FAIL (as it must)" if j else "PASS (the gate is blind)")
    print("plant PICTURE (Pam on kit's old ball hands):", "FAIL (as it must)" if p else "PASS (the gate is blind)")
    for x in (j + p)[:4]:
        print("    " + x)
    return bool(j) and bool(p)


if __name__ == "__main__":
    ok_plants = selftest()
    faults = run(11)
    faults += [x for f in (14,) for x in gap_faults(f, 11)]
    print("5.3 v11, %d drawings: %s" % (48, "PASS" if not faults else "FAIL (%d)" % len(faults)))
    for x in faults[:20]:
        print("    " + x)
    sys.exit(0 if ok_plants and not faults else 1)
