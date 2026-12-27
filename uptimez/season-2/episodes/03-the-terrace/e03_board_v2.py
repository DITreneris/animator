"""E03 The Terrace, board v2 (stills only): the shots of concept v2 on the locked terrace in its evening state.
  python3 e03_board_v2.py [shot ...]     frames/<shot>.png (1080x1920) + /tmp/e03/work/<shot>.png without bubbles and WORK marks
World = the terrace's own 960x540; a shot is drawn through pt_room.view (cx, cy, zoom)."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import cairo, cv2, numpy as np
import e03_cast as K, e03_terrace_evening as E, kit, speech, speech_gate, pt_room as R
from e03_terrace_evening import INK
OUT = os.environ.get("E03_OUT", "/home/claude/ag/out/e03"); speech.series_look()
TY = E.TB["y"] - E.TB["ry"]                                       # the table's far edge
S, RB, C = (316, TY + 82, .50), (392, TY + 82, .50), (471, TY + 104, .42)       # marks: x, feet (behind the cloth), scale: never moved
WIDE = (392, 398, 2.3)


class Shot:
    def __init__(s, cam, near=True):
        s.surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920); s.c = cairo.Context(s.surf); s.k = kit.Ctx(s.c, 0); s.c.scale(2, 2)
        s.cam = cam; s.marks = []; s.after = []; s.o = {}; s.c.save(); R.view(s.c, *cam); E.evening(s.c, near)

    def px(s, x, y):                                             # world -> frame units (540x960)
        cx, cy, z = s.cam; return 270 + (x - cx) * z, 480 + (y - cy) * z

    def people(s, sof=None, rub=None, cli=None, table=True, duck=False):
        if duck: bent_client(s.c)                            # the Client folded over his shoe, his back to them: he sees nothing
        q = dict(ruby=(K.ruby, RB, rub), sofia=(K.sofia, S, sof), client=(K.client, C, cli)); s.q = q
        for n in ("ruby", "sofia", "client"):
            f, m, kw = q[n]
            if kw is not None:
                kw = dict(kw); at = kw.pop("at", m); s.o[n] = f(s.k, *at, **kw)
        if table: E.table(s.c)
        return s

    def arm(s, n, side):                                         # an arm that reaches over the table: that arm again, over it
        f, m, kw = s.q[n]; kw = dict(kw); at = kw.pop("at", m); f(s.k, *at, only=side, **kw)

    def hand(s, n, side):                                        # the wrist's point and the forearm's angle
        (ex, ey), (hx, hy) = s.o[n]["pts"][side][1:]; return hx, hy, math.atan2(hy - ey, hx - ex)

    def work(s, x, y, r, what):
        X, Y = s.px(x, y); s.marks.append((X, Y, r, what))

    def frame(s): s.c.restore(); return s

    def done(s, name):
        for sub, marks in (("work", False), ("frames", True)):
            d = os.path.join(OUT, sub) if marks else os.path.join("/tmp/e03", sub); os.makedirs(d, exist_ok=True)
            if marks:
                for f in s.after: f()
                for x, y, r, what in s.marks: mark(s.c, x, y, r)
            s.surf.write_to_png(os.path.join(d, name + ".png"))
        zones(s, name)
        return s


def bent_client(c, over=False, lw=1.15):
    """the Client folded over at the table's side, his back to the two women, one arm down to the shoe that sticks out beside the cloth.
    New drawing in his rig's colours (client_ob look B); the hand is inside the napkin he wipes with (no hand to paint).
    over=False: what the table hides (leg, shoe, back); over=True: what hangs beside the cloth (arm, napkin, head)."""
    CO = K.CO; J, JD, CORD = CO.LOOKS["B"]["jacket"], CO.LOOKS["B"]["dark"], CO.CORD; P = E.poly
    def blob(pts, col, w=lw):
        c.new_path(); c.move_to(*pts[0])
        for a, b, d in zip(pts[1::3], pts[2::3], pts[3::3]): c.curve_to(*a, *b, *d)
        c.close_path(); c.set_source_rgb(*col); c.fill_preserve(); E.ink(c, w)
    if not over:
        E.shadow(c, 512, 497, 26, 5); P(c, [(480, 440), (504, 436), (514, 484), (496, 486)], CO.TROUSERS, lw)                                 # the leg, from under the cloth
        blob([(492, 494), (490, 482), (500, 478), (508, 480), (516, 482), (528, 484), (529, 494), (529, 497), (493, 497), (492, 494)], CO.BOOT)       # the shoe
        E.ell(c, 511, 484, 9, 3); c.set_source_rgb(*E.WINE); c.fill_preserve(); E.ink(c, lw * .7)
        blob([(446, 420), (440, 372), (452, 344), (476, 341), (500, 338), (520, 352), (525, 374), (528, 392), (516, 404), (504, 404), (490, 420), (470, 424), (446, 420)], J, lw * 1.2)   # the back, round over the hips
        c.move_to(462, 412); c.curve_to(458, 380, 470, 356, 494, 350); c.set_source_rgba(*INK, .45); c.set_line_width(lw * .9); c.stroke()            # the jacket's seam
        c.move_to(478, 346); c.curve_to(486, 350, 494, 350, 502, 346); c.set_source_rgba(*INK, .35); c.stroke()
        return
    blob([(504, 360), (512, 352), (526, 354), (528, 366), (534, 392), (530, 420), (524, 446), (516, 446), (513, 445), (510, 444), (512, 420), (506, 392), (504, 360)], J, lw * 1.1)     # the near arm straight down
    P(c, [(509, 443), (525, 445), (524, 451), (508, 449)], CO.SHIRT, lw * .9)
    blob([(505, 452), (506, 446), (526, 447), (527, 453), (533, 462), (530, 474), (522, 480), (514, 485), (501, 480), (500, 470), (498, 462), (503, 458), (505, 452)], (.97, .96, .95), lw)  # his napkin over his hand, on the shoe
    c.move_to(508, 460); c.curve_to(512, 466, 516, 468, 522, 466); c.move_to(507, 472); c.curve_to(513, 475, 519, 474, 524, 470); c.set_source_rgba(*INK, .6); c.set_line_width(lw * .7); c.stroke()
    E.ell(c, 511, 479, 6, 3); c.set_source_rgb(*E.WET); c.fill()
    P(c, [(492, 372), (510, 384), (505, 398), (487, 388)], CORD, lw)                                                                           # the cord collar
    blob([(480, 392), (476, 408), (484, 426), (498, 427), (512, 428), (520, 414), (517, 400), (514, 386), (500, 378), (490, 380), (484, 381), (481, 386), (480, 392)], (.23, .16, .13), lw * 1.1)     # his head from behind, bowed
    E.ell(c, 516, 409, 3.4, 5); c.set_source_rgb(*CO.SKIN); c.fill_preserve(); E.ink(c, lw * .9)
    blob([(506, 398), (514, 398), (517, 404), (512, 412), (508, 410), (505, 404), (506, 398)], (.62, .62, .64), lw * .7)                          # the grey temple
    for a in (0, 6): c.move_to(485 + a, 394 + a * .5); c.curve_to(487 + a, 404, 491 + a, 412, 497 + a, 416); c.set_source_rgba(1, 1, 1, .28); c.set_line_width(lw); c.stroke()


def zones(s, name):
    """faces (rig discs) and WORK hands against the app's dead zones, in 1080x1920 px; partly framed people are named."""
    q = [(n, *s.px(*o["head"]), (33 if n == "client" else 25) * s.cam[2]) for n, o in s.o.items()] + [("hand:" + w, x, y, r * .6) for x, y, r, w in s.marks]
    for n, x, y, r in q:
        x, y, r = 2 * x, 2 * y, 2 * r
        if x + r < 0 or x - r > 1080: continue
        f = [z for z, bad in (("top", y - r < 240), ("rail", x + r > 940 and y + r > 760 and y - r < 1720), ("bottom", y + r > 1440), ("cut", x - r < 0 or x + r > 1080)) if bad]
        if f: print("   zone", name, n, f, [round(v) for v in (x, y, r)])


def mark(c, x, y, r):
    """a WORK placeholder: a magenta dashed ring and the word (Gemini repaints this hand)."""
    c.save(); c.new_path(); c.arc(x, y, r, 0, 7); c.set_source_rgb(1, 1, 1); c.set_line_width(4.2); c.stroke_preserve(); c.set_dash([9, 6]); c.set_source_rgb(.93, .05, .60); c.set_line_width(2.6); c.stroke(); c.set_dash([])
    c.select_font_face("Inter", 0, 1); c.set_font_size(12); w = c.text_extents("WORK").width + 10; tx, ty = min(534 - w, x + r * .55), y + r * .75; c.rectangle(tx, ty, w, 17); c.set_source_rgb(.93, .05, .60); c.fill(); c.move_to(tx + 5, ty + 13); c.set_source_rgb(1, 1, 1); c.show_text("WORK"); c.restore()


def at(c, x, y, s, fn, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); fn(c); c.restore()


def wrap(c, x, y, ang, arm, part, s=.5, w=18.75, skin=None, nail=None):
    """the canon row wrap_palm at rig scale s; nail: Ruby's or Sofia's red on the four fingertips (WORK: the paint brings the real ones)."""
    def f(c):
        K.CH.wrap_palm(c, 0, 0, w, ang, skin or K.SKR, arm, part)
        if nail and part == "front":
            c.save(); c.rotate(ang - math.pi / 2); c.scale(arm, 1)
            for fy, tip in ((-.24, .30), (-.03, .36), (.18, .32), (.38, .22)):
                E.ell(c, (tip + .035) * w, (fy + .02) * w, .075 * w, .058 * w); c.set_source_rgb(*nail); c.fill_preserve(); E.ink(c, .9)
            c.restore()
    at(c, x, y, s, f)


# ---- the pour (1a, 9a, 9b): Ruby's far hand round the bottle's body, thumb and index toward the neck; the stream misses his glass
def pour(s, a=118, z=1.0):
    c = s.c; hx, hy, g = s.hand("ruby", 1); bx, by = hx + 1, hy + 7; ax = math.radians(a) + math.pi / 2
    wrap(c, bx, by, ax, -1, "back"); m = E.bottle(c, bx + 6 * z, by + 3 * z, a, z); wrap(c, bx, by, ax, -1, "front", nail=K.NAIL_R)
    s.work(bx, by, 17 * s.cam[2], "pour"); return m


def props(c, sg=True, rg=True, rw=.5):
    if sg: E.shadow(c, 322, 406, 8); E.glass(c, 322, 406, 1.05, .5)
    if rg: E.shadow(c, 352, 398, 8); E.glass(c, 352, 398, 1.05, rw)


POUR = dict(tr=(419, 354), tl=(389, 397), jobs=("quiet", "none"), el=("low", "out"))
HOLD = dict(tl=(446, 396), jobs=("none", "quiet"), el=("in", "low"))


def his_glass(s, dx=0.0, wine=.12, tip=-6, fist=(0, 0)):
    """the Client's hand round the stem (canon wrap_palm), the forearm from his side of the table; returns the hand's middle."""
    c = s.c; hx, hy, g = s.hand("client", -1); x, y = hx - 11 + fist[0], hy - 2 + fist[1]
    wrap(c, x, y, math.pi / 2, 1, "back", .42, 27, K.CO.SKIN); E.glass(c, x + dx, y + 12, 1.15, wine, tip); wrap(c, x, y, math.pi / 2, 1, "front", .42, 27, K.CO.SKIN)
    s.work(x + 3, y - 3, 17 * s.cam[2], "glass"); return x, y


def wet(c, x, y, lw=.7):
    """the wine on his hand: a splash on the knuckles, runs off the hand, a small pool on the cloth."""
    E.ell(c, x + 2, y + 15, 17, 4.4); c.set_source_rgb(*E.WINE); c.fill_preserve(); E.ink(c, lw)
    c.new_path(); c.move_to(x - 7, y - 4); c.curve_to(x - 4, y - 8, x + 5, y - 8, x + 8, y - 3); c.curve_to(x + 10, y + 3, x + 5, y + 1, x + 4.4, y + 12); c.line_to(x + 1.8, y + 12)
    c.curve_to(x + 2, y + 3, x - 1.4, y + 1, x - 2, y + 8); c.line_to(x - 4.4, y + 8); c.curve_to(x - 4.4, y + 1, x - 9, y, x - 7, y - 4); c.close_path(); c.set_source_rgb(*E.WINE); c.fill_preserve(); E.ink(c, lw)
    for dx, dy, r in ((-8, -11, 1.3), (12, -10, 1.6), (15, -3, 1.1)): E.drop(c, x + dx, y + dy, r, lw)


def the_miss(s, **kw):
    """client's arm, his glass, Ruby's arm, the bottle, the wine: in that order over the table."""
    c = s.c; s.arm("client", -1); gx, gy = his_glass(s, **kw); s.arm("ruby", 1); m = pour(s); E.stream(c, m[0], m[1], gx + 12, gy - 5, 2.8, 2, .7); wet(c, gx + 11, gy); return gx, gy


def spilled(c):
    """after 5b: the pool and Ruby's empty glass on its side, the same place to the end."""
    E.ell(c, 374, 392, 17, 4.6); c.set_source_rgb(*E.WINE); c.fill_preserve(); E.ink(c, .8); E.shadow(c, 408, 401, 12, 2.6); E.glass(c, 396, 401, 1.05, 0, 80)


def pushed(c):
    """the contract where his finger left it (3b): the same place and angle to the end, clear of the wine and of the napkin."""
    E.shadow(c, 354, 423, 22, 4); E.contract(c, 350, 420, .70, -5, .36, .8)


GIVE = dict(HOLD, face="warm")


def f1a(name="1a", end=False):
    s = Shot((431, 388, 3.3)); s.people(rub=dict(POUR, face="onair", stained=end, blot=int(end), **({"tl": None} if end else {})), cli=dict(GIVE, look=(-.9, -.35))); c = s.c
    if end: spilled(c); pushed(c)
    else: E.shadow(c, 352, 398, 8); E.glass(c, 352, 398, 1.05, .5)
    if not end: s.arm("ruby", -1)
    the_miss(s); s.frame(); E.camera(c, True); return s.done(name)


def f9b(): return f1a("9b", True)


def f9a():
    s = Shot((400, 402, 2.2)); c = s.c
    s.people(sof=dict(face=310, look=(.4, .8), open_arms=ARM_E), rub=dict(POUR, face="onair", stained=True, blot=1, tl=None), cli=dict(GIVE, look=(-.5, .9)))
    E.shadow(c, 322, 406, 8); E.glass(c, 322, 406, 1.05, .5); spilled(c); pushed(c); the_miss(s, wine=.04, tip=-16, dx=5)
    hx, hy, _ = s.hand("sofia", 1); s.frame(); X, Y = s.px(hx, hy); wring(c, X + 8, Y - 5, .74, a=-34); s.marks.append((X + 8, Y - 2, 38, "fist")); return s.done("9a")


def f1b():
    s = Shot((520, 474, 7.0), near=False); c = s.c; at_ = (497, 497, .62)
    K.client(s.k, *at_, look=(0, 0)); E.table(c); x, y = 527, 487
    E.ell(c, x + 3, 499, 30, 6); c.set_source_rgb(*E.WINE); c.fill_preserve(); E.ink(c, .5)
    c.save(); c.rectangle(507, 380, 90, 200); c.clip(); K.client(s.k, *at_, look=(0, 0)); c.restore()
    E.stream(c, x - 2, 380, x, y, 3.0, 1, .5)
    c.new_path(); c.move_to(x - 13, y + 1); c.curve_to(x - 9, y - 6, x + 9, y - 6, x + 14, y + 2); c.curve_to(x + 16, y + 9, x + 11, y + 7, x + 10, y + 11); c.curve_to(x + 5, y + 5, x - 1, y + 13, x - 5, y + 6); c.curve_to(x - 9, y + 11, x - 14, y + 7, x - 13, y + 1); c.close_path()
    c.set_source_rgb(*E.WINE); c.fill_preserve(); E.ink(c, .5)
    for dx, dy, r in ((-14, -8, 1.6), (-20, -3, 1.1), (15, -9, 1.8), (22, -4, 1.2), (7, -14, 1.2)): E.drop(c, x + dx, y + dy, r, .4)
    s.frame(); return s.done("1b")


def f2a(name="2a", closed=True):
    s = Shot((398, 402, 2.2)); c = s.c
    s.people(sof=dict(face=302 if closed else 322, look=(1.0, .2), R="W6_palm"), rub=dict(face="onair", tl=(384, 396)), cli=dict(face="warm", look=(-1, -.3), tl=(450, 400), tr=(498, 402)))
    for x, y, w in ((322, 406, .5), (476, 392, .45), (352, 398, .5)): E.shadow(c, x, y, 8); E.glass(c, x, y, 1.05, w)
    s.arm("ruby", -1); s.arm("client", -1); s.arm("client", 1)
    if closed: E.shadow(c, 418, 418, 18, 6); E.contract(c, 415, 413, .92, -8, .52, .9, open_=False)
    else: E.shadow(c, 424, 419, 32, 8); E.contract(c, 424, 416, .92, 0, .40, .8)
    s.arm("sofia", 1); s.frame(); return s.done(name)


def f2b(): return f2a("2b", False)


def say(s, line, who="ruby", y=0):
    """row `below` (rules-bubbles, 21 Dec): no wall beside her face in this two-shot, her chest is clear."""
    hx, hy = s.px(*s.o[who]["head"]); r = 25 * s.cam[2]; q = [s.px(*s.o[n]["head"]) for n in s.o if n != who]
    s.after.append(lambda: print("   bubble", line, speech.draw(s.k, line, (hx, hy, r), mouth=(hx, hy + .60 * r), chin=(hx, hy + .90 * r), below=True, others=[(a, b, r) for a, b in q], avoid=[speech_gate.RAIL])))


def hold_card(s, n, side, job="pinch", **kw):
    """the card in a rig's canon pinch: drawn from the pads outward."""
    c = s.c; hx, hy, g = s.hand(n, side); L = (dict(ruby=.5, client=.42)[n] * 15 * 1.25) * (1.0 if n == "ruby" else 1.5); x, y = hx + math.cos(g) * L * 1.35, hy + math.sin(g) * L * 1.35; return x, y


def f3a():
    s = Shot((434, 390, 3.1)); c = s.c
    s.people(rub=dict(face="onair", look=(.8, .3), tr=(427, 385), jobs=("quiet", "pinch"), tl=(384, 398)), cli=dict(face="plain", look=(-1, .9), tl=(462, 402), tr=(500, 402)))
    E.shadow(c, 476, 392, 8); E.glass(c, 476, 392, 1.05, .45); s.arm("ruby", -1); s.arm("client", -1); s.arm("client", 1)
    E.shadow(c, 470, 419, 30, 7); E.contract(c, 470, 416, .86, 3, .40, .8); x, y = hold_card(s, "ruby", 1); E.shadow(c, x + 4, y + 9, 14, 4); E.card(c, x + 3, y + 5, .92, 12, .74, .7); s.arm("ruby", 1)
    s.work(x - 5, y - 2, 44, "card"); say(s, "I have a friend."); s.frame(); return s.done("3a")


def f3b():
    s = Shot((446, 402, 6.4)); c = s.c
    s.people(rub=dict(face="onair"), cli=dict(face="warm", look=(-.5, .8), tl=(449, 399), jobs=("point", "quiet"), el=("in", "low")))
    E.shadow(c, 476, 392, 8); E.glass(c, 476, 392, 1.05, .45); E.shadow(c, 418, 424, 30, 6); c.save(); c.set_source_rgba(1, 1, 1, .5); c.set_line_width(.7)
    for i in range(3): c.move_to(449 + 2 * i, 408 + 5 * i); c.line_to(457 + 2 * i, 407 + 5 * i); c.stroke()
    c.restore(); E.contract(c, 414, 416, .86, -7, .46, .6); E.shadow(c, 462, 418, 14, 4); E.card(c, 462, 416, 1.0, 5, .62, .5); s.arm("client", -1)
    s.work(446, 402, 74, "push"); s.frame(); return s.done("3b")


def f3c():
    s = Shot((400, 402, 2.2)); c = s.c
    s.people(sof=dict(face=363, look=(1.2, .5)), rub=dict(face="onair", tl=(384, 396)), cli=dict(face="warm", look=(-.1, 1), tl=(456, 380), tr=(486, 380), jobs=("pinch", "pinch"), el=("low", "low")))
    E.shadow(c, 322, 406, 8); E.glass(c, 322, 406, 1.05, .5); E.shadow(c, 352, 398, 8); E.glass(c, 352, 398, 1.05, .5); s.arm("ruby", -1); pushed(c)
    s.arm("client", -1); s.arm("client", 1); E.card(c, 471, 372, 1.15, 0, 1, .7); s.work(458, 377, 24, "card L"); s.work(484, 377, 24, "card R"); s.frame(); return s.done("3c")


def f4():
    s = Shot((329, 367, 4.1)); c = s.c; q = dict(face=346, look=(1.0, .5), L="W3_spoon", R="W7_napkin")
    s.people(sof=q, rub=dict(face="onair", look=(.9, 0))); E.shadow(c, 352, 398, 8); E.glass(c, 352, 398, 1.05, .5); s.arm("sofia", 1); E.shadow(c, 322, 406, 8); E.glass(c, 322, 406, 1.05, .5); s.frame(); return s.done("4")


W7 = [(40, 1350), (252, 1350), (252, 1470), (330, 1480), (330, 1780), (40, 1780)]
W8 = [(100, 1100), (262, 1100), (262, 1180), (232, 1200), (199, 1224), (153, 1252), (100, 1254)]


def big_cut(c, n, poly, src, dst, z, rot=0.0, flip=1):
    """a piece (polygon, cut px) of one of her approved painted cuts, in frame units: src lands on dst."""
    c.save(); c.translate(*dst); c.rotate(rot); c.scale(z * flip, z); c.translate(-src[0], -src[1]); c.new_path()
    for p in poly: c.line_to(*p)
    c.close_path(); c.clip(); q = cairo.SurfacePattern(K._cut(n)); q.set_filter(cairo.FILTER_BEST); c.set_source(q); c.paint(); c.restore()


def sleeve(c, x0, y0, x1, y1, w0, w1, cuff=True, col=None, lw=4.4, cl=34):
    """a forearm out of the frame: the charcoal sleeve and her white cuff (frame units), from the wrist outward."""
    g = math.atan2(y1 - y0, x1 - x0); n = (-math.sin(g), math.cos(g)); d = (math.cos(g), math.sin(g)); q = lambda t, w: [(x0 + d[0] * t + n[0] * o * w, y0 + d[1] * t + n[1] * o * w) for o in (1, -1)]
    L = math.hypot(x1 - x0, y1 - y0); a, b = q(cl if cuff else 0, w0 * 1.12), q(L, w1); E.poly(c, [a[0], b[0], b[1], a[1]], col or K.SS.CHARCOAL, lw)
    if cuff: a, b = q(0, w0), q(cl, w0 * 1.04); E.poly(c, [a[0], b[0], b[1], a[1]], K.SS.BLOUSE, lw)


def held_napkin(c, x, y, z, ex, ey, w):
    """W7 mirrored (its bracelet left out) with a plain cuff and a sleeve out of the frame at (ex, ey); (x, y) = the cut's wrist."""
    n = "W7_napkin"; f = lambda q: (x - (q[0] - 222) * z, y + (q[1] - 1421) * z); g = math.radians(-70); a = f((240 + 40 * math.sin(-g), 1404 - 40 * math.cos(g)))
    sleeve(c, *a, ex, ey, 33 * z, w, False); big_cut(c, n, W7, (222, 1421), (x, y), z, 0, -1)
    c.save(); c.translate(x, y); c.scale(-z, z); c.translate(-222, -1421); K.bare_cuff(c, n, 5); c.restore()


def f5a():
    s = Shot((354, 384, 6.2), near=False); c = s.c; s.people(rub=dict(face="onair"))
    gx, gy = 366, 407; s.frame(); X, Y = s.px(gx - 1.0, gy - 25 * 1.35 + 3.4)
    held_napkin(c, X + 84, Y - 22, .80, -60, Y + 92, 46)                       # already beside the dress: before the glass goes over
    c.save(); R.view(c, *s.cam); E.shadow(c, gx, gy, 9, 2.6); E.glass(c, gx, gy, 1.35, .5, 15, .7); c.restore()
    z, r = .86, .62; at_ = (X + 3, Y + 6); M = lambda p: (at_[0] + z * ((p[0] - 466) * math.cos(r) - (p[1] - 1208) * math.sin(r)), at_[1] + z * ((p[0] - 466) * math.sin(r) + (p[1] - 1208) * math.cos(r)))
    wx, wy = M((172, 1240)); big_cut(c, "W8_tap", W8, (466, 1208), at_, z, r); sleeve(c, wx, wy, wx - 74, 1010, 31, 62, cl=54)
    for q in range(-2, 3): E.ell(c, wx + 1 + q * 13, wy + 9 + q * 1.8, 7.6, 7.6); c.set_source_rgb(.90, .68, .20); c.fill_preserve(); E.ink(c, 2.2)      # her bead bracelet, right wrist only
    a, b = M((254, 1147)), M((462, 1204)); g = math.atan2(b[1] - a[1], b[0] - a[0]); L = math.hypot(b[0] - a[0], b[1] - a[1])       # the series' one spoon, on from her fingers
    c.save(); c.translate(*a); c.rotate(g); E.poly(c, [(-3, -4.6), (L - 62, -4.4), (L - 62, 4.4), (-3, 4.6)], (.90, .91, .94), 2.6)
    E.ell(c, L - 37, 0, 37, 15); c.set_source_rgb(.84, .86, .90); c.fill_preserve(); E.ink(c, 2.9); E.ell(c, L - 36, 1.5, 25, 8.5); c.set_source_rgb(.70, .72, .78); c.fill(); E.ell(c, L - 42, -5, 16, 3); c.set_source_rgba(1, 1, 1, .8); c.fill(); c.restore()
    for a in (-150, -115, -80): c.move_to(X + 30 * math.cos(math.radians(a)), Y + 30 * math.sin(math.radians(a)) - 8); c.line_to(X + 52 * math.cos(math.radians(a)), Y + 52 * math.sin(math.radians(a)) - 8); c.set_source_rgb(1, 1, 1); c.set_line_width(5); c.set_line_cap(1); c.stroke()
    return s.done("5a")


def splash(c):
    """the arc from the tipping glass to the dress (world units): one body of wine, fingers and drops (WORK for the Runway key)."""
    P = [(371, 372), (374, 362), (382, 351), (392, 345), (401, 347), (408, 344), (407, 351), (414, 356), (406, 359), (408, 368), (400, 363), (396, 371), (391, 362), (384, 366), (379, 374), (374, 378)]
    c.new_path(); n = len(P); M = lambda a, b: ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); c.move_to(*M(P[-1], P[0]))
    for i in range(n): a, b = P[i], M(P[i], P[(i + 1) % n]); p0 = c.get_current_point(); c.curve_to((p0[0] + 2 * a[0]) / 3, (p0[1] + 2 * a[1]) / 3, (b[0] + 2 * a[0]) / 3, (b[1] + 2 * a[1]) / 3, *b)
    c.close_path(); c.set_source_rgb(*E.WINE); c.fill_preserve(); E.ink(c, 1.0); c.move_to(378, 364); c.curve_to(384, 355, 390, 351, 397, 351); c.set_source_rgba(1, .7, .75, .5); c.set_line_width(1.3); c.stroke()
    for x, y, r in ((380, 341, 1.7), (391, 336, 1.3), (411, 336, 1.8), (419, 350, 1.3), (368, 352, 1.3), (416, 366, 1.6), (387, 377, 1.4)): E.drop(c, x, y, r, .8)


def fly(name="5b", cam=(386, 366, 3.9)):
    s = Shot(cam); c = s.c; s.people(rub=dict(face="live_hit", look=(0, 0), tl=(346, 338), tr=(438, 338), jobs=("palm", "palm"), el=("low", "low")))
    E.shadow(c, 362, 397, 14, 3); E.glass(c, 358, 396, 1.15, .14, 58); splash(c)
    a, b = s.hand("ruby", -1), s.hand("ruby", 1); s.work(a[0] - 1, a[1] - 5, 44, "palm"); s.work(b[0] + 1, b[1] - 5, 44, "palm"); s.frame(); return s.done(name)


def f5b(): return fly()


def f5c():
    """the CEO office V1 (locked), Father on his mark 2, the dinner on its TV; its own process: that set pins other hand modules."""
    import subprocess
    fly("_tv", (416, 352, 3.0)); os.remove(os.path.join(OUT, "frames", "_tv.png")); subprocess.run([sys.executable, os.path.join(HERE, "e03_office_tv_v1.py"), "/tmp/e03/work/_tv.png", os.path.join(OUT, "frames", "5c.png")], check=True)


def f6a():
    s = Shot((406, 398, 2.08)); c = s.c
    s.people(sof=dict(face=360, look=(.35, 1.3), R="W7_napkin"), rub=dict(face="offair", look=(-.75, .75), stained=True, blot=1), duck=True)
    E.shadow(c, 322, 406, 8); E.glass(c, 322, 406, 1.05, .5); spilled(c); pushed(c); bent_client(c, True); s.arm("sofia", 1); s.frame(); E.camera(c, False); return s.done("6a")


def f6b():
    s = Shot((388, 350, 5.0)); c = s.c; s.people(rub=dict(face="offair", look=(-.85, .9), stained=True, blot=1), sof=None); spilled(c)
    s.frame(); X, Y = s.px(347, 357); held_napkin(c, X + 6, Y + 18, .72, -60, Y + 84, 38); return s.done("6b")


def f7a():
    s = Shot((353, 392, 3.0)); c = s.c
    s.people(sof=dict(face=302, look=(1, .1)), rub=dict(face="onair", stained=True, blot=1, tr=(400, 362), tl=(384, 398), jobs=("quiet", "fist"), el=("low", "low")), duck=True)
    E.shadow(c, 322, 406, 8); E.glass(c, 322, 406, 1.05, .5); spilled(c); pushed(c); s.arm("ruby", -1); x, y, _ = s.hand("ruby", 1); E.napkin_soaked(c, x - 9, y + 4, .95, .9, 1); s.arm("ruby", 1); s.work(x - 5, y + 1, 46, "dab"); s.frame(); E.camera(c, True); return s.done("7a")


def f7b():
    s = Shot((358, 388, 3.15)); c = s.c
    s.people(sof=dict(face=310, look=(.9, .7), R="W6_palm"), rub=dict(face="onair", stained=True, blot=1, tl=(384, 380), jobs=("fist", "quiet"), el=("low", "low")), duck=True)
    E.shadow(c, 322, 406, 8); E.glass(c, 322, 406, 1.05, .5); spilled(c); pushed(c); s.arm("sofia", 1); x, y, _ = s.hand("ruby", -1); E.napkin_soaked(c, x + 0, y + 9, .95, .9, 1); s.arm("ruby", -1); s.work(x, y + 5, 52, "give")
    say(s, "How thoughtful."); s.frame(); return s.done("7b")


RP = None
def ruby_palm(c, x, y, z, rot):
    """Ruby's own approved open palm (canon money_grip_v1/cut/empty.png, D: 1080x1920), turned over: palm down."""
    global RP
    RP = RP or cairo.ImageSurface.create_from_png("/home/claude/ag/canon/the-blueprint/rough_work/pic_hands/ruby_gemini/money_grip_v1/cut/empty.png")
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(z, z); c.translate(-820, -1120); q = cairo.SurfacePattern(RP); q.set_filter(cairo.FILTER_BEST); c.set_source(q); c.paint(); c.restore()


def f7c():
    s = Shot((388, 372, 7.6)); c = s.c; s.people(rub=dict(face="onair", stained=True, blot=1, skip=1)); s.frame(); x, y = 262, 560
    big_cut(c, "W6_palm", [(60, 1300), (240, 1300), (240, 1460), (60, 1460)], (247, 1396), (x - 98, y + 14), 1.45, .02, -1); sleeve(c, x - 70, y + 12, -80, y + 50, 47, 60, cl=50)
    c.save(); c.translate(x + 62, y - 26); c.scale(5.2, 4.0); E.napkin_soaked(c, 0, 0, 1, .85, 2); c.restore()
    ruby_palm(c, x + 70, y - 66, .98, math.pi + .16); E.poly(c, [(x + 330, y - 205), (x + 352, y - 160), (640, y - 330), (600, y - 400)], K.SKR, 4)
    s.marks.append((x + 70, y - 40, 120, "cover")); return s.done("7c")


def wring(c, x, y, z, arm=None, a=-34):
    """WORK, pose E v2: her fist round the soaked napkin, tilted with the forearm (a degrees). The napkin bulges out above and hangs out below, white at its
    ends and wine from the fist outward; thin drips leave the NAPKIN, none the fingers; the wet cloth lies on the white cuff and the stain spreads there.
    Hand: canon wrap_palm. (x, y) = the fist's middle, z = frame units per unit; arm = (x1, y1, width) draws the sleeve out to that point."""
    r = math.radians(a); D = lambda u, v: (x + z * (u * math.cos(r) - v * math.sin(r)), y + z * (u * math.sin(r) + v * math.cos(r))); w = 23.0
    cuff = lambda u0, u1, h0, h1, col, lw: E.poly(c, [D(u0, -h0), D(u1, -h1), D(u1, h1), D(u0, h0)], col, lw)
    ink = max(1.3, .62 * z)
    if arm: p = D(-54, 0); sleeve(c, *p, arm[0], arm[1], 13 * z, arm[2], False, lw=ink)
    cuff(-24, -60, 11.5, 13.2, K.SS.BLOUSE, ink)
    c.save(); c.new_path()
    for q in (D(-24, -11.5), D(-60, -13.2), D(-60, 13.2), D(-24, 11.5)): c.line_to(*q)
    c.close_path(); path = c.copy_path(); c.clip()                                                                  # the stain soaks in from the wet cloth's side, along the cuff
    for col, g in ((E.WET_L, 2.6), (E.WET, 0)):
        c.new_path()
        for u, v, a_, b_ in ((-27, 9, 7, 11), (-35, 10, 7, 9), (-42, 13, 6, 8)): c.save(); c.translate(*D(u, v)); c.rotate(r); c.scale(z * (a_ + g), z * (b_ + g)); c.new_sub_path(); c.arc(0, 0, 1, 0, 7); c.restore()
        c.set_source_rgb(*col); c.fill()
    c.restore(); c.append_path(path); E.ink(c, ink)
    c.save(); c.translate(x, y); c.scale(z, z); W_, P_, lw = (.985, .975, .965), E.WET, ink / z
    def cloth(pts, stains, folds):
        c.new_path()
        for q in pts: c.line_to(*q)
        c.close_path(); path = c.copy_path(); c.set_source_rgb(*W_); c.fill(); c.save(); c.append_path(path); c.clip()
        for grow, col in ((1.18, E.WET_L), (1.0, P_)):
            for (sx, sy, rx, ry) in stains: E.ell(c, sx, sy, rx * grow, ry * grow); c.set_source_rgb(*col); c.fill()
        for f in folds:
            c.move_to(*f[0])
            for q in f[1:]: c.line_to(*q)
            c.set_source_rgba(*INK, .8); c.set_line_width(lw * .75); c.stroke()
        c.restore(); c.append_path(path); E.ink(c, lw * 1.1)
    c.save(); K.CH.wrap_palm(c, 0, 0, w, math.pi / 2 + r, K.SK, -1, "back"); c.restore()
    # above the thumb: the napkin's crumpled corners, white, square-cut like the dry one in 4-6, wine only where it is squeezed
    cloth([(-12, -2), (-24, -12), (-37, -20), (-30, -28), (-34, -40), (-19, -35), (-12, -50), (-2, -37), (10, -46), (13, -32), (27, -30), (20, -18), (13, -8), (6, 0)],
          [(-3, -9, 17, 13), (-10, -20, 6, 9), (9, -19, 4, 6)], [((-8, -6), (-20, -22), (-30, -28)), ((-5, -8), (-10, -26), (-19, -35)), ((-1, -8), (0, -24), (-2, -37)), ((5, -8), (11, -22), (13, -32))])
    # below the little finger: one half hangs over the cuff's edge, one hangs free; hem to hem, white corners, the lowest corner soaked and dripping
    cloth([(-4, 4), (-16, 7), (-19, 16), (-23, 36), (-17, 41), (-14, 54), (-8, 41), (-1, 47), (4, 66), (13, 50), (27, 46), (23, 28), (20, 12), (12, 3)],
          [(3, 11, 18, 17), (6, 27, 6, 12), (-13, 24, 6, 9), (4, 62, 8, 9), (-14, 52, 4, 6)], [((-6, 8), (-14, 24), (-20, 40)), ((-1, 10), (-6, 26), (-8, 41)), ((4, 10), (2, 30), (4, 60)), ((9, 9), (14, 26), (13, 50))])
    c.save(); K.CH.wrap_palm(c, 0, 0, w, math.pi / 2 + r, K.SK, -1, "front"); c.rotate(r); c.scale(-1, 1)
    for fy, tip in ((-.24, .30), (-.03, .36), (.18, .32), (.38, .22)): E.ell(c, (tip + .035) * w, (fy + .02) * w, .075 * w, .058 * w); c.set_source_rgb(*K.SS.NAIL); c.fill_preserve(); E.ink(c, .5)
    c.restore()
    for px, y0, y1 in ((4, 66, 80), (-14, 54, 63)):                                                                  # two thin threads of wine from the cloth's points
        c.move_to(px, y0); c.line_to(px, y1); c.set_line_cap(1); c.set_source_rgb(*E.WINE); c.set_line_width(1.5); c.stroke()
    E.drop(c, 4, 88, 2.1, lw); E.drop(c, -14, 70, 1.6, lw); E.drop(c, 4, 101, 1.6, lw); c.restore()


ARM_E = {1: (24, 100)}                                                                                             # her raised forearm, tilted, not a post


def f8a():
    s = Shot((349, 350, 4.4)); c = s.c; s.people(rub=dict(face="onair", stained=True, blot=1)); spilled(c)
    s.frame(); wring(c, 226, 466, 3.2, (-70, 700, 58)); s.marks.append((232, 482, 150, "fist")); return s.done("8a")


def f8b():
    s = Shot((338, 366, 4.0)); c = s.c; s.people(sof=dict(face=310, look=(1.0, .75), open_arms=ARM_E), rub=dict(face="onair", stained=True, blot=1))
    (ex, ey), (hx, hy) = s.o["sofia"]["pts"][1][1:]; E.shadow(c, 322, 406, 8); E.glass(c, 322, 406, 1.05, .5); spilled(c); s.frame(); X, Y = s.px(hx, hy); wring(c, X + 14, Y - 9, 1.25, a=-34); s.marks.append((X + 14, Y - 4, 60, "fist")); return s.done("8b")


ALL = {k[1:]: v for k, v in list(globals().items()) if k[0] == "f" and k[1:2].isdigit()}
if __name__ == "__main__":
    for n in sys.argv[1:] or ALL: ALL[n](); print(n)
