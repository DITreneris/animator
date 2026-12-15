"""Approved. (E16): board v4, the coarse hands list (15 Dec): canon_picture.check on every still (the cast as drawn
under the shot's camera), the flagged picture saved for each shot that fails.

  python3 rv_board4_handlist.py  ->  /tmp/hl_<sid>.png (flag pictures), the list on stdout
"""
import cairo

import rv_board4_all as ALL
import rv_board4_act1 as A1
import rv_set_bp as S
import canon_picture as cp
import canon_hands as ch
import kit


def heads_of(sp):
    k = kit.Ctx(cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960)), 0)
    cam = sp["cam"]
    k.c.save(); S.R.view(k.c, *cam); S.PROPS_STATE.update(sp["state"])
    try:
        h = sp["draw"](k) or {}
    finally:
        k.c.restore()
    out = []
    for v in h.values():
        x, y = v[0], v[1]
        out.append((270 + (x - cam[0]) * cam[2], 480 + (y - cam[1]) * cam[2], 50 * 0.56 * cam[2]))
    return out


def run(sid):
    sp = A1.SHOTS[sid]()
    if "file" in sp:
        return None
    cam = sp["cam"]
    heads = heads_of(sp)

    def draw(k):
        k.c.save(); S.R.view(k.c, *cam); S.PROPS_STATE.update(sp["state"])
        with ch.people():
            sp["draw"](k)
        k.c.restore()
    return cp.check(draw, (540, 960), heads, 17 * 0.56 * cam[2], save="/tmp/hl_%s.png" % sid)


if __name__ == "__main__":
    import rv_board4_act6 as A6
    A1.SHOTS["6.2"] = A6.SHOTS["6.2"]
    for row in ALL.ORDER:
        for sid in row:
            try:
                f = run(sid)
            except Exception as e:
                f = ["ERROR %r" % e]
            if f is None:
                print(sid, "file (K2 v7, checked when locked)"); continue
            print(sid, "PASS" if not f else "; ".join(f), flush=True)
