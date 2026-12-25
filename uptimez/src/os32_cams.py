"""One Star v32, stage 2a v2: the cameras solved from the cast as measured, after the outside camera audit of 21 Dec
(Tomas: "tvarkom"). Its causes: the cameras were set by formula on grey silhouettes (cut people at DOOR and OTS,
background tangents at CLIENT, PAM and DESK, too much headroom), the women were E16's small scales, and every camera
had one size. This module:

  heights     Day One v4's line-up rule (day1_bp_room.REF, HORIZON; HC v12 D6 A): Pam = Sofía, Don x1.10, scaled by
              depth (feet - horizon); the Client and the robot keep E16's sizes relative to Don
  faces       the biggest face at the series' sizes (da_layouts.R_TARGET: W 30, M 50, MC 78, C 110 px at 540)
  headroom    from the top of the tallest subject (antenna and hair included): W 11 %, M 8 %, MC 6 %, C 5 %
  checks      os32_set.sign_faults (signs whole or out), the subjects whole where the size needs it (W, M), the
              foreground shoulder 20-30 % of the width (OTS), background tangents (a head with 5 % of the frame's
              width around it must not cross the edge of a contrasting object behind it: the monitor, the ficus,
              the door frame, the office glass, the counter, the cabinet)
A tangent is a property of the marks, not of the camera (the room is one plane per object), so marks move first,
then each camera is searched for the frame that passes all checks.

  python3 os32_cams.py OUT      the report, then os32_set's stills with the coloured cast (hands off: stage 3)
"""
import math
import os
import sys

import cairo
import numpy as np

import kit
import os32_set as O

HORIZON = 37.0
AT500 = {"don": 221.0, "pam": 221.0 * 1.02 / 1.12, "sofia": 221.0 * 1.02 / 1.12,   # Day One v4's REF (V4 line-up)
         "client": 221.0 * 238.0 / 230.0,  # E16: the Client 238 world at 0.52 beside Don 230 at 0.60, as a ratio
         "robot": 221.0 * 149.0 / 230.0}   # E16: the HR robot 149 at 0.48 beside Don 230
R_BODY = {"don": 50, "pam": 48, "sofia": 46, "client": 50, "robot": 50}           # head radius, body units (da_layouts.R)
R_TARGET = {"W": 30, "M": 50, "MC": 78, "C": 110}  # the series' face sizes (kept for the report)
HEADROOM = {"W": 0.11, "FS": 0.11, "M": 0.08, "MC": 0.06, "C": 0.05}   # the audit's 8-15 / 6-10 / 3-7 %
SHOWN = {"FS": 1.00, "M": 0.58, "MC": 0.42, "C": 0.30}   # how much of the tallest subject the frame holds, top down:
                                                         # full (to the feet), to the waist, to the chest, head+shoulders
FILL = {"FS": 0.78}                                      # a full shot's figure: 70-85 % of the frame's height
FACE_PX = {"M": 78, "MC": 110, "C": 175}   # the face's radius at 540 by size: M = the series' MC (78), MC = the series'
                                           # C (110), C = the audit's close-up (the face about 65 % of the width).
                                           # SHOWN's body fractions were tried first: with the canon's big heads they
                                           # framed the head alone
BACKDROP = {                                       # contrasting objects behind people (world boxes, measured 21 Dec)
    "monitor": (663, 688, 311, 330), "ficus": (144, 226, 225, 407), "door": (8, 145, 175, 402),
    "glass": (642, 863, 159, 321), "counter_top": (658, 846, 311, 318), "cabinet": (537, 600, 307, 415),
    "ceo_door": (876, 946, 162, 406),
}
MARK_SCALE = {"pam"}                               # Pam behind her desk keeps E16's 0.62 (os32_set.MARKS)
H1 = {}                                            # each rig's height at scale 1, measured
BOX1 = {}                                          # 2a v4: drawn boxes, measured (the audit: OTS a sliver)
SHOULDER1 = {}
HEAD1 = {}                                         # head centre above the feet at scale 1


NOBADGE = [False]
HANDS_ON = [False]                                 # stage 2a v3 (Tomas 21 Dec: "o tu išjungei rankas?"): the rest
                                                   # pose's canon hands. Off only for _measure (bounding boxes)


def hands_setup():
    """the rest-pose hands, as the canon has them (HANDS.md step 0): Don D-stand and the Client K1 (Gemini cut-outs),
    Sofía S2 (Gemini, laid on her episode-11 rig: her wrists line up, sheet sofia_cs_hands_test), Pam P-D1 (Gemini,
    the canon library's D sheet, painted on her own rig: os32_pam_hands), the robot its own rest hands. Edition named, never CURRENT by accident."""
    import canon_enforce
    canon_enforce.setup(edition="2026-12-13")
    import ctm_big_hands as BH
    import rv_gemini_hands as GH
    import don_v4 as dv                              # D2 (Tomas 21 Dec): no name badges on anyone. Don's and
    if not getattr(dv, "_OS32_NOBADGE", False):      # Pam's card come from don_v4.staff_badge; Sofía and the
        dv._OS32_KEEP = dv.staff_badge               # Client take badge=False in _raw
        dv.staff_badge = lambda *a, **kw: None
        dv._OS32_NOBADGE = True
    NOBADGE[0] = True
    BH.install()                                    # client_ob "stand": K1
    GH.install_poses(); GH.POSES_ON.add("D-stand")  # don_ps "stand": D-stand
    HANDS_ON[0] = True


SHADOW_ADD = {"don", "pam"}                        # 2a v4 (the audit P0 "pasted on the floor"): the rigs that
                                                   # draw no contact shadow get a flat one, in this film only


def _shadow(k, who, x, feet, s):
    if who not in SHADOW_ADD or who not in BOX1:
        return
    bl, br = BOX1[who]
    c = k.c
    c.save(); c.translate(x + 3 * s, feet + 1.5 * s); c.scale(1.0, 0.16)
    c.new_path(); c.arc(0, 0, 0.50 * (br - bl) * s, 0, 2 * math.pi)
    c.set_source_rgba(0.30, 0.20, 0.10, 0.15); c.fill(); c.restore()


def _draw(who, k, x, feet, s):
    _shadow(k, who, x, feet, s)
    import contextlib
    import ctm_big_hands as bh
    if not HANDS_ON[0]:
        with bh.no_hands():
            return _raw(who, k, x, feet, s)
    if who == "sofia":
        import sofia_v4 as sf
        sf.NO_BALL[0] = True
        try:
            with bh.no_hands():
                o = _raw(who, k, x, feet, s)
        finally:
            sf.NO_BALL[0] = False
        bh._paste(k, "sofia", x, feet, s)
        return o
    if who == "pam":                         # P-D1, the canon library's Gemini rest hands (plain nails), Tomas 21 Dec
        import os32_pam_hands as PH
        with bh.no_hands():
            o = _raw(who, k, x, feet, s)
        PH.paste(k, x, feet, s)
        return o
    return _raw(who, k, x, feet, s)


def _raw(who, k, x, feet, s):
    if who == "don":
        import don_ps; return don_ps.don(k, x, feet, s, "stand", "neutral", (0, 0))
    if who == "robot":
        import robot_ps; return robot_ps.robot(k, x, feet, s)
    if who == "client":                      # his office look (episodes 9-11: the green jacket), not client_ps's
        import client_ob; return client_ob.client(k, x, feet, s, pose="stand", badge=not NOBADGE[0])   # episode-14 oily coveralls
    if who == "pam":
        import pam_mf; return pam_mf.pam(k, x, feet, s, "stand", "stare")
    if who == "sofia":                       # her episode-11 look (sofia_cs, as v31), not E16's suit
        import sofia_cs; return sofia_cs.sofia(k, x, feet, s, "stand", "smile", badge=not NOBADGE[0])


def _measure():
    if H1:
        return
    for who in AT500:
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1000, 1000)
        k = kit.Ctx(cairo.Context(s), 0)
        r = _draw(who, k, 500, 900, 1.0)
        s.flush()
        a = np.ndarray((1000, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :1000, 3]
        ys, xs = np.nonzero(a > 20)
        H1[who] = 900 - ys.min()
        HEAD1[who] = 900 - r["head"][1]
        BOX1[who] = (xs.min() - 500, xs.max() - 500)                     # drawn width at s 1, from x
        sh = (ys >= ys.min() + 0.38 * H1[who]) & (ys <= ys.min() + 0.55 * H1[who])   # the shoulders' band
        SHOULDER1[who] = (xs[sh].min() - 500, xs[sh].max() - 500)


def scale(who, feet):
    _measure()
    return AT500[who] * (feet - HORIZON) / (500 - HORIZON) / H1[who]


def subject(mark):
    """world geometry of the person on a mark: bbox, head centre and radius"""
    _measure()
    x, feet, _ = O.MARKS[mark]
    who = mark.split("_")[0]
    s = O.MARKS[mark][2] if mark in MARK_SCALE else scale(who, feet)
    h = H1[who] * s
    hx, hy, r = x, feet - HEAD1[who] * s, R_BODY[who] * s
    bl, br = BOX1[who]; sl, sr = SHOULDER1[who]
    return dict(who=who, x=x, feet=feet, s=s, box=(x + bl * s, x + br * s, feet - h, feet), head=(hx, hy, r),
                shoulder=(x + sl * s, x + sr * s))


def tangents(mark, z=2.5):
    """the backdrop objects whose edge crosses this head (with 5 % of a frame's width around it)"""
    sub = subject(mark)
    hx, hy, r = sub["head"]
    m = 0.05 * 540 / z
    R_ = r + m
    out = []
    for n, (a, b, c, d) in BACKDROP.items():
        nx, ny = min(max(hx, a), b), min(max(hy, c), d)
        meets = (nx - hx) ** 2 + (ny - hy) ** 2 < R_ ** 2
        inside = a <= hx - R_ and b >= hx + R_ and c <= hy - R_ and d >= hy + R_
        if meets and not inside:
            out.append(n)
    return out


SPECS = {      # who must be whole / shown, the size, and the foreground (OTS)
    "WIDE": dict(who=["sofia", "robot", "don"], size="W", fixed=True),   # the audit: 8/10, keep as establishing
    "DON": dict(who=["robot", "don"], size="FS"),
    "DON_CU": dict(who=["don"], size="C"),
    "ROBOT_CU": dict(who=["robot"], size="C"),
    "DOOR": dict(who=["client_door"], size="FS"),        # Sofía steps into his eyeline from her mark (R1's take)
    "OTS": dict(who=["don_present"], size="M", fg="client"),
    "CLIENT": dict(who=["client"], size="FS"),
    "CLIENT_CU": dict(who=["client"], size="C"),
    "AT_DOOR": dict(who=["pam_door", "client_stop"], size="FS"),
    "PAM": dict(who=["pam_door"], size="FS"),            # the audit asked medium shots; in 9:16 with the canon's
    "DESK": dict(who=["pam"], size="FS"),                # big heads a full shot at 78 % already puts the face at the
    "SOFIA": dict(who=["sofia"], size="FS"),             # series' close size (~110 px): see the reply of 21 Dec
}


def frame_of(cx, cy, z):
    return cx - 270 / z, cx + 270 / z, cy - 480 / z, cy + 480 / z


def solve(name):
    """the camera; an over-the-shoulder that cannot hold both at its size tries closer, then wider"""
    cam, pen = _solve(name)
    if SPECS[name].get("fg") and pen > 20:
        tries = [(p_ + 40 * abs(k - 1), c_, p_) for k in (1.1, 1.2, 1.3, 1.4, 1.5, 0.95, 0.9, 0.85, 0.8)
                 for c_, p_ in [_solve(name, k)]]
        tries.append((pen, cam, pen))
        _, cam, pen = min(tries)
    return cam, pen


def _solve(name, zk=1.0):
    sp = SPECS[name]
    if sp.get("fixed"):
        return O.CAMS[name][0], 0.0
    subs = [subject(m) for m in sp["who"]]
    size = sp["size"]
    tall = max(s["box"][3] - s["box"][2] for s in subs)
    top = min(s["box"][2] for s in subs)
    hr = HEADROOM[size]
    if size == "FS":
        z = FILL["FS"] * 960 / tall
    else:                                                # the face's radius at 540 (FACE_PX)
        z = FACE_PX[size] / max(s["head"][2] for s in subs)
    z *= zk
    whole = size in ("FS", "M")                          # every subject's width in the frame
    for _ in range(60 if len(subs) > 1 else 0):         # two or more: everyone's width in the frame
        span = max(s["box"][1] for s in subs) - min(s["box"][0] for s in subs)
        if span * 1.10 <= 540 / z:
            break
        z *= 0.97
    cy = top - hr * 960 / z + 480 / z
    cy = min(cy, 540 - 480 / z)                         # the room ends at 540: never below its floor
    if size == "C":                                     # a close-up: from the head (5 % headroom) down to just above
        hands_top = min(s_["feet"] - 0.52 * (s_["box"][3] - s_["box"][2]) for s_ in subs)   # the hands at rest: no
        z = (1 - hr) * 960 / (hands_top - 6 - top)                                       # hand cut by the edge
        z = min(z, 540 / (2.7 * max(s_["head"][2] for s_ in subs)))                       # the head whole across (ears, hair)
        z *= 0.95                                                                         # 2a v4 (the audit): 5 % more air
        cy = top - hr * 960 / z + 480 / z
    mid = (min(s["box"][0] for s in subs) + max(s["box"][1] for s in subs)) / 2
    fg = subject(sp["fg"]) if sp.get("fg") else None
    best = None
    cy0 = cy
    for dx, dy in [(dx, dy) for dx in range(-160, 161, 2) for dy in range(-40, 41, 4)]:
        cx = mid + dx
        cy = min(cy0 + dy, 540 - 480 / z)
        x0, x1, y0, y1 = frame_of(cx, cy, z)
        pen = abs(dx) * 0.05 + abs(cy - cy0) * 0.5
        O.CAMS["_try"] = ((cx, cy, z), "")
        pen += 1000 * len(O.sign_faults("_try"))
        for s in subs:
            b = s["box"]; hx, hy, r = s["head"]
            if hx - r < x0 or hx + r > x1:
                pen += 800                               # a head cut by the edge
            if whole and len(subs) > 1 and (b[0] < x0 or b[1] > x1):
                pen += 400                               # a body cut where the size wants it whole
        if fg:                                           # 2a v4 (the audit P0): the shoulder 20-25 % of the width,
            b = fg["shoulder"]                           # measured on the drawing; part of his head in; the subject's
            share = (min(b[1], x1) - max(b[0], x0)) / (x1 - x0)    # face at 60-65 % across, clear of the shoulder
            if not 0.20 <= share <= 0.25:
                pen += 3000 * min(abs(share - 0.20), abs(share - 0.25))
            if not (b[1] > x1 or b[0] < x0):
                pen += 300                               # the shoulder comes in from an edge
            fx, fy_, fr = fg["head"]
            if not (fx + fr * 0.4 > x0 and fx - fr < x0) and not (fx - fr * 0.4 < x1 and fx + fr > x1):
                pen += 400                               # a part of his head and collar in, at the edge
            for s_ in subs:
                hx, hy, r = s_["head"]
                u = (hx - x0) / (x1 - x0)
                if not 0.60 <= u <= 0.65:
                    pen += 2000 * min(abs(u - 0.60), abs(u - 0.65))
                if b[1] > hx - r and b[0] < hx + r:
                    pen += 800                           # the shoulder over his face
        for n_, (a_, b_, c_, d_) in BACKDROP.items():    # 2a v4 (the audit P0): no sliver of an object at an edge
            if n_ in ("glass", "counter_top"):
                continue
            vis = min(b_, x1) - max(a_, x0)
            if 0 < vis < 0.50 * (b_ - a_) and d_ > y0 and c_ < y1:
                pen += 600
        if best is None or pen < best[0]:
            best = (pen, cx, cy)
    del O.CAMS["_try"]
    return (round(float(best[1]), 1), round(float(best[2]), 1), round(float(z), 3)), best[0]


def report():
    lines = []
    for m in O.MARKS:
        t = tangents(m)
        s = subject(m)
        lines.append("mark %-12s scale %.3f  head r %.1f  tangents %s" % (m, s["s"], s["head"][2], t or "none"))
    for n in SPECS:
        cam, pen = solve(n)
        lines.append("cam  %-10s %s  penalty %.1f" % (n, cam, pen))
    return "\n".join(lines)


if __name__ == "__main__":
    print(report())


# ------------------------------------------------------------------------------------------------- stills (2a v2)
def still(name, path, hi=2):
    """the room under the solved camera with the coloured cast at line-up size; hands off (stage 3 brings the
    Gemini cut-outs): a camera check, not a hands still"""
    import pt_room as R
    cam, _ = solve(name)
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540 * hi, 960 * hi)
    c = cairo.Context(s); c.scale(hi, hi)
    k = kit.Ctx(c, 0)
    people = sorted((subject(m)["feet"], m) for m in set(SPECS[name]["who"]) | ({SPECS[name]["fg"]} if
                                                                                 SPECS[name].get("fg") else set()))
    behind, front = [], []
    for feet, m in people:
        sub = subject(m)
        fn = (lambda k_, sub=sub: (R.contact(k_, sub["x"], sub["feet"], 26 * sub["s"] / 0.5),
                                   _draw(sub["who"], k_, sub["x"], sub["feet"], sub["s"])))
        (behind if feet <= 418 else front).append(fn)
    c.save(); R.view(c, *cam); O.room(k, behind=behind, front=front); c.restore()
    s.write_to_png(path)
    return path, cam


def sheet(out):
    from PIL import Image, ImageDraw
    os.makedirs(out, exist_ok=True)
    tiles = []
    for n in SPECS:
        p, cam = still(n, os.path.join(out, "os32_cam2_%s.png" % n))
        im = Image.open(p).convert("RGB").resize((270, 480))
        d = ImageDraw.Draw(im); d.rectangle((0, 0, 270, 30), fill=(0, 0, 0))
        d.text((4, 3), "%s  %s" % (n, SPECS[n]["size"]), fill=(255, 255, 0))
        d.text((4, 16), "(%g, %g, x%g)" % cam, fill=(255, 255, 255))
        tiles.append(im)
    cols = 6
    sh = Image.new("RGB", (270 * cols, 480 * ((len(tiles) + cols - 1) // cols)), (255, 255, 255))
    for i, t in enumerate(tiles):
        sh.paste(t, ((i % cols) * 270, (i // cols) * 480))
    p = os.path.join(out, "os32_cams_v2_sheet.png"); sh.save(p)
    return p


if __name__ == "__main__" and len(sys.argv) > 1:
    _measure()
    hands_setup()
    print(sheet(sys.argv[1]))
