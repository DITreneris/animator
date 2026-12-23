"""Season 2 CEO office (office_s2_v2, V1): Gemini work frame for the cast's hands (Tomas 20 Dec: "client blogos rankos
čia ... ir don ir sophia, reikės čia rankas daryti"). The set and cast exactly as office_s2_v2.render("V1"), pushed in on
the desk (x 0-540, y 380-800 frame units, 3x), the rigs drawn without hands; a guide with one box per person.
Opt-in: office_s2_v2 is unchanged.
  python3 office_hands_s2.py <ruby still png> <out dir>"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
STILL, OUT = sys.argv[1], sys.argv[2]
import office_s2_v2 as O                                   # its import order: rv_poses, split_s2_v1, CE.setup()
import ctm_big_hands as BH
import cairo

X0, Y0, X1, Y1, Z = 0, 380, 540, 800, 3                    # the push-in, frame units, and its scale
W, H = (X1 - X0) * Z, (Y1 - Y0) * Z


# Tomas 20 Dec ("A"): the arms by IK, the canon hands drawn as the guide (a figure is never sent to Gemini without
# hands). The Client and Father cannot reach the desk (reach y 618 / 624, the desk's far edge 652): fingers together
# in front of the waist just above it; Sofía reaches it (673): her hands at its far edge.
IK = [True]
NO_SOFIA = [False]
T_CLIENT = ((268, 606), (288, 606))
T_FATHER = ((96, 612), (108, 612))
T_SOFIA = ((426, 646), (442, 646))


def _install_ik():
    import of_cast as oc
    import dh_cast as dc
    import sofia_ob as so
    import client_ps as cp
    import hands_lr
    from cand_bc import ik
    SP = O.SP

    def client(k, x, f, s, look=(0, -1)):
        hands_lr.figure(); SP.R.contact(k, x, f, 30 * s / 0.52)
        cp.client(k, x, f, s, oc.arms_to(x, f, s, False, T_CLIENT), "bored", look=look)
    keep_f = dc.father

    def father(k, x, feet, s=1.0, pose="stand", face="hard", look=(0, 0), seed=1500):
        sy = -300 * 1.12 + 92
        free = {}
        for X, Y in T_FATHER:
            tx, ty = (X - x) / s, (Y - feet) / s
            side = -1 if X < x else 1
            free[side] = ik(side * 40, sy, tx, ty, 48, 48, side)
        return keep_f(k, x, feet, s, tuple(list(free[-1]) + list(free[1])), face, look, seed)

    def sofia(k, x, f, s, face="knowing", look=(0, -1)):
        if NO_SOFIA[0]:
            return None
        so.CANON[0] = True
        SP.R.contact(k, x, f, 28 * s / 0.47)
        so.POSES["desk"] = so._ik(-1, (T_SOFIA[0][0] - x) / s, (T_SOFIA[0][1] - f) / s) + \
            so._ik(1, (T_SOFIA[1][0] - x) / s, (T_SOFIA[1][1] - f) / s)
        so.sofia(k, x, f, s, "desk", face, look)
    keep = (SP.client, dc.father, SP.sofia)
    SP.client, dc.father, SP.sofia = client, father, sofia
    return lambda: (setattr(SP, "client", keep[0]), setattr(dc, "father", keep[1]), setattr(SP, "sofia", keep[2]))


def work():
    keep = O.cairo.ImageSurface
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)

    class _S:                                              # render() makes its own 1080x1920 surface: hand it ours
        FORMAT_RGB24 = cairo.FORMAT_RGB24

        @staticmethod
        def ImageSurface(fmt, w, h):
            return surf
    real_ctx = cairo.Context

    def ctx(s):
        c = real_ctx(s); c.translate(-X0 * Z, -Y0 * Z); c.scale(Z / 2, Z / 2)
        return c
    O.cairo = type("C", (), {"ImageSurface": staticmethod(lambda f, w, h: surf), "FORMAT_RGB24": cairo.FORMAT_RGB24,
                             "Context": staticmethod(ctx)})
    try:
        undo = _install_ik() if IK[0] else None
        try:
            ctx_ = __import__("contextlib").nullcontext() if IK[0] else BH.no_hands()
            with ctx_:
                try:
                    O.render("V1")
                except TypeError:                          # its return reads a 1080x1920 buffer; ours is drawn already
                    pass
        finally:
            if undo:
                undo()
    finally:
        O.cairo = cairo
    surf.flush()
    return surf


BOXES = {"father": (102, "FATHER"), "client": (278, "CLIENT"), "sofia": (434, "SOFIA")}


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    s = work()
    p = os.path.join(OUT, "office_hands_work_ik.png" if IK[0] else "office_hands_work.png"); s.write_to_png(p)
    if IK[0]:
        print("wrote", p); sys.exit(0)
    g = cairo.ImageSurface.create_from_png(p); gc = cairo.Context(g)
    gc.set_source_rgba(0.1, 0.9, 0.3, 0.9); gc.set_line_width(6); gc.set_dash([20, 12])
    for x, name in BOXES.values():
        bx, by = (x - 62 - X0) * Z, (636 - Y0) * Z
        gc.rectangle(bx, by, 124 * Z, 70 * Z); gc.stroke()
    g.write_to_png(os.path.join(OUT, "office_hands_guide.png"))
    print("wrote", OUT, W, H)


# ---- Gemini O3 (20 Dec, Tomas "Taip, good"): the hands painted on the IK work frame with the hand-examples sheet ----
O3 = os.path.join(HERE, "gemini", "office_hands_gemini_O3.png")
O3_BOXES = {"client": (716, 561, 916, 769), "father": (246, 659, 369, 765), "sofia": (1229, 757, 1361, 847)}   # O3 px


def render_gemini(variant="V1"):
    """office_s2_v2.render(variant) with the IK arms and the O3 hands pasted (1080x1920 BGR). Opt-in: a new function;
    office_s2_v2.render is unchanged."""
    import cv2, numpy as np
    undo = _install_ik()
    try:
        img = O.render(variant)
    finally:
        undo()
    o3 = cv2.imread(O3)
    k = 2 / Z                                              # O3 px -> render px; O3's origin is frame (X0, Y0)
    for x0, y0, x1, y1 in O3_BOXES.values():
        patch = o3[y0:y1, x0:x1]
        w, h = round((x1 - x0) * k), round((y1 - y0) * k)
        patch = cv2.resize(patch, (w, h), interpolation=cv2.INTER_AREA)
        dx, dy = round(x0 * k + X0 * 2), round(y0 * k + Y0 * 2)
        a = np.zeros((h, w), np.float32); f = 4
        a[f:-f, f:-f] = 1; a = cv2.GaussianBlur(a, (9, 9), 0)[..., None]
        roi = img[dy:dy + h, dx:dx + w].astype(np.float32)
        img[dy:dy + h, dx:dx + w] = (patch * a + roi * (1 - a)).astype(np.uint8)
    return img


# ---- P4 (Runway pack): the Client fixes the remote with a screwdriver, a close insert on the CEO desk ----
# Reach (above): his hands stop at y 618, so he holds the remote up in front of his belly, just above the desk edge.
P4_BOX = (188, 395, 368, 715, 6.0)                         # x0, y0, x1, y1 (frame units), scale -> 1080 x 1920
P4_HANDS = ((250, 598), (304, 604))                        # his right hand (screen left) the screwdriver, left the remote
REMOTE = (300, 598, -0.15)                                 # centre and angle: lying across his left hand, back up


def p4_props(k):
    """the remote, back open (battery lid off), and the screwdriver in his right hand, its tip in the remote's screw"""
    import kit
    c = k.c
    x, y, a = REMOTE
    c.save(); c.translate(x, y); c.rotate(a); c.scale(1.25, 1.25)
    kit.cut(k, [(-24, -6), (24, -6), (24, 6), (-24, 6)], (0.13, 0.14, 0.17), shadow=False, lw=1.4)
    kit.cut(k, [(-6, -4), (16, -4), (16, 4), (-6, 4)], (0.30, 0.31, 0.35), shadow=False, lw=1.0)      # the open bay
    for bx in (-1, 7):
        kit.cut(k, [(bx, -2.6), (bx + 7, -2.6), (bx + 7, 2.6), (bx, 2.6)], (0.82, 0.62, 0.20), shadow=False, lw=0.7)
    c.set_source_rgb(0.25, 0.75, 0.35); c.arc(-17, 0, 2.6, 0, 6.3); c.fill()                         # its green button
    c.restore()
    hx, hy = P4_HANDS[0]
    tip = (x - 12, y - 2)
    c.save(); c.set_line_cap(1)
    c.set_source_rgb(0.15, 0.13, 0.13); c.set_line_width(2.6); c.move_to(hx + 4, hy - 3); c.line_to(*tip); c.stroke()
    c.set_source_rgb(0.78, 0.80, 0.84); c.set_line_width(1.4); c.move_to(hx + 4, hy - 3); c.line_to(*tip); c.stroke()
    c.restore()
    kit.cut(k, [(hx - 10, hy - 2), (hx + 2, hy - 7), (hx + 5, hy - 1), (hx - 7, hy + 4)], (0.85, 0.20, 0.15), shadow=False, lw=1.2)


def p4_work(out_png):
    global X0, Y0, X1, Y1, Z, W, H, T_CLIENT
    keep = (X0, Y0, X1, Y1, Z, W, H, T_CLIENT)
    X0, Y0, X1, Y1, Z = P4_BOX
    W, H = round((X1 - X0) * Z), round((Y1 - Y0) * Z)
    T_CLIENT = P4_HANDS
    NO_SOFIA[0] = True                                     # Tomas 20 Dec: "šitame kadre Sofía nereikalinga"
    try:
        s = work()
        c = cairo.Context(s); c.translate(-X0 * Z, -Y0 * Z); c.scale(Z, Z)
        import kit
        p4_props(kit.Ctx(c, 0))
        s.flush(); s.write_to_png(out_png)
    finally:
        X0, Y0, X1, Y1, Z, W, H, T_CLIENT = keep
        NO_SOFIA[0] = False
    return out_png
