"""Approved. (E16): board v4, act III on the canon room (14 Dec, Tomas "proceed"): 3.1-3.6, 3.8, 3.9 as stills;
3.7 (the standing catch, Tomas A 14 Dec) as keys a/b/c + the cut-in. Same machine as act I (rv_board4_act1.still).

Reused, not drawn again: board v3's act III (rv_layouts: the panel text, the shudder lines, the tick, steam(), the tar
cup), rv_board4.client_with_mug (the canon fist round the caught mug, the mug first), rv_board4.s42's insert method
(the canon tapered arm from the frame's edge), props v2's machine on its mark with its own dial.

  python3 rv_board4_act3.py   ->  ../the-review/rv_board4_act3_v1.png (+ /tmp/rv_b4_<sid>.png)
"""
import math
import os
import sys

import rv_board4_act1 as A1
import rv_board4 as B
import rv_set_bp as S
import rv_props as pr
import rv_props2 as p2
import rv_hands as rh
import rv_poses as rpo
import rv_layouts as RL
import dh_cast as dc
import kit
import rv_keys as rk
import canon_enforce as CE

for _job in ("point", "fist", "quiet", "palm"):
    CE.job(_job)

EP = B.EP
MX, MY, MS = S.MARKS["machine"]                 # (800, 332, 0.62): on the desk
MUG = S.MARKS["mug"]                            # (752, 332)
CL = S.MARKS["client"]                          # (640, MID, 0.52)
CAM_E = A1._cam("E")
PANEL = (MX - 6 * MS / 0.72, MY - 108 * MS)     # board v3's panel place, on the canon machine
BUTTON = (MX - 30 * MS, MY - 34 * MS)           # try 3: low on the machine's front, so his arm reaches forward
                                                # and down (up at the panel it read "raises a hand / waves", board v3)
DON_M = (730, S.FRONT)                          # Don at the machine, in front of the desk (try 2: at 742 his hand met the
                                                # Client's, 9 px apart: hands_lr paired them, THUMB; try 3: 730, beside
                                                # the machine, not in front of it: the button then to his right)
PAM_E = "pam: quiet, quiet"                     # in E both her hands are inside the frame


def panel(k, text=True, button=True, pressed=False):
    if text:
        pr.screen(k, PANEL[0], PANEL[1], 25 * MS / 0.72, "HUMAN APPROVAL REQUIRED", shape="rect")
    if button and pressed:                                      # v2: pressed in: a dark ring, the green smaller, dimmer
        kit.ellipse(k, BUTTON[0], BUTTON[1], 5.6, 5.6, (0.10, 0.12, 0.12), 4811, shadow=False, lw=1.6)
        kit.ellipse(k, BUTTON[0] + 0.4, BUTTON[1] + 0.6, 3.4, 3.4, (0.12, 0.45, 0.20), 4810, shadow=False, lw=1.0)
    elif button:
        kit.ellipse(k, BUTTON[0], BUTTON[1], 5, 5, (0.20, 0.75, 0.30), 4810, shadow=False, lw=1.6)


def shudder(k):
    c = k.c; c.set_source_rgb(0.98, 0.95, 0.80); c.set_line_width(2.0); c.set_line_cap(1)
    for sd in (-1, 1):
        for i in range(3):
            x0 = MX + sd * (48 + i * 8) * MS; c.move_to(x0, MY - (100 - i * 14) * MS)
            c.line_to(x0 + sd * 7 * MS, MY - (96 - i * 14) * MS); c.stroke()
    c.set_line_cap(0)


def don_at(k, x, f, face="smug", look=(-1, -0.2), pose="stand", knee=0.0):
    import don_ps as dp
    import hands_lr
    hands_lr.figure()                  # the canon's own marker: his hands pair only with his (Prompt Telephone, 9 Dec)
    B.contact(k, x, f, 34)
    kw = dict(knee=knee) if knee else {}
    return dp.don(k, x, f, 0.60, pose, face, look, **kw)


def client(k, look=(1, 0.2), turn=0.0):
    import client_ps as cp
    import hands_lr
    hands_lr.figure()                  # try 3: THUMB paired his hand with Pam's behind him (one figure's reach)
    B.contact(k, CL[0], CL[1], 30)
    return cp.client(k, CL[0], CL[1], CL[2], look=look, turn=turn)


def father_seat(k, look):
    return rpo.father_folding(k, S.MARKS["chair"][0], S.MARKS["chair"][1], B.F_S, "C", chair_s=B.CS, look=look,
                              chair_fn=lambda k_, x, f: p2.chair(k_, x, f, B.CS, "fixed"))


# ---- 3.1 (Tomas A): an insert low on the tape: Don's shoes step over his own line; Father's chair feet behind ---------
def s31():
    def draw(k):
        father_seat(k, (1, 0.4))
        don_at(k, S.MARKS["tape"][0] - 8, 584, "neutral", (0.2, 1.0), knee=0.7)   # try 2: the line between his feet
        return {}
    return dict(cam=(S.MARKS["tape"][0] + 6, 586, 5.0),    # try 3: both legs whole (6.5 blew the knee up)
                state=dict(tag="TODAY", chair="none", needle="green"),
                behind=[], draw=draw, insert=True, hands="don: quiet, quiet",
                note="insert: Don's shoe steps over his own yellow line toward the counter; the cheap chair's feet on "
                "the tape behind (Father's side)")


# ---- 3.2 E: at the machine, the filter upside down; the Client watches; Pam doesn't move ----------------------------
def filter_upside_down(k):
    c = k.c
    x, y = MX - 4, MY - 132 * MS                                # on top of the machine, the cone point up
    kit.cut(k, [(x - 14, y), (x + 14, y), (x + 4, y - 18), (x - 4, y - 18)], (0.95, 0.93, 0.86), shadow=False, lw=1.6)


def s32():
    def draw(k):
        filter_upside_down(k)
        h = {"client": client(k, (1, 0.2))["head"]}
        h["don"] = don_at(k, *DON_M, "grin", (-1.6, -0.5))["head"]          # v2: proud, eyes to Father
        return h
    return dict(cam=CAM_E, state=dict(tag="TODAY", chair="none", needle="green"), behind=[], draw=draw,
                hands="client: quiet, quiet; don: quiet, quiet; " + PAM_E,
                note="Don at the machine for the first time: the filter on upside down; the Client watches; Pam "
                "doesn't move; Don turns to Father, proud")


# ---- 3.3 / 3.5 inserts: the panel; the needle ------------------------------------------------------------------------
def s33():
    return dict(cam=(PANEL[0], PANEL[1] + 6, 6.0), state=dict(tag="TODAY", chair="none", needle="green"), behind=[],
                draw=lambda k: (panel(k), {})[1], insert=True, hands="pam: -, -",
                note="the panel: HUMAN APPROVAL REQUIRED; the needle in the green")


def s35():
    cx, cy = MX + p2.DIAL[0] * MS, MY + p2.DIAL[1] * MS
    def footprint(k):                                           # v2b: where it stood: the uncovered strip of its old
        c = k.c                                                  # footprint, clean in the desk's dust (in the cast layer:
        x0 = MX - 7 + 44 * MS                                    # behind the desk, the top hid it)
        c.set_source_rgba(0.98, 0.95, 0.86, 0.55); c.rectangle(x0, MY - 3, MX + 46 * MS - x0, 3); c.fill()
        c.set_source_rgba(0.10, 0.08, 0.06, 0.6); c.set_line_width(0.8)
        c.move_to(MX + 46 * MS, MY - 3); c.line_to(MX + 46 * MS, MY); c.stroke()
        return {}
    return dict(cam=(cx - 8, cy + 4, 7.0), state=dict(tag="TODAY", chair="none", needle="yellow"), behind=[],
                marks=dict(machine=(MX - 7, MY, MS)), draw=footprint, insert=True, hands="pam: -, -",
                note="the needle in the yellow; the machine has walked a step toward the edge: its old footprint left behind")


# ---- 3.4 E: Don, eyes on Father, jabs the button with a fingertip (canon `point`) ------------------------------------
def _fit_point():
    """Don's screen-right arm pose whose fingertip (the wrist + 1.0 w along the hand) lands on BUTTON (dry draws)."""
    import cairo
    import don_ps as dp
    best = None
    for sh in range(10, 150, 6):
        for el in (20, 30, 40, 50):
            k = kit.Ctx(cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 8, 8)), 0)
            pose = (-8, 0, sh, el)
            o, held = rh.without_hands(k, lambda: dp.don(k, DON_M[0], DON_M[1], 0.60, pose, "grin", (-1, -0.2),
                                                         hands=False), (1,))
            hx, hy = held[1]["dev"]; d = held[1]["d"]; n = math.hypot(*d); w = held[1]["w"]
            tx, ty = hx + d[0] / n * 1.0 * w, hy + d[1] / n * 1.0 * w
            e = math.hypot(tx - BUTTON[0], ty - BUTTON[1])
            if best is None or e < best[0]:
                best = (e, pose)
    return best[1], best[0]


def s34():
    pose, err = _fit_point()

    def draw(k):
        import don_ps as dp
        import hands_ps as hp
        panel(k)
        B.contact(k, DON_M[0], DON_M[1], 34)
        o, held = rh.without_hands(k, lambda: dp.don(k, DON_M[0], DON_M[1], 0.60, pose, "grin", (-1, -0.2),
                                                     hands=False), (1,))
        h = held[1]
        x, y, d, w = rh._local(k, h)
        rh.prop(k, "the button", BUTTON[0] - 6, BUTTON[1] - 6, 12, 12)
        hp.draw(k, "point", x, y, w, h["skin"], d, h["arm"])
        return {"don": o["head"]}
    return dict(cam=(770, 300, 3.2), state=dict(tag="TODAY", chair="none", needle="green"), behind=[], draw=draw,
                hands="don: quiet, point; " + B.PAM,   # try 2: board v3's close (E: "raises a hand / waves" 2/2 twice)
                note="Don, eyes on Father, not the panel, jabs the button with a fingertip (fit %.0f px): "
                "\"Approved.\"" % err)


# ---- 3.6 E: a tick: only the Client's head turns; Don hasn't heard ---------------------------------------------------
def s36():
    def draw(k):
        c = k.c
        c.set_source_rgb(0.98, 0.95, 0.80); c.set_line_width(2.0); c.set_line_cap(1)
        for a_ in (-0.5, 0.0, 0.5):
            c.move_to(MX + 40 * MS + 5 * math.cos(a_), MY - 120 * MS + 5 * math.sin(a_))
            c.line_to(MX + 40 * MS + 12 * math.cos(a_), MY - 120 * MS + 12 * math.sin(a_)); c.stroke()
        c.set_line_cap(0)
        h = {"don": don_at(k, *DON_M, "smug", (-1, -0.2))["head"]}
        h["client"] = client(k, (1.6, -0.6), turn=0.25)["head"]   # v2: eyes, then the head to the machine; body still
        return h
    return dict(cam=CAM_E, state=dict(tag="TODAY", chair="none", needle="yellow"), behind=[], draw=draw,
                hands="client: quiet, quiet; don: quiet, quiet; " + PAM_E,
                note="a tick from the machine: only the Client's head turns to it; Don hasn't heard")


# ---- 3.8 I: the tar coffee, the spoon upright ------------------------------------------------------------------------
def s38():
    import da_cups as cups

    def draw(k):
        cups.install()
        x, y = MX - 60 * MS, MY + 1
        cups.cup_saucer(k, x, y, 1.0, state="rest")
        c = k.c
        c.set_source_rgb(0.03, 0.03, 0.03); c.save(); c.translate(x, y - 21); c.scale(1, 0.32)
        c.arc(0, 0, 16, 0, 2 * math.pi); c.restore(); c.fill()
        c.save(); c.translate(x, y - 22); c.scale(1, 0.85); c.arc(0, 0, 15, math.pi, 2 * math.pi); c.restore(); c.fill()
        c.move_to(x + 13, y - 22); c.curve_to(x + 16, y - 16, x + 15, y - 10, x + 13, y - 8)   # v2: a thick lip over
        c.curve_to(x + 11, y - 12, x + 11, y - 18, x + 11, y - 20); c.close_path(); c.fill()   # the rim, oozing
        c.set_source_rgba(1, 1, 1, 0.55); c.set_line_width(1.4)                                 # its gloss
        c.save(); c.translate(x - 5, y - 28); c.scale(1, 0.7); c.arc(0, 0, 7, 3.5, 4.7); c.restore(); c.stroke()
        kit.ellipse(k, x - 8, y - 31, 2.6, 2.4, (0.06, 0.06, 0.06), 4802, shadow=False, lw=0.9)   # one slow bubble
        c.set_source_rgba(1, 1, 1, 0.8); c.arc(x - 8.8, y - 31.8, 0.8, 0, 2 * math.pi); c.fill()
        for col, lw in ((kit.INK, 5), ((0.80, 0.82, 0.86), 3)):
            c.set_source_rgb(*col); c.set_line_width(lw); c.set_line_cap(1)
            c.move_to(x + 3, y - 28); c.line_to(x + 5, y - 52); c.stroke()
        c.set_line_cap(0)
        kit.ellipse(k, x + 5, y - 55, 4.5, 6, (0.80, 0.82, 0.86), 4801, shadow=False, lw=1.4)
        c.set_source_rgba(1, 1, 1, 0.75); c.set_line_width(1.6); c.set_line_cap(1)
        c.move_to(x - 9, y - 25); c.line_to(x - 4, y - 27); c.stroke(); c.set_line_cap(0)
        return {}
    return dict(cam=(MX - 60 * MS, MY - 30, 6.0), state=dict(tag="TODAY", chair="none", needle="yellow"), behind=[],
                draw=draw, insert=True, hands="pam: quiet, -",
                note="the cup: the coffee in one tar-like glug; the spoon stands upright in it by itself")


# ---- 3.9 L: Don sets the cup on the throne's armrest beside Father's chair; Father doesn't touch it ------------------
def s39():
    import da_cups as cups

    def draw(k):
        cups.install()
        tx, tf, ts = S.MARKS["throne"]
        cups.cup_saucer(k, tx + 106 * ts, tf - 178 * ts, cups.CUP_FLOOR, state="rest")   # on the right armrest
        h = {"father": father_seat(k, (-1.6, 0.5))["head"]}           # v2: his eyes on the cup
        h["don"] = don_at(k, 552, 540, "grin", (1, -0.2))["head"]     # v2: off the armrest (at 520 he hid the cup)
        return h
    return dict(cam=B.CAM_L, state=dict(tag="TODAY", chair="none"), behind=[], draw=draw,
                hands="father: quiet, quiet; don: quiet, quiet; " + B.PAM,
                note="Don has set the cup on the throne's armrest beside Father's chair; Father doesn't touch it, "
                "his eyes on it")


# ---- 3.4 (Tomas: two parts) a: the line where he is seen, his hand down; b: the insert, his fingertip on the button ---
def s34a():
    def draw(k):
        panel(k)
        return {"don": don_at(k, *DON_M, "grin", (-1.8, -0.4))["head"]}   # v2: a stronger look left, to Father
    return dict(cam=(770, 300, 3.2), state=dict(tag="TODAY", chair="none", needle="green"), behind=[], draw=draw,
                hands="don: quiet, quiet; " + B.PAM,
                note="a: Don beside the machine, eyes on Father, not the panel: \"Approved.\" (the line where he is "
                "seen, lesson 266)")


def s34b():
    import don_ps as dp
    import canon_hands as ch
    import da_cups as cups

    def draw(k):
        panel(k, pressed=True)
        w = cups.hand_w(0.60)
        ch.tap_insert(k, BUTTON[0], BUTTON[1], "left", w, rk.SKIN, cuff=rk.SHIRT, arm=-1)   # rv_keys: Don's skin, shirt
        import da_hand_gate as g_
        c_ = k.c
        g_.HANDS.append(dict(g="tap_insert", at=g_._f(c_, *BUTTON), d=(1.0, 0.0), d_user=(1.0, 0.0), arm=-1,
                             w=w * c_.get_matrix()[0] / g_.S[0]))
        return {}
    return dict(cam=(BUTTON[0] + 8, BUTTON[1] - 22, 6.5), state=dict(tag="TODAY", chair="none", needle="green"),
                behind=[], draw=draw, insert=True, hands="don: tap_insert, -; pam: -, -",
                note="b: insert: his fingertip (white shirt cuff, from the left) on the green button under HUMAN "
                "APPROVAL REQUIRED")


SHOTS = {"3.1": s31, "3.2": s32, "3.3": s33, "3.4a": s34a, "3.4b": s34b, "3.5": s35, "3.6": s36, "3.8": s38, "3.9": s39}
CAMS = {"3.1": "I", "3.2": "E", "3.3": "I", "3.4a": "C", "3.4b": "I", "3.5": "I", "3.6": "E", "3.8": "I", "3.9": "L"}

if __name__ == "__main__":
    A1.SHOTS.update(SHOTS); A1.CAMS.update(CAMS)
    sids = sys.argv[1:] or list(SHOTS)
    A1.sheet(os.path.join(EP, "rv_board4_act3_v1.png"), sids, "act III v1")
