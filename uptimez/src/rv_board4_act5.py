"""Approved. (E16): board v4, act V on the canon room (14 Dec): 5.1-5.4, 5.6, 5.7, 5.8, 5.8b, 5.10, 5.11, 5.11b.
5.9 is rv_board4.s59 (built). Same machine as act I (rv_board4_act1.still).

Reused, not drawn again: board v3's act V (rv_layouts s51-s511: the unfurling report, the hand-off by held_sheet PINCH,
the invoice insert on the velvet, the robot's screens), act II's robot_with_report / close_spec, act III's don_at,
father_seat and the machine-dial insert, props v2's report accordion and invoice, the throne's opt-in lean.

  python3 rv_board4_act5.py   ->  ../the-review/rv_board4_act5_v1.png (+ /tmp/rv_b4_<sid>.png)
"""
import math
import os
import sys

import rv_board4_act1 as A1
import rv_board4_act2 as A2
import rv_board4_act3 as A3
import rv_board4 as B
import rv_set_bp as S
import rv_props2 as p2
import rv_hands as rh
import rv_poses as rpo
import rv_layouts as RL
import robot_ps as rp
import kit
import canon_enforce as CE

for _job in ("quiet", "palm", "pinch"):
    CE.job(_job)

EP = B.EP
ROBOT_AT = A2.ROBOT_AT                        # (528, FRONT): where it rolled up to Father in act II
STATION = A2.STATION
DON_52 = (468, S.FRONT + 22)                  # stage left of the robot: the paper runs to his shoes
DON_T = (470, S.FRONT)                        # 5.7/5.8b: by the throne, in T
DON_510 = (362, S.FRONT)                      # between the throne and Father's chair
CAM_510 = (500, 380, 1.50)                    # W widened: W (450, 332, 1.8) cuts Father's chair at 600
FATHER_EYES = (-1, 0.3)


def father_seat(k, look=FATHER_EYES):
    return A3.father_seat(k, look)


def sofia_side(k):
    import rv_props as pr
    x, f = A2.SOF_25
    B.contact(k, x, f, 28)
    return pr.sofia_ceo(k, x, f, A2.SOF_S, "stand", "knowing", look=(-0.6, 0.2))["head"]


# ---- 5.1 R: the robot at its station, head up: "Yes." -----------------------------------------------------------------
S51_V2 = [True]                 # 21 Dec (Tomas: "Sofía and the robot look glued, it climbs on her"; outside review D, b):
ROBOT_51 = (152, STATION[1])    # the robot left of the plant's pot, drawn BEHIND her (v1 drew it after her: its arm and the
SOF_51 = (256, A2.SOF_25[1])    # report lay on her chest), apart, a 3 deg lean to her; 16 % closer (R 2.15 -> 2.5), the
S51_HOLD = [False]              # 21 Dec (cold test 3/3 "it hands her a paper"): no lean, the report held to its own
                                # chest, its eyes up past her, hers on it. Opt-in (the film's 5.1); False: as before
Z_51 = 2.5                      # report near the frame's middle; the plant at 80 %; contact shadows doubled. False: v1


def s51():
    if not S51_V2[0]:
        def draw0(k):
            h = {"sofia": sofia_side(k)}
            o = A2.robot_with_report(k, *STATION, look=(0.4, -1.0), badge=False, out=False)
            h["robot"] = o["head"]
            return h
        return dict(cam=A1._cam("R"), state=dict(tag="TODAY", chair="none", needle="orange"), behind=[], draw=draw0,
                    hands="sofia: -, -", note="the robot at its station, head up: ROBOT: \"Yes.\"")
    rx, fa = ROBOT_51
    sx, fs = SOF_51
    z = Z_51
    cam = ((rx + sx) / 2 + (270 - 0.515 * 540) / z, 312.8 + 192 / z, z)   # the robot's antenna at 30 % of the height

    def draw(k):
        import rv_props as pr
        c = k.c
        B.contact(k, rx, fa, 26); B.contact(k, rx, fa, 18)
        if S51_HOLD[0]:
            with RL.no_badge():
                o = rp.robot(k, rx, fa, 0.48, arms=((-8, 0), (14, -78)), look=(0.6, -1.0))
            gx, gy = o["hands"][1]
            p2.report(k, gx - 2, gy - 4, 0.6, u=0.0)
            look_s = (-1.0, -0.2)
        else:
            c.save(); c.translate(rx, fa); c.rotate(math.radians(3.0)); c.translate(-rx, -fa)   # a lean toward her
            try:
                o = A2.robot_with_report(k, rx, fa, look=(0.4, -1.0), badge=False, out=False)
            finally:
                c.restore()
            look_s = (-0.8, 0.6)
        B.contact(k, sx, fs, 28); B.contact(k, sx, fs, 20)
        hs = pr.sofia_ceo(k, sx, fs, A2.SOF_S, "stand", "knowing", look=look_s)["head"]   # her eyes down on the report
        return {"robot": o["head"], "sofia": hs}

    return dict(cam=cam, state=dict(tag="TODAY", chair="none", needle="orange"), behind=[], draw=draw,
                hands="sofia: -, -", plant_fade=0.80,
                note="the robot, apart from Sofía and behind her, leans to her with the report: ROBOT: \"Yes.\"")


# ---- 5.2 L: it rolls to Father; the report unfurls from its chest over Don's shoes; Don steps back ---------------------
def s52():
    def draw(k):
        import don_ps as dp
        h = {"father": father_seat(k, (-1, 0.5))["head"]}
        B.contact(k, ROBOT_AT[0], ROBOT_AT[1], 26)            # try 3: no folded report left in its gripper
        with RL.no_badge():
            o = rp.robot(k, ROBOT_AT[0], ROBOT_AT[1], 0.48, arms=((-8, 0), (22, 50)), look=(-1, 0.4))
        h["robot"] = o["head"]
        sx_, sy_ = o["screen"][:2]
        c = k.c                                              # try 2: from its chest (not the gripper), all out, down and
        c.save(); c.translate(sx_, sy_ + 34); c.scale(-1, 1)   # along the floor to screen left, to his shoes
        p2.report(k, 0, 0, 0.6, u=1.0)
        c.restore()
        B.contact(k, DON_52[0], DON_52[1], 34)
        h["don"] = dp.don(k, DON_52[0], DON_52[1], 0.60, (-24, -22, 8, 0), "shock", (1, 0.9),
                          hands=("palm", "quiet"), lean=-0.05)["head"]   # 15 Dec (Tomas C): one palm up, the right off the robot
        return h
    return dict(cam=B.CAM_L, state=dict(tag="TODAY", chair="none", needle="orange"), behind=[], draw=draw,
                hands="father: quiet, quiet; don: palm, quiet; " + B.PAM,
                note="it rolls to Father; the report unfurls from its chest over Don's shoes; Don leans back from it (the step: legs "
                "`front` in the animation)")


# ---- 5.3 L: the gripper let go across a clear gap; the invoice in Father's pinch at his chest --------------------------
def s53():
    def draw(k):
        B.contact(k, S.MARKS["chair"][0], S.MARKS["chair"][1], 34)
        import rv_gemini_hands as gh
        gem = "FS3" in gh.POSES_ON                             # 20 Dec (step 7, G3): both hands = the Gemini paint
        rec = gh.record_father() if gem else None
        if gem:
            rec.__enter__()
        try:
            of = rpo.father_folding(k, S.MARKS["chair"][0], S.MARKS["chair"][1], B.F_S, "A", chair_s=B.CS,
                                    look=(-0.6, 0.6), arms=(-30, -125, 30, -26), hold=(0, 1) if gem else (0,),
                                    chair_fn=lambda k_, x, f: p2.chair(k_, x, f, B.CS, "fixed"))
        finally:
            if gem:
                rec.__exit__(None, None, None)
        sheet = lambda k_, P: p2.invoice(k_, P[0], P[1] + 58 * 0.42, 0.42, ang=0.0)
        if gem:                                                 # the invoice where the canon's hold puts it, no hand;
            import canon_hands as ch_                           # then the painted hands over it
            keep = ch_.sheet_hold; ch_.sheet_hold = lambda *a, **kw: None
            try:
                with rh.second_pass():
                    RL.held_sheet(k, of["held"][0], sheet, "the invoice", 19, 49, pose="PINCH")
            finally:
                ch_.sheet_hold = keep
            gh.paste_at(k, "FS3", rec)
        else:
            RL.held_sheet(k, of["held"][0], sheet, "the invoice", 19, 49, pose="PINCH")
        B.contact(k, ROBOT_AT[0], ROBOT_AT[1], 26)
        with RL.no_badge():
            o = rp.robot(k, ROBOT_AT[0], ROBOT_AT[1], 0.48, arms=((-8, 0), (70, 80)), look=(1, -0.3))
        return {"father": of["head"], "robot": o["head"]}
    return dict(cam=B.CAM_L, state=dict(tag="TODAY", chair="none", needle="orange"), behind=[], draw=draw,
                hands="father: sheet_hold, quiet; " + B.PAM,
                note="the gripper has let go across a clear gap; the invoice in Father's fingertips at his chest")


# ---- 5.4 I: the invoice on his velvet, going into the inside pocket ---------------------------------------------------
INS = (170, 130)                              # on the empty wall (at his chest a rig hand behind was logged)


HAND_54 = [True]                              # H9 (15 Dec): Father's hand on the invoice, row sheet_hold as in 5.3
W54 = 20.0                                    # the hand's width in the insert: 5.3's hand to sheet ratio (try 2)


def _sleeve(c, hand, d, w, sleeve, cuff, stub):
    """of_scenes.insert_cuff's sleeve stub and cuff, copied: importing of_scenes changes later stills (md5, 15 Dec)."""
    def limb(p, q, w0, w1, col, e):
        dx, dy = q[0] - p[0], q[1] - p[1]; L = math.hypot(dx, dy) or 1.0
        nx, ny = -dy / L, dx / L
        c.set_source_rgb(*col); c.new_path()
        c.move_to(p[0] + nx * (w0 / 2 + e), p[1] + ny * (w0 / 2 + e)); c.line_to(q[0] + nx * (w1 / 2 + e), q[1] + ny * (w1 / 2 + e))
        c.line_to(q[0] - nx * (w1 / 2 + e), q[1] - ny * (w1 / 2 + e)); c.line_to(p[0] - nx * (w0 / 2 + e), p[1] - ny * (w0 / 2 + e))
        c.close_path(); c.fill()
        for (x, y), ww in ((p, w0), (q, w1)):
            c.new_path(); c.arc(x, y, ww / 2 + e, 0, 2 * math.pi); c.fill()
    back = (hand[0] - d[0] * (stub + 14), hand[1] - d[1] * (stub + 14))
    cx_, cy_ = hand[0] - d[0] * 14, hand[1] - d[1] * 14
    parts = [(back, (cx_, cy_), w * 0.98, w * 0.92, sleeve),
             ((cx_ - d[0] * 6, cy_ - d[1] * 6), (cx_ + d[0] * 6, cy_ + d[1] * 6), w * 0.84, w * 0.84, cuff)]
    for e, ink in ((3.5, True), (0.0, False)):
        for p0, p1, w0, w1, col in parts:
            limb(p0, p1, w0, w1, kit.INK if ink else col, e)


def _hand_54(k, x, y):
    """the invoice in Father's hand by the canon's sheet_hold (one prop, one hold: 5.3 holds it the same way): the hand
    on its right edge, the forearm and a velvet sleeve stub out of the frame's right edge, the four fingers over the
    paper's right margin between REPAIR and the $80 (off the words). The sheet stays where it was (x - 4). Logged to the
    hand gate as sheet_hold."""
    import canon_hands as ch
    import da_hand_gate as g
    import dh_cast as dc
    ang = -0.04
    d = (-math.cos(ang), -math.sin(ang))                        # the forearm points left, into the sheet
    sx, sy = x - 4, y - 8                                       # the invoice's centre, as before
    mx, my = sx + 44 * math.cos(ang) + 9 * math.sin(ang), sy - 9 + 44 * math.sin(ang)   # its right edge at local y -9
    e0 = ch.sheet_edge(0.0, 0.0, W54, d)
    wx, wy = mx - e0[0], my - e0[1]                             # the wrist, so the row's edge lands on the sheet's edge
    ch.sheet_hold(k, wx, wy, W54, dc.SKIN_F, d, 1, "back")
    hx, hy = wx + d[0] * 6, wy + d[1] * 6                       # the sleeve over the row's forearm, from just behind the
    _sleeve(k.c, (hx, hy), d, W54 * 0.80, dc.VELVET, dc.VELVET_L, 70)   # out of the frame's right edge (no wider than the arm)
    with RL.no_cut_shadow():
        p2.invoice(k, sx, sy, 1.0, ang=ang)
    ch.sheet_hold(k, wx, wy, W54, dc.SKIN_F, d, 1, "front")
    c = k.c
    if not g._IN_REDRAW[0] and g._real(c):
        ux, uy = c.user_to_device_distance(*d)
        n = math.hypot(ux, uy) or 1.0
        g.HANDS.append(dict(g="sheet_hold", at=g._f(c, wx, wy), d=(ux / n, uy / n), d_user=tuple(d), arm=1,
                            w=W54 * c.get_matrix()[0] / g.S[0]))


HAND_54_GEMINI = [True]                       # 15 Dec (Tomas: "Gemini ranka"): the cut-out from rv_invoicehand_cutout_tool


def _gemini_54(k):
    """Gemini's hand holding the invoice (rv_invoicehand_cut.png): its thumb on the front, the fingers behind, the velvet
    sleeve out of the frame's corner. Placed in 5.4's user units as the work frame was drawn. Logged as sheet_hold."""
    import cairo
    import json
    import da_hand_gate as g
    here = os.path.dirname(os.path.abspath(__file__))
    J = json.load(open(os.path.join(here, "rv_invoicehand_cut.json")))
    img = cairo.ImageSurface.create_from_png(os.path.join(here, "rv_invoicehand_cut.png"))
    c = k.c
    c.save(); c.translate(*J["tl_user"]); c.scale(J["px_user"], J["px_user"])
    c.set_source_surface(img, 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint()
    c.restore()
    wx, wy = J["tl_user"][0] + 470 * J["px_user"], J["tl_user"][1] + 560 * J["px_user"]   # its wrist, at the cuff
    d = (-0.62, -0.78)
    if not g._IN_REDRAW[0] and g._real(c):
        ux, uy = c.user_to_device_distance(*d); n = math.hypot(ux, uy) or 1.0
        g.HANDS.append(dict(g="sheet_hold", at=g._f(c, wx, wy), d=(ux / n, uy / n), d_user=d, arm=1,
                            w=34.0 * c.get_matrix()[0] / g.S[0]))


def s54():
    def draw(k):
        x, y = INS
        kit.cut(k, [(x - 90, y - 130), (x + 90, y - 130), (x + 90, y + 130), (x - 90, y + 130)], (0.31, 0.04, 0.10),
                shadow=False, lw=0)                                         # Father's velvet behind the sheet
        if HAND_54_GEMINI[0]:                                               # 15 Dec: Gemini's hand (Tomas's pick), the
            kit.cut(k, [(x - 90, y + 86), (x + 90, y + 80), (x + 90, y + 130), (x - 90, y + 130)], (0.27, 0.03, 0.09),
                    shadow=True, lw=2.0)                                    # pocket's lip lowered below the hand (the
            _gemini_54(k)                                                   # work frame); v2: Gemini's paper and hand as
                                                                            # one piece (Tomas: a gap palm / our invoice)
            return {}
        if not HAND_54[0]:
            p2.invoice(k, x - 4, y - 8, 1.0, ang=-0.04)
        else:
            _hand_54(k, x, y)
        kit.cut(k, [(x - 90, y + 50), (x + 90, y + 44), (x + 90, y + 130), (x - 90, y + 130)], (0.27, 0.03, 0.09),
                shadow=True, lw=2.0)                                        # the pocket's edge over its bottom
        return {}
    return dict(cam=(INS[0], INS[1], 4.2), state=dict(tag="TODAY", chair="none", needle="orange"), behind=[],
                draw=draw, insert=True, hands=("father: -, sheet_hold; pam: -, -" if HAND_54[0] else "pam: -, -"),
                note="insert: COFFEE MACHINE REPAIR · $80 · UNPAID, going into his inside pocket")


# ---- 5.6 / 5.8 I: the robot's screen --------------------------------------------------------------------------------
def s56():
    return A2.close_spec(*STATION, "the robot's screen: UPTIME 100%", kind="UPTIME 100%", badge=False)


def s58():
    return A2.close_spec(*STATION, "the robot's screen: SALARY $0", kind="SALARY $0", badge=False)


# ---- 5.7 / 5.8b T: Don by the throne: the nod; then nodding at the numbers ------------------------------------------
def s57():
    def draw(k):
        import don_ps as dp
        B.contact(k, DON_T[0], DON_T[1], 34)
        return {"don": dp.don(k, DON_T[0], DON_T[1], 0.60, "stand", "squint", (0, 1.0), lean=0.07)["head"]}
    return dict(cam=A1._cam("T"), state=dict(tag="TODAY", chair="none", needle="orange"), behind=[], draw=draw,
                hands="don: quiet, quiet", note="Don by the throne: mid-yawn his eyes close, his head nods (key 2 of 3)")


def s58b():
    def draw(k):
        import don_ps as dp
        B.contact(k, DON_T[0], DON_T[1], 34)
        return {"don": dp.don(k, DON_T[0], DON_T[1], 0.60, "stand", "smug", (-1.5, 0.1), chin=3)["head"]}
    return dict(cam=A1._cam("T"), state=dict(tag="TODAY", chair="none", needle="orange"), behind=[], draw=draw,
                hands="don: quiet, quiet", note="Don nods at the robot's numbers like an investor: DON: \"Excellent margins.\"")


# ---- 5.10 W: Don tilts the throne's back to show it to Father -------------------------------------------------------
BACK_PT = [(401, 342)]   # Tomas A: the back's LEFT gold edge (free; its right edge was behind his body)                       # the back's right gold edge at his hand's height (dry-fitted below)


def _fit_palm():
    """Don's screen-right arm (Tomas A: he stands at the throne's left) whose palm lands on BACK_PT (dry draws)."""
    import cairo
    import don_ps as dp
    best = None
    for sh in range(20, 170, 4):                       # try 2: the elbow may bend further (60 was the limit: 37 px)
        for el in range(-60, 150, 10):
            k = kit.Ctx(cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 8, 8)), 0)
            pose = (-8, 0, sh, el)
            o, held = rh.without_hands(k, lambda: dp.don(k, DON_510[0], DON_510[1], 0.60, pose, "grin", (1, -0.2),
                                                         hands=False), (1,))
            hx, hy = held[1]["dev"]; d = held[1]["d"]; n = math.hypot(*d); w = held[1]["w"]
            tx, ty = hx + d[0] / n * 0.5 * w, hy + d[1] / n * 0.5 * w
            e = math.hypot(tx - BACK_PT[0][0], ty - BACK_PT[0][1])
            if best is None or e < best[0]:
                best = (e, pose)
    return best[1], best[0]


def s510():
    pose, err = _fit_palm()

    def draw(k):
        import don_ps as dp
        import hands_ps as hp
        h = {"father": father_seat(k, (-1, 0.2))["head"]}
        import hands_lr
        hands_lr.figure()
        B.contact(k, DON_510[0], DON_510[1], 34)
        import rv_gemini_hands as gh
        gem = "D-510" in gh.POSES_ON                           # 20 Dec (step 7b, D4): both hands = the Gemini paint
        o, held = rh.without_hands(k, lambda: dp.don(k, DON_510[0], DON_510[1], 0.60, pose, "grin", (1, -0.2),
                                                     hands=False), (0, 1) if gem else (1,))
        hh = held[1]
        x, y, d, w = rh._local(k, hh)
        rh.prop(k, "the throne's back", BACK_PT[0][0] - 8, BACK_PT[0][1] - 10, 16, 20)
        if gem:
            gh.lay(k, "D-510", DON_510[0], DON_510[1], 0.60, "don")
        else:
            hp.draw(k, "palm", x, y, w, hh["skin"], d, hh["arm"])
        h["don"] = o["head"]
        return h
    return dict(cam=CAM_510, state=dict(tag="TODAY", chair="none", needle="orange", throne_lean=0.14), behind=[],
                draw=draw, hands="father: quiet, quiet; don: quiet, palm; " + B.PAM,
                note="Don, proud, tilts the throne's back to show Father (palm on its gold edge, fit %.0f px): DON: "
                "\"Executive infrastructure.\"" % err)


# ---- 5.11 L: Father seated, the report in his pinch: doubt ----------------------------------------------------------
def s511():
    def draw(k):
        B.contact(k, S.MARKS["chair"][0], S.MARKS["chair"][1], 34)
        of = rpo.father_folding(k, S.MARKS["chair"][0], S.MARKS["chair"][1], B.F_S, "A", chair_s=B.CS,
                                look=(-0.5, 0.7), arms=(-30, -125, 30, -26), hold=(0,),
                                chair_fn=lambda k_, x, f: p2.chair(k_, x, f, B.CS, "fixed"))
        RL.held_sheet(k, of["held"][0], lambda k_, P: p2.report(k_, P[0], P[1] + 22 * 0.7, 0.7, u=0.0),
                      "the report", 22, 32, pose="PINCH")
        return {"father": of["head"]}
    return dict(cam=B.CAM_L, state=dict(tag="TODAY", chair="none", needle="orange"), behind=[], draw=draw,
                hands="father: sheet_hold, quiet; " + B.PAM, note="Father, seated, the report in his fingertips: doubt")


# ---- 5.11b I: the dial, the needle in the orange, nobody looking ----------------------------------------------------
def s511b():
    MX, MY, MS = A3.MX, A3.MY, A3.MS
    cx, cy = MX + p2.DIAL[0] * MS, MY + p2.DIAL[1] * MS
    return dict(cam=(cx - 8, cy + 4, 7.0), state=dict(tag="TODAY", chair="none", needle="orange"), behind=[],
                draw=lambda k: {}, insert=True, hands="pam: -, -", note="the dial: the needle in the orange, nobody looking")


SHOTS = {"5.1": s51, "5.2": s52, "5.3": s53, "5.4": s54, "5.6": s56, "5.7": s57, "5.8": s58, "5.8b": s58b,
         "5.9": B.SHOTS["5.9"], "5.10": s510, "5.11": s511, "5.11b": s511b}
CAMS = {"5.1": "R", "5.2": "L", "5.3": "L", "5.4": "I", "5.6": "I", "5.7": "T", "5.8": "I", "5.8b": "T", "5.9": "L",
        "5.10": "W", "5.11": "L", "5.11b": "I"}


if __name__ == "__main__":
    A1.SHOTS.update(SHOTS); A1.CAMS.update(CAMS)
    sids = sys.argv[1:] or list(SHOTS)
    A1.sheet(os.path.join(EP, "rv_board4_act5_v1.png"), sids, "act V v1")
