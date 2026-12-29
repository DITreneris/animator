"""PICK A SIDE v9: every hand of the film looked at one by one (Tomas, 28 Dec: "visas rankas dar karta ziuri, kiekviena ranka").
Each from its canon row; install() last (ps_frame calls it)."""
import math
import os
import cv2
import numpy as np
import cairo
LIB = os.path.join(os.environ.get("UPTIMEZ_LIB", "/home/claude/uptimez/the-blueprint/rough_work/pic_hands"), "")
GRD = (140, 176, 230); N = 4
PINCH = dict(q=0.27, wrist=(133, 204), tip=(216, 110))        # Sofia library v3, 235: thumb and finger round a small thing (his nose), the rest curled


def build(out):
    a = cv2.imread(os.path.join(LIB, "sofia_gemini/library_v3/hands/cut/235.png"), -1); v = a[..., :3].astype(int); B, G, R = v[..., 0], v[..., 1], v[..., 2]
    skin = (B > 105) & (R > 215) & (G > 150) & (G < 215) & (R - B > 60); nail = (R > 150) & (G < 80); sk = ((skin | nail) & (a[..., 3] > 200)).astype(np.uint8); sk[210:] = 0
    n, lb, st, _ = cv2.connectedComponentsWithStats(sk); sk = np.isin(lb, [i for i in range(1, n) if st[i, 4] > 40]).astype(np.uint8)
    body = cv2.morphologyEx(sk, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))); gap = np.zeros_like(body); cv2.fillPoly(gap, [np.array([(168, 95), (206, 103), (240, 96), (240, 132), (206, 122), (184, 128)])], 1)
    m = cv2.dilate(body, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 11))); m[(gap > 0) & (cv2.dilate(sk, np.ones((9, 9), np.uint8)) == 0)] = 0; m[210:] = 0
    im = np.full(v.shape, (24, 30, 38), np.float32); im[sk > 0] = GRD; m, im = m[:, ::-1], im[:, ::-1]
    up = lambda z, r: cv2.GaussianBlur(cv2.resize(z.astype(np.float32), None, fx=N, fy=N, interpolation=cv2.INTER_CUBIC), (0, 0), r * N)
    cv2.imwrite(os.path.join(out, "g_pinch.png"), np.dstack([up(im, 0.45), np.clip((up(m, 0.7) - 0.5) * 6 + 0.5, 0, 1) * 255]).clip(0, 255).astype(np.uint8))


PH57 = (0.43, (85, 300))                                    # 5.7: how big, and the picture's point at the frame's corner


CUFF_AT = [0.10]


def install():
    import kit, hands_ps as hp, ps_gem_hands as PG, ps_scenes as ps, ps_film as pf, ps_film_end as fe, ps_cast_canon as CC, dh_gem_hands as GH, dh_cast as dc, don_ps as dp, pm_ps, ps_set as pss, robot_ps as rp
    SID = PG.SID; d0 = hp.draw

    def draw(k, g, hx, hy, w, skin, d, arm):                   # 4.3: his nose between thumb and finger
        if g != "pinch" and SID[0] == "4.3" and PG.WHO.get(tuple(round(v, 2) for v in skin)) == "guard":      # v20: his hand at his side: out of the cuff, nothing above it
            L_ = math.hypot(*d); ux, uy = d[0] / L_, d[1] / L_; c = k.c; c.save(); c.new_path(); [c.line_to(hx + p * ux * w - r * uy * w, hy + p * uy * w + r * ux * w) for p, r in ((0, -4), (6, -4), (6, 4), (0, 4))]; c.close_path(); c.clip()
            try:
                return d0(k, g, hx, hy, w, skin, d, arm)
            finally:
                c.restore()
        if g != "pinch" or SID[0] != "4.3":
            return d0(k, g, hx, hy, w, skin, d, arm)
        q, (wx, wy), (tx, ty) = PINCH["q"] * w / 29.4, PINCH["wrist"], PINCH["tip"]; c = k.c
        X, Y = hx + d[0] * 0.80 * w, hy + d[1] * 0.80 * w; a = math.atan2(d[1], d[0]) - math.atan2(ty - wy, -(tx - wx))
        L_ = math.hypot(*d); ux, uy = d[0] / L_, d[1] / L_; bx, by = hx - CUFF_AT[0] * w * ux, hy - CUFF_AT[0] * w * uy      # v20: nothing of the wrist under the cuff, over the sleeve
        c.save(); c.new_path(); [c.line_to(bx + p * ux * w - r * uy * w, by + p * uy * w + r * ux * w) for p, r in ((0, -4), (6, -4), (6, 4), (0, 4))]; c.close_path(); c.clip()
        c.translate(X, Y); c.rotate(a); c.scale(q / N, q / N); c.translate(-(300 - tx) * N, -ty * N); c.set_source_surface(PG.png(os.path.join(PG.OUT, "g_pinch.png")), 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()
    hp.draw = draw
    lay0 = GH.lay

    def lay(k, who, n, hx, hy, w, d, arm):                     # 5.1: the knocking arm seen: the elbow down at his side, the sleeve and cuff up to the fist
        if who == "guard" and n == "barfist" and SID[0] == "5.1":
            c = k.c; x, y = hx, hy - 0.85 * w; c.save(); c.set_line_join(1)
            for p, col in (([(x - 25, y + 30), (x + 25, y + 30), (x + 31, y + 122), (x + 16, y + 144), (x - 40, y + 138), (x - 44, y + 100)], (0.09, 0.09, 0.11)), ([(x - 23, y + 14), (x + 23, y + 14), (x + 25, y + 32), (x - 25, y + 32)], (0.97, 0.96, 0.93))):
                c.new_path(); [c.line_to(*q) for q in p]; c.close_path(); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*kit.INK); c.set_line_width(2.4); c.stroke()
            c.restore()
        return lay0(k, who, n, hx, hy, w, d, arm)
    GH.lay = lay
    sof0 = ps.sofia

    def sofia(k, where, pose="stand", *a, **kw):               # 1.4, 2.1: her arm down (library D, row 1, cell 1), off Mom's hand
        return sof0(k, where, "stand" if SID[0] in ("1.4", "2.1") and pose == "hip_out" else pose, *a, **kw)
    ps.sofia = sofia
    don0 = ps.don; TH, ST = dp.POSES["thumbs"], dp.POSES["stand"]

    def don(k, at, pose="stand", *a, **kw):                    # 3.1: one thumb up, as in the photo right after it; the other arm at his side
        if SID[0] == "3.1":
            p = TH if pose == "thumbs" else pose if isinstance(pose, tuple) else dp.POSES.get(pose, ST); pose = (p[0], p[1], ST[2], ST[3])
        if SID[0] == "2.11" and pose == "bump":                # his arm flies up over his own head, not onto the robot's
            pose = BUMP
        if SID[0] == "2.2" and pose == "push":                 # his free arm down, not out of the frame
            p = dp.POSES["push"]; pose = (-8, 0, p[2], p[3]); PG.FORCE[("2.2", "don", "relax", 1)] = "open_"
        elif SID[0] == "2.2":
            PG.FORCE.pop(("2.2", "don", "relax", 1), None)
        if SID[0] == "3.4" and isinstance(pose, tuple):        # before it sinks: the forearm upright, the thumb off his headset
            u = (pose[2] - TH[2]) / 38.0; pose = (pose[0], pose[1], TH[2] + 34 * u, TH[3] - 18 * u)
        return don0(k, at, pose, *a, **kw)
    ps.don = don
    PG.FORCE[("3.1", "don", "relax", -1)] = "thumb"
    PG.FORCE.update({("2.11", "don", "relax", -1): "open_", ("2.11", "don", "relax", 1): "open_"})
    back0 = rp.phone_back

    def phone57(k):                                             # 5.7: her phone alone, bigger (Tomas 28 Dec 13:27: a mug hung in the air beside it)
        k.c.set_source_rgb(0.55, 0.48, 0.40); k.c.paint()
        PG.paste(k.c, os.path.join(PG.OUT, "pam_phone_cu.png"), 0, 0, PH57[0], 0.0, PH57[1])
    pf.BOARD["5.7"]["draw"] = phone57
    c14 = ps.cast_14

    def cast_14(k):                                            # 1.4: before the cut in, the three stand clear of the roll as it comes up
        ps.TRIO_DX_14[0] = 62 if ps.FACES_14[0] is None else 0
        try:
            return c14(k)
        finally:
            ps.TRIO_DX_14[0] = 0
    ps.cast_14 = cast_14
    import ps_motion as pmo; h2 = pmo.h2_state

    def h2_state(t):                                           # 2.11: the robot rolls back off the bump, clear of his flying hand
        s = h2(t); return dict(s, rx=s["rx"] - 26) if s["phase"] == "bump" else s
    pmo.h2_state = h2_state
    ddon = dp.don; ps.JUMP_61B[0] = False

    def big_don(k, x, feet, s, pose="stand", *a, **kw):        # 6.1b: the shock's arms: the left one bent up at the elbow, its hand in the frame
        for i in (-1, 1):
            if SID[0] == "6.1b" and s > 1.4 and pose == "balance":
                PG.FORCE[("6.1b", "don", "relax", i)] = "open_"
            else:
                PG.FORCE.pop(("6.1b", "don", "relax", i), None)
        return ddon(k, x, feet, s, SHOCK if SID[0] == "6.1b" and s > 1.4 and pose == "balance" else pose, *a, **kw)
    dp.don = big_don
    import ps_motion; ps_motion.RIP_LINES[0] = False
    pss.SPIN_ARCS[:] = [(-0.42, -0.10), (-0.36, -0.04), (-0.30, 0.02)]      # 2.2: the spin's strokes on the far side, none across his hand


SHOCK = (-16, -116, 58, 10)
BUMP = (-160, -6, 40, -30)

if __name__ == "__main__":
    import ps_gem_hands as PG
    build(PG.OUT)
