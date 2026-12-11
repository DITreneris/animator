"""RUSH from behind: the canon sheet (Tomas 9 Dec: "paruošk Rush nugaros lapą"). Stills only, no render.
python3 rush_back_sheet.py OUT_DIR  ->  uptimez-rush-back-sheet.png"""
import os
import sys
import math
import cairo
import kit
import canon_hands
import rush_v3 as rv
import rush_back as RB
from pt_canon_sheets import base, t, wrap, box, clip, PAPER, TEAL, GREY
from kit import INK


def guide(c, x0, x1, y, label):
    c.save(); c.set_source_rgba(0.55, 0.55, 0.60, 0.8); c.set_line_width(0.8); c.set_dash([4, 3])
    c.move_to(x0, y); c.line_to(x1, y); c.stroke(); c.restore()
    t(c, label, x1 + 4, y + 3, 7.5, col=GREY)


def sheet(out):
    canon_hands.setup(edition="2026-12-10")
    with canon_hands.people():
        surf, c, k = base("RUSH", "from behind · for over-the-shoulder shots · v3 back")
        # the back, big, on his teal wall
        box(c, 20, 76, 250, 470, fill=TEAL)
        clip(c, 20, 76, 250, 470); RB.rush_back(k, 145, 530, 1.22); c.restore()
        t(c, "BACK · NEUTRAL", 28, 540, 8.5, bold=True, col=(1, 1, 1))

        # turnaround: front and back at one scale, with the rig's lines
        t(c, "TURNAROUND (same rig, same scale)", 290, 92, 10, bold=True)
        box(c, 290, 100, 420, 300)
        clip(c, 290, 100, 420, 300)
        s, feet = 0.80, 388
        rv.rush(k, 390, feet, s, "stand", "neutral", seed=601)
        RB.rush_back(k, 560, feet, s)
        c.restore()
        bt = -300 * kit.PEOPLE["RUSH"]["h"] + 78
        for y_, lbl in ((feet + (bt - 94) * s, "head top"), (feet + (bt - 44) * s, "head centre"),
                        (feet + (bt + 14) * s, "shoulders"), (feet + bt * 0.45 * s, "waist"), (feet, "feet")):
            guide(c, 300, 652, y_, lbl)
        t(c, "front v3", 372, 398, 8.5, col=GREY); t(c, "back", 548, 398, 8.5, col=GREY)

        # poses from behind
        t(c, "POSES FROM BEHIND", 730, 92, 10, bold=True)
        poses = [("stand", dict(), "neutral"),
                 ("panic · arms up", dict(arms={-1: ("at", -70, -270, "quiet"), 1: ("at", 70, -270, "quiet")}), "panic"),
                 ("hands on head", dict(arms={-1: ("at", -44, -278, "palm"), 1: ("at", 44, -278, "palm")}), "frantic"),
                 ("reaching away (keys)", dict(arms={-1: ("at", -52, -262, "palm"), 1: ("at", 52, -262, "palm")},
                                               reach_away=True), "frantic"),
                 ("points up-left", dict(arms={-1: ("at", -96, -258, "point_t"), 1: (8, 0)}), "neutral"),
                 ("shrug", dict(arms={-1: ("at", -110, -186, "palm", "low"), 1: ("at", 110, -186, "palm", "low")}), "neutral")]
        faults = []
        for i, (lbl, kw, face) in enumerate(poses):
            x, y = 730 + (i % 3) * 152, 100 + (i // 3) * 150
            box(c, x, y, 146, 144, lbl)
            clip(c, x, y, 146, 130)
            r = RB.rush_back(k, x + 73, y + 126, 0.36, face=face, **kw)
            c.restore()
            for a_ in r["arms"]:
                faults += ["%s: %s" % (lbl, f_) for f_ in canon_hands.arm_check(*a_)]

        # reach: what the rig's arms can do (the over-the-shoulder constraint)
        t(c, "REACH (rig arms: two bones of 48, head r 50)", 290, 426, 10, bold=True)
        box(c, 290, 434, 420, 150)
        clip(c, 290, 434, 420, 150)
        cx_, feet2, s2 = 450, 662, 0.70
        sh = (cx_ + 40 * s2, feet2 + (bt + 14) * s2)
        R = 0.97 * 96 * s2
        c.set_source_rgba(0.30, 0.66, 0.66, 0.18); c.arc(sh[0], sh[1], R, 0, 2 * math.pi); c.fill()
        c.set_source_rgba(0.30, 0.66, 0.66, 0.9); c.set_line_width(1); c.set_dash([3, 3])
        c.arc(sh[0], sh[1], R, 0, 2 * math.pi); c.stroke(); c.set_dash([])
        RB.rush_back(k, cx_, feet2, s2, arms={-1: (-8, 0), 1: ("at", 112, -236, "point_t")}, lean=False)
        c.restore()
        wrap(c, "The teal disc is where his hand can go without a straight arm (a pole). In an over-the-shoulder "
                "shot, whatever he types on or presses must sit inside it: the screen comes to him, not his arm to "
                "the screen. Framing the loop's 4b-6b with this is the next step.", 296, 600, 8.5, 410, col=GREY)

        # colours and rules
        t(c, "COLOURS (as front v3)", 730, 426, 10, bold=True)
        sw = [("skin", RB.SKIN), ("hair", RB.HAIR), ("shirt", rv.SHIRT), ("seam", RB.SHADE),
              ("trousers", rv.TROUSER), ("belt", rv.BELT)]
        for i, (lbl, col) in enumerate(sw):
            x = 730 + i * 74
            c.set_source_rgb(*col); c.rectangle(x, 434, 66, 26); c.fill()
            c.set_source_rgb(*INK); c.set_line_width(0.8); c.rectangle(x, 434, 66, 26); c.stroke()
            t(c, lbl, x, 472, 8, bold=True)
            t(c, "#%02X%02X%02X" % tuple(int(v * 255) for v in col), x, 483, 7.5, col=GREY)
        y = wrap(c, "BUILT FROM HIS OWN RIG — kit.person and rush_v3 measures: head r 50 at body top - 44, body 86 "
                    "wide (94 at the hem), arm roots at +-40, two bones of 48, upper arm 19 wide, forearm 15, the "
                    "series hand; rush_v3's legs, belt (loops, no buckle) and shoes; the 5 deg hurry lean, mirrored.",
                 730, 506, 9, 450)
        y = wrap(c, "FROM BEHIND — no tie, pens or badge (all on his front). Hair over the whole back of the head to "
                    "a bumpy nape, sideburns over the ears; small ears (new: kit draws none in front; a back without "
                    "ears reads as a ball); the collar band and the yoke seam; the cowlick mirrored: up in a panic, "
                    "the usual curl otherwise.", 730, y + 4, 9, 450)
        if faults:
            print("\n".join(faults))
        y = wrap(c, "RULES — arms two fixed bones (canon_hands.arm_ik), the elbow out from behind; hanging and raised "
                    "arms in front of the head, a reach away (the keys) behind it; hands_lr.check_arms on every "
                    "pose (this sheet: %d faults)." % len(faults), 730, y + 4, 9, 450)

        # phone-size check
        t(c, "PHONE-SIZE CHECK (270 px tile)", 20, 580, 9, bold=True)
        tile = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 360)
        tc = cairo.Context(tile); tc.set_source_rgb(*PAPER); tc.paint(); tk = kit.Ctx(tc, 0)
        RB.rush_back(tk, 150, 350, 1.0); RB.rush_back(tk, 400, 350, 1.0, arms={-1: ("at", -70, -270, "quiet"), 1: ("at", 70, -270, "quiet")}, face="panic")
        c.save(); c.translate(20, 590); c.scale(0.45, 0.45); c.set_source_surface(tile, 0, 0); c.paint(); c.restore()
    surf.write_to_png(out)
    return faults


if __name__ == "__main__":
    d = sys.argv[1] if len(sys.argv) > 1 else "."
    os.makedirs(d, exist_ok=True)
    print("arm faults:", sheet(os.path.join(d, "uptimez-rush-back-sheet.png")))
