"""New Year 2027, "Stuck at 99.9%": test stills v3 (two outside audits; the chair is Father's folding chair of E16, rv_props2.chair: Tomas). 1 the bar in Don's cheek, 2 Pam takes him out.
Physics: the bar runs in a wall track at the height of his head; he stands on the canon stool with his head IN the track. Out of it he hangs lower, in front, and the bar passes.
Room: the canon hall (bp_set through pt_room), no TV. Don: don_s2 + Gemini arms + a library face. Pam: her rig + the Gemini fist of cell D15, the arm turned up at the shoulder.
UPTIMEZ_CANON=<canon> python3 ny_stills_v1.py 1|2 <out.png>"""
import os, sys, math, json
HERE = os.path.dirname(os.path.abspath(__file__)); S2 = os.path.join(HERE, "..", "..", ".."); CAN = os.environ.setdefault("UPTIMEZ_CANON", "/home/claude/canon")
sys.path[:0] = [os.path.join(S2, "characters"), os.path.join(S2, "split"), os.path.join(S2, "..", "src")]
N, OUT = int(sys.argv[1]), sys.argv[2]; sys.argv = ["x", "", ""]
import bp_leg_side as LEG, split_s2_v1 as SP, gemini_arms_s2 as GA, don_s2 as DS, kit, cairo, cv2, numpy as np, pm_ps, ast, types
def _dad_chair():
    """rv_props2.chair as it is: importing the module would set up E16's hands over ours, so only its own lines are read"""
    src = os.path.join(S2, "..", "src"); t = open(src + "/rv_props2.py").read(); col = {}
    for ln in open(src + "/rv_props.py"):
        if ln.startswith(("STEEL", "SEAT", "PAPER")) and "=" in ln:
            try: exec(ln.split("#")[0], {}, col)
            except Exception: pass
    g = dict(math=math, kit=kit, cairo=cairo, rp=types.SimpleNamespace(**col), INK=kit.INK); want = {"SHORT", "FOOT_L", "FOOT_R", "TILT", "FOOT_SHADOWS", "_line", "_limb", "chair"}
    for n in ast.parse(t).body:
        nm = {n.name} if isinstance(n, ast.FunctionDef) else {q.id for a in getattr(n, "targets", []) for q in ast.walk(a) if isinstance(q, ast.Name)}
        if nm & want: exec(ast.get_source_segment(t, n), g)
    return g["chair"]
RP = types.SimpleNamespace(chair=_dad_chair())
FACES = os.path.join(CAN, "the-blueprint/rough_work/pic_hands/don_gemini/library_v2/faces/cut"); INK = kit.INK; W, H = 1080, 1920
GA.PAM["grip"] = (3, 2)
GOLD, GOLD_L, GOLD_D, TRACK, CREAM, RED = (.98, .75, .16), (1, .88, .45), (.86, .57, .07), (.22, .20, .24), (.97, .94, .86), (.84, .16, .15)


def room(cam=(285, 318, 1.62)):
    keep = SP.bs._logo; SP.bs._logo = lambda k: None; s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s); k = kit.Ctx(c, 0); c.save(); c.scale(2, 2); SP.R.view(c, *cam); SP.wall_up(k)
    fic, SP.bs._ficus = SP.bs._ficus, lambda k: None                       # the plant out: it stood behind Pam's head (as in the bloopers)
    try: SP.R.room(k, behind=[], front=[])
    finally: SP.bs._logo, SP.bs._ficus = keep, fic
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


def text(c, t, x, y, size, col, edge=CREAM, w=13, track_=0., word=0.):
    """track_: air between letters, word: extra air at a space (share of the size)"""
    c.select_font_face("Lilita One"); c.set_font_size(size); adv = [c.text_extents(q).x_advance + size * (track_ + (word if q == " " else 0)) for q in t]; x -= (sum(adv) - size * track_) / 2; c.new_path()
    for q, a in zip(t, adv): c.move_to(x, y); c.text_path(q); x += a
    c.set_line_join(1)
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


def squash(c, hx, hy, s, xb, no=61, bar_on=True):
    """his head against the bar's end at xb (now about a third narrower on that side): the ear cup gone, the cheek flat and spilling over the edge, the hair bent, one eye shut and one popping out"""
    R = DS.HEAD_R * s; h = R * .70
    c.save(); c.set_operator(cairo.OPERATOR_CLEAR); c.rectangle(xb - 90, hy - R * 1.30, hx - R * .10 - xb + 90, R * 2.42); c.fill(); c.rectangle(hx - R * .5, hy - R * 2.3, R * 1.45, R * 1.02); c.fill(); c.restore()
    def left():
        c.move_to(hx - R * .10, hy - R * 1.315); c.curve_to(hx - R * .42, hy - R * 1.27, xb + 1, hy - R * 1.16, xb + 1, hy - h * 1.1); c.line_to(xb + 1, hy + R * .08)
        c.curve_to(xb - R * .30, hy + R * .10, xb - R * .34, hy + R * .72, xb - R * .02, hy + R * .80); c.curve_to(xb + R * .06, hy + R * 1.06, hx - R * .40, hy + R * 1.17, hx - R * .10, hy + R * 1.21)
    c.new_path(); left(); c.line_to(hx + R * .2, hy + R * 1.1); c.line_to(hx + R * .2, hy - R * 1.1); c.close_path(); c.set_source_rgb(*DS.SKIN); c.fill()
    c.save(); c.rectangle(0, 0, hx - R * .10, 960); c.clip(); c.new_path(); left(); ink(c, 3.6); c.restore()
    c.new_path(); c.move_to(hx + R * .02, hy - R * 1.25); c.curve_to(hx - R * .02, hy - R * 1.52, hx + R * .30, hy - R * 1.66, hx + R * .52, hy - R * 1.46); c.curve_to(hx + R * .66, hy - R * 1.30, hx + R * .44, hy - R * 1.24, hx + R * .40, hy - R * 1.38); c.set_line_cap(1); ink(c, 5.2)
    headset(c, hx, hy, s); blank(c, hx + R * .12, hy, s); c.save(); c.translate(hx + R * .05, hy + R * .82); c.scale(1, .36); c.arc(0, 0, R * .42, 0, 7); c.restore(); c.set_source_rgb(*DS.SKIN); c.fill(); c.save(); c.translate(xb - R * .04, hy + R * .42); c.scale(.62, 1); c.arc(0, 0, R * .26, 0, 7); c.restore(); c.set_source_rgba(.90, .42, .36, .40); c.fill()
    for dy, l in ((-.62, .15), (-.36, .22), (-.08, .28)): c.new_path(); c.move_to(xb + 3, hy + R * dy); c.curve_to(xb + 3 + R * l * .5, hy + R * dy - 4, xb + R * l, hy + R * dy - 1, xb + 3 + R * l, hy + R * dy + 7); ink(c, 2.6)
    if no == 61:                                                             # the shut half small and close to the bar, the open eye half as big again
        m = hx - R * .02; c.save(); c.new_path(); c.rectangle(0, 0, m, 960); c.rectangle(m, hy + R * .47, 540, 400); c.clip(); face(c, 61, hx, hy, s, True, dx=R * .10, dy=R * .16, z=.86); c.restore()
        c.save(); c.rectangle(m, 0, 540, hy + R * .52); c.clip(); face(c, 61, hx, hy, s, True, dx=R * .04, dy=-R * .13, z=1.26); c.restore()
    elif no: face(c, no, hx, hy, s, dx=R * .10, dy=R * .02, z=.92)


def drop(c, x, y, z): c.new_path(); c.move_to(x, y - 11 * z); c.curve_to(x + 9 * z, y + 2 * z, x + 7 * z, y + 10 * z, x, y + 10 * z); c.curve_to(x - 7 * z, y + 10 * z, x - 9 * z, y + 2 * z, x, y - 11 * z); c.set_source_rgb(.60, .84, .97); c.fill_preserve(); ink(c, 2.2)
def shake(c, x, y, d, z=1):
    for q in (0, 1): c.new_path(); c.move_to(x + d * q * 8 * z, y - 13 * z); c.curve_to(x + d * (q * 8 + 7) * z, y - 5 * z, x + d * (q * 8 + 7) * z, y + 5 * z, x + d * q * 8 * z, y + 13 * z); c.set_line_cap(1); ink(c, 2.6)


def chair(k, x, feet, s, state="tilt", rot=0.):
    """Father's folding chair (E16, approved): its short leg makes it rock under Don; rot: knocked over"""
    c = k.c; c.save(); c.translate(x, feet); c.rotate(rot); RP.chair(k, 0, 0, s, state); c.restore()
def soft(c, x, y, w, a):
    for q in (1, .72): c.save(); c.translate(x, y); c.scale(w * q, w * q * .17); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgba(.12, .07, .05, a); c.fill()


def headset(c, hx, hy, s):
    """what is left of his headset, knocked round: the rig's cup and boom, same greys, turned about the ear and hanging"""
    R = DS.HEAD_R * s; c.save(); c.set_operator(cairo.OPERATOR_CLEAR); c.rectangle(hx + R * .80, hy - R * 1.6, R * 1.0, R * 2.22); c.fill(); c.restore()
    def side(): c.move_to(hx + R * .79, hy - R * .96); c.curve_to(hx + R * 1.07, hy - R * .52, hx + R * 1.11, hy + R * .18, hx + R * .79, hy + R * .80)
    c.new_path(); side(); c.close_path(); c.set_source_rgb(*DS.SKIN); c.fill(); c.new_path(); side(); ink(c, 3.6)
    c.save(); c.translate(hx + R * 1.0, hy + R * .30); c.rotate(.50); c.scale(R / 52, R / 52)
    c.new_path(); c.move_to(4, 2); c.curve_to(24, -14, 26, -44, 14, -66); c.set_line_cap(1); c.set_source_rgb(*INK); c.set_line_width(8.4); c.stroke_preserve(); c.set_source_rgb(.44, .44, .49); c.set_line_width(4.6); c.stroke()
    c.save(); c.translate(13, -70); c.scale(1.35, 1); c.arc(0, 0, 7.6, 0, 7); c.restore(); c.set_source_rgb(.13, .12, .14); c.fill()
    c.new_path(); c.move_to(-8, -20); c.line_to(9, -18); c.line_to(7, 21); c.line_to(-10, 19); c.close_path(); c.set_source_rgb(.55, .55, .56); c.fill_preserve(); ink(c, 3)
    c.restore()


def confetti(c, n, keep, seed=7):
    g = np.random.default_rng(seed); col = ((.84, .16, .15), (.98, .75, .16), (.169, .714, .459), (1, .98, .92), (.40, .27, .58)); i = 0
    while i < n:
        x, y = g.uniform(6, 534), g.uniform(60, 700)
        if any(a < x < b and u < y < v for a, u, b, v in keep): continue
        flake(c, x, y, g.uniform(0, 6.3), col[i % 5], g.uniform(.8, 1.25), g.uniform(.45, 1)); i += 1
def flake(c, x, y, a, q, z=1., f=1.): c.save(); c.translate(x, y); c.rotate(a); c.new_path(); c.rectangle(-8 * z, -4.6 * z * f, 16 * z, 9.2 * z * f); c.set_source_rgb(*q); c.fill_preserve(); c.restore(); ink(c, 1.8)
def finish(s): a = arr(s)[..., :3].copy(); cv2.imwrite(OUT, a)


def still1():
    global TY, TH
    TY, TH = 200, 172; base = room((285, 318, 1.78)); c = cairo.Context(base); c.scale(2, 2); k = kit.Ctx(c, 0); s, x = 1.50, 370; R = DS.HEAD_R * s; feet = 287 + (664 - 296.7) / 1.3 * s; xb = x + 6 - R * .74; floor = feet + 71 * s
    text(c, "2027 LOADING", 206, 174, 53, (.122, .165, .267), track_=.015, word=.10); track(c); bar(c, xb); text(c, "99.9%", 164, 316, 86, INK, (1, .97, .88), 11, track_=.01)
    soft(c, x, floor + 2, 78, .20); chair(k, x, floor, s)
    L, lc, lk = layer(); hx, hy = don(lk, x, feet, s, "rest", None, step="down"); squash(lc, hx, hy, s, xb); print("head", hx, hy, R, feet, floor)
    drop(lc, hx + R * .30, hy - R * .92, 1.25)
    c.save(); c.identity_matrix(); c.set_source_surface(L, 0, 0); c.paint(); c.restore()
    shake(c, x - 88, feet - 56, -1, 1.1); shake(c, x + 84, feet - 56, 1, 1.1); finish(base)


def still2():
    base = room(); c = cairo.Context(base); c.scale(2, 2); k = kit.Ctx(c, 0); s = 1.30; px, pf, dx, df = 140, 856, 300, 826
    text(c, "HAPPY NEW YEAR", 252, 172, 47, (.122, .165, .267), track_=.025, word=.22); track(c); bar(c, TX1 - 12); text(c, "2027", 212, 303, 112, INK, (1, .97, .88), 12)
    SP.R.contact(k, px, pf, 58); soft(c, 440, 864, 104, .17); chair(k, 526, 834, s, "neutral", -1.50); soft(c, dx - 26, pf + 8, 62, .26)
    import pam_mf as pm; g = pm.brand.GREEN; pm.brand.GREEN = pm.PURPLE                      # season 2: no badge, so no ribbon and no keys
    try:
        with GA.armless(): GA.pam_rig(k, px, pf, s, "stare", (1, -.4))
    finally: pm.brand.GREEN = g
    c.save(); c.translate(px + 21 * s, pf - 149 * s); c.scale(1, 1); c.arc(0, 0, 12.4 * s, 0, 7); c.restore(); c.set_source_rgb(*pm.PURPLE); c.fill()
    GA.lay(k, "pam", "rest/none", px, pf, s); fx, fy = px + FIST[0], pf + FIST[1]
    L, lc, lk = layer(); hx, hy = don(lk, dx, df, s, "rest", None); R = DS.HEAD_R * s; squash(lc, hx, hy, s, hx - R * .74, FACE2)
    c.save(); c.translate(fx, fy); c.rotate(TILT); c.translate(-fx, -fy); c.save(); c.scale(.5, .5); c.set_source_surface(L, 0, 0); c.paint(); c.restore()
    ax, ay, bx, by = dx - 45 * s, df - 226 * s, dx - 14 * s, df - 238 * s                       # his collar, stretched up into her fist
    c.new_path(); c.move_to(ax - 2, ay + 8); c.curve_to(ax, ay - 14, fx - 12, fy + 14, fx - 10, fy - 19); c.line_to(fx + 13, fy - 21); c.curve_to(fx + 26, fy - 14, bx - 16, by - 12, bx, by); c.line_to(bx + 2, by + 46); c.curve_to(bx - 10, by + 40, ax + 8, ay + 34, ax + 2, ay + 42); c.close_path(); c.set_source_rgb(.137, .20, .33); c.fill_preserve(); c.save(); c.clip_preserve(); ink(c, 5.4); c.restore(); c.new_path()
    for u, v in ((ax + 9, ay + 20), (ax + 20, ay + 26), (bx - 7, by + 24)): c.new_path(); c.move_to(fx + 1, fy + 14); c.curve_to(fx + 1, fy + 24, u, v - 16, u, v); c.set_line_cap(1); ink(c, 2)
    c.restore(); GA.lay(k, "pam", "none/grip", px, pf, s, (0, TURN)); confetti(c, 46, ((0, 120, 480, 356), (66, 330, 410, 700))); flake(c, hx + 4, hy - R * 1.13, .10, (.84, .16, .15), 1.2); finish(base)


FIST, TILT, FACE2 = (106, -340), .10, 57
TURN = -1.45
if __name__ == "__main__": (still1 if N == 1 else still2)()
