"""E03 The Terrace, board v1 (stills only): the shots of concept v2 on the locked terrace in its evening state.
  python3 e03_board_v1.py [shot ...]     frames/<shot>.png (1080x1920) + /tmp/e03/work/<shot>.png without bubbles and WORK marks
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
        if duck:                                             # the Client bent down to his shoe: only his back hair over the table's edge; he sees nothing
            s.c.save(); s.c.rectangle(0, 0, 2000, E.TB["y"]); s.c.clip(); K.client(s.k, 466, TY + 104 + 80, .42, face="plain", look=(0, 1), rot=.10); s.c.restore()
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
    """the contract where his finger left it (3b): the same place and angle to the end, clear of both pools of wine."""
    E.shadow(c, 408, 422, 24, 5); E.contract(c, 404, 418, .72, -7, .40, .8)


GIVE = dict(HOLD, face="warm")


def f1a(name="1a", end=False):
    s = Shot((431, 388, 3.3)); s.people(rub=dict(POUR, face="onair", stained=end, blot=int(end), **({"tl": None} if end else {})), cli=dict(GIVE, look=(-.9, -.35))); c = s.c
    if end: spilled(c); pushed(c)
    else: E.shadow(c, 352, 398, 8); E.glass(c, 352, 398, 1.05, .5)
    if not end: s.arm("ruby", -1)
    the_miss(s); s.frame(); E.camera(c, True); return s.done(name)


def f9b(): return f1a("9b", True)


def f9a():
    s = Shot((394, 402, 2.4)); c = s.c
    s.people(sof=dict(face=310, look=(.4, .8), open_arms={1: (24, 132)}), rub=dict(POUR, face="onair", stained=True, blot=1, tl=None), cli=dict(GIVE, look=(-.5, .9)))
    E.shadow(c, 322, 406, 8); E.glass(c, 322, 406, 1.05, .5); spilled(c); pushed(c); the_miss(s, wine=.04, tip=-16, dx=5)
    hx, hy, _ = s.hand("sofia", 1); s.frame(); X, Y = s.px(hx, hy); raised_fist(c, X - 4, Y + 4, 1.4, ln=62); s.marks.append((X - 3, Y - 16, 34, "fist")); return s.done("9a")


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


def f2():
    s = Shot((397, 402, 2.5)); c = s.c
    s.people(sof=dict(face=322, look=(1.0, .2), R="W6_palm"), rub=dict(face="onair", tl=(384, 396)), cli=dict(face="warm", look=(-1, -.3), tl=(450, 400), tr=(498, 402)))
    E.shadow(c, 322, 406, 8); E.glass(c, 322, 406, 1.05, .5); E.shadow(c, 476, 392, 8); E.glass(c, 476, 392, 1.05, .45); E.shadow(c, 352, 398, 8); E.glass(c, 352, 398, 1.05, .5)
    s.arm("ruby", -1); s.arm("client", -1); s.arm("client", 1); E.shadow(c, 424, 419, 32, 8); E.contract(c, 424, 416, .92, 0, .40, .8); s.arm("sofia", 1)
    s.frame(); return s.done("2")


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
    s = Shot((408, 400, 2.3)); c = s.c
    s.people(sof=dict(face=363, look=(1.2, .5)), rub=dict(face="onair", tl=(384, 396)), cli=dict(face="warm", look=(-.1, 1), tl=(456, 380), tr=(486, 380), jobs=("pinch", "pinch"), el=("low", "low")))
    E.shadow(c, 322, 406, 8); E.glass(c, 322, 406, 1.05, .5); E.shadow(c, 352, 398, 8); E.glass(c, 352, 398, 1.05, .5); s.arm("ruby", -1); pushed(c)
    s.arm("client", -1); s.arm("client", 1); E.card(c, 471, 372, 1.15, 0, 1, .7); s.work(458, 377, 24, "card L"); s.work(484, 377, 24, "card R"); s.frame(); return s.done("3c")


def f4():
    s = Shot((329, 367, 4.1)); c = s.c; q = dict(face=346, look=(1.0, .5), L="W3_spoon", R="W7_napkin")
    s.people(sof=q, rub=dict(face="onair", look=(.9, 0))); E.shadow(c, 352, 398, 8); E.glass(c, 352, 398, 1.05, .5); s.arm("sofia", 1); E.shadow(c, 322, 406, 8); E.glass(c, 322, 406, 1.05, .5); s.frame(); return s.done("4")


W7 = [(40, 1350), (300, 1350), (300, 1470), (330, 1480), (330, 1780), (40, 1780)]
W8 = [(100, 1100), (238, 1106), (372, 1167), (470, 1192), (470, 1222), (400, 1222), (350, 1197), (262, 1163), (262, 1240), (228, 1322), (100, 1322)]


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


def f5a():
    s = Shot((354, 384, 6.2), near=False); c = s.c; s.people(rub=dict(face="onair"))
    gx, gy = 366, 407; s.frame()
    X, Y = s.px(gx - 1.0, gy - 25 * 1.35 + 3.4)
    z = .86; w, h = X + 226, Y - 60                                            # the napkin, already beside the dress: before the glass goes over
    sleeve(c, w - 168, h + 36, -60, h + 150, 25, 44); big_cut(c, "W7_napkin", W7, (222, 1421), (w - 150, h + 34), z * .92, 0, -1); c.save(); R.view(c, *s.cam); E.shadow(c, gx, gy, 9, 2.6); E.glass(c, gx, gy, 1.35, .5, 15, .7); c.restore()
    r = .62; big_cut_at = (X + 3, Y + 6); d = (175 - 466, 1312 - 1208); wx = big_cut_at[0] + z * (d[0] * math.cos(r) - d[1] * math.sin(r)); wy = big_cut_at[1] + z * (d[0] * math.sin(r) + d[1] * math.cos(r))
    sleeve(c, wx + 6, wy - 12, wx - 46, 1010, 33, 66, cl=40); big_cut(c, "W8_tap", W8, (466, 1208), big_cut_at, z, r)
    for a in (-150, -115, -80): c.move_to(X + 26 * math.cos(math.radians(a)), Y + 26 * math.sin(math.radians(a)) - 4); c.line_to(X + 46 * math.cos(math.radians(a)), Y + 46 * math.sin(math.radians(a)) - 4); c.set_source_rgb(1, 1, 1); c.set_line_width(5); c.set_line_cap(1); c.stroke()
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
    fly("_tv", (388, 352, 3.3)); os.remove(os.path.join(OUT, "frames", "_tv.png")); subprocess.run([sys.executable, os.path.join(HERE, "e03_office_tv_v1.py"), "/tmp/e03/work/_tv.png", os.path.join(OUT, "frames", "5c.png")], check=True)


def f6a():
    s = Shot((388, 398, 2.5)); c = s.c
    s.people(sof=dict(face=360, look=(.35, 1.3), R="W7_napkin"), rub=dict(face="offair", look=(-.75, .75), stained=True, blot=1), duck=True)
    E.shadow(c, 322, 406, 8); E.glass(c, 322, 406, 1.05, .5); spilled(c)
    pushed(c); s.arm("sofia", 1); s.frame(); E.camera(c, False); return s.done("6a")


def f6b():
    s = Shot((388, 350, 5.0)); c = s.c; s.people(rub=dict(face="offair", look=(-.85, .9), stained=True, blot=1), sof=None); spilled(c)
    s.frame(); X, Y = s.px(347, 357); sleeve(c, X - 10, Y + 20, -60, Y + 74, 20, 34); big_cut(c, "W7_napkin", W7, (222, 1421), (X + 6, Y + 18), .72, 0, -1); return s.done("6b")


def f7a():
    s = Shot((362, 392, 2.9)); c = s.c
    s.people(sof=dict(face=302, look=(1, .1)), rub=dict(face="onair", stained=True, blot=1, tr=(400, 362), tl=(384, 398), jobs=("quiet", "fist"), el=("low", "low")), duck=True)
    E.shadow(c, 322, 406, 8); E.glass(c, 322, 406, 1.05, .5); spilled(c); pushed(c); s.arm("ruby", -1); x, y, _ = s.hand("ruby", 1); E.napkin_soaked(c, x - 9, y + 4, .95, .9, 1); s.arm("ruby", 1); s.work(x - 5, y + 1, 46, "dab"); s.frame(); E.camera(c, True); return s.done("7a")


def f7b():
    s = Shot((362, 388, 3.15)); c = s.c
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


def raised_fist(c, x, y, z, runs=True, ln=150):
    """WORK: her closed hand upright on the soaked napkin, wine between the fingers, down the white cuff, onto the sleeve. (x, y) = the wrist."""
    c.save(); c.translate(x, y); c.scale(z, z)
    sleeve(c, 0, 0, -8 * ln / 150, ln, 11.5, 11.5 + 5.5 * ln / 150, True, None, 1.0, 26)
    E.poly(c, [(9, -22), (22, -30), (18, -12)], (.72, .16, .24), 1.0); E.poly(c, [(-10, -26), (-20, -37), (-4, -34)], (.97, .90, .91), 1.0)
    c.save(); c.scale(.44, .44); K._draw(kit.Ctx(c, 0), "fist", 0, 0, 60, K.SK, (0, -1), 1); c.restore()
    for a in (-6.5, -1.5, 3.8): E.ell(c, a - 2.5, -13.5, 2.3, 1.8); c.set_source_rgb(*K.SS.NAIL); c.fill_preserve(); E.ink(c, 1.0)
    if runs:
        for x0, y0, y1, w in ((-6, -9, 34, 2.7), (-.5, -7, 21, 2.2), (5, -9, 46, 3.0)):
            c.move_to(x0, y0); c.curve_to(x0 - 2, y0 + 10, x0 + 1.6, (y0 + y1) / 2, x0 - .6, y1); c.set_source_rgb(*INK); c.set_line_cap(1); c.set_line_width(w + 1.5); c.stroke_preserve(); c.set_source_rgb(*E.WINE); c.set_line_width(w); c.stroke()
        E.ell(c, -1, 21, 9.5, 3.6); c.set_source_rgba(*E.WINE, .55); c.fill(); E.drop(c, 5, 58, 2.3, 1.2)
    c.restore()


def f8a():
    s = Shot((349, 350, 4.4)); c = s.c; s.people(rub=dict(face="onair", stained=True, blot=1)); spilled(c)
    s.frame(); raised_fist(c, 250, 520, 6.4); s.marks.append((250, 420, 118, "fist")); return s.done("8a")


def f8b():
    s = Shot((338, 366, 4.0)); c = s.c; s.people(sof=dict(face=310, look=(1.0, .75), open_arms={1: (24, 132)}), rub=dict(face="onair", stained=True, blot=1))
    (ex, ey), (hx, hy) = s.o["sofia"]["pts"][1][1:]; E.shadow(c, 322, 406, 8); E.glass(c, 322, 406, 1.05, .5); spilled(c); s.frame(); X, Y = s.px(hx, hy); raised_fist(c, X - 6, Y + 6, 2.35, ln=52); s.marks.append((X - 4, Y - 26, 50, "fist")); return s.done("8b")


ALL = {k[1:]: v for k, v in list(globals().items()) if k[0] == "f" and k[1:2].isdigit()}
if __name__ == "__main__":
    for n in sys.argv[1:] or ALL: ALL[n](); print(n)
