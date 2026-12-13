"""Raises for Everyone v5, step 2: the rigs on the canon hands, every pose the film uses (tg-hand-jobs-v1.md).
Each cell: v4 (as approved) on the left, v5 (tg_canon) on the right, then the same pair at feed size (270 px wide
for the whole frame, so the cell is scaled by 0.5). Every v5 cell goes through canon_picture.check (skin shapes of a
hand's size that touch no canon hand) and hands_lr.check / check_arms.

  python3 tg5_sheet.py        -> ../raises-for-everyone/regress/tg5_rigs_sheet.png, the gate report on stdout"""
import os
import sys

import cairo
import kit
from kit import Ctx

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "raises-for-everyone", "regress")
CW, CH = 300, 380           # one cell: head to hips at film scale (1.0 at 540 x 960)
FEET = 430                   # feet below the cell: the table hides the legs in the film anyway


def cells():
    import don_tg as dt
    import pam_tg as pt
    import tg_sb as sb
    D = [("Don stand", "don", "stand", None), ("Don SLAP (shot A)", "don", dt.POSE_SLAP, None),
         ("Don LAUGH s4", "don", dt.POSE_LAUGH, None), ("Don TAP s6", "don", sb.POSE_TAP_DOWN, None),
         ("Don TEAR s8a", "don", dt.POSE_TEAR, (0, 145, 1)), ("Don POINT s8a/c", "don", dt.POSE_POINT, (0, 178, 1)),
         ("Don BITE s8c/s10b", "don", dt.POSE_BITE, (1, -150, 1)), ("Don BACKME s10a", "don", dt.POSE_BACKME, (1, 100, 0)),
         ("Don FREEZE_BITE s10b", "don", dt.POSE_FREEZE_BITE, (2, -110, 1)),
         ("Don SLUMP s11", "don", dt.POSE_SLUMP, (2, 95, 1)), ("Don BLOCK s11", "don", dt.POSE_BLOCK, (3, 0, 1, 1.5))]
    P = [("Pam stand", "pam", "stand", False), ("Pam READ + form s3/s7", "pam", pt.POSE_READ, True),
         ("Pam PUSH s7", "pam", pt.POSE_PUSH, False), ("Pam TUG s9", "pam", pt.POSE_TUG, False),
         ("Pam PRIMP s9 (row pending)", "pam", pt.POSE_PRIMP, False)]
    S = [("Sofia stand", "sofia", "stand", None), ("Sofia aside s3", "sofia", "aside", None),
         ("Sofia correct s8b", "sofia", "correct", None)]
    return D + P + S


def draw_cell(k, who, pose, extra):
    import don_tg as dt
    import pam_tg as pt
    import sofia_tg as st
    x = CW / 2
    if who == "don":
        o = dt.don(k, x, FEET, 1.0, pose, "grin", seed=98, leg=extra)
    elif who == "pam":
        o = pt.pam(k, x, FEET - 40, 1.0, pose, "neutral", seed=96)
        if extra:
            pt.form_held(k, [(hx, hy - 14) for hx, hy in o["hands"]], 1.0, 960)
    else:
        o = st.sofia(k, x, FEET - 40, 1.0, pose, "neutral", look=(0.9, 0), seed=95)
    return o


def render(cellspec, canon):
    import canon_hands as ch
    import hands_lr
    import tg_canon
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, CW, CH)
    c = cairo.Context(s); c.set_source_rgb(0.93, 0.89, 0.82); c.paint()
    k = Ctx(c, 0)
    label, who, pose, extra = cellspec
    head = None
    if canon:
        tg_canon.enable()
        hands_lr.reset_log(); hands_lr.frame(cut=True)
        arms0 = len(hands_lr.ARMS)
    try:
        o = draw_cell(k, who, pose, extra)
        head = o["head"]
        faults = []
        if canon:
            faults = [f[2] for f in hands_lr.check()] + [f[1] for f in hands_lr.check_arms(hands_lr.ARMS[arms0:])]
    finally:
        if canon:
            tg_canon.disable()
    return s, head, faults


def allow_on_body(cellspec, faults):
    """A FOLD on an arm recorded in tg_canon.EXCEPT (a hand on the character's own body) is allowed, with its reason;
    every other fault stays."""
    import re
    import tg_canon
    name = "POSE_" + cellspec[0].split()[1]
    pose = cellspec[2]
    if not isinstance(pose, str):
        pose = tg_canon.REMAP_SEEN.get(tg_canon._key(pose), pose)     # the pose as drawn (v5 re-aims some)
    if isinstance(pose, str):
        return faults, []
    excepted = {}
    for side in (0, 1):
        why = tg_canon.EXCEPT.get((name, side))
        if why:
            excepted[round(tg_canon._inner(pose[2 * side + 1]))] = why
    keep, allowed = [], []
    for f in faults:
        m = re.match(r"FOLD: elbow inner angle (\d+)", f)
        if m and int(m.group(1)) in excepted:
            allowed.append("%s (inner %s)" % (excepted[int(m.group(1))], m.group(1)))
        else:
            keep.append(f)
    return keep, allowed


def picture_gate(cellspec, head):
    import canon_picture as cp
    import tg_canon

    def draw(k):                                    # the canon is set up before canon_picture flags its drawers
        k.c.set_source_rgb(0.93, 0.89, 0.82); k.c.paint()
        draw_cell(k, cellspec[1], cellspec[2], cellspec[3])
    tg_canon.enable()
    try:
        return cp.check(draw, (CW, CH), [(head[0], head[1], 50)], 18)
    finally:
        tg_canon.disable()


def main():
    os.makedirs(OUT, exist_ok=True)
    cs = cells()
    cols = 2
    pad, lab = 12, 26
    cellw = CW * 2 + CW + 3 * pad                 # v4, v5 at full size, then v4+v5 at half size side by side
    W = cols * cellw + pad
    rows = (len(cs) + cols - 1) // cols
    Hh = rows * (CH + lab + pad) + pad + 40
    sheet = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, Hh)
    c = cairo.Context(sheet); c.set_source_rgb(1, 1, 1); c.paint()
    kit.text(Ctx(c, 0), "Raises for Everyone v5 - rigs on the canon hands (edition 2026-12-11b): left v4, right v5, then both at feed size",
             W / 2, 26, 18, (0, 0, 0), font="Inter", bold=True)
    report = []
    for i, cs_ in enumerate(cs):
        r, q = divmod(i, cols)
        ox, oy = pad + q * cellw, 40 + pad + r * (CH + lab + pad)
        a, _, _ = render(cs_, False)
        b, head, faults = render(cs_, True)
        pf = picture_gate(cs_, head)
        faults, allowed = allow_on_body(cs_, faults)
        bad = faults + ["PICTURE " + str(p) for p in pf]
        for why in allowed:
            print("  allowed (tg_canon.EXCEPT): %s: %s" % (cs_[0], why))
        report.append((cs_[0], bad))
        kit.text(Ctx(c, 0), cs_[0] + ("   OK" if not bad else "   %d fault(s)" % len(bad)), ox + cellw / 2, oy + 16, 15,
                 (0.1, 0.5, 0.2) if not bad else (0.8, 0.1, 0.1), font="Inter", bold=True)
        for j, src in enumerate((a, b)):
            c.save(); c.translate(ox + j * (CW + pad), oy + lab); c.set_source_surface(src, 0, 0); c.paint(); c.restore()
        for j, src in enumerate((a, b)):
            c.save(); c.translate(ox + 2 * (CW + pad) + j * CW / 2, oy + lab + CH / 4); c.scale(0.5, 0.5)
            c.set_source_surface(src, 0, 0); c.paint(); c.restore()
    p = os.path.join(OUT, "tg5_rigs_sheet.png")
    sheet.write_to_png(p)
    for name, bad in report:
        print(("OK    " if not bad else "FAULT ") + name + ("" if not bad else ": " + "; ".join(map(str, bad))))
    print("wrote", p)


if __name__ == "__main__":
    main()
