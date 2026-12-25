"""Mr. Vale's place, work frames v2 (outside review 22 Dec, Tomas: "tobulinam"). Same idea as v1: guests are dropped in
from the waist up and the table hides the cut. New: people 20 % bigger, a smaller sponsor TV (podcast only), boom
microphones, walnut and amber, the gold mouth; the living room goes from a bare wall to an Art Deco penthouse.

    import vale_set_v2 as V
    V.scene("podcast", [("vale", fig), ("solo", fig)], tv=pic)          # two guests: "g1", "g2"
    V.scene("living", people, tv=pic, stage=1..6)
    V.cam(V.scene(..., close=True), "two")                              # closer, no TV, plain wall for bubbles
    python3 vale_set_v2.py  -> work_v2/ ; exits 1 on a fault in the marks
A figure is fig(rgba, hands): rgba cut at the table line; hands = the part lying on the table (or None), drawn over it.
"""
import math, os, sys
import cairo, cv2, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); S2 = os.path.join(H, "..", "..")
for p in (H, os.path.join(S2, "split"), os.path.join(S2, "..", "src"), os.path.join(S2, "episodes", "inserts", "word-of-mouth")):
    sys.path.insert(0, p)
import s2_tv
import vale_set_v1 as V1
from vale_set_v1 import surf, fs, rr, glow, over, neon, W, HH, INK, clean
OUT = os.path.join(H, "work_v2")
TY = {"podcast": 1440, "living": 1520}                                 # where a figure meets the table
HEAD_UNIT = 636                                                        # crown to table of a full-size seat in the podcast
# x, size; inside a room Vale never moves or changes size, so his clips fit every film
MARKS_ALL = {"podcast": {"vale": (268, 1.0), "solo": (775, 0.96), "g1": (628, 0.86), "g2": (856, 0.86)},
             "living": {"vale": (292, 0.88), "solo": (735, 0.88), "g1": (572, 0.88), "g2": (838, 0.88)}}
MARKS = MARKS_ALL["podcast"]; LMARKS = MARKS_ALL["living"]
FACE_HW = 92                                                           # half a face at size 1 (brows to jaw, ears out)
CAMS = {"two": (520, 1150, 1.08), "vale": (330, 1150, 1.55), "solo": (775, 1150, 1.55)}
POD_TV = (254 / 1080, 372 / 1920, 572 / 1080)                          # 28 % smaller than the season TV
WALNUT, WALNUT_D, WALNUT_L = (0.30, 0.185, 0.125), (0.20, 0.12, 0.085), (0.42, 0.265, 0.175)
BRASS, BRASS_D, BRASS_L = (0.84, 0.64, 0.28), (0.58, 0.40, 0.14), (0.98, 0.86, 0.54)
AMBER = (1.0, 0.70, 0.30)
NAVY, NAVY_D = (0.085, 0.115, 0.235), (0.055, 0.075, 0.165)
EMER, EMER_D, EMER_L = (0.035, 0.36, 0.27), (0.02, 0.24, 0.185), (0.10, 0.50, 0.38)
TEAL, TEAL_D, TEAL_L = (0.06, 0.30, 0.33), (0.04, 0.20, 0.23), (0.12, 0.43, 0.46)


def lin(c, x0, y0, x1, y1, stops):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    for t, col, a in stops:
        g.add_color_stop_rgba(t, *col, a)
    c.set_source(g)


def poly(c, pts):
    c.new_path(); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path()


# ------------------------------------------------------------------ props
def mouth(c, x, y, k=1.0):
    """the gold mouth on a black plinth: the show's trophy (x centre, y the shelf)."""
    c.save(); c.translate(x, y); c.scale(k, k)
    c.rectangle(-46, -40, 92, 40); fs(c, (0.09, 0.08, 0.10), 5); c.rectangle(-22, -27, 44, 13); c.set_source_rgb(*BRASS); c.fill()
    c.rectangle(-5, -62, 10, 24); fs(c, BRASS_D, 4)
    c.new_path(); c.move_to(-74, -104); c.curve_to(-50, -140, -20, -152, 0, -132); c.curve_to(20, -152, 50, -140, 74, -104)
    c.curve_to(44, -58, -44, -58, -74, -104); c.close_path(); fs(c, BRASS, 6)
    c.new_path(); c.move_to(-50, -106); c.curve_to(-20, -116, 20, -116, 50, -106); c.curve_to(26, -80, -26, -80, -50, -106); c.close_path(); fs(c, (0.20, 0.09, 0.07), 4)
    c.rectangle(-28, -110, 56, 9); c.set_source_rgb(1, 0.97, 0.86); c.fill()
    c.move_to(-42, -124); c.curve_to(-30, -136, -20, -138, -10, -134); c.set_source_rgb(*BRASS_L); c.set_line_width(6); c.stroke(); c.restore()


def boom(c, base, tip, face, rise=74):
    """a studio microphone on a folding arm: base on the table, the capsule below the chin, turned to the mouth."""
    bx, by = base; tx, ty = tip; el = (bx + (34 if tx < bx else -34), ty - rise)
    c.new_path(); c.move_to(bx + 12, by); c.curve_to(bx + 46, by - 60, el[0] + 26, el[1] + 70, el[0], el[1] + 6); c.curve_to((el[0] + tx) / 2, el[1] + 56, tx, ty - 6, tx, ty)
    c.set_source_rgb(0.05, 0.05, 0.06); c.set_line_width(6); c.stroke()                                          # the cable
    for w, col in ((22, INK), (13, (0.17, 0.17, 0.20))):
        c.move_to(bx, by); c.line_to(*el); c.line_to(tx, ty); c.set_source_rgb(*col); c.set_line_width(w); c.stroke()
    c.arc(*el, 15, 0, 7); fs(c, BRASS, 4)
    rr(c, bx - 34, by - 22, 68, 32, 8); fs(c, (0.12, 0.12, 0.14), 5); c.rectangle(bx - 34, by - 5, 68, 6); c.set_source_rgb(*BRASS); c.fill()
    a = math.atan2(face[1] - ty, face[0] - tx)
    c.save(); c.translate(tx, ty); c.rotate(a); rr(c, -52, -37, 118, 74, 30); fs(c, (0.13, 0.13, 0.155), 6)
    rr(c, 14, -37, 54, 74, 28); fs(c, (0.24, 0.24, 0.275), 5)
    for i in range(3):
        c.move_to(28 + i * 12, -24); c.line_to(28 + i * 12, 24); c.set_source_rgb(0.42, 0.42, 0.47); c.set_line_width(3.5); c.stroke()
    c.rectangle(2, -37, 11, 74); fs(c, BRASS, 3); c.restore()


def mug(c, x, y, col=(0.10, 0.09, 0.12)):
    c.arc(x + 36, y - 38, 19, -1.5, 1.6); c.set_source_rgb(*INK); c.set_line_width(16); c.stroke(); c.arc(x + 36, y - 38, 19, -1.5, 1.6); c.set_source_rgb(*col); c.set_line_width(7); c.stroke()
    rr(c, x - 36, y - 76, 72, 78, 10); fs(c, col, 5)
    c.save(); c.translate(x, y - 24); c.scale(0.30, 0.30); c.new_path(); c.move_to(-74, -44); c.curve_to(-50, -80, -20, -92, 0, -72); c.curve_to(20, -92, 50, -80, 74, -44)
    c.curve_to(44, 2, -44, 2, -74, -44); c.close_path(); c.set_source_rgb(1.0, 0.45, 0.62); c.fill(); c.restore()


def headphones(c, x, y):
    c.new_path(); c.arc(x, y - 30, 44, math.pi, 0); c.set_source_rgb(*INK); c.set_line_width(20); c.stroke(); c.new_path(); c.arc(x, y - 30, 44, math.pi, 0); c.set_source_rgb(0.20, 0.20, 0.23); c.set_line_width(10); c.stroke()
    for s in (-1, 1):
        rr(c, x + s * 44 - 17, y - 46, 34, 50, 14); fs(c, (0.13, 0.13, 0.155), 5); c.rectangle(x + s * 44 - 4, y - 38, 8, 34); c.set_source_rgb(*BRASS); c.fill()


# ------------------------------------------------------------------ the podcast
def slats(c, x0, x1):
    c.rectangle(x0, 0, x1 - x0, 1500); c.set_source_rgb(*WALNUT_D); c.fill()
    x = x0 + 5
    while x < x1 - 6:
        c.rectangle(x, 0, 19, 1500); c.set_source_rgb(*WALNUT); c.fill(); c.rectangle(x, 0, 5, 1500); c.set_source_rgb(*WALNUT_L); c.fill(); x += 27


def podcast_back(close=False, signs=True):
    b, s, c = surf(); c.set_source_rgb(0.155, 0.12, 0.205); c.paint()
    for r, yy in enumerate(range(0, 1500, 74)):
        for xx in range(-90 if r % 2 else 0, W, 180):
            k = 0.018 * ((xx * 7 + r * 13) % 5); rr(c, xx + 4, yy + 4, 172, 66, 6); c.set_source_rgb(0.215 + k, 0.165 + k, 0.285 + k); c.fill()
    for x in (300, 780):                                                                      # two amber cones from above
        lin(c, 0, 0, 0, 1100, ((0, AMBER, 0.30), (1, AMBER, 0))); poly(c, [(x - 30, 0), (x + 30, 0), (x + 230, 1100), (x - 230, 1100)]); c.fill()
    slats(c, 0, 226); slats(c, 856, W)
    for x, d in ((226, 1), (856, -1)):                                                        # brass edge with hidden light
        lin(c, x, 0, x + 120 * d, 0, ((0, AMBER, 0.55), (1, AMBER, 0))); c.rectangle(min(x, x + 120 * d), 0, 120, 1500); c.fill()
        c.rectangle(x - 5, 0, 10, 1500); c.set_source_rgb(*BRASS); c.fill()
    # the shelves over Vale: the gold mouth, a few chosen things
    for y, h in ((372, 206), (600, 190)):
        rr(c, 26, y, 178, h, 8); fs(c, (0.10, 0.065, 0.055), 6)
        lin(c, 0, y, 0, y + h, ((0, AMBER, 0.75), (0.75, AMBER, 0.10), (1, AMBER, 0))); rr(c, 30, y + 4, 170, h - 8, 6); c.fill()
        c.rectangle(20, y + h - 6, 190, 13); fs(c, BRASS, 4)
    mouth(c, 115, 572, 1.02)
    for i, (w, h, col) in enumerate(((22, 118, (0.55, 0.12, 0.20)), (26, 132, TEAL), (20, 108, BRASS_D), (24, 126, (0.28, 0.20, 0.38)))):
        c.rectangle(44 + i * 27, 784 - h, w, h); fs(c, col, 4)
    c.arc(177, 757, 20, 0, 7); fs(c, BRASS, 4)
    if close:
        s.flush(); return b[..., :3].copy()
    # the glass door to the living room, set in the right walnut
    c.rectangle(912, 372, 176, 1070); c.set_source_rgb(*NAVY); c.fill(); glow(c, 1010, 640, 230, (1.0, 0.82, 0.52), 0.70)
    c.move_to(1010, 660); c.line_to(1010, 1100); c.set_source_rgb(*BRASS); c.set_line_width(8); c.stroke()
    for dx in (-26, 26):
        c.arc(1010 + dx, 632, 27, 0, 7); fs(c, (1.0, 0.95, 0.82), 4)
    rr(c, 905, 1060, 260, 380, 40); fs(c, EMER, 5)
    c.set_source_rgba(0.80, 0.92, 1, 0.10); poly(c, [(930, 372), (1000, 372), (950, 1440), (912, 1440)]); c.fill()
    c.rectangle(902, 362, 14, 1080); fs(c, BRASS, 4); c.rectangle(902, 356, 190, 14); fs(c, BRASS, 4)
    if not signs:
        s.flush(); return b[..., :3].copy()
    glow(c, 540, 270, 470, (1.0, 0.36, 0.58), 0.30)
    neon(c, "WORD OF MOUTH", 152, 322, 101)
    rr(c, 440, 712, 200, 66, 12); fs(c, (0.86, 0.11, 0.14), 6); glow(c, 540, 745, 170, (1, 0.2, 0.2), 0.22)
    c.select_font_face("Lilita One"); c.set_font_size(48); e = c.text_extents("ON AIR"); c.move_to(540 - e.width / 2 - e.x_bearing, 762); c.set_source_rgb(1, 0.95, 0.90); c.show_text("ON AIR")
    s.flush(); return b[..., :3].copy()


def podcast_chairs(marks):
    b, s, c = surf()
    for m in marks:
        x, k = MARKS[m]; w, top = 214 * k, 1440 - 330 * k
        rr(c, x - w, top, 2 * w, 420, 74 * k); fs(c, TEAL, 7)
        lin(c, 0, top, 0, top + 120, ((0, TEAL_L, 0.9), (1, TEAL_L, 0))); rr(c, x - w + 8, top + 8, 2 * w - 16, 130, 66 * k); c.fill()
        for d in (-0.86, 0.86):
            c.move_to(x + w * d, top + 50); c.line_to(x + w * d, 1450); c.set_source_rgb(*TEAL_D); c.set_line_width(5); c.stroke()
        for d in (-0.93, 0.93):
            for y in range(int(top + 90), 1440, 56):
                c.arc(x + w * d, y, 5, 0, 7); c.set_source_rgb(*BRASS); c.fill()
    s.flush(); return b


def podcast_front(marks):
    b, s, c = surf(); T = 1440
    c.rectangle(0, 1700, W, 220); c.set_source_rgb(0.105, 0.075, 0.115); c.fill()                                 # floor
    lin(c, 0, 1700, 0, 1860, ((0, AMBER, 0.30), (1, AMBER, 0))); c.rectangle(0, 1700, W, 160); c.fill()          # light under the desk
    rr(c, 14, T + 20, W - 28, 270, 74); fs(c, WALNUT, 7)
    for x in range(78, W - 60, 54):
        c.move_to(x, T + 78); c.line_to(x, T + 256); c.set_source_rgb(*WALNUT_D); c.set_line_width(5); c.stroke()
    c.rectangle(44, T + 236, W - 88, 9); c.set_source_rgb(*BRASS); c.fill()
    rr(c, 0, T, W, 62, 31); fs(c, WALNUT_L, 7); c.rectangle(24, T + 42, W - 48, 9); c.set_source_rgb(*BRASS); c.fill()
    s.flush(); return b


def podcast_top(marks, room_for_mug=True):
    b, s, c = surf(); T = 1440
    vx = MARKS["vale"][0]
    boom(c, (548, T + 22), (vx + 152, 1312 if "g1" in marks else 1290), (vx + 20, 1130), rise=8 if "g1" in marks else 74)
    if "solo" in marks:
        x = MARKS["solo"][0]; boom(c, (1022, T + 22), (x + 142, 1296), (x + 20, 1140)); mug(c, 655, T + 38) if room_for_mug else None
    if "g1" in marks:
        x = (MARKS["g1"][0] + MARKS["g2"][0]) // 2; boom(c, (1026, T + 22), (x + 8, 1342), (x - 30, 1210))
    if marks == ["vale"]:
        headphones(c, 640, T + 34); mug(c, 790, T + 38)
    s.flush(); return b


# ------------------------------------------------------------------ the living room
def skyline(c, x0, x1, base, tall):
    x, i = x0, 0
    while x < x1:
        w = 44 + (i * 37) % 46; h = tall * (0.42 + ((i * 53) % 58) / 100)
        c.rectangle(x, base - h, w, h + 4); c.set_source_rgb(0.075, 0.085, 0.20); c.fill()
        for yy in range(int(base - h + 16), int(base - 12), 27):
            for k in range(int(w // 17)):
                if (yy + k * 5 + i) % 3:
                    c.rectangle(x + 8 + k * 16, yy, 7, 12); c.set_source_rgba(1, 0.80, 0.42, 0.90); c.fill()
        x += w + 3; i += 1


def living_back(stage, close=False):
    b, s, c = surf(); fancy = stage >= 4
    if fancy:
        lin(c, 0, 0, 0, 1500, ((0, (0.12, 0.16, 0.31), 1), (1, NAVY_D, 1))); c.paint()
    else:
        c.set_source_rgb(0.55, 0.50, 0.46); c.paint()                                                             # bare plaster
        for x, y, r in ((250, 980, 90), (820, 1010, 120), (520, 140, 100)):
            c.save(); c.translate(x, y); c.scale(1, 0.55); c.arc(0, 0, r, 0, 7); c.restore(); c.set_source_rgb(0.60, 0.555, 0.51); c.fill()
        c.move_to(610, 730); c.line_to(640, 800); c.line_to(622, 850); c.line_to(660, 930); c.set_source_rgb(0.40, 0.355, 0.32); c.set_line_width(5); c.stroke()
    if not close:
        X0 = 206 if stage >= 6 else 962                                                                                # the window grows with the money
        c.rectangle(X0, 60, W - X0 + 20, 860); lin(c, 0, 60, 0, 920, ((0, (0.05, 0.07, 0.20), 1), (1, (0.30, 0.20, 0.42), 1))); c.fill()
        if not fancy or stage >= 6:
            c.arc(1016 if not fancy else 540, 180 if not fancy else 160, 30, 0, 7); c.set_source_rgb(0.98, 0.95, 0.82); c.fill()
        skyline(c, X0 + 4, W, 918, 560)
        for x in range(X0, W + 1, 216 if stage >= 6 else 200):
            c.rectangle(x - 6, 56, 12, 868); fs(c, BRASS if fancy else (0.82, 0.80, 0.76), 4)
        c.rectangle(X0 - 6, 912, W, 14); fs(c, BRASS if fancy else (0.82, 0.80, 0.76), 4)
        if stage >= 4:
            for x, w in ((126, 96), (1012, 96)) if stage >= 6 else ((936, 84),):
                poly(c, [(x, 40), (x + w, 40), (x + w - 18, 930), (x + 8, 930)]); fs(c, EMER, 6)
                for d in (24, 48, 70):
                    c.move_to(x + d, 44); c.line_to(x + d - 4, 926); c.set_source_rgb(*EMER_D); c.set_line_width(5); c.stroke()
    if stage >= 5:                                                                                                # brass deco lines
        for i in range(5) if stage == 5 else ():
            c.new_path(); c.arc(540, 1130, 150 + i * 46, math.pi * 1.02, math.pi * 1.98); c.set_source_rgba(*BRASS, 0.85); c.set_line_width(5); c.stroke()
        for y in (946, 960) if not close else ():
            c.move_to(130, y); c.line_to(W, y); c.set_source_rgb(*BRASS); c.set_line_width(4); c.stroke()
    if close:
        s.flush(); return b[..., :3].copy()
    c.rectangle(0, 120, 112, 1400); c.set_source_rgb(0.16, 0.12, 0.21); c.fill()                                  # the podcast through the glass
    glow(c, 40, 330, 190, (1.0, 0.36, 0.58), 0.75); glow(c, 60, 900, 200, AMBER, 0.45)
    c.set_source_rgba(0.80, 0.92, 1, 0.10); poly(c, [(26, 120), (84, 120), (40, 1500), (0, 1500)]); c.fill()
    c.rectangle(108, 108, 16, 1420); fs(c, BRASS if fancy else (0.30, 0.30, 0.33), 4)
    if stage < 4:
        c.move_to(946, 0); c.line_to(946, 790); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
        glow(c, 946, 822, 230, (1.0, 0.88, 0.58), 0.60); c.arc(946, 822, 27, 0, 7); fs(c, (1.0, 0.95, 0.74), 5); c.rectangle(934, 780, 24, 22); fs(c, (0.2, 0.2, 0.22), 4)
    else:                                                                                                         # brass lamp, two milk globes
        glow(c, 1000, 830, 330, (1.0, 0.80, 0.46), 0.75)
        c.move_to(1000, 860); c.line_to(1000, 1500); c.set_source_rgb(*INK); c.set_line_width(20); c.stroke(); c.move_to(1000, 860); c.line_to(1000, 1500); c.set_source_rgb(*BRASS); c.set_line_width(10); c.stroke()
        c.new_path(); c.arc(1000, 850, 46, 0, math.pi); c.set_source_rgb(*INK); c.set_line_width(18); c.stroke(); c.new_path(); c.arc(1000, 850, 46, 0, math.pi); c.set_source_rgb(*BRASS); c.set_line_width(9); c.stroke()
        for dx, dy in ((-46, 0), (46, 0)):
            c.arc(1000 + dx, 826 + dy, 36, 0, 7); fs(c, (1.0, 0.96, 0.84), 5)
    s.flush(); return b[..., :3].copy()


def living_seats(stage, marks):
    b, s, c = surf()
    if stage < 4:
        for i, m in enumerate(marks):
            if i > stage - 1:
                break                                                                                             # one chair, then two, then three
            x = LMARKS[m][0]
            for d in (-1, 1):
                c.move_to(x + d * 118, 1150); c.line_to(x + d * 118, 1560); c.set_source_rgb(*INK); c.set_line_width(26); c.stroke(); c.move_to(x + d * 118, 1150); c.line_to(x + d * 118, 1560); c.set_source_rgb(0.80, 0.80, 0.82); c.set_line_width(14); c.stroke()
            rr(c, x - 150, 1130, 300, 170, 26); fs(c, ((0.93, 0.92, 0.88), (0.86, 0.45, 0.28), (0.40, 0.52, 0.64))[i % 3], 7)
        s.flush(); return b
    rr(c, 66, 1050, 1000, 620, 92); fs(c, EMER, 8)
    lin(c, 0, 1050, 0, 1230, ((0, EMER_L, 0.95), (1, EMER_L, 0))); rr(c, 74, 1058, 984, 190, 84); c.fill()
    for x in range(160, 1010, 94):
        c.move_to(x, 1074); c.curve_to(x + 5, 1200, x - 5, 1320, x, 1500); c.set_source_rgb(*EMER_D); c.set_line_width(6); c.stroke()
        c.move_to(x + 9, 1084); c.line_to(x + 9, 1330); c.set_source_rgba(*EMER_L, 0.65); c.set_line_width(4); c.stroke()
    s.flush(); return b


def living_front(stage, marks):
    b, s, c = surf(); T = 1520; fancy = stage >= 4; marble = stage >= 5
    if fancy:
        c.rectangle(0, 1660, W, 260); c.set_source_rgb(0.10, 0.075, 0.12); c.fill()
        c.save(); c.translate(540, 1850); c.scale(1, 0.24); c.arc(0, 0, 600, 0, 7); c.restore(); fs(c, (0.80, 0.74, 0.64), 6); c.save(); c.translate(540, 1850); c.scale(1, 0.24); c.arc(0, 0, 545, 0, 7); c.restore(); c.set_source_rgb(*BRASS_D); c.set_line_width(8); c.stroke()
        for x in (22, 962):                                                                                       # round arms, in front of the people's hips
            rr(c, x, 1300, 112, 410, 56); fs(c, EMER, 8); c.arc(x + 56, 1356, 34, 0, 7); c.set_source_rgb(*EMER_D); c.set_line_width(6); c.stroke()
            c.arc(x + 56, 1356, 10, 0, 7); c.set_source_rgb(*BRASS); c.fill()
        rr(c, 120, 1480, 850, 220, 30); fs(c, EMER_D, 7)
        x0, x1 = 84, 1012; rr(c, x0 + 40, T + 40, x1 - x0 - 80, 220, 24)
        fs(c, (0.93, 0.90, 0.85) if marble else WALNUT, 7)
        rr(c, x0, T, x1 - x0, 66, 26); fs(c, (0.985, 0.965, 0.925) if marble else WALNUT_L, 7)
        if marble:
            for a, d, e in (((200, T + 66), (300, T + 150), (260, T + 250)), ((560, T + 60), (500, T + 160), (620, T + 254)), ((830, T + 64), (880, T + 140), (800, T + 252)), ((300, T + 10), (420, T + 40), (520, T + 20))):
                c.move_to(*a); c.curve_to(a[0] + 60, a[1] + 26, d[0], d[1], *e); c.set_source_rgba(0.62, 0.60, 0.60, 0.75); c.set_line_width(5); c.stroke()
        c.rectangle(x0 + 16, T + 48, x1 - x0 - 32, 10); c.set_source_rgb(*BRASS); c.fill(); c.rectangle(x0 + 44, T + 236, x1 - x0 - 88, 10); c.fill()
    else:
        c.rectangle(0, 1690, W, 230); c.set_source_rgb(0.40, 0.34, 0.30); c.fill()
        for y in (1740, 1810):
            c.move_to(0, y); c.line_to(W, y); c.set_source_rgb(0.33, 0.275, 0.24); c.set_line_width(5); c.stroke()
        for x, w in ((40, 340), (376, 318), (690, 350)):
            c.rectangle(x, T + 34, w, 250); fs(c, (0.72, 0.54, 0.36), 7); c.rectangle(x + w / 2 - 28, T + 34, 56, 250); c.set_source_rgb(0.84, 0.71, 0.52); c.fill()
        c.rectangle(16, T, W - 32, 38); fs(c, (0.80, 0.66, 0.48), 7)
    s.flush(); return b


def living_top(stage, marks):
    """what each sponsor left; on the table, low, in the free spots."""
    b, s, c = surf(); T = 1520; two = "g1" in marks; rich = stage >= 5
    if stage >= 2:                                                                                                # Otto: the sweets
        x = 444 if two else 492
        poly(c, [(x - 34, T - 62), (x + 34, T - 62), (x + 24, T + 22), (x - 24, T + 22)]); fs(c, (0.80, 0.90, 0.95), 5)
        for i, col in enumerate(((0.90, 0.25, 0.28), (0.98, 0.78, 0.25), (0.20, 0.62, 0.60), (0.95, 0.55, 0.65))):
            c.arc(x - 12 + (i % 2) * 24, T + 4 - (i // 2) * 23, 11, 0, 7); c.set_source_rgb(*col); c.fill()
        if rich:
            for d in (-16, 0, 16):
                c.move_to(x + d * 1.3, T - 60); c.line_to(x + d, T + 18); c.set_source_rgba(1, 1, 1, 0.75); c.set_line_width(3); c.stroke()
        c.new_path(); c.arc(x, T - 64, 34, math.pi, 0); c.close_path(); fs(c, BRASS if rich else (0.86, 0.30, 0.30), 5); c.arc(x, T - 104, 8, 0, 7); fs(c, BRASS if rich else (0.86, 0.30, 0.30), 4)
    if stage >= 3:                                                                                                # Flora: three roses, one crooked
        x = 706 if two else 580
        for tx, ty, bend in ((-26, -150, 0), (0, -176, 0), (34, -118, 26)):
            c.move_to(x, T - 50); c.curve_to(x + tx * .3, T - 100, x + tx, T + ty + 46, x + tx + bend, T + ty); c.set_source_rgb(0.16, 0.40, 0.22); c.set_line_width(7); c.stroke()
            c.arc(x + tx + bend, T + ty, 21, 0, 7); fs(c, (0.86, 0.12, 0.19), 5); c.arc(x + tx + bend, T + ty, 9, 0, 5); c.set_source_rgb(0.58, 0.05, 0.11); c.set_line_width(4); c.stroke()
        c.new_path(); c.move_to(x - 15, T - 70); c.curve_to(x - 44, T - 30, x - 30, T + 14, x - 18, T + 22); c.line_to(x + 18, T + 22); c.curve_to(x + 30, T + 14, x + 44, T - 30, x + 15, T - 70); c.close_path(); fs(c, (0.10, 0.09, 0.12) if rich else (0.62, 0.76, 0.80), 5)
        if rich:
            c.rectangle(x - 31, T - 22, 62, 7); c.set_source_rgb(*BRASS); c.fill()
    if stage >= 4:                                                                                                # Benny: bagels on a plate
        x = 912; c.save(); c.translate(x, T + 20); c.scale(1, 0.22); c.arc(0, 0, 88, 0, 7); c.restore(); fs(c, (0.99, 0.98, 0.96), 5)
        c.save(); c.translate(x, T + 19); c.scale(1, 0.22); c.arc(0, 0, 76, 0, 7); c.restore(); c.set_source_rgb(*BRASS); c.set_line_width(4); c.stroke()
        for dx, dy in ((-34, 0), (34, 0), (0, -25)):
            c.save(); c.translate(x + dx, T + 2 + dy); c.scale(1, 0.62); c.arc(0, 0, 33, 0, 7); c.restore(); fs(c, (0.86, 0.58, 0.28), 5)
            c.save(); c.translate(x + dx, T + dy); c.scale(1, 0.55); c.arc(0, 0, 9, 0, 7); c.restore(); fs(c, (0.50, 0.29, 0.13), 3)
    if stage >= 5:                                                                                                # the club: a gold lion on a plinth
        x = 162; c.rectangle(x - 34, T - 14, 68, 34); fs(c, (0.09, 0.08, 0.10), 5); V1.lion(c, x, T - 56, 0.98)
    s.flush(); return b


# ------------------------------------------------------------------ people
def soft(rgba):
    """the cut's rough, light edge: one pixel in, then smoothed."""
    a = cv2.erode(rgba[..., 3], np.ones((3, 3), np.uint8), iterations=2); a = cv2.GaussianBlur(a, (7, 7), 0)
    a = np.clip((a.astype(np.float32) - 70) * 255 / 115, 0, 255).astype(np.uint8); r = rgba.copy(); r[..., 3] = a; return r


def fig(rgba, cut_pod, cut_liv, k=1.0, hands=None):
    """cut_pod / cut_liv: the share of the cut-out's height that shows above each table; hands = (rows below the table)."""
    return dict(im=soft(rgba), cut=dict(podcast=cut_pod, living=cut_liv), k=k, hands=hands)


def blit(base, src, x0, y0):
    h, w = src.shape[:2]; a0, a1, b0, b1 = max(0, x0), min(W, x0 + w), max(0, y0), min(HH, y0 + h)
    p = src[b0 - y0:b1 - y0, a0 - x0:a1 - x0]; a = p[..., 3:4].astype(np.uint16)
    base[b0:b1, a0:a1] = ((p[..., :3].astype(np.uint16) * a + base[b0:b1, a0:a1].astype(np.uint16) * (255 - a) + 127) // 255).astype(np.uint8)


def place(f, room, mark):
    """the scaled figure and where its crown and its table line fall."""
    x, size = MARKS_ALL[room][mark]; k = HEAD_UNIT * size * f["k"] / (f["im"].shape[0] * f["cut"]["podcast"])
    im = cv2.resize(f["im"], None, fx=k, fy=k, interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC)
    line = int(im.shape[0] * f["cut"][room]); return im, int(x - im.shape[1] / 2), TY[room] + 6 - line, line


def scene(room, people=(), tv=None, stage=6, marks=None, close=False):
    marks = marks or [m for m, _ in people]
    img = podcast_back(close) if room == "podcast" else living_back(stage, close)
    if tv is not None and not close:
        img = s2_tv.on_plate(img, tv, hang=room == "living", std=POD_TV if room == "podcast" else s2_tv.STD)
    img = over(img, podcast_chairs(marks) if room == "podcast" else living_seats(stage, marks))
    for m, f in people:
        im, x0, y0, line = place(f, room, m); blit(img, im[:line + 10], x0, y0)
    img = over(img, podcast_front(marks) if room == "podcast" else living_front(stage, marks))
    for m, f in people:
        if f["hands"] is not None and room == "podcast":
            im, x0, y0, line = place(dict(f, im=f["hands"]), room, m); up = int(52 * im.shape[0] / f["im"].shape[0]); blit(img, im[line - up:], x0, y0 + line - up)
    return over(img, podcast_top(marks, all(m == "vale" or f["hands"] is None for m, f in people)) if room == "podcast" else living_top(stage, marks))


def plate(room, stage=6, marks=("vale", "solo")):
    """an empty room for Gemini: no TV, no words, nothing on the table (all of that is laid on in code)."""
    m = list(marks)
    if room == "podcast":
        return over(over(podcast_back(signs=False), podcast_chairs(m)), podcast_front(m))
    return over(over(living_back(stage), living_seats(stage, m)), living_front(stage, m))


def cam(img, name):
    cx, cy, z = CAMS[name]; w, h = W / z, HH / z; x = min(max(cx - w / 2, 0), W - w); y = min(max(cy - h / 2, 0), HH - h)
    return cv2.resize(img[int(y):int(y + h), int(x):int(x + w)], (W, HH), interpolation=cv2.INTER_CUBIC)


def faults(allm=None):
    f = []
    for room, m in (allm or MARKS_ALL).items():
        for n, (x, k) in m.items():
            if x + FACE_HW * k > 940 or x - FACE_HW * k < 24:
                f.append(f"{room} {n}: the face reaches the app's buttons or the edge ({x - FACE_HW * k:.0f}..{x + FACE_HW * k:.0f})")
        for a, b in (("vale", "solo"), ("vale", "g1"), ("g1", "g2")):
            if abs(m[a][0] - m[b][0]) < FACE_HW * (m[a][1] + m[b][1]) + 24:
                f.append(f"{room} {a} and {b}: faces too close")
    return f


# ------------------------------------------------------------------ the cast, from the libraries
def on_table(sheet, r, c, idx, line, wood):
    """a 'hands on the table' cell: (body above the table line, the hands alone), both with the cell's own size."""
    im = cv2.imread(sheet); h, w = im.shape[:2]; y, x = divmod(idx, c); im = im[y * h // r + 5:(y + 1) * h // r - 5, x * w // c + 5:(x + 1) * w // c - 5]
    L = int(im.shape[0] * line); bg = np.median(im[:L, :8].reshape(-1, 3), 0)
    ff = np.zeros((L + 2, im.shape[1] + 2), np.uint8)
    for sx in (3, im.shape[1] - 4):
        for sy in (L // 3, L - 14):
            cv2.floodFill(im[:L].copy(), ff, (sx, sy), 0, (16,) * 3, (16,) * 3, cv2.FLOODFILL_MASK_ONLY | cv2.FLOODFILL_FIXED_RANGE | (255 << 8))
    body = np.zeros(im.shape[:2], np.uint8); body[:L] = (ff[1:-1, 1:-1] == 0) * 255
    near = (np.abs(im.astype(int) - bg).max(2) < 14).astype(np.uint8) * 255; n0, l0, s0, _ = cv2.connectedComponentsWithStats(near)
    for q in range(1, n0):
        if s0[q, 4] > 500:
            body[cv2.dilate((l0 == q).astype(np.uint8), np.ones((3, 3), np.uint8)) > 0] = 0
    low = im[L:].astype(int); skin = ((low[..., 2] > 200) & (low[..., 1] > 130) & (low[..., 2] - low[..., 0] > 25)).astype(np.uint8)                # skin, then the ink that hugs it
    ring = cv2.dilate(skin, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (17, 17))); dark = (low.max(2) < 105).astype(np.uint8)
    near_skin = cv2.dilate(skin, np.ones((7, 7), np.uint8)); ring[:9] = near_skin[:9]
    hm = np.zeros_like(body); hm[L:] = cv2.morphologyEx(((skin | (ring & dark)) * 255).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    up = im[L - 46:L].astype(int); sk = ((up[..., 2] > 200) & (up[..., 1] > 130) & (up[..., 2] - up[..., 0] > 25) & (body[L - 46:L] > 0)).astype(np.uint8)
    hm[L - 46:L] = cv2.dilate(sk, np.ones((9, 9), np.uint8)) * 255 & body[L - 46:L]
    n, lab, st, _ = cv2.connectedComponentsWithStats(hm); keep = [i for i in range(1, n) if st[i, 4] > 900]; hm = (np.isin(lab, keep) * 255).astype(np.uint8)
    full = np.dstack([im, body]); hd = np.dstack([im, cv2.GaussianBlur(hm, (3, 3), 0)]); x0, _, ww, _ = cv2.boundingRect(cv2.max(body, hm)); y0 = cv2.boundingRect(body)[1]
    return full[y0:, x0:x0 + ww], hd[y0:, x0:x0 + ww], (L - y0) / (im.shape[0] - y0)


def cast():
    import wom_board_v1 as B
    L = os.path.join(S2, "characters", "new_faces_library"); v2 = lambda f: os.path.join(L, "bodies_v2", f); v1 = lambda f: os.path.join(L, "bodies", f)
    vb, vh, vl = on_table(v1("vale_D_basic.jpg"), 4, 4, 15, 0.822, None); bb, bh, bl = on_table(v1("benny_D_basic.jpg"), 4, 4, 15, 0.902, None)
    cell = B.cell
    return dict(vale=fig(vb, vl, vl, hands=vh), vale_rest=fig(cell(v2("vale_01-08.jpg"), 2, 4, 0), 0.71, 0.82), benny=fig(bb, bl, bl, 0.93, hands=bh),
                benny_rest=fig(cell(v2("benny_01-08.jpg"), 2, 4, 0), 0.76, 0.86, 0.95), otto=fig(cell(v2("otto_01-08.jpg"), 2, 4, 0), 0.70, 0.80, 0.98),
                flora=fig(cell(v1("flora_D_basic24.jpg"), 4, 6, 0), 0.70, 0.80, 0.93), ruby=fig(clean(B.cell_ruby("R11")), 0.60, 0.68))


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True); P = cast(); C = V1.card()
    show = cv2.imread(os.path.join(S2, "location-pack", "dentist", "tv", "tv_ruby_mention.png"))
    off = np.zeros((720, 1280, 3), np.uint8); off[:] = (44, 34, 30)
    F = {
        "P0_empty": scene("podcast", (), off, marks=["vale", "solo"]),
        "P1_vale": scene("podcast", [("vale", P["vale"])], C),
        "P2_one_guest": scene("podcast", [("vale", P["vale"]), ("solo", P["otto"])], C),
        "P3_two_guests": scene("podcast", [("vale", P["vale"]), ("g1", P["flora"]), ("g2", P["benny"])], C),
        "P2_close": cam(scene("podcast", [("vale", P["vale"]), ("solo", P["benny"])], close=True), "two"),
        **{f"L{n}_empty": scene("living", (), off, stage=n, marks=["vale", "g1", "g2"]) for n in range(1, 7)},
        "L1_people": scene("living", [("vale", P["vale_rest"]), ("solo", P["ruby"])], show, stage=1),
        "L6_people": scene("living", [("vale", P["vale_rest"]), ("g1", P["ruby"]), ("g2", P["flora"])], show, stage=6),
    }
    for n, im in F.items():
        cv2.imwrite(os.path.join(OUT, n + ".png"), im)
    def sheet(names, out):
        t = [np.hstack([cv2.resize(F[n], (405, 720), interpolation=cv2.INTER_AREA), np.full((720, 10, 3), 255, np.uint8)]) for n in names]; cv2.imwrite(os.path.join(OUT, out), np.hstack(t)[:, :-10])
    sheet(["P0_empty", "P1_vale", "P2_one_guest", "P3_two_guests", "P2_close"], "sheet_podcast_v2.png")
    sheet(["L1_empty", "L2_empty", "L3_empty", "L4_empty", "L5_empty", "L6_empty"], "sheet_living_v2_stages.png")
    F["L4_people"] = scene("living", [("vale", P["vale_rest"]), ("solo", P["benny_rest"])], show, stage=4); cv2.imwrite(os.path.join(OUT, "L4_people.png"), F["L4_people"])
    sheet(["L1_people", "L4_people", "L6_people"], "sheet_living_v2_people.png")
    planted = faults({"podcast": dict(MARKS, g2=(900, 0.86))}) and faults({"living": dict(LMARKS, g1=(380, 0.8))}); f = faults()
    print("marks:", f or "0 faults", "| planted faults caught:", bool(planted)); sys.exit(1 if f or not planted else 0)
