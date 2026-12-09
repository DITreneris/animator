"""Downloads Expedition loop: the board v3, 9 bars of 56 frames (16.8 s), two key drawings a bar (9 Dec 2026).
v3 (second grill): frame 0 is RUSH facing us, already going down; Pam asks over it; the beard goes into the office
shredder in bar 8; bar 9 returns to the door.
Grill picks: Don's door with a DOWNLOADS plate; Don asks for the original; frame 0 = RUSH at the door from behind;
KEVIN stays; and after the set audit: no avalanche (he climbs out and shuts the door), Pam hands him FINAL (28).
Everything is drawn by the canon rigs and dlx_set; the hands here are placeholders for the canon hands pass.
Usage: python3 dlx_board.py OUT.png"""
import math
import random
import sys
import cairo
import kit
from kit import INK, text, file_sheet
import bp_set as bs
import canon_hands
import hands_lr
import speech
import dlx_set as D
import rush_dlx as RX
import kevin_v3 as KV
import pam_mf as pm
import pt_room as R
import dlx_loop as L
import don_v4 as dv

CAM_DESK = (762, 292, 2.4)                       # bars 5-6: Pam, the desk's end, RUSH (faces a quarter of the width)
CAM_TWO = (838, 288, 2.7)                        # bar 7: Don and RUSH
RUSH_DESK = (826, 452, 0.60)                     # at the desk's right end
HY_R = -300 * kit.PEOPLE["RUSH"]["h"] + 78 - 44
HY_D = -300 * kit.PEOPLE["DON"]["h"] + 78 - 44
HY_P = -300 * kit.PEOPLE["PAM"]["h"] + 78 - 44


def scr(cam, x, y):
    return 270 + cam[2] * (x - cam[0]), 480 + cam[2] * (y - cam[1])


def head(cam, mark, hy):
    x, y = scr(cam, mark[0], mark[1] + hy * mark[2])
    return (x, y, 50 * mark[2] * cam[2])


def sheet_at(k, x, y, label, w=44, rot=-0.08):
    """A FINAL sheet in world units, its whole name on it, big enough to read at phone size (polish checklist)."""
    label = "FINAL " + label
    w = max(w, 44)
    file_sheet(k, x, y, w, w * 0.62, "", 9000 + len(label), rot=rot)
    text(k, label, x, y + 0.5, w * 0.155, INK)


def pam(face="stare", look=(0.9, 0.3), pose="stand"):
    def d(k):
        hands_lr.figure()
        with canon_hands.people():
            pm.pam(k, *D.PAM_MARK, pose, face, look=look)
    return d


def clip_above_sill(k, fn):
    x, y, w, h = D.DOOR
    k.c.save(); k.c.rectangle(x - 60, 0, w + 120, y + h - 1); k.c.clip(); fn(k); k.c.restore()


def kevin_on_ledge(k, y3, s=0.8, x=404):
    k.c.save(); k.c.translate(x, y3(D.LEDGE_Y) - 5); k.c.rotate(math.radians(4)); k.c.translate(-x, -(y3(D.LEDGE_Y) - 5))
    KV.kevin(k, x, y3(D.LEDGE_Y) - 5, s, "sit")
    k.c.restore()


def rush_on_rope(k, x, feet, s, face, look):
    with canon_hands.people(left="fist", right="fist"):
        o = RX.rush_x(k, x, feet, s, "abseil", face, look=look, rope=False)
    hi = min(o["hands"], key=lambda p: p[1])
    D.rope_through(k.c, hi[0], o["hands"], s)
    return o


# ------------------------------------------------------------------ the eighteen drawings
def b1a(k):                                                              # frame 0: dlx_loop's own bar 1, with Pam's line over it
    L.b1_hook(k, 0)
    speech.draw(k, "Where's the final?", None, name="PAM")


def b1b(k):                                                              # 1.0 s: he is gone; the rope pulls the desk; she types
    j = 9.0

    def moved(fn):
        def d(k_, *a, **kw):
            k_.c.save(); k_.c.translate(j, 0); fn(k_, *a, **kw); k_.c.restore()
        return d
    keep = bs._counter, R.desk_things
    bs._counter, R.desk_things = moved(keep[0]), moved(keep[1])

    def rope(k_):
        k_.c.save(); k_.c.translate(j, 0); D.rope_anchor(taut=True)(k_); k_.c.restore()
    try:
        D.office(k, CAM_DESK, behind=[pam("stare", (0.2, 0.9), "type"), rope], door=1.0)
    finally:
        bs._counter, R.desk_things = keep


def b2a(k):
    def act(k_, y3):
        kevin_on_ledge(k_, y3)
        rush_on_rope(k_, 210, y3(D.LEDGE_Y) + 130, 0.95, "dlx_flat", (0, 1))
    D.cave(k, cam_y=600, action=act, rope=[], action_dark=0.90,
           lamp=(D.lamp_of(210, D.LEDGE_Y + 130 - 600, 0.95), (200, D.LEDGE_Y - 600 + 420)))


def b2b(k):
    k.c.save(); k.c.translate(270, 480); k.c.scale(1.32, 1.32); k.c.translate(-306, -350)

    def act(k_, y3):
        kevin_on_ledge(k_, y3)
        rush_on_rope(k_, 210, y3(D.LEDGE_Y) + 130, 0.95, "dlx_stare", (1, -0.2))
    D.cave(k, cam_y=600, action=act, rope=[], planes=(0, 1, 2, 3), action_dark=0.62,
           lamp=(D.lamp_of(210, D.LEDGE_Y + 130 - 600, 0.95), (404, D.LEDGE_Y - 600 - 110)), beam=0.36)
    k.c.restore()


def _bottom(k, face, look, pulled):
    def act(k_, y3):
        with canon_hands.people(right="fist"):
            o = RX.rush_x(k_, 200, y3(D.PILE_Y) - 70, 0.95, "dig", face, look=look)
        r = random.Random(5)
        for i in range(6):
            file_sheet(k_, 150 + i * 22 + r.uniform(-6, 6), y3(D.PILE_Y) - 84 + r.uniform(-10, 14), 92, 60, "", 7600 + i,
                       rot=r.uniform(-0.4, 0.4))
        if pulled:
            hx, hy = o["hands"][1]
            file_sheet(k_, hx + 30, hy - 8, 112, 76, "", 7700, rot=-0.08); text(k_, "FINAL (27)", hx + 30, hy - 7, 19, INK)
    hx_t = (330, D.PILE_Y - 1500 - 120) if not pulled else (320, D.PILE_Y - 1500 - 200)
    D.cave(k, cam_y=1500, action=act, rope=[(270, -80), (262, D.PILE_Y - 330)],
           lamp=(D.lamp_of(200, D.PILE_Y - 70 - 1500, 0.95), hx_t), beam=0.17, dark=0.80)


def b3a(k):
    _bottom(k, "dlx_flat", (1, 0.6), False)


def b3b(k):
    k.c.save(); k.c.translate(270, 480); k.c.scale(1.4, 1.4); k.c.translate(-290, -500)
    _bottom(k, "dlx_flat", (1, 0.2), True)
    k.c.restore()


def b4a(k):                                                              # up the same rope: his hat and shoulders over the sill
    def rush(k_):
        def r(k__):
            with canon_hands.people(left="fist", right="fist"):
                RX.rush_x(k__, D.RUSH_MARK[0], D.RUSH_MARK[1] + 78, D.RUSH_MARK[2], "abseil", "dlx_after", beard=1, lamp=0.0, rope=False)
        clip_above_sill(k_, r)
    D.office(k, D.CAM_DOOR, behind=[D.rope_anchor(taut=True), rush], door=1.0)


def b4b(k):                                                              # out, the door shut behind him; nobody looks
    def rush(k_):
        with canon_hands.people():
            RX.rush_x(k_, D.RUSH_MARK[0] - 26, D.RUSH_MARK[1] + 6, 0.54, "stand", "dlx_after", beard=1, lamp=0.0)
    D.office(k, D.CAM_DOOR, behind=[D.rope_anchor(to=(D.RUSH_MARK[0] - 12, D.RUSH_MARK[1] + 4)), rush], door=0.0)


def _office(k, cam, rush_face, rush_look, don=None, held=None, on_desk=None, rush_mark=RUSH_DESK, pam_look=(0.2, 0.9)):
    def people(k_):
        if don:
            hands_lr.figure()
            with canon_hands.people():
                dv.don(k_, *D.DON_MARK, "stand", don[0], look=don[1])
        hands_lr.figure()
        with canon_hands.people(right="fist" if held else "quiet"):
            o = RX.rush_x(k_, *rush_mark, "click" if held else "stand", rush_face, look=rush_look, beard=1, lamp=0.0)
        if held:
            hx, hy = o["hands"][1]
            sheet_at(k_, hx + 10, hy - 6, held)

    def desk(k_):
        if on_desk:
            sheet_at(k_, on_desk[1], bs.TOP_FRONT - 14, on_desk[0], rot=0.04)
    D.office(k, cam, behind=[pam("stare", pam_look)], on_desk=[desk], front=[people], door=0.0)


def b5a(k):
    _office(k, CAM_DESK, "dlx_after", (-1, 0), held="(27)")
    speech.draw(k, "Got it.", head(CAM_DESK, RUSH_DESK, HY_R), others=[head(CAM_DESK, D.PAM_MARK, HY_P)])


def b5b(k):                                                              # FINAL (27) on the desk; Pam does not look up
    _office(k, CAM_DESK, "dlx_after", (-1, 0.3), on_desk=("(27)", 790))


def b6a(k):                                                              # she slides the next one over, eyes on her screen
    _office(k, CAM_DESK, "dlx_after", (-1, 0.5), on_desk=("(28)", 776))
    speech.draw(k, "New version.", head(CAM_DESK, D.PAM_MARK, HY_P), others=[head(CAM_DESK, RUSH_DESK, HY_R)])


def b6b(k):                                                              # he takes it: one blink
    _office(k, CAM_DESK, "dlx_blink", (0, 0), held="(28)")


def b7a(k):
    _office(k, CAM_TWO, "dlx_after", (-1, 0), don=("neutral", (1, 0)), held="(28)", rush_mark=D.RUSH_FRONT)
    speech.draw(k, "Got the original?", head(CAM_TWO, D.DON_MARK, HY_D), others=[head(CAM_TWO, D.RUSH_FRONT, HY_R)])


def b7b(k):
    _office(k, CAM_TWO, "dlx_after", (0, 0), don=("neutral", (1, 0)), held="(28)", rush_mark=D.RUSH_FRONT)
    speech.draw(k, "Downloads.", head(CAM_TWO, D.RUSH_FRONT, HY_R), others=[head(CAM_TWO, D.DON_MARK, HY_D)])


CAM_SHRED = (560, 368, 2.6)                      # bar 8: the room's own shredder (ARCHIVE), RUSH behind it
RUSH_SHRED = (561, 474, 0.66)                    # over the slot
SLOT_Y = bs.SHRED_AT[1] - 119 * bs.SHRED_AT[2]   # the slot's line, world


def _shred(k, beard, fill, look):
    """The beard goes into the office shredder. He stands; the machine does it. beard 1..0: how much is left."""
    import acts_ob as ac
    x, feet, s = RUSH_SHRED
    hy = feet + RX.HY * s

    def rush(k_):
        hands_lr.figure()
        with canon_hands.people():
            RX.rush_x(k_, x, feet, s, "stand", "dlx_after", look=look, lamp=0.0)

    def whiskers(k_):                                                    # in front of the machine's top, down to the slot
        if beard <= 0:
            return
        c = k_.c
        c.save(); c.rectangle(0, 0, 960, SLOT_Y); c.clip()
        RX._in_lean(k_, x, feet)
        c.translate(0, -(1 - beard) * 150 * s)                           # it is pulled in from the end: the chin end goes last
        c.rectangle(0, hy + 10 * s + (1 - beard) * 150 * s, 960, 600); c.clip()
        RX.beard2(k_, x, hy + (1 - beard) * 150 * s, s)
        c.restore(); c.restore()
    keep, strip = ac.shredder, ac.STRIP
    ac.STRIP = RX.BEARD2
    ac.shredder = lambda k_, x_, f_, s_, fill=0.0, seed=20: keep(k_, x_, f_, s_, fill=fill_, seed=seed)
    fill_ = fill
    keep_s = bs._shredder

    def between(k_):                                                     # he stands in front of the cabinet, behind the shredder
        rush(k_); keep_s(k_)
    bs._shredder = between
    try:
        D.office(k, CAM_SHRED, front=[whiskers], door=0.0)
    finally:
        ac.shredder, ac.STRIP, bs._shredder = keep, strip, keep_s


def b8a(k):
    _shred(k, 1.0, 0.0, (0, 0))


def b8b(k):
    _shred(k, 0.0, 0.7, (0, 0))


def b9a(k):                                                              # wide: back at the door, opening it; Pam types
    def rush(k_):
        hands_lr.figure()
        with canon_hands.people():
            RX.rush_x_back(k_, D.RUSH_MARK[0] - 6, D.RUSH_MARK[1] + 4, D.RUSH_MARK[2])
    D.office(k, D.CAM_OFFICE, behind=[pam("stare", (0.2, 0.9), "type"), D.rope_anchor(to=(D.RUSH_MARK[0] + 6, D.RUSH_MARK[1])), rush],
             door=0.5)


def b9b(k):
    L.b1_hook(k, 0)


BARS = [("1", "Where's the final?", b1a, b1b, "Frame 0: RUSH on the DOWNLOADS sill, on the rope, going down backwards while Pam asks. 0.6 s: only his eyes and hat. 1.0 s: gone, the rope jerks the desk; Pam types.", "PAM (off): Where's the final?"),
        ("2", "KEVIN", b2a, b2b, "Down the rope. The lamp drops, then crosses the ledge: he is there. Hold; nobody moves.", ""),
        ("3", "The final", b3a, b3b, "The bottom. He looks through the paper and takes out one sheet: FINAL (27).", ""),
        ("4", "Back", b4a, b4b, "Up the same rope, with a beard. He shuts the door. The office is as it was.", ""),
        ("5", "Got it.", b5a, b5b, "He walks to the desk and puts FINAL (27) down. Pam does not look up.", "RUSH: Got it."),
        ("6", "New version.", b6a, b6b, "Pam slides FINAL (28) across, eyes on her screen. He takes it. One blink.", "PAM: New version."),
        ("7", "The original", b7a, b7b, "Don, passing. RUSH answers with the same face.", "DON: Got the original?  RUSH: Downloads."),
        ("8", "ARCHIVE", b8a, b8b, "The office shredder. He stands over it; the beard goes in from the end. The bin fills. Same face.", ""),
        ("9", "The door", b9a, b9b, "Wide: he is back at the door, opening it on black. Cut in as he turns: the last drawing is frame 0.", "")]


def board(out):
    import pt_canon_sheets as ls
    t, wrap, GREY = ls.t, ls.wrap, ls.GREY
    surf, c, k = ls.base("DOWNLOADS EXPEDITION", "board v3 · 9 bars, 16.8 s · hook from the front, the shredder")
    c.set_source_rgb(*ls.PAPER); c.rectangle(ls.W - 330, 20, 330, 24); c.fill()
    t(c, "UPTIMEZ INC. · BOARD", ls.W - 300, 34, 9, bold=True, col=GREY)
    w = 110; h = w * 16 / 9.0
    for i, (num, name, fa, fb, action, line) in enumerate(BARS):
        col, row = i % 5, i // 5
        x0, y0 = 20 + col * 236, 84 + row * 330
        t(c, "BAR %s · %s" % (num, name), x0, y0 - 4, 10, bold=True)
        t(c, "%.1f-%.1f s" % (i * 56 / 30.0, (i + 1) * 56 / 30.0), x0 + 178, y0 - 4, 8, col=GREY)
        for j, fn in enumerate((fa, fb)):
            x = x0 + j * (w + 6)
            c.save(); c.rectangle(x, y0, w, h); c.clip(); c.translate(x, y0); c.scale(w / 540.0, w / 540.0)
            fn(kit.Ctx(c, 0)); c.restore()
            c.set_source_rgb(0.25, 0.25, 0.27); c.set_line_width(1); c.rectangle(x, y0, w, h); c.stroke()
        y = wrap(c, action, x0, y0 + h + 13, 8.2, 222) or (y0 + h + 13)
        if line:
            t(c, line, x0, y0 + h + 66, 8.2, bold=True, col=(0.75, 0.15, 0.15))
    x0 = 20 + 4 * 236
    t(c, "THE LOOP", x0, 84 + 330 + 8, 10, bold=True)
    wrap(c, "Beard: on in bar 4, into the shredder in bar 8. Lamp: dead when he comes up, lights again in bar 1's hold "
            "as he sinks into the dark. Door: he shuts it in bar 4, opens it in bar 9. Sheets: (27) stays on Pam's desk "
            "edge out of bar 1's frame; (28) goes down with him. Last drawing = frame 0: one function draws both.",
         x0, 84 + 330 + 26, 8.2, 222, col=GREY)
    wrap(c, "Measured on these 18 drawings: canon hand and arm checks (hands_lr.check, check_arms). NOT checkable on "
            "stills: the bars' timing, the seam in motion, lips, whether the shredder reads at phone size in motion.",
         20, 752, 8.4, 1160, col=GREY)
    surf.write_to_png(out)


if __name__ == "__main__":
    board(sys.argv[1] if len(sys.argv) > 1 else "dlx_board_v3.png")
