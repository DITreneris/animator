"""DADDY'S HOME loop 1 in the canon office (plan: ../daddys-home/daddys-home-loop1-office-plan-v1.md, step 1).

The room is the Blueprint (uptimez the-blueprint/set-16x9.md, bp_set.py) through pt_room.room, as Approved. (E16,
rv_set_bp) does: nothing of it moves. Two props stand on E16's marks: the throne and the coffee machine. Not here: the
tape (E14), the REVIEW ticket (E15), Father's chair (E16). Day.
  CAMS   setup -> ((cx, cy, zoom), shots, what); frames chosen so every sign is whole or out (signs_cut checks it)
  room(k, setup, behind, front, machine, throne)   the room under a setup with callables in its planes
  python3 dh_office.py OUT_DIR   -> each setup's empty still, 1080x1920"""
import os
import sys

import cairo

import bp_set as bs
import dh_props as dp
import pt_room as R
from kit import Ctx

FRONT = 500
THRONE = (430, 478, 0.60)
MACHINE = (806, bs.TOP_FRONT - 8, 0.62)
SIGNS = {"logo": (330, 17, 493, 59), "portrait": (452, 79, 549, 197), "price tag": (370, 253, 426, 286), "crown": (392, 206, 468, 240),
         "FILES": (537, 307, 598, 407), "ARCHIVE": (536, 425, 584, 445), "CEO plate": (877, 162, 944, 197), "machine": (768, 226, 845, 331)}
CAMS = {
    "A": ((467, 438.5, 2.04), "0.2a-0.2c, SIT"), "B": ((484, 411.5, 2.30), "0.4, 0.5b, 0.6, 0.7b"),
    "C": ((160, 352, 1.95), "5.1"), "C2": ((266, 396, 4.30), "6.2"), "C3": ((230, 400, 3.00), "7.3b"),
    "D": ((466, 449, 1.95), "5.2"), "D2": ((438, 362, 3.00), "5.3, 6.3"),
    "E": ((757, 326, 2.30), "5.4, 5.4''"), "E2": ((815, 352, 3.20), "7.2a, 7.2a', 7.2a''"), "E3": ((756, 316, 2.60), "7.8"),
    "F0": ((417, 389, 1.49), "6.1, 6.1'"), "F": ((379, 465, 1.80), "6.1''"), "F2": ((358, 402, 2.40), "6.4"),
    "G": ((803, 345, 1.85), "7.1a, 7.1c, 7.4, 7.6"), "H": ((524, 384, 1.55), "7.1a', 7.2b"),
    "I": ((484, 411.5, 2.30), "7.3, 7.5, 7.7"), "J": ((457, 457.3, 1.88), "8.2, 8.2', 8.2'', 8.2'''"),
}


def signs_cut(name):
    """signs the frame's edge cuts: a sign is whole in the frame or out of it"""
    cx, cy, z = CAMS[name][0]; x0, y0, x1, y1 = cx - 270 / z, cy - 480 / z, cx + 270 / z, cy + 480 / z
    bad = []
    for s, (a, b, c, d) in SIGNS.items():
        out = c <= x0 or a >= x1 or d <= y0 or b >= y1
        if not out and not (a >= x0 and c <= x1 and b >= y0 and d <= y1):
            bad.append(s)
    return bad


def room(k, name, behind=(), front=(), machine="broken", throne=True, t=0.4, over=()):
    c = k.c; c.save(); R.view(c, *CAMS[name][0])

    def seat(k_):
        R.contact(k_, THRONE[0], THRONE[1], 60)
        keep = dp.TAG_FONT[0]; dp.TAG_FONT[0] = 19          # CANON.md, Props: the price inside its gold rule (from E15)
        try:
            dp.ceo_chair(k_, *THRONE)
        finally:
            dp.TAG_FONT[0] = keep
    R.room(k, behind=list(behind), on_desk=[lambda k_: dp.coffee_machine(k_, *MACHINE, state=machine, t=t)],
           front=([seat] if throne else []) + list(front), chairs=(True, True))
    for fn in over:
        fn(k)
    c.restore()


def still(name, path, hi=2, **kw):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, 540 * hi, 960 * hi); c = cairo.Context(s); c.scale(hi, hi)
    room(Ctx(c, 0), name, **kw); s.write_to_png(path)


if __name__ == "__main__":
    import dh_film_v11 as fv
    fv.setup()
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    assert "FILES" in [s for n in ("X",) for s in (CAMS.update(X=((450, 396, 2.5), "plant")) or signs_cut("X"))]; CAMS.pop("X")   # the check bites
    for n in CAMS:
        still(n, "%s/%s.png" % (out, n), machine="ok" if n in ("E3", "A", "B", "I", "J") else "broken"); print(n, CAMS[n][0], "cut:", signs_cut(n), flush=True)
    still("E2", out + "/E2_ok.png", machine="ok")
