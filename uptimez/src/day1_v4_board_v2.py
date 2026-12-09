"""Day One v4: BOARD of the whole film (stills only, no animation), with the canon looks:
Sofía = sofia_v4, Don = don_v4, Pam = pam_mf (office purple, readers), the machine = dh_props.coffee_machine
with the fist. The robot stays the Day One desk robot (DON 2.0): that is this episode's form of the one robot.
Staging, bubbles and timing of the middle (9:02 .. 17:00) are loop v3's, unchanged; the opening and the end are new.
Decided here and flagged for Tomas: she wears the DAY 1 sticker to the end (so the last frame can be frame 0),
and the clock cards move to the top band.
v2 (9 Dec, after Tomas's "tinka"): the join is drawn from BOTH ends and compared; the partition slides shut
at the end (so the set is the 9:00 set again); no mug at 17:00 and she never gets the approved cup (the note
drops back first), so nothing is in her hands at the join; Don's pressing arm is his shirt; two crowded
shots reframed.
Usage: python3 day1_v4_board_v2.py [out_dir]  ->  day1_v4_board_v2.png"""
import numpy as np
import math, os, sys
import cairo
import kit, pt42
import sofia_v4 as s4
import don_v4, pam_mf, dh_props
import day1_kit as dk
import day1_sb_v3 as sb
import day1_anim_v2 as av2
import day1_machine_sheet_v5 as m
import day1_motion_test_v4 as mt
from kit import Ctx, rect, grain, INK

_person = pt42._orig_person


def person(k, name, x, feet, s=1.0, pose="stand", face="neutral", seed=1, look=(0, 0), seated=False, badge=True):
    if name == "DON":
        return don_v4.don(k, x, feet, s, pose=pose, face=face, look=look, seed=seed)
    if name == "PAM":
        try:
            return pam_mf.pam(k, x, feet, s, pose=pose, face=face, look=look, seed=seed)
        except Exception:
            return _person(k, name, x, feet, s, pose, face, seed, look, seated, badge)
    return _person(k, name, x, feet, s, pose, face, seed, look, seated, badge)


MACH = dict(state="waiting", flap=0.0, fist=None, needle=2.6, lamp=None)


def machine(k, x, y, s=1.0, state="waiting", pour=0.0, **kw):
    """waiting: the taped note. approved: the machine lifts the note like a flap and pours; lamp green."""
    ok = state == "approved"
    dh_props.CUP_XS[0] = (4,)
    dh_props.NOTE[0] = ("WAITING FOR", "APPROVAL", 10.5)
    try:
        dh_props.coffee_machine(k, m.MX, y, 1.0, "ok" if ok else "broken", t=0.4)
    finally:
        dh_props.CUP_XS[0] = (-30, 4); dh_props.NOTE[0] = ("OUT OF", "ORDER", 13.5)
    c = k.c
    c.save(); c.translate(m.MX, y)
    if ok:                                                 # the note, flipped up on its tape
        rect(k, -36, -66, 80, 7, (0.99, 0.98, 0.92), 2290, shadow=False, lw=1.6)
        c.set_source_rgba(0.85, 0.80, 0.55, 0.9); c.rectangle(-5, -62, 18, 8); c.fill()
    bx, by, br = m.BUTTON
    kit.ellipse(k, bx, by, br + 2.5, br + 2.5, dh_props.STEEL_D, 960, shadow=False, lw=1.8)
    kit.ellipse(k, bx, by, br, br, (0.86, 0.14, 0.14), 961, shadow=False, lw=2)
    c.restore()


class Patch:
    def __enter__(self):
        self.old = (av2.sf, dk.coffee_maker, pt42._orig_person, av2.state, list(sb.CARDS))
        self.body = kit.PEOPLE["DON"]["body"]; kit.PEOPLE["DON"]["body"] = don_v4.SHIRT      # his pressing arm is his shirt
        av2.sf, dk.coffee_maker, pt42._orig_person = mt.SofProxy, machine, person
        st0 = self.old[3]

        def state(t):
            s = st0(t); s["sof_badge"] = "day1"
            if t >= 20.2:                                   # 17:00: Pam's mug was eight hours ago
                s["sof_mug"] = False
                if s.get("sof_named") == "mug" or s["sof_pose"] == "mug":
                    s["sof_pose"] = "stand"
            return s
        av2.state = state
        sb.CARDS[:] = [(t0, lbl, (270, 150)) for t0, lbl, _ in sb.CARDS]      # top band
        mt.LEAN[0] = 0.0
        return self

    def __exit__(self, *a):
        av2.sf, dk.coffee_maker, pt42._orig_person, av2.state = self.old[:4]
        sb.CARDS[:] = self.old[4]
        kit.PEOPLE["DON"]["body"] = self.body


def old_shot(t, cam=None):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960)
    c = cairo.Context(surf); c.set_source_rgb(1, 1, 1); c.paint()
    k = Ctx(c, 0)
    with Patch():
        for t0, t1, cam0, bub, ding in sb.SHOTS:
            if t0 <= t < t1:
                fn = av2.make_shot(t0, t1, cam or cam0, bub, ding) if cam else dict((a, f_) for a, _, f_ in av2.PANELS)[t0]
                fn(k, t, t - t0)
    grain(k, 0.06)
    return surf


EVENING = dict(sof_badge="day1", sof_mug=False, train=None, pressed=False, don_press=False, pour=0.0, overflow=0.0)


def new_shot(f, evening=None, grade=0.0):
    """The opening's shot. evening=part: the same shot drawn from the 17:00 state (part 1 = partition open .. 0 = shut)."""
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960)
    if evening is not None:
        mt.BASE_T[0] = 24.9; mt.EXTRA[0] = dict(EVENING, part=evening)
    old = pt42._orig_person, kit.PEOPLE["DON"]["body"]
    pt42._orig_person = person; kit.PEOPLE["DON"]["body"] = don_v4.SHIRT
    try:
        mt.frame(f, surf)
    finally:
        mt.BASE_T[0] = 0.45; mt.EXTRA[0] = {}
        pt42._orig_person, kit.PEOPLE["DON"]["body"] = old
    if grade:
        c = cairo.Context(surf); c.set_operator(cairo.OPERATOR_MULTIPLY)
        c.set_source_rgb(1.0, 1 - 0.07 * grade, 1 - 0.17 * grade); c.paint()
    return surf


def card(surf, text):
    c = cairo.Context(surf); k = Ctx(c, 0)
    c.save(); c.translate(270, 150); c.rotate(-0.05)
    c.select_font_face(kit.FONT); c.set_font_size(76); e = c.text_extents(text)
    rect(k, -e.x_advance / 2 - 24, -54, e.x_advance + 48, 92, (1, 1, 1), 1400, lw=3)
    c.move_to(-e.x_advance / 2, 27); c.set_source_rgb(*INK); c.show_text(text); c.restore()
    return surf


def end_machine(approved, fist=False):
    """Close on the machine at 17:00 (evening grade off for the board)."""
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960)
    c = cairo.Context(surf); c.set_source_rgb(*kit.WALL); c.paint()
    k = Ctx(c, 0)
    c.save(); c.translate(270, 480); c.scale(3.0, 3.0); c.translate(-m.MX, -700)
    rect(k, -400, 640, 1600, 16, (0.62, 0.5, 0.36), 102, shadow=False, lw=2)
    dk.counter(k, -60, 200, sb.COUNTER)
    machine(k, 0, sb.COUNTER, state="approved" if approved else "waiting")
    c.restore(); grain(k, 0.06)
    return surf


SHOTS = [
    ("NEW 0:00  FRAME 0: the fist is already up (she pressed at the end of the film)", lambda: new_shot(31)),
    ("NEW 0:00.2  insert: the fist knocks her hoop", lambda: new_shot(36)),
    ("NEW 0:00.5  she recoils, the arm goes back", lambda: new_shot(42)),
    ("NEW 0:01.5  the machine sits there; her look. Card 9:00 (top)", lambda: card(new_shot(84), "9:00")),
    ("0:03  Don: I approve everything.", lambda: old_shot(4.2)),
    ("0:05.6  Don: Trained it myself. (tie tug, the robot copies)", lambda: old_shot(6.4)),
    ("0:07.6  Don: Pam?", lambda: old_shot(8.5)),
    ("0:09  Pam points, never looks up", lambda: old_shot(9.3)),
    ("0:09.6  the partition slides, the approval train, DING", lambda: old_shot(10.75)),
    ("0:11.6  her eyebrow", lambda: old_shot(11.9)),
    ("0:12.2  Sofia: Can you help me?", lambda: old_shot(13.2)),
    ("0:14.4  robot: Pam?", lambda: old_shot(15.3)),
    ("0:16.8  Don: Perfect.", lambda: old_shot(17.3)),
    ("0:17.8  Pam looks at us", lambda: old_shot(18.3)),
    ("0:18.8  Pam brings her coffee (reframed)", lambda: old_shot(19.7, (545, 640, 1.7))),
    ("0:20.2  17:00, robot: Can you help me? (reframed, no mug)", lambda: old_shot(21.3, (345, 640, 2.0))),
    ("0:22  Sofia: Pam?  (she is one of them)", lambda: old_shot(22.4, (310, 640, 2.0))),
    ("0:22.8  Don presses APPROVE without looking (reframed)", lambda: old_shot(23.3, (520, 585, 2.0))),
    ("NEW 0:23.6  APPROVED: the machine lifts its own note and pours", lambda: end_machine(True)),
    ("NEW 0:24.1  before she can take it the note drops back. WAITING again", lambda: end_machine(False)),
    ("NEW 0:24.4  she presses again (evening light, partition open)", lambda: new_shot(7, evening=1.0, grade=1.0)),
    ("NEW 0:24.7  the fist comes up; the partition slides shut, the light turns to morning", lambda: new_shot(17, evening=0.5, grade=0.5)),
    ("NEW 0:25  LAST FRAME, drawn from 17:00 = FRAME 0", lambda: new_shot(31, evening=0.0)),
]


def main(out):
    cols, tw, th = 6, 300, 533
    rows = math.ceil(len(SHOTS) / cols)
    W, H = 20 + cols * (tw + 12), 50 + rows * (th + 58)
    sheet = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(sheet); c.set_source_rgb(0.96, 0.95, 0.93); c.paint()
    c.select_font_face("Inter", 0, 1); c.set_font_size(20); c.set_source_rgb(0.1, 0.1, 0.1)
    c.move_to(20, 30); c.show_text("HOW SOFIA SURVIVED DAY ONE · v4 board · canon looks · stills only")
    for i, (lbl, fn) in enumerate(SHOTS):
        x, y = 20 + (i % cols) * (tw + 12), 50 + (i // cols) * (th + 58)
        try:
            s = fn()
            c.save(); c.translate(x, y); c.scale(tw / 540, tw / 540); c.set_source_surface(s, 0, 0); c.paint(); c.restore()
        except Exception as e:                              # a shot that cannot be drawn yet is shown as such
            c.set_source_rgb(0.8, 0.3, 0.3); c.rectangle(x, y, tw, th); c.fill(); print("FAILED:", lbl, repr(e))
        c.select_font_face("Inter", 0, 1); c.set_font_size(12.5)
        c.set_source_rgb(0.75, 0.1, 0.1) if lbl.startswith("NEW") else c.set_source_rgb(0.1, 0.1, 0.1)
        words, line, yy = lbl.split(" "), "", y + th + 16
        for w in words:
            if c.text_extents(line + " " + w).x_advance > tw - 4:
                c.move_to(x, yy); c.show_text(line.strip()); line, yy = "", yy + 15
            line += " " + w
        c.move_to(x, yy); c.show_text(line.strip())
    sheet.write_to_png(os.path.join(out, "day1_v4_board_v2.png"))
    a, z = new_shot(31), new_shot(31, evening=0.0)
    d = np.abs(np.frombuffer(a.get_data(), np.uint8).astype(int) - np.frombuffer(z.get_data(), np.uint8).astype(int)).reshape(960, 540, 4).max(2)
    ys, xs = np.where(d > 12)
    print(f"JOIN: last frame (from 17:00) vs frame 0 (from 9:00): mean {d.mean():.3f}, max {d.max()}", "differs in x %d..%d y %d..%d" % (xs.min(), xs.max(), ys.min(), ys.max()) if len(xs) else "identical")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "sofia-day-one"))
