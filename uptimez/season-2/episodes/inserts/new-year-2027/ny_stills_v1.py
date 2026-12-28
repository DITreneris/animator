"""New Year 2027, "Stuck at 99.9%": test stills. 1 the bar in Don's cheek, 2 Pam takes him out.
Physics: the bar runs in a wall track at the height of his head; he stands on the canon stool with his head IN the track. Out of it he hangs lower, in front, and the bar passes.
Room: the canon hall (bp_set through pt_room), no TV. Don: don_s2 + Gemini arms + a library face. Pam: her rig + the Gemini fist of cell D15, the arm turned up at the shoulder.
UPTIMEZ_CANON=<canon> python3 ny_stills_v1.py 1|2 <out.png>"""
import os, sys, math, json
HERE = os.path.dirname(os.path.abspath(__file__)); S2 = os.path.join(HERE, "..", "..", ".."); CAN = os.environ.setdefault("UPTIMEZ_CANON", "/home/claude/canon")
sys.path[:0] = [os.path.join(S2, "characters"), os.path.join(S2, "split"), os.path.join(S2, "..", "src")]
N, OUT = int(sys.argv[1]), sys.argv[2]; sys.argv = ["x", "", ""]
import bp_leg_side as LEG, split_s2_v1 as SP, gemini_arms_s2 as GA, don_s2 as DS, kit, cairo, cv2, numpy as np, pm_ps
FACES = os.path.join(CAN, "the-blueprint/rough_work/pic_hands/don_gemini/library_v2/faces/cut"); INK = kit.INK; W, H = 1080, 1920
GA.PAM["grip"] = (3, 2)
GOLD, GOLD_L, GOLD_D, TRACK, CREAM, RED = (.98, .75, .16), (1, .88, .45), (.86, .57, .07), (.22, .20, .24), (.97, .94, .86), (.84, .16, .15)


def room(cam=(285, 318, 1.62)):
    keep = SP.bs._logo; SP.bs._logo = lambda k: None; s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s); k = kit.Ctx(c, 0); c.save(); c.scale(2, 2); SP.R.view(c, *cam); SP.wall_up(k)
    try: SP.R.room(k, behind=[], front=[])
    finally: SP.bs._logo = keep
    c.restore(); s.flush(); return s


def rr(c, x, y, w, h, r): c.new_path(); c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2); c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()
def ink(c, lw=3.4): c.set_source_rgb(*INK); c.set_line_width(lw); c.set_line_join(1); c.stroke()


TY, TH, TX1 = 200, 140, 466                                                   # the track: top, height, right end (540 units); it comes in from the left edge
def track(c):
    rr(c, -40, TY + 9, TX1 + 48, TH + 4, 26); c.set_source_rgba(0, 0, 0, .20); c.fill()
    rr(c, -40, TY - 13, TX1 + 53, TH + 26, 30); c.set_source_rgb(.93, .90, .82); c.fill_preserve(); ink(c)
    rr(c, -40, TY, TX1 + 40, TH, 19); c.set_source_rgb(*TRACK); c.fill_preserve(); ink(c)
    for bx in (60, 250, 440): c.arc(bx, TY - 6.5, 2.6, 0, 7); c.set_source_rgb(.55, .52, .48); c.fill(); c.arc(bx, TY + TH + 6.5, 2.6, 0, 7); c.fill()


def bar(c, x1):
    y, h = TY + 7, TH - 14; c.save(); rr(c, -40, y, x1 + 40, h, 13); c.set_source_rgb(*GOLD); c.fill_preserve(); c.clip()
    c.set_source_rgb(*GOLD_L); c.rectangle(-40, y + 8, x1 + 26, 13); c.fill(); c.set_source_rgb(*GOLD_D); c.rectangle(-40, y + h - 19, x1 + 60, 19); c.fill(); c.set_source_rgba(1, 1, 1, .20)
    for q in range(-1, 9): c.new_path(); c.move_to(q * 74, y + h); c.line_to(q * 74 + 30, y + h); c.line_to(q * 74 + 82, y); c.line_to(q * 74 + 52, y); c.fill()
    c.restore(); rr(c, -40, y, x1 + 40, h, 13); ink(c)


def text(c, t, x, y, size, col, edge=CREAM, w=13, centre=True):
    c.select_font_face("Lilita One"); c.set_font_size(size); e = c.text_extents(t); c.new_path(); c.move_to(x - e.x_advance / 2 if centre else x, y); c.text_path(t); c.set_line_join(1)
    for lw, q in ((w + 5, INK), (w, edge)): c.set_source_rgb(*q); c.set_line_width(lw); c.stroke_preserve()
    c.set_source_rgb(*col); c.fill()


def layer(): s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); c.scale(2, 2); return s, c, kit.Ctx(c, 0)
def arr(s): s.flush(); return np.ndarray((s.get_height(), s.get_width(), 4), np.uint8, s.get_data())
def over(c, a): a = np.ascontiguousarray(a); s = cairo.ImageSurface.create_for_data(a, cairo.FORMAT_ARGB32, a.shape[1], a.shape[0]); c.save(); c.identity_matrix(); c.set_source_surface(s, 0, 0); c.paint(); c.restore(); return a


def face(c, no, hx, hy, s, mirror=False, dx=0, dy=0, z=1.0):
    b = json.load(open(FACES + "/faces.json"))[str(no)]["box"]; im = cairo.ImageSurface.create_from_png(FACES + "/%d.png" % no); q = 2 * DS.HEAD_R * s / b["w"] * z
    c.save(); c.translate(hx + dx, hy + dy); c.scale(-q if mirror else q, q); c.translate(-b["cx"], -b["cy"]); c.set_source_surface(im, 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()


def blank(c, hx, hy, s): c.set_source_rgb(*DS.SKIN); c.save(); c.translate(hx, hy + 6 * s); c.scale(1, .82); c.arc(0, 0, DS.HEAD_R * s * .80, 0, 7); c.restore(); c.fill()


def don(k, x, feet, s, pose, no, turn=(0, 0), step="pass", **q):
    """on the canon front legs (his rig has a block for trousers)"""
    got = {}
    def body(k_, x_, f_, s_): got["o"] = GA.don(k_, x_, f_, s_, pose, None, FACES, turn); got["s"] = s_
    LEG.front(k, x, feet, s, "don", step, body); hx, hy = got["o"]["head"]; blank(k.c, hx, hy, s)
    if no: face(k.c, no, hx, hy, s, **q)
    return hx, hy


def squash(c, hx, hy, s, xb):
    """his head against the bar's end at xb: the ear cup gone from that side, the cheek flat, a roll of skin under and over it"""
    R = DS.HEAD_R * s; h = R * .74
    c.save(); c.set_operator(cairo.OPERATOR_CLEAR); c.rectangle(xb - 60, hy - R * 1.30, hx - R * .22 - xb + 60, R * 2.42); c.fill(); c.restore()
    def left():
        c.move_to(hx - R * .20, hy - R * 1.275); c.curve_to(hx - R * .62, hy - R * 1.20, xb + 1, hy - R * 1.06, xb + 1, hy - h); c.line_to(xb + 1, hy + h * .80); c.curve_to(xb - 1, hy + R * .98, hx - R * .55, hy + R * 1.13, hx - R * .20, hy + R * 1.20)
    c.new_path(); left(); c.line_to(hx + R * .1, hy + R * 1.1); c.line_to(hx + R * .1, hy - R * 1.1); c.close_path(); c.set_source_rgb(*DS.SKIN); c.fill(); c.save(); c.rectangle(0, 0, hx - R * .20, 960); c.clip(); c.new_path(); left(); ink(c, 3.6); c.restore()
    c.set_source_rgba(.90, .42, .36, .38); c.save(); c.translate(xb + 13, hy + R * .30); c.scale(.55, 1); c.arc(0, 0, R * .30, 0, 7); c.restore(); c.fill()
    for dy, l in ((-.36, 9), (-.10, 13), (.62, 11)): c.new_path(); c.move_to(xb + 3, hy + R * dy); c.curve_to(xb + 3 + l * .5, hy + R * dy - 3, xb + l, hy + R * dy - 1, xb + 3 + l, hy + R * dy + 5); ink(c, 2.6)


def stool(k, x, feet, s): pm_ps.stool(k, x, feet, s, 34)
def finish(s): a = arr(s)[..., :3].copy(); cv2.imwrite(OUT, a)


def still1():
    base = room(); c = cairo.Context(base); c.scale(2, 2); k = kit.Ctx(c, 0); xb, s, x, feet = 350, 1.30, 402, 664
    text(c, "2027 LOADING", 206, 174, 55, (.122, .165, .267)); track(c); bar(c, xb); text(c, "99.9%", 176, 297, 82, INK, (1, .97, .88), 10)
    SP.R.contact(k, x, feet + 50, 74); stool(k, x, feet + 48, 1.3)
    L, lc, lk = layer(); hx, hy = don(lk, x, feet, s, "rest", None, step="down"); R = DS.HEAD_R * s
    keep = arr(L).copy(); squash(lc, hx, hy, s, xb); blank(lc, hx + 6, hy, s); face(lc, 61, hx, hy, s, True, dx=7, dy=5, z=.92); print("head", hx, hy, R)
    c.save(); c.identity_matrix(); c.set_source_surface(L, 0, 0); c.paint(); c.restore(); finish(base)


def still2():
    base = room(); c = cairo.Context(base); c.scale(2, 2); k = kit.Ctx(c, 0); s = 1.30; px, pf, dx, df = 146, 838, 294, 794
    text(c, "HAPPY NEW YEAR", 252, 172, 52, (.122, .165, .267)); track(c); bar(c, TX1 - 12); text(c, "2027", 212, 303, 112, INK, (1, .97, .88), 12)
    SP.R.contact(k, px, pf, 58); SP.R.contact(k, dx, pf + 6, 46)
    import pam_mf as pm; g = pm.brand.GREEN; pm.brand.GREEN = pm.PURPLE                      # season 2: no badge, so no ribbon and no keys
    try:
        with GA.armless(): GA.pam_rig(k, px, pf, s, "stare", (1, -.4))
    finally: pm.brand.GREEN = g
    c.save(); c.translate(px + 21 * s, pf - 149 * s); c.scale(1, 1); c.arc(0, 0, 12.4 * s, 0, 7); c.restore(); c.set_source_rgb(*pm.PURPLE); c.fill()
    GA.lay(k, "pam", "rest/none", px, pf, s); fx, fy = px + FIST[0], pf + FIST[1]
    c.save(); c.translate(fx, fy); c.rotate(TILT); c.translate(-fx, -fy); hx, hy = don(k, dx, df, s, "rest/~heart", 117)
    for a, b, u, v in ((15, -12, 20, -36), (13, 14, 24, 44), (6, 20, 12, 58)):                 # his vest bunched in her fist
        c.new_path(); c.move_to(fx + a, fy + b); c.curve_to(fx + (a * 2 + u) / 3, fy + (b * 2 + v) / 3 - 3, fx + (a + 2 * u) / 3, fy + (b + 2 * v) / 3 - 2, fx + u, fy + v); c.set_line_cap(1); ink(c, 2.4)
    c.restore(); GA.lay(k, "pam", "none/grip", px, pf, s, (0, TURN)); finish(base)


FIST, TILT = (106, -340), .05
TURN = -1.45
if __name__ == "__main__": (still1 if N == 1 else still2)()
