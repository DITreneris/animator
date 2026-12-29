"""PICK A SIDE: Don's hands from the canon (uptimez pic_hands/e16_pose_rows, one Gemini paint per pose), whole, with the wrist (Tomas,
28 Dec: "rankos imamos ne is Daddy's Home, o is musu repo canono"). Opt-in, after ps_gem_hands.install(). Only D-stand so far."""
import json, math, os
import cv2, cairo
import numpy as np
import ps_gem_hands as PG, dh_gem_hands as GH, kit

ROWS = os.path.join(os.environ.get("UPTIMEZ_LIB", "/home/claude/uptimez/the-blueprint/rough_work/pic_hands"), "e16_pose_rows")
U = 8; SKIN = (168, 199, 245); INKB = (22, 28, 40)          # BGR: his film skin (0.96, 0.78, 0.66), the film's ink
OUTER, INNER = 1.5, 1.9                                    # the outline out and in from the cut's edge, in the paint's pixels


def build():
    m = cv2.imread(os.path.join(ROWS, "D-stand_cut.png"), -1)[1216:1378, 268:369]      # his right hand: clean (the other one carries the night's edge)
    a = m[..., 3:].astype(np.float32) / 255; L = (m[..., :3] * a).max(2) * 1.0         # the paint's light: skin high, ink and outside low
    L = cv2.resize(L, None, fx=U, fy=U, interpolation=cv2.INTER_CUBIC); L = cv2.GaussianBlur(L, (0, 0), U * 0.45); sk = np.clip((L - 118) / 24, 0, 1)
    A = cv2.GaussianBlur(cv2.resize(a[..., 0], None, fx=U, fy=U, interpolation=cv2.INTER_CUBIC), (0, 0), U * 1.1)                       # the cut's stepped edge smoothed
    D = cv2.distanceTransform((A < 0.45).astype(np.uint8), cv2.DIST_L2, 5) - cv2.distanceTransform((A >= 0.45).astype(np.uint8), cv2.DIST_L2, 5)
    D = cv2.GaussianBlur(D, (0, 0), U * 0.5); A = np.clip(OUTER * U - D, 0, 1); sk = np.minimum(sk, np.clip(-(D + INNER * U), 0, 1))      # his ink as thick as the rig's
    out = np.array(SKIN) * sk[..., None] + np.array(INKB) * (1 - sk[..., None]); cv2.imwrite(os.path.join(PG.OUT, "don_cstand_L.png"), np.dstack([out, A * 255]).round().clip(0, 255).astype(np.uint8))


    paint(os.path.join("..", "don_gemini", "library_v3", "look_club_manager_1-4.png"), (258, 340, 184, 254), "don_cvest_L.png", 0.6, 1.8, 3.0)
    paint(os.path.join("..", "don_gemini", "library_v3", "look_club_manager_1-4.png"), (170, 262, 684, 746), "don_cthumb_L.png", 0.6, 1.8, 3.0)
    paint(os.path.join("..", "don_gemini", "library_v1", "don_library_F_leisure.png"), (128, 198, 52, 116), "don_cgrip_L.png", 0.35, 1.8, 3.0, 192)


    paint(os.path.join("..", "don_gemini", "library_v1", "don_library_G2_costumes.png"), (1096, 1172, 328, 384), "don_ccord_L.png", 0.45, 1.8, 3.0, 160, (1137, 1152, 354, 363))   # the wand's end out of his palm

    paint(os.path.join("..", "don_gemini", "library_v1", "don_library_D_basic.png"), (754, 818, 128, 198), "don_csal_L.png", 0.45, 1.6, 2.0, 160)
    give()
    paint("D-palms_cut.png", (1062, 1272, 336, 506), "don_cpalm_L.png", 1.0, 2.6, 11.0, 140, None, (404, 1135, 0.35, 0.94))


def give():
    """D8, the palm held out to someone (sheet D, row 2, cell 4)"""
    paint(os.path.join("..", "don_gemini", "library_v1", "don_library_D_basic.png"), (490, 534, 946, 1008), "don_cgive_L.png", 0.45, 1.6, 2.0, 160)


def paint(row, win, name, soft=0.6, ink=3.4, notch=5.0, th=140, clean=None, wrist=None):
    """a canon hand, whole: its skin as painted, its ink lines inside; the outline drawn anew round the skin (the cut's own edge carries the night)"""
    y0, y1, x0, x1 = win; m = cv2.imread(os.path.join(ROWS, row), -1)[y0:y1, x0:x1].astype(np.float32)
    if clean:
        r0, r1, c0, c1 = clean; q = m[r0 - y0:r1 - y0, c0 - x0:c1 - x0]; q[q.max(2) < 150] = np.median(m[(m[..., 2] > 235) & (m[..., 2] - m[..., 0] > 40)], 0)
    a = m[..., 3:] / 255 if m.shape[2] == 4 else 1.0; L = (m[..., :3] * a).max(2)
    if m.shape[2] == 3: L = np.where(m[..., 2] - m[..., 0] > 12, L, 0)                 # a sheet without alpha: only what is warm is skin
    L = cv2.GaussianBlur(cv2.resize(L, None, fx=U, fy=U, interpolation=cv2.INTER_CUBIC), (0, 0), U * soft); sk = np.clip((L - th) / 26, 0, 1); b = (sk > 0.5).astype(np.uint8)
    n, lb, st, _ = cv2.connectedComponentsWithStats(b); b = np.isin(lb, 1 + np.nonzero(st[1:, 4] > (0.02 if wrist else 0.999) * st[1:, 4].max())[0]).astype(np.uint8); sk *= cv2.dilate(b, np.ones((9, 9), np.uint8))
    if wrist:                                                # his bare forearm above the wrist is not needed: the film's sleeve is there
        yy, xx = np.mgrid[:b.shape[0], :b.shape[1]]; b[(xx / U + x0 - wrist[0]) * wrist[2] + (yy / U + y0 - wrist[1]) * wrist[3] < -6] = 0
    r = int(notch * U) | 1; el = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (r, r)); q = cv2.morphologyEx(cv2.copyMakeBorder(b, r, r, r, r, cv2.BORDER_CONSTANT), cv2.MORPH_CLOSE, el)[r:-r, r:-r]
    D = cv2.GaussianBlur(cv2.distanceTransform(1 - q, cv2.DIST_L2, 5), (0, 0), U * 0.5); A = np.clip(ink * U - D, 0, 1)
    out = np.array(SKIN) * sk[..., None] + np.array(INKB) * (1 - sk[..., None]); cv2.imwrite(os.path.join(PG.OUT, name), np.dstack([out, A * 255]).round().clip(0, 255).astype(np.uint8))


def cuff(k, hx, hy, w, d, half=None, off=0.0, back=0.30, rise=0.0):
    """the end of his own sleeve over the wrist; rise: how much higher its upper edge stands at the back (the forearm's taper)"""
    c = k.c; c.save(); c.translate(hx, hy); c.rotate(math.atan2(d[1], d[0])); h = (half or HALF) * w; c.translate(0, off * w)
    if d[0] < 0 and rise:
        c.scale(1, -1)
    b, e, r = -back * w, CUFF * w, rise * w
    c.move_to(b, -h - r); c.line_to(e, -h); c.line_to(e, h); c.line_to(b, h); c.close_path(); c.set_source_rgb(0.97, 0.97, 0.94); c.fill()
    c.set_source_rgb(*kit.INK); c.set_line_width(LW * w); c.set_line_join(1); c.move_to(b, -h - r); c.line_to(e, -h); c.line_to(e, h); c.line_to(b, h); c.stroke(); c.restore()


THUMB_D12 = [None]
GIVE = [False]
VEST = ("2.2", "2.10", "2.11", "5.4", "6.1")


def install():
    import don_ps as dp, acts_ob as ac
    dp.POSES["salute"] = (-8, 0) + ac._pose(1.12, right=SALP)[2:]
    GH._BANK["don_cstand_L"] = dict(at=[0, 0], p=[(322 - 268) * U, (1234 - 1216) * U], d=[-0.139, 0.99], w=97.0 * U, file=os.path.join(PG.OUT, "don_cstand_L"))
    GH._BANK["don_cvest_L"] = dict(at=[0, 0], p=[(198 - 184) * U, (307 - 258) * U], d=[1.0, 0.0], w=VESTW * U, file=os.path.join(PG.OUT, "don_cvest_L")); GH.FWD[("don", "cvest")] = 0.0
    GH._BANK["don_cthumb_L"] = dict(at=[0, 0], p=[(714 - 684) * U, (249 - 170) * U], d=[0.0, -1.0], w=VESTW * U, file=os.path.join(PG.OUT, "don_cthumb_L")); GH.FWD[("don", "cthumb")] = 0.0
    GH._BANK["don_cgrip_L"] = dict(at=[0, 0], p=[(66 - 52) * U, (166 - 128) * U], d=[0.98, -0.20], w=42.0 * U, file=os.path.join(PG.OUT, "don_cgrip_L")); GH.FWD[("don", "cgrip")] = 0.0
    GH._BANK["don_ccord_L"] = dict(at=[0, 0], p=[(355 - 328) * U, (1150 - 1096) * U], d=[-0.05, -1.0], w=42.0 * U, file=os.path.join(PG.OUT, "don_ccord_L")); GH.FWD[("don", "ccord")] = 0.0
    GH._BANK["don_csal_L"] = dict(at=[0, 0], p=[(141 - 128) * U, (799 - 754) * U], d=[0.88, -0.47], w=SALW * U, file=os.path.join(PG.OUT, "don_csal_L")); GH.FWD[("don", "csal")] = 0.0
    GH._BANK["don_cpalm_L"] = dict(at=[0, 0], p=[(404 - 336) * U, (1135 - 1062) * U], d=[0.35, 0.94], w=85.6 * U, file=os.path.join(PG.OUT, "don_cpalm_L")); GH.FWD[("don", "cpalm")] = 0.0
    GH._BANK["don_cgive_L"] = dict(at=[0, 0], p=[(1000 - 946) * U, (511 - 490) * U], d=[-0.98, 0.17], w=SALW * U, file=os.path.join(PG.OUT, "don_cgive_L")); GH.FWD[("don", "cgive")] = 0.0
    GH.FWD[("don", "cstand")] = 0.0; lay0 = GH.lay

    def lay(k, who, n, hx, hy, w, d, arm):
        if who == "don" and GIVE[0] and arm > 0 and d[0] > 0.5:                      # his hand held out to the robot (D8, the whole arm mirrored)
            lay0(k, who, "cgive", hx, hy, w, d, arm); cuff(k, hx, hy, w, d); return
        if who == "don" and n == "open_" and d[1] > 0.3 and PG.SID[0] in ("2.2", "2.11"):   # an open palm held down and out (D-palms)
            lay0(k, who, "cpalm", hx, hy, w, d, arm); cuff(k, hx, hy, w, d); return
        if who == "don" and n == "hang" and PG.SID[0] in ("5.4", "3.1") and d[1] < 0.6:            # arms out for balance: the flat hand, fingers together, the thumb up
            lay0(k, who, "csal", hx, hy, w, d, -arm); cuff(k, hx, hy, w, d); return
        if who == "don" and (n == "hang" and d[1] > 0.5 or n == "clench" and arm < 0 and PG.SID[0] == "1.4"):   # hanging: the canon's hand, then the end of his own sleeve over its wrist
            lay0(k, who, "cstand", hx, hy, w, d, arm); cuff(k, hx, hy, w, d); return
        if who == "don" and n == "clench" and arm < 0 and PG.SID[0] in ("1.1", "6.2"):    # the blind's cord: hand up = the wand's fist (sheet G2), pulled down = the mug's
            up = d[1] < -0.62; L = math.hypot(*d); d = (d[0] / L, d[1] / L); q = (0.98, 0.20) if up else (0.42, 0.0)    # where the cord runs through that fist: along the forearm, across
            CP[:] = [k.c.user_to_device(hx + q[0] * w * d[0] - q[1] * w * d[1], hy + q[0] * w * d[1] + q[1] * w * d[0]), up]
            lay0(k, who, "ccord" if up else "cgrip", hx, hy, w, d, arm); cuff(k, hx, hy, w, d, None, 0.0, 0.45); return
        if who == "don" and n == "chest" and PG.SID[0] == "2.5":                       # the salute: the flat hand, fingertips at his brow, in front of the headset
            f = PG.FD[0] or d; lay0(k, who, "csal", hx, hy, w, SALD if f[0] < 0 else f, arm); cuff(k, hx, hy, w, f); return
        if who == "don" and n == "bar":                                                 # the roll's rim in his closed fist (sheet F, the beer mug's handle)
            lay0(k, who, "cgrip", hx, hy, w, d, arm); cuff(k, hx, hy, w, d); return
        if who == "don" and n == "thumb" and THUMB_D12[0]:                              # v17: library D, cell 12: the fist side on, its fingers seen, the forearm across to it (a bare fist with a thin thumb read as a middle finger)
            cuff(k, hx, hy, w, d); c = k.c; L = math.hypot(*d); sg = 1 if d[0] >= 0 else -1; dx, dy = abs(d[0]) / L, d[1] / L; c.save(); c.translate(hx, hy); c.scale(sg, 1); c.rotate(0.5 * (math.atan2(dy, dx) + 0.38))
            q = THUMB_D12[0] * w / 220.0; c.scale(q, q); c.translate(-16, -232); c.set_source_surface(PG.png(os.path.join(PG.OUT, "don_thumb_d12.png")), 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore(); return
        if who == "don" and n == "thumb":                                               # his thumbs up: the sleeve's end first, the whole fist standing on it, as painted
            cuff(k, hx, hy, w, d); lay0(k, who, "cthumb", hx, hy + 0.10 * w, w, (0.0, -1.0), arm); return
        if who == "don" and n == "clench" and PG.SID[0] in VEST:                       # his fists on the vest's edges
            if abs(d[1]) > 0.30:                                                      # on the way off the vest: the same hand on its own sleeve's end, the thumb still up
                lay0(k, who, "cvest", hx + 0.02 * w * d[0], hy, w, (-arm, 0.0), arm); cuff(k, hx, hy, w, d, 0.33, 0.0, 0.12); return
            hx += -arm * 0.27 * w; lay0(k, who, "cvest", hx, hy, w, (-arm, 0.0), arm); cuff(k, hx, hy, w, d, 0.315, -0.022 * arm, 0.45, 0.045); return   # as painted: the thumb up on the edge, whatever the forearm's slope
        lay0(k, who, n, hx, hy, w, d, arm)
    GH.lay = lay
    import ps_scenes as ps, ps_motion as pm
    pss = ps.pss; PG.CANON[0] = True; CP = []; don1 = ps.don; arms0 = pm.don_arms; BUSY = [False]; U_ = [0.0]

    def don_arms(x, feet, left=None, right=None):                # the pull ends with the forearm level: below that no fist can close round a hanging cord
        if PG.SID[0] in ("1.1", "6.2") and left:
            y = min(left[1], feet - LOW * pm.DON_S); u = max(0.0, 1 - (feet - LOW * pm.DON_S - y) / ((310 - LOW) * pm.DON_S)); U_[0] = u; left = (left[0] + HX * u, y)      # and stays inside the door's frame, the cord hanging straight
        return arms0(x, feet, left=left, right=right)
    pm.don_arms = don_arms

    def don_c(k, at, *a, **kw):
        if PG.SID[0] not in ("1.1", "6.2") or BUSY[0]:
            return don1(k, at, *a, **kw)
        kw = dict(kw, lean=LEAN * U_[0] * (1 + 0.15 * min(3.0, abs(kw.get("lean") or 0.0) / 0.05)))                         # he hangs back from the cord as he pulls: the elbow stays outside his chest
        BUSY[0] = True; k.c.push_group()
        try:
            CP.clear(); don1(k, at, *a, **kw)
        finally:
            k.c.pop_group(); BUSY[0] = False
        c = k.c
        if CP:
            x, y = c.device_to_user(*CP[0]); c.set_source_rgb(*pss.CORD); c.set_line_width(4.0); c.set_line_cap(1); c.move_to(pss.CORD_L, pss.GY0 + 2); c.line_to(x, y); c.stroke()
            if not CP[1]:                                        # pulled down: its end hangs out under the fist, the white pull on it
                c.move_to(x, y); c.line_to(x, y + 22); c.stroke(); c.save(); c.translate(x, y + 28); c.scale(5, 8); c.new_path(); c.arc(0, 0, 1, 0, 6.3); c.restore()
                c.set_source_rgb(*pss.PULL); c.fill_preserve(); c.set_source_rgb(*kit.INK); c.set_line_width(1.4); c.stroke()
            c.set_line_cap(0)
        o, h = don1(k, at, *a, **kw); hs = list(o["hands"])
        if CP:
            hs[0] = (x, y - 72 if CP[1] else y + 6)              # the pull's two strokes: beside the cord, above a raised fist, under a lowered one
        return dict(o, hands=hs), h
    ps.don = don_c

    def cast_24(k):                                              # 2.4: Pam's landing strokes on the floor BEHIND Don, not across his fingers
        d0 = ps.don

        def don(k_, *a, **kw):
            x, f = ps.at("pam_don"); c = k_.c; c.set_source_rgb(*kit.INK); c.set_line_width(2.4); c.set_line_cap(1)
            for sd in (-1, 1):
                if sd > 0:                                       # on Don's side the upper one would come out from under his hand
                    c.move_to(x + sd * 26, f + 2); c.line_to(x + sd * 44, f - 6); c.stroke()
                c.move_to(x + sd * 28, f + 10); c.line_to(x + sd * 48, f + 10); c.stroke()
            c.set_line_cap(0); return d0(k_, *a, **kw)
        ps.don = don
        try:
            return ps._cast_scene2_24(k)
        finally:
            ps.don = d0
    ps.cast_24 = cast_24
    # the boxes off his hands (28 Dec): 0:36 over his bare scalp (rules-bubbles, "overhead": this very line), 0:29 under his thumb, 1:05 his thumb under the box
    ps.DON_OVER = tuple(ps.DON_OVER) + ("3.4",)
    HAND = [None]; lay1 = GH.lay

    def lay2(k, who, n, hx, hy, w, d, arm):
        if who == "don" and arm > 0 and n == "thumb" and PG.SID[0] in ("3.1", "3.4", "6.1"):
            x, y = k.c.user_to_device(hx, hy); r = abs(k.c.user_to_device_distance(w, 0)[0]) or 20; HAND[0] = (x - 0.6 * r, y - 1.7 * r, x + 0.6 * r, y + 0.2 * r)
        return lay1(k, who, n, hx, hy, w, d, arm)
    GH.lay = lay2; bub0 = ps.bubble_v4

    def bubble_v4(k, who, text, fc, taken):
        return bub0(k, who, text, fc, list(taken) + ([HAND[0]] if HAND[0] and PG.SID[0] in ("3.1",) else []))
    ps.bubble_v4 = bubble_v4
    use0 = PG.use; T0 = dp.POSES["thumbs"]

    def use(sid, t=0.0):
        HAND[0] = None; use0(sid, t); dp.POSES["thumbs"] = (T0[0], T0[1]) + T61 if sid in ("6.1", "6.1b") else (T0[0], T0[1]) + T31[0] if sid == "3.1" and T31[0] else T0
    PG.use = use


SALP, SALD, SALW = (60, -314), (-0.84, -0.54), 31.0
VESTW = 50.0; T61, T31 = (30, 74), [(86, 88)]
LOW, HX, LEAN = 215, 5, 0.075
HALF, CUFF, LW = 0.341, 0.08, 0.08
if __name__ == "__main__":
    build()
