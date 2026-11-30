"""Secret Santa v6: the props of the new opening, in one place (30 Nov). The film's own drawings (props_ss, robot_ss,
pam_sheet_ss) with three episode-local changes the cold test of the v6 board asked for; those files are not edited:

- tag6: the tag as pam_sheet_ss.gift_tag draws it (big names), with the kiss print moved to the lower right corner,
  clear of PAM, a little over the tag's edge, and its bar to match. In v5 the kiss's bar sat against PAM and read as
  "her own name censored" (1 of 2).
- lips6: her lips in a kiss, the SAME outline as the print (props_ss.kiss), so the mouth and the print are one shape
  (kiss variant 3: 2 of 2 over a round pucker, "a snout, a button", and a narrow bow, "a beak").
- stamp_arm: the robot's arm on the stamp (v5's shot 13 arm: its own white-grey with ink, a joint and a cuff), so the
  stamp has an owner in every frame it is in ("who stamps?" 2 of 2).

  python3 ss6_props.py [out.png]   the props sheet
"""
import math
import sys

import cairo

import kit
import pam_sheet_ss as pss
import pam_ss as ps
import props_ss as props
import robot_ss as rs
import ss_set as S
from charsheets import corp
from kit import Ctx, INK

NAVY = (0.20, 0.20, 0.45)
ARM = (0.60, 0.62, 0.66)
KISS_AT, KISS_K = (24.0, 8.0), 0.52                     # the print: centre on the tag, scale of props.kiss
BARS = {"to": (-15, -15, 33, 12), "from": (-13, 2.5, 27, 12), "kiss": (14.5, 2.0, 18.0, 11.5)}
HOLE = (28.0, -9.0)        # v6.2: the string hole up in the tip (the kiss bar cut its lower half: "a black corner")
BAR_C = {k: (r[0] + r[2] / 2, r[1] + r[3] / 2) for k, r in BARS.items()}


def _outline(c):
    c.new_path(); c.move_to(-34, -20); c.line_to(26, -20); c.line_to(38, 0); c.line_to(26, 20); c.line_to(-34, 20); c.close_path()


def tag6(k, x, y, s, rot=-0.04, bars=(), state="signed", back=False):
    """state: "blank", "signed" (the names, no kiss) or "kissed". back: its other side (no print, no names)."""
    c = k.c
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    _outline(c)
    c.set_source_rgb(*pss.CREAM); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.6); c.stroke()
    hx = -HOLE[0] if back else HOLE[0]
    c.new_path(); c.arc(hx, HOLE[1], 3, 0, 2 * math.pi); c.set_source_rgb(*INK); c.stroke()
    if back:
        c.restore(); return
    corp(c, "TO:", -29, -6, 6.5, col=pss.GREY, bold=True)
    corp(c, "FROM:", -31, 11, 5.0, col=pss.GREY, bold=True)
    if state != "blank":
        corp(c, "DON", -14, -5, 10.5, col=NAVY, bold=True)
        pss.heart(c, 13, -9.5, 4.0, pss.RED)
        corp(c, "PAM", -12, 12, 10.5, col=NAVY, bold=True)
    if state == "kissed" and "kiss" not in bars:
        print6(c, KISS_AT[0], KISS_AT[1], KISS_K, ang=-0.16)
    c.save(); _outline(c); c.clip()                        # a bar never leaves the tag
    for key in ("to", "from", "kiss"):
        if key in bars:
            c.rectangle(*BARS[key]); c.set_source_rgb(0.08, 0.08, 0.10); c.fill_preserve()
            c.set_source_rgb(*pss.CREAM); c.set_line_width(1.4); c.stroke()
    c.restore()
    c.restore()


def print6(c, x, y, s, ang=-0.12):
    """The print of her kiss: props_ss.kiss without its crease ticks (at feed size they read as "lashes, a comb, a
    moustache" 2 of 2), the parting line kept."""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    c.new_path(); c.move_to(-16, 0); c.curve_to(-12, -9, -5, -9, 0, -3); c.curve_to(5, -9, 12, -9, 16, 0)
    c.curve_to(10, 11, -10, 11, -16, 0); c.close_path()
    c.set_source_rgb(*ps.ROSE); c.fill()                                 # her lips' own colour (v4: "a pale smudge")
    c.set_source_rgb(*ps.ROSE_LINE); c.set_line_width(1.3); c.set_line_cap(1)
    c.move_to(-13, 0.5); c.curve_to(-6, 2.2, 6, 2.2, 13, 0.5); c.stroke()
    c.set_line_cap(0)
    c.restore()


def bar_point(x, y, s, key, rot=-0.04):
    bx, by = BAR_C[key]
    return x + (bx * math.cos(rot) - by * math.sin(rot)) * s, y + (bx * math.sin(rot) + by * math.cos(rot)) * s


def lips6(c, x, y, s, press=0.0):
    """Her lips in a kiss at (x, y): props.kiss's outline. press 0..1: from her pout (tall, the parting line straight)
    to the print itself (v6.2, the props audit: "the pressed lips are tall and level, the print low and tilted: the eye
    has to find the shape again across the cut"): at press 1 the outline, its tilt and its curved parting line are
    print6's, scaled PRESS_S."""
    p = max(0.0, min(1.0, press))
    sx = s * (0.42 + (PRESS_S - 0.42) * p)
    sy = s * (0.66 + (PRESS_S - 0.66) * p)
    ang = -0.16 * p
    c.save(); c.translate(x, y); c.rotate(ang)
    c.save(); c.scale(sx, sy)
    c.new_path(); c.move_to(-16, 0); c.curve_to(-12, -9, -5, -9, 0, -3); c.curve_to(5, -9, 12, -9, 16, 0)
    c.curve_to(10, 11, -10, 11, -16, 0); c.close_path()
    c.restore()
    c.set_source_rgb(*ps.ROSE); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.6 * s); c.set_line_join(1); c.stroke()
    c.set_source_rgb(*ps.ROSE_LINE); c.set_line_width(1.4 * s); c.set_line_cap(1)
    bow = 1.7 * p                                                        # the parting line: straight -> the print's curve
    c.move_to(-13 * sx, 0.5 * sy); c.curve_to(-6 * sx, (0.5 + bow) * sy, 6 * sx, (0.5 + bow) * sy, 13 * sx, 0.5 * sy); c.stroke()
    c.set_line_cap(0)
    c.restore()


PRESS_S = 0.50                                     # v6.2: the pressed lips' scale (the print's outline, uniform)


def robot_edge(k, at=(-4, 14)):
    """The robot's body at the frame's corner (the film's shot 13 foreground), so the arm has an owner."""
    import waiter_kit as w
    kit.ellipse(k, at[0], at[1], 40, 36, w.BODY, 3, shadow=False, lw=2.4)


def stamp_arm(k, bx, by, lift, s=0.7, shoulder=(104, 30), weight=0, elbow=None):
    """The robot's stamp over (bx, by), lifted by `lift`, on its arm from the frame's edge. weight: impact lines.
    elbow: fixed (v6 film: the arm keeps to the frame's right edge and comes from one place both times)."""
    c = k.c
    down = lift < 1
    top = (bx, by - lift - 3 - 46 * s)                       # the knob
    ex, ey = elbow or ((shoulder[0] + top[0]) / 2 + 6, min(shoulder[1], top[1]) - 16)      # the elbow, above the line
    for col, lw in ((INK, 9.0), (ARM, 5.8)):
        c.set_source_rgb(*col); c.set_line_width(lw); c.set_line_cap(1); c.set_line_join(1)
        c.new_path(); c.move_to(*shoulder); c.line_to(ex, ey); c.line_to(top[0] + 2, top[1] + 2); c.stroke()
    kit.ellipse(k, ex, ey, 4.6, 4.6, (0.86, 0.87, 0.90), 44, shadow=False, lw=1.6)          # the joint
    rs.stamp_prop(k, bx, by - lift - 3, s, "down" if down else "up", 0.0, 7)
    kit.ellipse(k, top[0] + 3.5, top[1] + 4.5, 3.4, 3.0, ARM, 41, shadow=False, lw=1.5)     # its grip, beside the red knob (the knob stays whole)
    if weight and down:
        rs.impact_lines(c, bx, by, weight, s)
    c.set_line_cap(0); c.set_line_join(0)


def gift(c, top=112):
    c.set_source_rgb(0.97, 0.97, 0.95); c.rectangle(0, 0, 98, 174.3); c.fill()
    c.set_source_rgb(*S.RED); c.rectangle(-10, top, 120, 80); c.fill()
    c.set_source_rgb(*S.GOLD); c.rectangle(40, top, 14, 80); c.fill()


def sheet(out):
    W, H = 1500, 1010
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    c = cairo.Context(surf); c.set_source_rgb(0.97, 0.96, 0.93); c.paint()
    k = Ctx(c, 0)
    corp(c, "SECRET SANTA v6 · PROPS OF THE OPENING", 30, 44, 24, bold=True)
    corp(c, "the film's own props; the kiss print moved clear of PAM, her lips and the print one shape, the stamp on the robot's arm", 30, 68, 12.5, col=pss.GREY)

    def cell(x, y, w, h, label, note=""):
        c.set_source_rgb(1, 1, 1); c.rectangle(x, y, w, h); c.fill()
        c.set_source_rgb(0.80, 0.78, 0.74); c.set_line_width(1); c.rectangle(x, y, w, h); c.stroke()
        corp(c, label, x + 8, y + 18, 11.5, bold=True)
        if note:
            corp(c, note, x + 8, y + h - 9, 10, col=pss.GREY)

    # row 1: the tag's states
    corp(c, "THE TAG, in the order of the first second", 30, 104, 13, bold=True)
    states = [("its back (frame 0, last frame)", dict(back=True)), ("blank (the film's end)", dict(state="blank")),
              ("signed", dict(state="signed")), ("kissed", dict(state="kissed")),
              ("THUNK 1: DON", dict(state="kissed", bars=("to",))), ("THUNK 2: the kiss", dict(state="kissed", bars=("to", "kiss"))),
              ("the film's end: all three", dict(state="kissed", bars=("to", "from", "kiss")))]
    for i, (lab, kw) in enumerate(states):
        x = 30 + i * 208
        cell(x, 114, 200, 150, lab)
        tag6(k, x + 96, 196, 2.3, **kw)

    # row 2: the kiss, the stamp, the lipstick
    y2 = 300
    corp(c, "THE KISS: her lips and the print are one outline", 30, y2 - 10, 13, bold=True)
    cell(30, y2, 408, 300, "her lips (kiss variant 3)  ·  pressed  ·  the print", "the match cut: lips at the lens, then the print in the same place")
    lips6(c, 110, y2 + 150, 5.2)
    lips6(c, 238, y2 + 150, 5.2, press=1.0)
    print6(c, 366, y2 + 150, 2.6, ang=-0.16)
    corp(c, "THE STAMP: one bar a hit, on the robot's arm", 462, y2 - 10, 13, bold=True)
    cell(462, y2, 560, 300, "up  ·  down, THUNK  ·  lifted off a finished bar", "the rubber face is one bar wide; the black appears only after contact")
    for i, (lift, bars, wt) in enumerate(((30, (), 0), (0, ("to",), 2), (22, ("to",), 0))):
        c.save(); c.rectangle(462 + i * 186 + 4, y2 + 24, 180, 250); c.clip()
        c.translate(462 + i * 186 + 6, y2 + 30); c.scale(1.78, 1.78)
        tag6(k, 46, 96, 1.15, state="kissed", bars=bars)
        bx, by = bar_point(46, 96, 1.15, "to")
        stamp_arm(k, bx, by, lift, 0.62, shoulder=(104, 22), weight=wt)
        c.restore()
    corp(c, "THE LIPSTICK and THE GIFT", 1046, y2 - 10, 13, bold=True)
    cell(1046, y2, 424, 300, "capped  ·  uncapped  ·  the tag on the gift", "not in the first second any more; it stays in the 0:02 line")
    props.lipstick(k, 1100, y2 + 250, 3.0, 0.0, 0.0, 5, cap_col=props.CAP_BLACK)
    props.lipstick(k, 1190, y2 + 250, 3.0, 0.0, 1.0, 6, cap_col=props.CAP_BLACK)
    c.save(); c.rectangle(1250, y2 + 30, 210, 240); c.clip(); c.translate(1250, y2 + 20); c.scale(2.15, 2.15)
    gift(c, 78); c.set_source_rgba(0, 0, 0, 0.16); c.rectangle(4, 76, 82, 4); c.fill()
    tag6(k, 46, 54, 1.15, state="kissed")
    c.restore()

    # row 3: feed size
    y3 = 640
    corp(c, "AT FEED SIZE (the tag as wide as it is on a phone, 135 px frame)", 30, y3 - 10, 13, bold=True)
    for i, (lab, kw) in enumerate(states[2:]):
        x = 30 + i * 150
        cell(x, y3, 142, 252, "")
        c.save(); c.rectangle(x + 3, y3 + 6, 135, 240); c.clip(); c.translate(x + 3, y3 + 6); c.scale(135 / 98.0, 135 / 98.0)
        gift(c); tag6(k, 46, 88, 1.22, **kw)
        c.restore()
        corp(c, lab, x + 4, y3 + 264, 9.5, col=pss.GREY)
    corp(c, "Rules kept: one prop, one shape, one place · a sign whole or out · the black only after contact ·", 800, y3 + 40, 12, col=INK)
    corp(c, "the print 2-3x bigger than v1's and in its own beat (lesson 305) · no new prop, no new metaphor.", 800, y3 + 60, 12, col=INK)
    corp(c, "Colours: cream tag, navy hand, red heart, dusty rose (lips, print, lipstick), ink bars.", 800, y3 + 90, 12, col=pss.GREY)
    surf.write_to_png(out)
    return out


if __name__ == "__main__":
    print(sheet(sys.argv[1] if len(sys.argv) > 1 else "/tmp/ss6_props_sheet_v1.png"))


CLOTH = (0.97, 0.95, 0.90)                        # v6.2 (Tomas 30 Nov, "Šluostė"): Don's polishing rag, white with red checks
CHECK = (0.84, 0.18, 0.20)
RUB = (1.5, 1.0)                                  # v6.2: the rub's circle (x, y radii, rag units)


def _rag_fill(c, path, ox):
    """The rag's colour with red check stripes (a kitchen rag: it reads as cloth, not a lump of ice cream)."""
    path(); c.set_source_rgb(*CLOTH); c.fill()
    c.save(); path(); c.clip()
    c.set_source_rgba(*CHECK, 0.85); c.set_line_width(2.6)
    for i in range(-6, 7):
        c.move_to(i * 6 + ox, -40); c.line_to(i * 6 + ox + 10, 40); c.stroke()
    c.set_source_rgba(*CHECK, 0.55)
    for i in range(-6, 7):
        c.move_to(-40, i * 6); c.line_to(40, i * 6 - 4); c.stroke()
    c.restore()
    path(); c.set_source_rgb(*kit.INK); c.set_line_width(1.8); c.stroke()


def cloth(c, x, y, s=1.0, ph=0.0):
    """Don's polishing rag bunched over his hand on the dome (his hand is under it: the open palm on the crown read
    as a fist three times; lesson 178, change the gesture). (x, y): the hand's centre; ph: the rub's phase, 0..1 a
    turn. A corner hangs from the bunch down the far side of his head and swings with the rub."""
    INK = kit.INK
    a = 2 * math.pi * ph
    ox, oy = RUB[0] * math.cos(a), RUB[1] * math.sin(a)                # v6.2 (props audit): the press travels round
    c.save(); c.translate(x + ox * s, y + oy * s); c.rotate(0.10 * math.sin(a)); c.scale(s, s)
    sw = 5 * math.sin(a - 1.2)                                         # the corner lags the hand

    def tail():
        c.new_path(); c.move_to(4, 4); c.curve_to(10, 8, 13 + sw * 0.4, 12, 12 + sw, 17)
        c.line_to(5 + sw, 16); c.curve_to(4, 12, 2, 9, -3, 6); c.close_path()

    def bunch():
        c.new_path(); c.move_to(-17, 3)
        c.curve_to(-20, -6, -12, -13, -5, -11)
        c.curve_to(-1, -16, 8, -15, 10, -9)
        c.curve_to(17, -9, 19, 0, 14, 5)
        c.curve_to(10, 10, -2, 9, -8, 8)
        c.curve_to(-13, 9, -17, 7, -17, 3)
        c.close_path()
    _rag_fill(c, tail, ox)
    _rag_fill(c, bunch, ox)
    c.set_source_rgb(*INK); c.set_line_width(1.1); c.set_line_cap(1)
    for p in (((-10, -4), (-4, -1), (2, -2)), ((0, -9), (3, -5), (8, -4))):
        c.new_path(); c.move_to(*p[0])
        for q in p[1:]:
            c.line_to(*q)
        c.stroke()
    c.restore()
