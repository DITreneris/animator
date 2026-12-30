"""PICK A SIDE: Sofia's, Pam's and the robot's hands from the canon (uptimez pic_hands). Tomas, 28 Dec: the coded balls are not painted
over, they are gone; then one whole hand for each wrist. After ps_don_canon.install()."""
import json, math, os
import cv2, cairo
import numpy as np
import ps_gem_hands as PG, dh_gem_hands as GH, hands_ps as hp, kit

LIB = os.environ.get("UPTIMEZ_LIB", "/home/claude/uptimez/the-blueprint/rough_work/pic_hands"); U = 8; INKB = (22, 28, 40)
SOF, PAM, GRD, NAIL = (133, 171, 222), (171, 219, 255), (140, 176, 230), (38, 30, 214)
# name: sheet, window (y0, y1, x0, x1), skin, the paint's px a rig unit, wrist, the way the forearm runs, threshold, notch
CUT = {"s_hang_L": ("sofia_gemini/sofia_hands_cut.png", (1540, 1738, 262, 384), SOF, 4.0, (330.5, 1580), (0.03, 1.0), 120, 5),
       "s_hip_L": ("sofia_gemini/library_v1/sofia_library_D_basic.png", (226, 272, 1020, 1080), SOF, 1.2275, (1035, 238), (0.527, 0.85), 150, 3),
       "s_hold": ("sofia_gemini/library_v1/sofia_library_A_phone_docs.png", (796, 836, 1130, 1190), SOF, 1.13, (1141, 818), (1.0, -0.12), 150, 2),       # an envelope: the thumb over its face
       "s_reach": ("sofia_gemini/library_v1/sofia_library_A_phone_docs.png", (1072, 1128, 840, 900), SOF, 1.13, (850, 1115), (1.0, -0.12), 150, 2)}      # the two fingers open round a card
CUT["p_hang_L"] = ("pam_gemini/library_v1/pam_library_D_basic.png", (244, 308, 66, 100), PAM, 1.25, (88.5, 257), (-0.02, 1.0), 214, 7)      # the canon's "both hands hanging relaxed"
SIP = [0.0]                                                 # opt-in (1.3): radians her whole mug arm is raised about the shoulder: the sip
CUT["p_mug"] = ("pam_gemini/library_v1/pam_library_D_basic.png", (1106, 1160, 406, 466), PAM, 1.25, (419, 1144), (0.93, -0.36), 170, 2)
CUT["g_open"] = ("big_men_gemini/library_v1/guard_library_D_basic.png", (512, 572, 1178, 1254), GRD, 1.0, (1186, 544), (1.0, 0.06), 150, 2)      # row 2, cell 4: the open hand held out
CUT["f_phone"] = ("father_gemini/library_v1/father_library_A_business.png", (524, 612, 1064, 1168), GRD, 1.35, (1158, 588), (-0.96, -0.28), 170, 2)      # row 2, cell 4: a big man's phone at his chest (his ring off)
# the robot's gripper (robot_library_D_basic, arms out): its outline traced off the sheet, the forearm running along +x, arm 12 wide
JAW = [[(0, -6.2), (12.0, -21.8), (30.2, -19.0), (32.8, -14.4), (16.4, -10.0), (13.0, -2.3), (2.6, 0)], [(2.6, 0), (13.0, -2.3), (19.3, 2.9), (34.5, -0.5), (37.0, 3.8), (19.0, 15.9), (3.1, 7.2)]]
B = {}
W = []


def build():
    for n, (f, (y0, y1, x0, x1), skin, u, p, d, th, notch) in CUT.items():
        m = cv2.imread(os.path.join(LIB, f), -1)
        if n == "f_phone":
            m[574:604, 1099:1122] = m[570, 1130]
        m = m[y0:y1, x0:x1].astype(np.float32); a = m[..., 3:] / 255 if m.shape[2] == 4 else 1.0; bgr = m[..., :3] * a
        up = lambda z, s: cv2.GaussianBlur(cv2.resize(z, None, fx=U, fy=U, interpolation=cv2.INTER_CUBIC), (0, 0), U * s)
        L = np.where(((bgr[..., 2] - bgr[..., 0] > 25) | False) & (bgr[..., 2] > 120), bgr.max(2), 0); red = np.where((bgr[..., 2] > 130) & (bgr[..., 1] < 0.55 * bgr[..., 2]) & (bgr[..., 2] - bgr[..., 0] > 60), 255.0, 0).astype(np.float32)
        sk = np.clip((up(L.astype(np.float32), 0.5) - th) / 26, 0, 1); b = (sk > 0.5).astype(np.uint8); k, lb, st, _ = cv2.connectedComponentsWithStats(b)
        b = np.isin(lb, 1 + np.nonzero(st[1:, 4] > (0.2 if n == "p_mug" else 0.012) * st[1:, 4].max())[0]).astype(np.uint8); yy, xx = np.mgrid[:b.shape[0], :b.shape[1]]; q = (xx / U + x0 - p[0]) * d[0] + (yy / U + y0 - p[1]) * d[1]
        w = u * 1.9 / 1.0; b[q < -4 * u] = 0; r = int(notch * U) | 1; el = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (r, r))
        c = cv2.morphologyEx(cv2.copyMakeBorder(b, r, r, r, r, cv2.BORDER_CONSTANT), cv2.MORPH_CLOSE, el)[r:-r, r:-r]; D = cv2.GaussianBlur(cv2.distanceTransform(1 - c, cv2.DIST_L2, 5), (0, 0), U * 0.5)
        A = np.clip(w * U - D, 0, 1) * np.clip(q / 2 + 0.5, 0, 1); rd = np.clip((up(red, 0.5) - 110) / 40, 0, 1)[..., None]; sk = (sk * cv2.dilate(b, np.ones((9, 9), np.uint8)))[..., None]      # the wrist's end left open: it runs into her bare forearm
        o = (np.array(skin) * (1 - rd) + np.array(NAIL) * rd) * sk + np.array(INKB) * (1 - sk); cv2.imwrite(os.path.join(PG.OUT, n + ".png"), np.dstack([o, A * 255]).round().clip(0, 255).astype(np.uint8))
        print(n, o.shape)


def put(k, n, x, y, ang, flip=False, size=1.0):
    """a canon hand on a wrist (x, y), the forearm running at ang; user units = the rig's"""
    f, (y0, y1, x0, x1), skin, u, p, d, *_ = CUT[n]; c = k.c; q = size / (u * U); c.save(); c.translate(x, y); c.rotate(ang); c.scale(q, -q if flip else q); c.rotate(-math.atan2(d[1], d[0])); c.translate(-(p[0] - x0) * U, -(p[1] - y0) * U)
    c.set_source_surface(PG.png(os.path.join(PG.OUT, n + ".png")), 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()


GRIP_IN = [0.50]                                             # 3.1: the phone's edge inside the claw, not beside it
ARM_53, END_53, DX_53 = (-44, -88), (-26, -104), [-7]                                    # 5.3: how far the paper follows her forearm; her own step


def install():
    import sofia_ps as sp, ps_holds
    sf = sp.sbc.sf; sf.NO_BALL[0] = True; arm0 = sf._arm

    sp.sbc.POSES.setdefault("hip_out", (-58, 118, 8, 0))
    for P in (sp.sbc.POSES, getattr(sp.ss, "POSES", {})):       # her fist on her hip: the angles measured off library D, row 1, cell 4
        for q in ("hip", "hip_out"):
            if q in P:
                P[q] = (-62, 94) + tuple(P[q][2:])

    def _arm(k, sx, sy, a1, a2, seed, ln=48, w=17):
        if PG.SID[0] in ("6.1", "6.1b") and not left0(sx) and a2 < -60:
            k.c.push_group(); r = arm0(k, sx, sy, a1, a2, seed, ln=ln, w=w); k.c.pop_group(); return r      # the painted arm with the card is there: the rig's own off
        if PG.SID[0] == "5.5" and sx < 0:
            a1, a2 = -12, 4                                    # one hand holds the card, the other hangs (it was a fist at her throat)
        hx, hy = arm0(k, sx, sy, a1, a2, seed, ln=ln, w=w); t = math.radians(a1 + a2); a = math.atan2(math.cos(t), math.sin(t)); left = sx < 0
        if PG.SID[0] == "5.3" and left and 1.25 <= PG.T[0] < 1.80 and math.cos(t) > 0.05:
            W[:] = [None]                                      # her arm still down: the hanging hand, nothing laid on the card
        elif PG.SID[0] == "5.5" and not left or PG.SID[0] == "5.3" and left and 1.25 <= PG.T[0] < 2.45:
            W[:] = [k.c.get_matrix(), hx, hy, a, w]; return hx, hy        # the hand that takes or holds the card is laid on the card itself
        c = k.c; c.save(); c.translate(hx, hy); c.rotate(a); c.rectangle(-3, -w / 2 + 1.0, 5, w - 2.0); c.set_source_rgb(*[v / 255 for v in SOF[::-1]]); c.fill(); c.restore()
        hip = left and abs(a2) > 90; put(k, "s_hip_L" if hip else "s_hang_L", hx, hy, a, flip=not left, size=1.0 if hip else w / 17.0 * 0.96); return hx, hy
    sf._arm = _arm
    d0 = hp.draw

    def draw(k, g, hx, hy, w, skin, d, arm):
        if PG.WHO.get(tuple(round(v, 2) for v in skin)) != "sofia" or g not in ("grab", "palm") or not W:
            return d0(k, g, hx, hy, w, skin, d, arm)
        if W[0] is None:
            return None
        c = k.c; m, x, y, a, wd = W; c.save(); c.set_matrix(m); c.save(); c.translate(x, y); c.rotate(a); c.rectangle(-3, -wd / 2 + 1.0, 5, wd - 2.0); c.set_source_rgb(*[v / 255 for v in SOF[::-1]]); c.fill(); c.restore()
        c.restore(); return ps_holds.card(k, PG, sp, None, W, 1.0)      # reaching, taking, holding: one hand, her four whole fingers (ps_holds)
    hp.draw = draw

    import ps_scenes as ps, ps_film_end as fe
    import ps_film as pf
    pf.SLAP_21B[:] = [-2.6, -2.1, -1.6]
    fe.LEG_55B[0] = True
    e = fe.e; e.C53_DX[0] = 57; e.SOF_53["C"] = ARM_53; fe.END_53C[0] = END_53; sof0, card0, cv0 = ps.sofia, e._card_at, sp.cv_coo

    def sofia(k, where, pose="stand", *a, **kw):                # 5.3: a hand's length off the card, the thumb clear of her name
        return sof0(k, (where[0] + DX_53[0], where[1]) if pose == "_take53a" else where, pose, *a, **kw)

    def _card_at(k, cx, cy, ang, s=1.0):                        # hers: it goes with her hand, held by the same edge to the end
        if s >= 1.0:
            return card0(k, cx, cy - 7, 0.05, s)               # in his hand
        if W and W[0] is not None:
            return ps_holds.card(k, PG, sp, lambda X, Y, z, d: card0(k, X, Y, d, z), W, 1.0)
        return card0(k, cx, cy, ang, s)

    def cv_coo(k, x, y, s=1.0, *a, **kw):
        if PG.SID[0] == "5.5" and W and W[0] is not None:       # the card goes with the hand that holds it (ps_holds: her whole hand 243)
            return ps_holds.card(k, PG, sp, lambda X, Y, z, d: sp.invite_card(k, X, Y, z, d), W, s)
        return cv0(k, x, y, s, *a, **kw)
    ps.sofia, e._card_at, sp.cv_coo = sofia, _card_at, cv_coo

    # --- Pam: the hanging hand and the fist round the mug's handle, both on the end of her sleeve ---
    import pm_ps, robot_ps as rp, ps_motion as pm, ps_set as pss
    lay0, hand0, F = GH.lay, hp.hand, []

    def hand(k, hx, hy, w, skin, seed, d, side):
        F[:] = [k.c.get_matrix(), hx, hy, d]; return hand0(k, hx, hy, w, skin, seed, d, side)
    hp.hand = hand

    def lay(k, who, n, hx, hy, w, d, arm):
        if who != "pam" or n not in ("rest", "mughand") or PG.SID[0] == "5.6":
            return lay0(k, who, n, hx, hy, w, d, arm)
        if F:
            hx, hy, d = F[1] - BACK[0] * F[3][0], F[2] - BACK[0] * F[3][1], F[3]      # on the sleeve's end, along her forearm
        if n == "rest":
            return put(k, "p_hang_L", hx, hy, math.atan2(d[1], d[0]), flip=arm > 0, size=PS[0])
        L_ = math.hypot(*d); up = min(max(math.degrees(math.asin(-d[1] / L_)), 0.0), 28.0); g = math.radians(180 + up)      # the fist stays upright, bent at the wrist if need be
        c = k.c; c.new_path(); c.arc(hx - 1.5 * d[0], hy - 1.5 * d[1], 7.0, 0, 2 * math.pi); c.set_source_rgb(*kit.INK); c.set_line_width(3.6); c.stroke_preserve(); c.set_source_rgb(*[v / 255 for v in PAM[::-1]]); c.fill()
        H[:] = [c.get_matrix(), hx + 21 * math.cos(g), hy + 21 * math.sin(g)]
        return put(k, "p_mug", hx, hy, g, flip=True, size=PS[0])
    GH.lay = lay
    pam0, UP = pm_ps.pam, []

    def pam(k, x, feet, s=0.54, pose="stand", *a, **kw):        # with her mug: library D, row 4, cell 2, the whole arm as it is there
        if not str(pose).startswith(("cup_", "half_salute")) or PG.SID[0] in ("6.1", "6.1b"):
            return pam0(k, x, feet, s, pose, *a, **kw)
        keep = kit.ARM_FN[0]

        def arm(k, sx, sy, a1, a2, col, skin, seed, ln, w):
            if sx < 0:
                hp._N[0] += 1; UP[:] = [k.c.get_matrix(), col]; return (-32.0, -166.0)
            kit.ARM_FN[0] = None
            try:
                return kit.arm(k, sx, sy, a1, a2, col, skin, seed, ln=ln, w=w)
            finally:
                kit.ARM_FN[0] = arm
        kit.ARM_FN[0] = arm; kw["mug"] = False
        try:
            UP[:] = []; o = pam0(k, x, feet, s, "stand", *a, **kw)
        finally:
            kit.ARM_FN[0] = keep
        if UP:                                                 # after her flower: the arm lies over it
            k.c.save(); k.c.set_matrix(UP[0]); sip_arm(k, UP[1], SIP[0] / .88) if SIP[0] > .01 else mug_arm(k, UP[1]); k.c.restore()
        return o
    pm_ps.pam = pam

    def sip_arm(k, col, u):
        """drinking, as Father's sheet C2 (father_library_C_personal.png, row 1 cell 2), mirrored for her arm: the mug upright, its rim at her lips,
        the fist beside it on the handle, the elbow where it hung, out to the side; only the forearm has come up. u: 0 at her chest .. 1 at her lips"""
        c = k.c; m = lambda a, b: a + (b - a) * u; mx, my = m(13.4, 2.0), m(-181.0, -229.5); an = math.radians(m(21, 54)); wx, wy = m(-40.6, -36.0), m(-170.5, -213.0); ex, ey = m(-66, -69), m(-160, -157); ink = lambda f, lw=2.4: (c.set_source_rgb(*f), c.fill_preserve(), c.set_source_rgb(*kit.INK), c.set_line_width(lw), c.stroke())
        c.set_line_join(1); c.set_line_cap(1)

        def limb(a, b, ra, rb):                                # a sleeve between two joints, round at both, one outline
            q = math.atan2(b[1] - a[1], b[0] - a[0]); c.new_path(); c.arc(a[0], a[1], ra, q + math.pi / 2, q - math.pi / 2); c.arc(b[0], b[1], rb, q - math.pi / 2, q + math.pi / 2); c.close_path(); ink(col)
        limb((-39.5, -211), (ex, ey), 11.5, 12.0); q = math.atan2(wy - ey, wx - ex); n = (-math.sin(q), math.cos(q)); cx, cy = wx - 2 * math.cos(q), wy - 2 * math.sin(q)
        for y in (-7.5 - 3.5, 17.0 - 4.0):                       # the handle, into her fist
            c.new_path(); c.rectangle(mx - 31, my + y * .62 - 2.5, 20, 5); ink(pm_ps.MUG)
        h = m(17, 14.5); w = 15.0; c.new_path(); c.move_to(mx - w, my - h); c.curve_to(mx - w * .5, my - h + 3.2 * (1 - 2 * u), mx + w * .5, my - h + 3.2 * (1 - 2 * u), mx + w, my - h); c.line_to(mx + w * m(.98, .84), my + h - 3); c.curve_to(mx + w * .7, my + h + 4, mx - w * .7, my + h + 4, mx - w * m(.98, .84), my + h - 3); c.close_path(); ink(pm_ps.MUG)
        if u < .75:                                            # its opening, until it is at her lips
            c.save(); c.translate(mx, my - h); c.scale(w, 2.8 * (1 - u)); c.new_path(); c.arc(0, 0, 1, 0, 7); c.restore(); ink((0.24, 0.16, 0.10), 2.0)
        else:                                                  # tipped: we see its foot
            c.save(); c.translate(mx, my + h - 2.2); c.scale(w * .58, 2.6); c.new_path(); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgb(*[v * .72 for v in pm_ps.MUG]); c.fill()
        put(k, "p_mug", wx, wy, -an, size=1.0)
        c.new_path(); c.arc(ex, ey, 12.0, q + math.pi / 2, q - math.pi / 2); c.line_to(cx - n[0] * 9.2, cy - n[1] * 9.2); c.line_to(cx + n[0] * 9.2, cy + n[1] * 9.2); c.close_path(); ink(col); c.set_line_cap(0)      # the forearm's sleeve, its cuff over the wrist

    def mug_arm(k, col):
        """traced off pam_library_D_basic.png (the cell at 4x: 5.02 px a rig unit, her buttons on x = 628)"""
        c = k.c; X = lambda v: (v - 628) / 5.02; Y = lambda v: -126.1 + (v - 1043) / 5.02
        M = lambda p: c.move_to(X(p[0]), Y(p[1])); L = lambda *q: [c.line_to(X(p[0]), Y(p[1])) for p in q]
        C_ = lambda p, q, r: c.curve_to(X(p[0]), Y(p[1]), X(q[0]), Y(q[1]), X(r[0]), Y(r[1]))

        def done(fill, lw=2.4):
            c.set_source_rgb(*fill); c.fill_preserve(); c.set_source_rgb(*kit.INK); c.set_line_width(lw); c.stroke()
        c.set_line_join(1); c.set_line_cap(1); c.new_path()
        M((480, 612)); L((414, 786), (403, 790)); C_((396, 815), (402, 845), (420, 868)); L((362, 895)); C_((335, 908), (305, 908), (288, 892)); C_((270, 874), (272, 846), (284, 818))
        L((376, 598)); C_((390, 560), (425, 545), (455, 560)); C_((474, 570), (484, 590), (480, 612)); c.close_path(); done(col)
        c.new_path(); M((342, 805)); L((403, 789)); c.stroke()
        for y0, y1 in ((699, 723), (821, 846)):                  # the handle's two ends, out of her fist
            c.new_path(); M((560, y0)); L((630, y0), (630, y1), (560, y1)); c.close_path(); done(pm_ps.MUG)
        c.new_path(); M((409, 794)); L((436, 782), (440, 852), (423, 862)); C_((408, 845), (404, 815), (409, 794)); c.close_path(); c.set_source_rgb(*[v / 255 for v in PAM[::-1]]); c.fill()      # the wrist, up to the cuff
        put(k, "p_mug", X(424), Y(820), math.atan2(-0.36, 0.93), size=1.0)
        c.new_path(); M((620, 686)); L((622, 848)); C_((640, 870), (750, 870), (768, 848)); L((771, 686)); c.close_path(); done(pm_ps.MUG)
        c.save(); c.translate(X(695.5), Y(686)); c.scale(75.5 / 5.02, 14 / 5.02); c.new_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); done((0.24, 0.16, 0.10), 2.0); c.set_line_cap(0)
    import dh_cast as dc_; dc_.CUFF_AT[0] = -1.0
    # --- the bodyguard: Tomas's own Gemini fist at the glass (0:49), the canon's open hand once he has let the card go (0:53) ---
    lay1, d1, gat0, tg0, cvp0, fin0, IN = GH.lay, hp.draw, e.guard_at, e.through_glass, e.cv_plain, e.fingers, [False]

    def fist(k, x, y, w):
        """traced off his take 13569ce7 (the front of the fist, four fingers, the thumb under them); w: its width"""
        c = k.c; q = w / 480.0; c.save(); c.translate(x, y); c.scale(q, q); c.translate(-385, -330); c.set_line_join(1); c.set_line_cap(1); sk = [v / 255 for v in GRD[::-1]]

        def shape(p):
            c.new_path(); c.move_to(*p[0])
            for a_, b_, d_ in p[1:]:
                c.curve_to(*a_, *b_, *d_)
            c.close_path(); c.set_source_rgb(*sk); c.fill_preserve(); c.set_source_rgb(*kit.INK); c.set_line_width(2.4 / q); c.stroke()
        shape([(150, 385), ((120, 410), (130, 480), (185, 520)), ((240, 530), (300, 536), (330, 536)), ((372, 530), (366, 480), (350, 465)), ((300, 400), (200, 380), (150, 385))])
        shape([(355, 480), ((420, 500), (520, 500), (590, 445)), ((560, 420), (400, 420), (355, 480))])
        shape([(160, 330), ((158, 190), (190, 160), (225, 166)), ((275, 172), (300, 146), (345, 146)), ((375, 148), (395, 172), (425, 166)), ((470, 158), (500, 178), (525, 189)), ((600, 186), (626, 215), (625, 300)), ((626, 370), (628, 430), (590, 448)), ((560, 456), (535, 445), (525, 432)),
               ((515, 468), (425, 472), (402, 436)), ((390, 476), (300, 480), (275, 436)), ((262, 466), (160, 462), (160, 330))])
        c.set_source_rgb(*kit.INK); c.set_line_width(2.6 / q)
        for a_, b_ in ((275, 436), (403, 436), (526, 432)):
            c.new_path(); c.move_to(a_, 262 if a_ < 500 else 288); c.line_to(a_, b_); c.stroke()
        c.set_line_cap(0); c.restore()

    def lay2(k, who, n, hx, hy, w, d, arm):
        if who == "guard" and n == "barfist" and PG.SID[0] == "5.1":
            return fist(k, hx, hy - 0.85 * w, 2.1 * w)
        return lay1(k, who, n, hx, hy, w, d, arm)
    GH.lay = lay2

    def draw2(k, g, hx, hy, w, skin, d, arm):
        if PG.SID[0] == "5.3" and PG.WHO.get(tuple(round(v, 2) for v in skin)) == "guard" and g in ("palm", "grab") and len(PG.G) > 1:
            m, x, y, w_, d_, side = PG.G[0]; c = k.c; c.save(); c.set_matrix(m)
            if g == "palm":
                put(k, "g_open", x + 2, y, math.atan2(d_[1], d_[0]), size=GO[0])
            else:
                GIVE(k, x, y, w_, d_)
            return c.restore()
        return d1(k, g, hx, hy, w, skin, d, arm)
    hp.draw = draw2

    def guard_at(k, x, pose_r=None, pose_l=None, flip=False):    # 5.3: client_don_library_H, cells 1-3: one hand for the card, the forearm across him; then back at his side
        if PG.SID[0] != "5.3" or not pose_r:
            return gat0(k, x, pose_r=pose_r, pose_l=pose_l, flip=flip)
        import dh_cast as dc
        u = max(0.0, min(1.0, (pose_r[0] - 120) / 65.0)); gone = PG.T[0] >= 2.10; A = HANG if gone else HOLD; HB[0] = not gone or u > 0.75
        o = dc.guard(k, x + 26, ps.F + 46, e.GS, pose=tuple(p + (q - p) * u for p, q in zip(A, OFFER)) + (-9, -3), flip=flip)
        if 1.25 <= PG.T[0] < 2.27 and len(PG.G) > 1:           # his other hand hangs (the old hand-over left that wrist to the card)
            m, x_, y_, w_, d_, side = PG.G[1]; k.c.save(); k.c.set_matrix(m); GH.lay(k, "guard", "rest", x_, y_, w_ * 1.12, d_, 1); k.c.restore()
        return dict(o, hands=[o["hands"][1], o["hands"][0]])
    e.guard_at = guard_at

    def GIVE(k, x, y, w_, d_):
        HB[1] = True
        try:
            GH.lay(k, "guard", "give", x, y, w_ * GO[1], (1.0, -0.03), -1)      # the cell: the hand level, the page's edge under all four fingers
        finally:
            HB[1] = False

    def hold(k, word=True):                                    # the card by its edge in that hand, his four fingers over it
        m, x, y, w_, d_, side = PG.G[0]; c = k.c; X, Y = c.device_to_user(*_dev(c, m, x, y)); cvp0(k, X + e.C53_DX[0], Y - 1, 1.0, word=word, ang=0.05); c.save(); c.set_matrix(m); GIVE(k, x, y, w_, d_); c.restore()

    HOLD_53G[0] = hold

    def _dev(c, m, x, y):
        c.save(); c.set_matrix(m); r = c.user_to_device(x, y); c.restore(); return r

    def through_glass(k, draw_, open_):                       # 5.1: his other hand and the card stand outside too: behind the glass
        if PG.SID[0] != "5.1":
            return tg0(k, draw_, open_)

        def all_():
            v = XF51[0]
            if v is None:
                o = draw_(); hold(k, True); return o
            c = k.c; x_, y_, q, dy, deg, dx = v; c.save(); c.translate(x_ + dx, y_ + dy); c.rotate(math.radians(deg)); c.scale(q, q); c.translate(-x_, -y_)      # v19: he comes up to the glass, the card with him
            try:
                o = draw_(); hold(k, True); return o
            finally:
                c.restore()
        try:
            return tg0(k, all_, open_)
        finally:
            IN[0] = True
    # 28 Dec, Tomas: "why is he smaller, why are his legs cut, what is that behind the door": one guard in every shot, whole, his shoes on
    # the floor line while he is outside, the same size on both sides of the door
    gd0, gl0 = dc_.guard, GH.lay; LIT = [False]

    def guard(k, x, feet, *a, **kw):
        sid, t = PG.SID[0], PG.T[0]
        if sid == "5.3G":                                      # the invitation stays in that hand from the glass to the hand-over
            kw["pose"] = HOLD + tuple(kw["pose"][2:]); HB[0] = True
        elif sid == "5.1" or sid == "5.3" and t < fe.A_53:
            ps_ = kw.get("pose") or dc_.GUARD_POSE; kw["pose"] = HOLD + ((4, -2) if sid == "5.1" else (8, 0)); HB[0] = True
        elif sid != "5.3":
            HB[0] = False
        elif t >= fe.B_53:                                     # the can: that arm starts from his side, not from a hand-over it never made
            HB[0] = False; p = kw.get("pose"); u = min(max((t - fe.B_53 - 0.05) / 0.30, 0.0), 1.0); gv = 1 - u * u * (3 - 2 * u)
            if p:
                bl = [(p[2] - 10 * gv) / (1 - gv), (p[3] - 20 * gv) / (1 - gv)] if gv < 0.999 else [8, 0]; kw["pose"] = (p[0], p[1], 8, 0)     # 5.3b: that hand hangs whole in the frame (it was a hand at his belt, cut by the edge)
        if sid == "5.1" or sid == "5.3" and t < 0.22:
            feet = ps.F - 5
        elif sid == "5.3" and t < 0.22 + STEP_IN[0]:             # Coming to the Meeting 3.1b: over the threshold on the canon's legs (door31)
            import bp_leg_side as BL, ctm_legs
            u = (t - 0.22) / STEP_IN[0]; en = 1 - (1 - u) ** 2; s_ = a[0] if a else kw.get("s", 1.0); y0, y1 = ps.F - 5, ps.F + 46; fy = y0 + (y1 - y0) * en; x0 = pss.GX0 + pss.GW / 2 - 4; x1 = x0 + IN_X[0]; gx = x0 + IN_X[0] * en
            spec = BL.COSTUME["guard"]; side = (BL._gap(spec["hip"]) + spec["splay"]) * s_; plant, swing, frac, O_ = (x1 + side, y1), (gx - side, fy), min(0.999, en), []
            body = lambda bk, bx, bf, bs_: O_.append(gd0(bk, bx, bf, bs_, *a[1:], **kw))
            ctm_legs.front_walk(k, plant[0] - ctm_legs.stance_blend("guard", frac, 1) * s_, fy, s_, "guard", frac, body, root=gx, forward=1, swing=swing[0], swing_lift=0.5 * spec["hip"] * 0.12 * math.sin(math.pi * frac), dy=(plant[1] - fy, swing[1] - fy), mirror=False, knee_cap=9.0)
            return O_[0]
        elif sid == "5.3" and t < fe.A_53:
            x = pss.GX0 + pss.GW / 2 - 4 + IN_X[0]
        return gd0(k, x, feet, *a, **kw)
    dc_.guard = guard

    def lay3(k, who, n, hx, hy, w, d, arm):
        if who == "guard" and arm < 0 and HB[0] and not HB[1]:
            return None                                        # that hand is laid with the card, over its edge
        if who == "guard" and LIT[0] and arm > 0:
            m, x, y, w_, d_, side = PG.G[1]; c = k.c; a = math.atan2(d_[1], d_[0]); an = math.atan2(-0.28, -0.96); c.save(); c.translate(x, y); c.rotate(a - an); c.scale(1 / 1.35, 1 / 1.35); c.translate(-1158, -588)
            g = cairo.RadialGradient(1095, 470, 4, 1095, 470, 110); g.add_color_stop_rgba(0, 0.70, 0.95, 1.0, 0.75); g.add_color_stop_rgba(1, 0.70, 0.95, 1.0, 0.0); c.set_source(g); c.arc(1095, 470, 110, 0, 2 * math.pi); c.fill()
            c.rectangle(1068, 498, 58, 124); c.set_source_rgb(0.13, 0.13, 0.15); c.fill_preserve(); c.set_source_rgb(*kit.INK); c.set_line_width(3.4); c.stroke(); c.restore()
            return put(k, "f_phone", x, y, a)
        return gl0(k, who, n, hx, hy, w, d, arm)
    GH.lay = lay3

    def outside(k, x=None, lit=False):                         # 3.1-3.6: the set's dark shape is him
        x_, y_, w_, h_ = e.sto.DOOR; c = k.c; cx = x_ + w_ / 2 - 4; g = list(dc_.GUARD_POSE); c.save(); c.rectangle(x_, y_, w_, h_); c.clip(); LIT[0] = bool(lit)
        if lit:
            co = dc_.co; g[2], g[3] = 18, -118           # the cell's arm: the elbow low at his side, the forearm level
        try:
            dc_.guard(k, cx, ps.F - 5, e.GS, pose=tuple(g))
        finally:
            LIT[0] = False
        c.set_source_rgba(*e.sto.GLASS, 0.26); c.rectangle(x_, y_, w_, h_); c.fill(); c.restore()
    pss.behind_glass = outside

    def cam(fn, sid):
        def f(t):
            sh = dict(fn(t)); v = sh.get("cam")
            if isinstance(v, tuple) and len(v) == 3 and v[2] in (1.75, 1.45):      # the camera of the hand-over: his size does not jump at the cut
                sh["cam"] = ((158, v[1], 1.4) if v[2] == 1.75 else (v[0] - 17.4, v[1], 1.4))
            return sh
        return f
    for q in ("5.1", "5.3"):
        pf.SHOT_FN[q] = cam(pf.SHOT_FN[q], q)

    def team_photo(w=184, h=184):                             # 3.2 and the phones: the same guard at the door, everybody with her own hands
        f = cairo.ImageSurface(cairo.FORMAT_ARGB32, w * 6, h * 6); f.set_device_scale(6, 6); c = cairo.Context(f); k = kit.Ctx(c, 0); keep = PG.SID[0]; PG.SID[0] = "photo"
        fl = h * 0.88; r = 0.475; c.set_source_rgb(*kit.WALL); c.paint(); c.set_source_rgb(*kit.FLOOR); c.rectangle(0, fl, w, h - fl); c.fill()
        x_, y_, w_, h_ = e.sto.DOOR; c.save(); c.translate(26 - (x_ + w_ / 2) * r, fl - ps.F * r); c.scale(r, r); c.rectangle(x_, y_, w_, h_); c.set_source_rgb(0.80, 0.90, 0.95); c.fill_preserve(); c.set_source_rgb(0.36, 0.38, 0.45); c.set_line_width(12); c.stroke(); outside(k); c.restore()
        tx = w * 0.70; kit.cut(k, [(tx - 2.5, fl), (tx + 2.5, fl), (tx + 7, h), (tx - 7, h)], rp.TAPE, shadow=False, lw=1)
        try:
            ps.dp.don(k, w * 0.33, fl + 6, 0.285, "thumbs", "smile", look=(0.2, 0)); pm_ps.pam(k, w * 0.52, fl + 4, 0.256, "stand", "smile", (-0.6, 0)); pm_ps.mom(k, tx, fl, 0.256, "folded", "unimpressed", (-0.6, 0.2)); sp.sofia(k, w * 0.88, fl + 8, 0.235, "stand", "smile", look=(-0.4, 0))
        finally:
            PG.SID[0] = keep
        return f
    rp.team_photo = team_photo
    bub1 = ps.bubble_v4

    def bubble_v4(k, who, text, fc, taken):                    # 5.3: WELCOME. stays over its antenna while he walks in
        if PG.SID[0] == "2.10" and who == "robot":             # BOTH. beside its head, not on its face
            x_, y_, r_ = fc[who]; fc = dict(fc, robot=(x_, y_, r_ * BOTH[0]))
        return bub1(k, who, text, fc, [] if PG.SID[0] == "5.3" and who == "robot" else taken)
    ps.bubble_v4 = bubble_v4
    # 28 Dec, Tomas: the invitation too small to read on a phone: 5.2 whole insert (card, hand, pen as they are) x CARD_52 about one point
    if "5.2" in pf.BOARD:
        d52 = pf.BOARD["5.2"]["draw"]

        def near52(k):
            c = k.c; c.save(); c.translate(*CARD_52[1]); c.scale(CARD_52[0], CARD_52[0]); c.translate(-CARD_52[2][0], -CARD_52[2][1])
            try:
                return d52(k)
            finally:
                c.restore()
        pf.BOARD["5.2"]["draw"] = near52
    e.through_glass = through_glass; e.cv_plain = lambda k, *a, **kw: None if IN[0] and PG.SID[0] == "5.1" else hold(k) if PG.SID[0] == "5.3" and PG.T[0] < fe.A_53 else cvp0(k, *a, **kw); e.fingers = lambda k, *a, **kw: None if PG.SID[0] in ("5.1", "5.3") else fin0(k, *a, **kw)
    # --- the robot: the gripper on every arm that works, the ball only on an arm at rest ---
    rob0, arm0_, again0, cord0 = rp.robot, kit.arm, rp.hand_again, pm.cord_to; C = []

    def claw(k, x, y, w, skin, seed, d, side):
        N[0] += 1
        if PG.SID[0] in SELFIE and N[0] == 2:                  # the long arm: its hand is at the far end, on the phone
            return
        if d[1] > 0.88 and abs(d[0]) < 0.48:
            return kit.ellipse(k, x, y, 7.2, 7.2, skin, seed, shadow=False, lw=2)
        C[:] = [k.c.get_matrix(), x, y, d]; (mitt if PG.SID[0] in ('1.1', '6.2', '5.3') else jaws)(k, x, y, d)

    def jaws(k, x, y, d):
        c = k.c; c.save(); c.translate(x, y); c.rotate(math.atan2(d[1], d[0])); c.set_line_join(1)
        for J in JAW:
            c.new_path(); [c.line_to(*q) for q in J]; c.close_path(); c.set_source_rgb(*rp.dq.rm.w.STEEL); c.fill_preserve(); c.set_source_rgb(*kit.INK); c.set_line_width(2.4); c.stroke()
        c.restore()

    def mitt(k, x, y, d):                                     # the gripper shut, side on (the sheet's bar hold)
        c = k.c; c.save(); c.translate(x, y); c.rotate(math.atan2(d[1], d[0])); c.set_line_join(1); c.new_path()
        c.arc(8.5, 0, 10, 0.45 * math.pi, 1.55 * math.pi); c.line_to(29, -4.6); c.arc(30, 0, 4.4, -1.4, 1.4); c.close_path()
        c.set_source_rgb(*rp.dq.rm.w.STEEL); c.fill_preserve(); c.set_source_rgb(*kit.INK); c.set_line_width(2.4); c.stroke(); c.restore()

    def robot(k, *a, **kw):
        if PG.SID[0] == "5.3" and kw.get("arms") and kw["arms"][0] == (-30, -40):
            kw["arms"] = ((-1, 3), kw["arms"][1])           # its free arm at rest, off the guard
        if PG.SID[0] == "5.3" and kw.get("arms") and kw["arms"][0] == (-12, -10):
            a = (a[0] - 12,) + a[1:]; kw["arms"] = ((-12, -10), (3, 0))      # a step off Sofia: her arm in the clear
        tl = kw.get("tilt", 0.0); vi0 = rp.visor_icon           # its sign leans with its head, not left where the head was
        fx, fy = a[0], a[1]

        def visor_icon(k_, sx, sy, r, kind):
            c_ = k_.c; c_.save(); c_.translate(fx, fy); c_.rotate(tl); c_.translate(-fx, -fy); vi0(k_, fx + (sx - fx) * math.cos(tl) + (sy - fy) * math.sin(tl) if LEANT[0] else sx, sy, r, kind); c_.restore()
        rp.visor_icon = visor_icon if tl else vi0
        if PG.SID[0] in SELFIE and kw.get("selfie"):
            ar = kw["arms"]; kw["arms"] = ((-3, 5), (170, 0) if ar[1] == (160, 0) else ar[1])
            if ar[1] == (160, 0):
                kw["tele"] = 0.17
        N[0] = 0; keep = kit.HAND[0]; kit.HAND[0] = claw
        try:
            return rob0(k, *a, **kw)
        finally:
            kit.HAND[0] = keep; rp.visor_icon = vi0
    rp.robot = robot
    tel0, back0, scr0, TIP = rp.telescope, rp.phone_back, rp.phone_screen, []

    def telescope(k, bx, by, s, u, *a, **kw):
        r = tel0(k, bx, by, s, u, *a, **kw); TIP[:] = [r[0], r[1], s, kw.get("angle", a[0] if a else 0.30)]; return r

    def grip_c(k, h, w):
        """library G, row 4, cell 3: the round claw shut over the phone's lower edge; h, w: the phone's half height and half width"""
        x, y, s, an = TIP; c = k.c; dx, dy = math.sin(an), -math.cos(an); r = 14 * s; X, Y = x + dx * r, y + dy * r; TIP[:] = []
        return X, Y, r

    def claw_c(k, X, Y, r, s):
        c = k.c; c.set_line_cap(1); c.new_path(); c.arc(X, Y, r, 1.32 * math.pi, 2.70 * math.pi)      # the cell mirrored: open to the left, the phone whole in the frame
        c.set_source_rgb(*kit.INK); c.set_line_width(15.0 * s); c.stroke_preserve(); c.set_source_rgb(*rp.dq.rm.w.STEEL); c.set_line_width(10.4 * s); c.stroke(); c.set_line_cap(0)

    def phone_back(k, x, y, s, ang=0.35, *a, **kw):
        if not TIP:
            return back0(k, x, y, s, ang, *a, **kw)
        q = TIP[2]; X, Y, r = grip_c(k, 104 * s, 60 * s); o = back0(k, X - (52 - 60 * GRIP_IN[0]) * s, Y - 74 * s, s, 0.10, *a, **kw); claw_c(k, X, Y, r, q); return o

    def phone_screen(k, x, y, s, *a, **kw):
        if not TIP:
            return scr0(k, x, y, s, *a, **kw)
        q = TIP[2]; Y = TIP[1]; TIP[:] = []; o = scr0(k, x, y, s, *a, **kw); claw_c(k, x + 60 * s + 3 * q, Y, 14 * q, q); return o
    rp.telescope, rp.phone_back, rp.phone_screen = telescope, phone_back, phone_screen

    def hand_again(k, hx, hy, s):                              # over what it holds: the same gripper once more
        if C:
            k.c.save(); k.c.set_matrix(C[0]); mitt(k, *C[1:]); k.c.restore()
    rp.hand_again = hand_again

    def cord_to(c, x, top, hand, pull):                       # its cord ends between the jaws
        if tuple(pull) == tuple(pss.PULL_R) and C:             # where the gripper really is: it leans with the robot
            m, x_, y_, d = C; c.save(); c.set_matrix(m); X, Y = c.user_to_device(x_ + 10 * d[0], y_ + 10 * d[1]); c.restore(); hand = c.device_to_user(X, Y)
        return cord0(c, x, top, hand, pull)
    pm.cord_to = cord_to


N, left0 = [0], lambda v: v < 0
GO = [1.0, 1.0, -1]
STEP_IN, IN_X = [0.45], [24]
BOTH = [1.32]
CARD_52 = [2.35, (243, 404), (249, 540)]                        # size, the card's middle in the frame, its middle in the old one
HOLD_53G = [None]
XF51 = [None]
HOLD, OFFER, HANG, HB = (-8, 98), (4, 42), (-8, 0), [False, False]
LEANT, SELFIE = [False], ("3.1", "3.3", "3.4")
H, PS, BACK = [], [1.0], [14.0]
EDGE = [-26, -29]                                               # the card's middle from the point where her hand meets its edge


if __name__ == "__main__":
    build()
