"""Approved. (E16): board v4, act II on the canon room (14 Dec, Tomas "einam toliau"): 2.1, 2.3, 2.4, 2.5, 2.6 a/b.
Same machine as act I (rv_board4_act1.still: night v2, props v2, canon hands, the gates).

Reused, not drawn again: board v3's act II (rv_layouts.sofia_in_throne from dh_scenes, the robot close's oil drop and
NOTED., rv_poses.father_folding with the palm, robot_tg's HR badge), Sofía's rig with its canon opt-in
(sofia_ob.CANON: The Onboarding v21's canon hands: the clipboard by a pinch, the pearl pinch).

  python3 rv_board4_act2.py   ->  ../the-review/rv_board4_act2_v1.png (+ /tmp/rv_b4_<sid>.png)
"""
import math
import os
import sys

import rv_board4_act1 as A1                  # canon_enforce.setup() and the jobs run there
import rv_board4 as B
import rv_set_bp as S
import rv_props as pr
import rv_props2 as p2
import rv_hands as rh
import rv_poses as rpo
import rv_layouts as RL
import robot_ps as rp
import sofia_ob as so
import kit
import canon_enforce as CE

so.CANON[0] = True                           # Sofía's hands by the canon (opt-in, The Onboarding v21)
for _job in ("palm", "pinch", "quiet"):
    CE.job(_job)

EP = B.EP
SOF_S = 0.47
ROBOT_AT = (528, S.FRONT)                    # 2.3/2.4: where it rolls up to Father
DON_UP = (538, 528)                          # 2.1 try 2: Don up where he lay (his floor mark), between the throne and
                                             # Father (try 1, left of the throne, was cut by the frame's edge)
CAM_21 = B.CAM_L                             # try 2: W (450, 332, 1.8) cut Father's chair at its right edge (x 600; the
                                             # chair is at 603): L holds the throne and the chair both


def father_palm(k, look=(-1, -0.2)):
    """Father on the cheap chair (fixed), his screen-left palm up toward the throne: father_folding's arms and hands."""
    o = rpo.father_folding(k, S.MARKS["chair"][0], S.MARKS["chair"][1], B.F_S, "C", chair_s=B.CS, look=look,
                           arms=(-75, -55, 30, -26), hands=("palm", "quiet"),
                           chair_fn=lambda k_, x, f: p2.chair(k_, x, f, B.CS, "fixed"))
    return o["head"]


def sofia_throne(k, look=(0.3, -0.5)):
    o = A1.moved(k, A1.OLD2NEW[0], A1.DY_SEAT, lambda: RL.sofia_in_throne(k, "knowing", look))
    return (o[0] + A1.OLD2NEW[0], o[1] + A1.DY_SEAT)


def s21():
    def draw(k):
        import don_ps as dp
        h = {"sofia": sofia_throne(k)}
        h["father"] = father_palm(k, (-1, -0.2))
        h["don"] = rpo.don_on_back(k, *B.DON_FLOOR, 0.60, "B", cup=False, arm=(-30, 25, 35, -30), face="shock",   # v2: arms bent
                                   look=(1.0, -0.6))["head"]        # try 3: still on the floor, starting up (standing,
                                                                     # he covered Father's palm: try 2)
        return h
    return dict(cam=CAM_21, state=dict(tag="TODAY", chair="none"), behind=[], draw=draw,
                hands="sofia: -, quiet; father: palm, quiet; don: quiet, quiet; " + B.PAM,   # 19 Dec (hands plan step 3): her screen-left
                # hand is the clipboard pinch (SIDE_ROW "none" under CANON_HANDS_V5), and both her hands sit under the throne's
                # seat cut (rv_layouts.sofia_in_throne clips the rig at the seat): not seen; the hold is group G6 (Gemini).
                  # Sofía's canon pinch (sofia_ob.CANON) draws
                                                                          # canon_hands.pinch itself: unlogged, seen by eye
                note="Sofía is in the throne first, chin up; Father's palm up at her: no; Don, still on the floor, starting up")


SCREEN_R = 50 * 0.48 * 1.16                  # v2: one screen radius for every close (2.6a was 24, 2.6b 27.8)


def flat_face(k, sx, sy, look=(0, 0)):
    """its screen with the smile gone: dark, two dots, a flat line (board v3's 2.6a face), looking `look`."""
    c = k.c
    c.set_source_rgb(0.05, 0.08, 0.14); c.arc(sx, sy, SCREEN_R * 0.86, 0, 2 * math.pi); c.fill()
    c.set_source_rgb(0.55, 0.85, 1.0)
    ox, oy = look[0] * 4.0, look[1] * 3.0
    for ex in (-8, 9):
        c.arc(sx + ex + ox, sy - 8 + oy, 3.2, 0, 2 * math.pi); c.fill()
    c.set_line_width(2); c.move_to(sx - 7 + ox, sy + 8 + oy); c.line_to(sx + 7 + ox, sy + 8 + oy); c.stroke()


def robot_with_report(k, x, f, look=(1, -0.3), badge=True, out=True):
    arms = ((-8, 0), (112, 122)) if out else ((-8, 0), (22, 50))   # v2: out, level, toward Father; or withdrawn
    def body():
        return rp.robot(k, x, f, 0.48, arms=arms, look=look)   # try 2: the report up toward Father
    B.contact(k, x, f, 26)
    if badge:
        o = body()
    else:
        with RL.no_badge():
            o = body()
    gx, gy = o["hands"][1]
    p2.report(k, gx + (14 if out else 4), gy - (6 if out else 2), 0.6, u=0.0)
    return o


def s23():
    def draw(k):
        h = {"sofia": sofia_throne(k, (1, 0.2))}           # 15 Dec (continuity): still in the throne she took in 2.1
        h["father"] = father_palm(k, (-1, 0))              # v2: Father first: the robot is in front of him (FRONT plane;
        o_r = robot_with_report(k, *ROBOT_AT)              # drawn first, his leg covered the report)
        h["robot"] = o_r["head"]
        return h
    return dict(cam=CAM_21, state=dict(tag="TODAY", chair="none"), behind=[], draw=draw,
                hands="sofia: -, quiet; father: palm, quiet; " + B.PAM,   # 19 Dec: as 2.1 (G6)
                note="Sofía still in the throne; the robot rolls up holding out a report; Father's palm up before it can present it")


def robot_close(x, f, kind=None, badge=True, drop=False, flat=False, report=False):
    """board v3's close on the robot's screen (rv_layouts.robot_close), moved onto the canon marks."""
    def draw(k):
        c = k.c
        o = robot_with_report(k, x, f, (0, 0), badge, out=False) if report else None
        if o is None:
            B.contact(k, x, f, 26)
            if badge:
                o = rp.robot(k, x, f, 0.48, look=(0, 0))
            else:
                with RL.no_badge():
                    o = rp.robot(k, x, f, 0.48, look=(0, 0))
        sx, sy = o["screen"][:2]
        if kind:
            pr.screen(k, sx, sy, 50 * 0.48 * 1.16, kind)
        elif flat:
            flat_face(k, sx, sy)
        if drop:
            c.set_source_rgba(0.12, 0.11, 0.10, 0.55); c.set_line_width(1.8); c.set_line_cap(1)   # v2: a narrower trail
            c.move_to(sx + 9, sy - 8); c.line_to(sx + 14, sy + 6); c.stroke(); c.set_line_cap(0)
            c.save(); c.translate(sx + 15, sy + 15); c.scale(2.1, 2.1)
            c.move_to(0, -6); c.curve_to(5, 0, 5, 6, 0, 7); c.curve_to(-5, 6, -5, 0, 0, -6); c.close_path()
            c.set_source_rgb(0.12, 0.11, 0.10); c.fill_preserve(); c.set_source_rgb(0.62, 0.66, 0.72)
            c.set_line_width(0.9); c.stroke()
            c.set_source_rgba(1, 1, 1, 0.9); c.arc(-1.5, 1, 1.4, 0, 2 * math.pi); c.fill()
            c.restore()
        return {}
    return draw


def close_spec(x, f, note, **kw):
    return dict(cam=(x, f - 114 * 0.48 - 10, 5.0), state=dict(tag="TODAY", chair="none"), behind=[],
                draw=robot_close(x, f, **kw), insert=True, hands="pam: -, -", note=note)


STATION = S.MARKS["robot"][:2]
SOF_25 = (290, S.FRONT)                      # v2: 300 cut her ponytail (R ends at 344); the overlap with the robot stays                      # try 2: her ponytail inside R (306 cut it)


def s25():
    def draw(k):
        import robot_tg as rt
        with RL.no_badge():
            B.contact(k, STATION[0], STATION[1], 26)
            o_r = rp.robot(k, STATION[0], STATION[1], 0.48, look=(1, 0.2))
        flat_face(k, *o_r["screen"][:2], look=(1, 0.3))      # v2: the smile gone, eyes on its card on her jacket
        B.contact(k, SOF_25[0], SOF_25[1], 28)
        o_s = pr.sofia_ceo(k, SOF_25[0], SOF_25[1], SOF_S, "pinch", "knowing", look=(0.4, 0.6))   # v2: knowing, eyes on her card
        hx, hy = o_s["head"][:2]
        c = k.c                                             # the HR card on her jacket, just below the pinch
        c.save(); c.translate(hx + 12 * SOF_S, hy + 118 * SOF_S); c.scale(0.42, 0.42)
        rt.tg_badge(k, -29, -20, 5010)
        c.restore()
        return {"sofia": o_s["head"], "robot": o_r["head"]}
    return dict(cam=A1._cam("R"), state=dict(tag="TODAY", chair="none"), behind=[], draw=draw,
                hands="sofia: -, -",                      # 19 Dec (hands plan step 3): both hands are the Gemini patch laid on the finished
                #                                          still (rv_board4_patch, as CTM's "gemini"); before 15 Dec: her rig logs two; the canon pinch on the card is drawn by
                                                          # sofia_ob.CANON itself (unlogged, seen by eye)
                note="Sofía has the robot's HR card on her jacket, her pinch on it; the robot, badge gone, looks to "
                "its corner")


def s25i():
    """insert: the robot's chest at its station; Sofía's hand in from the frame's right edge (the canon tapered arm,
    her black CEO sleeve), the canon pinch v9 grip on the HR card's top edge, lifting it off its chest."""
    import robot_tg as rt
    import arm_taper
    import canon_hands as ch
    import da_cups as cups
    x, f = STATION
    with RL.no_badge():
        probe = {}

    def draw(k):
        c = k.c
        with RL.no_badge():
            B.contact(k, x, f, 26)
            o = rp.robot(k, x, f, 0.48, look=(1, 0.3))
        flat_face(k, *o["screen"][:2], look=(1, 0.4))
        bx, by = x - 4, f - 66                              # the card, just off its chest (where the badge hung)
        c.save(); c.translate(bx, by); c.rotate(-0.12); c.scale(0.42, 0.42)
        rt.tg_badge(k, -29, -20, 5010)
        c.restore()
        rh.prop(k, "the HR card", bx - 13, by - 9, 26, 18)
        w = cups.hand_w(SOF_S) * 0.9
        tip = (bx + 10, by - 9)                             # the card's top right corner
        import hands_v9_pinch as h9
        d = (-0.97, 0.24)                                   # try 2 (Tomas A): level, from her side (the right), at
                                                            # chest height; try 1 came down from the top right
        hx, hy = tip[0] - d[0] * h9.RIM_X * w, tip[1] - d[1] * h9.RIM_X * w
        ln = 40
        a1 = math.degrees(math.atan2(d[0], d[1]))           # kit angles (0 down, 90 right): the forearm along d
        sx, sy = hx - 2 * ln * math.sin(math.radians(a1)), hy - 2 * ln * math.cos(math.radians(a1))
        with ch.people("quiet", "quiet"):
            keep = kit.HAND[0]; kit.HAND[0] = lambda *a: None   # the arm without its hand: the pinch is drawn below
            try:
                arm_taper.arm(k, sx, sy, a1, 0, (0.10, 0.10, 0.12), so.SKIN, 9, ln=ln, w=w)
            finally:
                kit.HAND[0] = keep
        n = math.hypot(*d)
        for i in range(-2, 3):                               # her pearl bracelet across the wrist (sofia_ob.pearl)
            t = -0.15 * w                                    # just behind the wrist, up the forearm
            px = hx - d[0] / n * (0.98 * w) + (-d[1] / n) * i * 0.26 * w
            py = hy - d[1] / n * (0.98 * w) + (d[0] / n) * i * 0.26 * w
            so.pearl(k, px, py, 0.17 * w, 90 + i, lw=1.0)     # try 2b: larger, seen at 270 px
        import rv_gemini_hands as gh
        gem = gh.lay_here(k, "G7", "sofia")                  # 20 Dec (step 8, G7): her pinch = the Gemini paint
        if not gem:
            ch.pinch(k, hx, hy, w, so.SKIN, d, 1, pose="grip")
        import sofia_v4 as sv
        ex = x + 6 + 270 / 5.5                               # the frame's right edge (cam x + half width)
        ty = by - 30                                         # the tip of her ponytail, in at the edge above her arm
        c.save()
        c.move_to(ex + 4, ty - 26); c.curve_to(ex - 14, ty - 18, ex - 20, ty - 2, ex - 12, ty + 14)
        c.curve_to(ex - 6, ty + 6, ex - 2, ty - 4, ex + 4, ty - 6); c.close_path()
        c.set_source_rgb(*sv.HAIR); c.fill_preserve(); c.set_source_rgb(*kit.INK); c.set_line_width(1.4); c.stroke()
        c.move_to(ex - 4, ty - 16); c.curve_to(ex - 10, ty - 8, ex - 12, ty + 0, ex - 10, ty + 6)
        c.set_source_rgb(*sv.HAIR_SHINE); c.set_line_width(1.2); c.stroke()
        c.restore()
        import da_hand_gate as g_
        if not gem:
            g_.HANDS.append(dict(g="pinch", at=g_._f(c, hx, hy), d=d, d_user=d, arm=1,
                                 w=w * c.get_matrix()[0] / g_.S[0], contacts={"pads": g_._f(c, *tip)}))
        return {}
    return dict(cam=(x + 6, f - 66, 5.5), state=dict(tag="TODAY", chair="none"), behind=[], draw=draw, insert=True,
                hands="sofia: -, pinch",
                note="insert: Sofía's fingers take the HR card off the robot's chest; its face goes flat, eyes on it")


SHOTS = {"2.1": s21, "2.3": s23,
         "2.4": lambda: close_spec(*ROBOT_AT, "the robot's screen: POSITION VACANT (it left HR to apply)",
                                   kind="POSITION VACANT", report=True),
         "2.5i": s25i, "2.5": s25,
         "2.6a": lambda: close_spec(*STATION, "a: one oil drop on its cheek, a wet trail from its eye; the face flat",
                                    badge=False, drop=True, flat=True),
         "2.6b": lambda: close_spec(*STATION, "b: the screen goes flat: NOTED.", kind="NOTED.", badge=False)}
CAMS = {"2.1": "L", "2.3": "L", "2.4": "I", "2.5i": "I", "2.5": "R", "2.6a": "I", "2.6b": "I"}

if __name__ == "__main__":
    A1.SHOTS.update(SHOTS); A1.CAMS.update(CAMS)
    sids = sys.argv[1:] or list(SHOTS)
    A1.sheet(os.path.join(EP, "rv_board4_act2_v1.png"), sids, "act II v1")
