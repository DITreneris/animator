"""DON, "Office Noir 5: The Red Thread", v1 (29 Nov, Tomas's /grill-me): Santa Don in mid-January, and Don the cop with
the Santa beard still stuck to him. Nothing in his rig changes: don_ps.don draws him; the Santa coat is laid by wrapping
don_v4's costume hook (under his arms), the hat, beard and props are drawn over him. don_ps, don_v4 and on4_cast draw
exactly as before.
What Tomas picked (29 Nov):
- SANTA, tired after the holidays: the Santa coat OPEN, his own vest under it with the KETCHUP STAIN (how Sofia knows
  him), the beard on its elastic slipped down to his chin (canon: nothing over the face, so it sits below the mouth),
  the hat's pompom hanging limp, his one hair sticking out under the brim; a trumpet; his hat on the stones for coins.
- THE COP: Office Noir 4's Don the traffic cop (on4_cast.don_cop2: the cap, the shield, white gloves) with the Santa
  beard stuck on: on the cap (6.1), on his glove (6.1), on the torch (6.2-6.3). The torch is new.
In the dream everything is grey (engine_on.accent_pass with mom_on5.ACCENTS): the Santa coat's red is NOT the accent
red, so it goes grey; only Mom's yarn stays red.
Usage: o = santa(k, x, feet, s, pose, face, look, beard="chin"|"stretch", hat_down=False, trumpet=None|"play"|"hold")
       o = cop(k, x, feet, s, pose, face, look, beard=None|"cap"|"glove"|"torch", torch=False)"""
import math
import sys
import contextlib
import kit
import hands_ps as hp
import don_ps
import don_v4 as dv
import fs_storyboard as sb
import on4_cast as c4
from kit import INK, cut, ellipse

SANTA = (0.66, 0.16, 0.18)                                  # not mom_on5.RED: the accent pass turns it grey
SANTA_DARK = (0.46, 0.10, 0.12)
FUR = (0.95, 0.94, 0.91)
FUR_SHADE = (0.72, 0.71, 0.68)
BRASS = (0.80, 0.66, 0.30)
BRASS_DARK = (0.55, 0.43, 0.16)
TORCH = (0.20, 0.20, 0.23)
LENS = (0.96, 0.96, 0.86)
POSES = dict(don_ps.POSES, play=(-34, -112, 46, 108), hold=(-8, 0, 30, 100), bow=(-20, 0, 20, 0),
             torch=(-70, 20, 8, 0), glove=(-8, 0, 140, 60), point=(-8, 0, 92, 0))
HANDS = dict(don_ps.HANDS, play=("grab", "grab"), hold=("relax", "grab"), bow=("relax", "relax"),
             torch=("grab", "relax"), glove=("relax", "palm"), point=("relax", "point"))


@contextlib.contextmanager
def _swap(*items):
    old = [(o, n, getattr(o, n)) for o, n, _ in items]
    for o, n, v in items:
        setattr(o, n, v)
    try:
        yield
    finally:
        for o, n, v in old:
            setattr(o, n, v)


def _fur(k, pts, w):
    """A fluffy white band along pts (rig units): bumps on both edges."""
    c = k.c
    for col, ww in ((INK, w + 4), (FUR, w)):
        c.set_source_rgb(*col); c.set_line_width(ww); c.set_line_cap(1); c.set_line_join(1)
        c.new_path(); c.move_to(*pts[0])
        for p in pts[1:]:
            c.line_to(*p)
        c.stroke()
    c.set_line_cap(0); c.set_line_join(0)
    c.set_source_rgb(*FUR_SHADE); c.set_line_width(1.4)
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        n = max(1, int(math.hypot(bx - ax, by - ay) / 9))
        for i in range(n):
            u = (i + 0.5) / n
            c.new_path(); c.arc(ax + (bx - ax) * u, ay + (by - ay) * u, w * 0.22, 0.2, 2.6); c.stroke()


def _santa_costume(orig):
    """don_v4's costume (vest, stain, trousers), then the open Santa coat over its sides, under his arms."""
    def make(stain, badge, name="DON", legs="block"):
        inner = orig(False, False, name, legs)                  # no staff badge on Santa; the stain lower, below the beard

        def hook(k, name_, p, bt, seed):
            inner(k, name_, p, bt, seed)
            if stain:
                dv.ketchup(k, 0, bt + 128, seed + 70)
            hem = bt + 236
            for sx in (-1, 1):
                panel = [(sx * 34, bt - 4), (sx * 58, bt + 2), (sx * 76, hem), (sx * 36, hem), (sx * 40, bt + 150)]
                cut(k, panel, SANTA, shadow=False, lw=2.2)
                c = k.c
                c.set_source_rgb(*SANTA_DARK); c.set_line_width(2.0)
                c.new_path(); c.move_to(sx * 56, bt + 40); c.curve_to(sx * 60, bt + 110, sx * 66, bt + 170, sx * 68, hem - 8); c.stroke()
                _fur(k, [(sx * 36, bt - 2), (sx * 40, bt + 150), (sx * 38, hem)], 12)        # the open front's trim
                _fur(k, [(sx * 37, hem), (sx * 76, hem)], 13)                                   # the hem's trim
                cut(k, [(sx * 46, bt + 150), (sx * 60, bt + 150), (sx * 58, bt + 166), (sx * 44, bt + 166)], INK, shadow=False, lw=1.4)  # the belt, undone, hanging
            _fur(k, [(-34, bt - 4), (-18, bt - 10), (18, bt - 10), (34, bt - 4)], 12)          # the collar
        return hook
    return make


def _hat(k, hx, hy, s, down=False):
    """The Santa hat, the brim at the top of his head (down: pulled to his eyebrows, the eyes still clear), the tip and
    its pompom hanging limp to one side; his one hair pokes out under the brim."""
    c = k.c
    c.save(); c.translate(hx, hy); c.scale(s, s)
    by = -26 if down else -40
    c.set_source_rgb(*INK); c.set_line_width(3.2); c.set_line_cap(1)                  # the one hair, out under the brim
    c.new_path(); c.move_to(26, by + 2); c.curve_to(40, by - 8, 46, by + 6, 38, by + 12); c.stroke(); c.set_line_cap(0)
    cut(k, [(-52, by), (-40, by - 42), (-6, by - 70), (36, by - 62), (66, by - 24), (78, by + 26), (66, by + 30), (52, by - 4)],
        SANTA, shadow=False, lw=2.4)                                                   # the cone, flopped over to his left
    c.set_source_rgb(*SANTA_DARK); c.set_line_width(2.0)
    c.new_path(); c.move_to(-20, by - 6); c.curve_to(0, by - 50, 30, by - 52, 56, by - 10); c.stroke()
    _fur(k, [(-56, by + 2), (-20, by - 6), (20, by - 6), (56, by + 2)], 16)            # the brim
    ellipse(k, 72, by + 38, 14, 13, FUR, 901, shadow=False, lw=2)                       # the pompom, hanging
    c.restore()


def _beard(k, hx, hy, s, stretch=0.0):
    """The beard on its elastic, slipped below his mouth (canon: nothing over the face). stretch 0..1: pulled down on
    the elastic (the bow, 4.3) before it snaps back."""
    c = k.c
    c.save(); c.translate(hx, hy); c.scale(s * 0.86, s * 0.86)               # v1 sheet: a size smaller, the vest shows
    top = 58 + 70 * stretch
    c.set_source_rgb(*INK); c.set_line_width(1.6)                                      # the elastic, ear to ear
    for sx in (-1, 1):
        c.new_path(); c.move_to(sx * 52, 4); c.curve_to(sx * 52, 22, sx * 44, top - 6, sx * 34, top + 2); c.stroke()
    c.new_path(); c.move_to(-36, top)
    for i in range(7):                                                                 # a cloud: bumps round its edge
        a0 = math.pi + i * math.pi / 6
        c.curve_to(-36 + 12 * i, top - 8, -36 + 12 * i + 6, top - 8, -36 + 12 * (i + 1), top)
    c.curve_to(52, top + 30, 40, top + 70, 0, top + 82)
    c.curve_to(-40, top + 70, -52, top + 30, -36, top)
    c.close_path()
    c.set_source_rgb(*FUR); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2.4); c.stroke()
    c.set_source_rgb(*FUR_SHADE); c.set_line_width(1.6)
    for dx in (-20, 0, 20):
        c.new_path(); c.move_to(dx, top + 14); c.curve_to(dx + 4, top + 34, dx - 4, top + 50, dx, top + 66); c.stroke()
    c.restore()


def beard_loose(k, x, y, s, ang=0.0):
    """The beard off his face, stuck to something (cap, glove, torch): the same cloud, its elastic dangling."""
    c = k.c
    c.save(); c.translate(x, y); c.rotate(ang); c.translate(-x, -y)
    _beard(k, x, y - 44 * s, s * 0.82)
    c.restore()


def trumpet(k, x, y, s, ang=0.0):
    """A brass trumpet, the mouthpiece at (x, y), the bell along ang (pointing down and away from his face)."""
    c = k.c
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    for col, w in ((INK, 9), (BRASS, 5)):
        c.set_source_rgb(*col); c.set_line_width(w); c.set_line_cap(1)
        c.new_path(); c.move_to(0, 0); c.line_to(92, 0); c.stroke()
        c.new_path(); c.move_to(18, 0); c.curve_to(18, 18, 70, 18, 70, 0); c.stroke()
    c.set_line_cap(0)
    for i, vx in enumerate((34, 44, 54)):
        c.new_path(); c.rectangle(vx - 3, -14, 6, 14); c.set_source_rgb(*BRASS); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.6); c.stroke()
    c.new_path(); c.move_to(92, -4); c.curve_to(110, -6, 120, -22, 126, -26); c.line_to(126, 26); c.curve_to(120, 22, 110, 6, 92, 4); c.close_path()
    c.set_source_rgb(*BRASS); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2.2); c.stroke()
    c.set_source_rgb(*BRASS_DARK); c.new_path(); c.save(); c.translate(126, 0); c.scale(5, 26); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.fill()
    c.restore()


def torch(k, x, y, s, ang=0.0, beam=True, length=260):
    """A police torch held at (x, y) (the grip), shining along ang."""
    c = k.c
    c.save(); c.translate(x, y); c.rotate(ang)
    if beam:
        c.save(); c.scale(s, s)
        c.new_path(); c.move_to(46, -10); c.line_to(46 + length, -70); c.line_to(46 + length, 70); c.line_to(46, 10); c.close_path()
        c.set_source_rgba(1, 1, 0.92, 0.22); c.fill()
        c.restore()
    c.scale(s, s)
    cut(k, [(-24, -7), (30, -7), (30, 7), (-24, 7)], TORCH, shadow=False, lw=2)
    cut(k, [(30, -11), (46, -14), (46, 14), (30, 11)], TORCH, shadow=False, lw=2)
    c.new_path(); c.save(); c.translate(46, 0); c.scale(3, 13); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    c.set_source_rgb(*LENS); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.4); c.stroke()
    c.restore()


SH = (40, -244)                                             # his screen-right shoulder, in person units (kit.person, h 1.12)
HEAD = -302                                                  # his head's centre, person units
ARM = 48


def ik(side, tx, ty):
    """kit arm angles (a1, a2) putting this hand at person point (tx, ty), the elbow outward and down."""
    sx, sy = side * SH[0], SH[1]
    vx, vy = tx - sx, ty - sy
    D = min(math.hypot(vx, vy), 2 * ARM - 0.5)
    angD = math.degrees(math.atan2(vx, vy))
    al = math.degrees(math.acos(D / (2 * ARM)))
    best = None
    for sg in (1, -1):
        a1 = angD + sg * al
        ex = sx + math.sin(math.radians(a1)) * ARM
        ey = sy + math.cos(math.radians(a1)) * ARM
        score = ex * side + ey * 0.6                         # outward, and below the shoulder
        if best is None or score > best[0]:
            best = (score, a1, -2 * sg * al)
    return best[1], best[2]


TR_ANG, TR_S, MOUTH = 0.32, 1.15, (14, HEAD + 33)            # the trumpet: from the corner of his mouth, down and away


def _along(u):
    return MOUTH[0] + u * TR_S * math.cos(TR_ANG), MOUTH[1] + u * TR_S * math.sin(TR_ANG)


POSES["play"] = ik(-1, *_along(26)) + ik(1, *_along(48))
HANDS["play"] = ("grab", "point_t")


def _tired(orig):
    """kit.face_draw plus "tired": the neutral eyes under heavy lids, bags beneath, the mouth turned down a little."""
    def face_draw(k, x, y, face, look, glasses=False, seed=0):
        if face != "tired":
            return orig(k, x, y, face, look, glasses=glasses, seed=seed)
        orig(k, x, y, "neutral", (look[0], 0.6), glasses=glasses, seed=seed)
        c = k.c
        skin = kit.PEOPLE["DON"]["skin"]
        for sx in (-17, 17):
            c.save(); c.new_path(); c.save(); c.translate(sx, y); c.scale(11.5, 11.5); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.clip()
            c.set_source_rgb(*skin); c.rectangle(sx - 14, y - 14, 28, 13); c.fill(); c.restore()
            c.set_source_rgb(*INK); c.set_line_width(4); c.set_line_cap(1)
            c.new_path(); c.move_to(sx - 11, y - 1); c.line_to(sx + 11, y - 1); c.stroke()
            c.set_line_width(1.8)
            c.new_path(); c.arc(sx, y + 6, 11, 0.25 * math.pi, 0.75 * math.pi); c.stroke()
            c.set_line_cap(0)
        my = y + 28
        c.set_source_rgb(*skin); c.rectangle(-14, my - 3, 28, 6); c.fill()
        c.set_source_rgb(*INK); c.set_line_width(4); c.set_line_cap(1)
        c.new_path(); c.move_to(-11, my + 3); c.curve_to(-4, my - 2, 4, my - 2, 11, my + 3); c.stroke(); c.set_line_cap(0)
    return face_draw


def santa(k, x, feet, s=0.60, pose="stand", face="tired", look=(0, 0), beard="chin", hat_down=False, trumpet_=None,
          stretch=0.0, lean=0.0):
    p = POSES.get(pose, pose)
    hands = HANDS.get(pose, ("relax", "relax"))
    with _swap((dv, "_costume", _santa_costume(dv._costume)), (sb, "don_signs", lambda *a, **kw: None),
               (kit, "face_draw", _tired(kit.face_draw))):
        o = don_ps.don(k, x, feet, s, p, face, look, hands=hands, lean=lean)
    hx, hy = o["head"]
    c = k.c
    c.save(); c.translate(x, feet); c.rotate(lean); c.translate(-x, -feet)          # the hat and beard lean with him
    _hat(k, hx, hy, s, hat_down)
    if beard:
        _beard(k, hx, hy, s, stretch if beard == "stretch" else 0.0)
    c.restore()
    (lx, ly), (rx, ry) = o["hands"]
    if trumpet_ == "play":                                  # the mouthpiece at the corner of his mouth, the bell down and away
        trumpet(k, x + MOUTH[0] * s, feet + MOUTH[1] * s, s * TR_S, TR_ANG)
        hp.redraw_at(k, rx, ry); hp.redraw_at(k, lx, ly)
    elif trumpet_ == "hold":
        trumpet(k, rx - 8 * s, ry - 4 * s, s * 0.9, 1.25)
        hp.redraw_at(k, rx, ry)
    return o


def cop(k, x, feet, s=0.60, pose="stand", face="neutral", look=(0, 0), beard=None, torch_=False, beam=True):
    p = POSES.get(pose, pose)
    hands = HANDS.get(pose, ("relax", "relax"))
    with _swap((don_ps, "POSES", dict(don_ps.POSES, **{pose: p})), (don_ps, "HANDS", dict(don_ps.HANDS, **{pose: hands}))):
        o = c4.don_cop2(k, x, feet, s, pose, face, look)
    hx, hy = o["head"]
    (lx, ly), (rx, ry) = o["hands"]
    if torch_:
        torch(k, lx, ly, s * 1.3, math.pi + 0.15 if pose == "torch" else 0.05, beam)
        hp.redraw_at(k, lx, ly)
    if beard == "cap":
        beard_loose(k, hx + 56 * s, hy - 52 * s, s * 0.62, -0.7)
    elif beard == "glove":
        beard_loose(k, rx + 4 * s, ry - 6 * s, s * 0.62, 0.2)
    elif beard == "torch" and torch_:
        beard_loose(k, lx - 52 * s, ly - 2 * s, s * 0.55, 0.0)
    return o


# ---- the sheet ------------------------------------------------------------------------------------------------------
def sheet(out):
    import cairo
    import engine_on as eo
    import mom_on5 as m
    import noir2_cast as n2
    from kit import Ctx
    PAPER = (0.95, 0.93, 0.88)

    def label(c, t, x, y, size=16, bold=True):
        c.select_font_face("Inter", 0, 1 if bold else 0); c.set_font_size(size); c.set_source_rgb(*INK)
        e = c.text_extents(t); c.move_to(x - e.x_advance / 2, y); c.show_text(t)

    def panel(w, h, draw):
        s_ = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h); c_ = cairo.Context(s_); k_ = Ctx(c_, 0)
        g = cairo.RadialGradient(w * 0.4, h * 0.3, 10, w * 0.4, h * 0.3, max(w, h))
        g.add_color_stop_rgb(0, 0.82, 0.82, 0.84); g.add_color_stop_rgb(1, 0.40, 0.40, 0.43); c_.set_source(g); c_.paint()
        draw(k_, c_)
        eo.accent_pass(s_, m.ACCENTS)
        return s_

    W, H = 1700, 1700
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S)
    c.set_source_rgb(*PAPER); c.paint()
    label(c, "DON in OFFICE NOIR 5: THE RED THREAD  (v1, 29 Nov)", W / 2, 46, 28)
    label(c, "Santa in mid-January, worn out: the coat open, HIS VEST AND KETCHUP STAIN under it (how Sofia knows him), the beard below "
          "his mouth. Then the cop, the beard stuck to him.", W / 2, 78, 15, False)
    fl = 560

    def row(k, c):
        S_ = 0.9
        xs = [110, 300, 500, 700, 905, 1110, 1310, 1510]
        don_ps.don(k, xs[0], fl, S_, "stand", "neutral")
        santa(k, xs[1], fl, S_, "stand")
        santa(k, xs[2], fl, S_, "play", trumpet_="play")
        santa(k, xs[3], fl, S_, "play", trumpet_="play", hat_down=True, look=(1, 0))
        santa(k, xs[4] - 20, fl, S_, "bow", beard="stretch", stretch=1.0, lean=0.22)
        cop(k, xs[5], fl, S_, "stand", beard="cap")
        cop(k, xs[6], fl, S_, "glove", beard="glove", face="confused")
        cop(k, xs[7] + 20, fl, S_, "torch", beard="torch", torch_=True, beam=False)
    p = panel(1640, 600, row); c.set_source_surface(p, 30, 100); c.paint()
    for x, t in zip([110, 300, 500, 700, 885, 1110, 1310, 1530], ["office Don", "Santa, tired", "the trumpet (4.1)", "hat down, louder (4.2)",
                                                                  "the bow, the snap (4.3)", "the cop, beard on the cap (6.1)",
                                                                  "on the glove (6.1)", "on the torch (6.2)"]):
        label(c, t, 30 + x, 728, 14)

    def faces(k, c):
        santa(k, 170, 250 + 302 * 2.2, 2.2, "stand", look=(0.2, 0.5))
        cop(k, 470, 250 + 302 * 2.2, 2.2, "stand", face="confused", beard=None)
    p = panel(640, 460, faces); c.set_source_surface(p, 30, 760); c.paint()
    label(c, "faces: tired (new) / confused", 30 + 320, 1246, 15)

    def scale(k, c):
        fl2 = 420
        n2.sofia(k, 90, fl2, 0.47 * 0.8, "n_walk", umbrella_=False)
        santa(k, 250, fl2, 0.60 * 0.8, "play", trumpet_="play")
        m.rim_light(k, lambda: m.granny(k, 420, fl2, 0.50 * 0.8, "g_knit"))
        cop(k, 560, fl2, 0.60 * 0.8, "stand", beard="cap")
    p = panel(640, 460, scale); c.set_source_surface(p, 700, 760); c.paint()
    label(c, "series scale: Sofia 0.47, Don 0.60, Mom 0.50 (Don the tallest and widest)", 700 + 320, 1246, 15)

    def phone(k, c):
        santa(k, 330, 1000, 1.25, "play", trumpet_="play", hat_down=True, look=(-1, 0.3))   # Sofia's view: the stain
        n2.sofia(k, 110, 1060, 1.0, "n_walk", umbrella_=False, look=(1, 0))
    ph = cairo.ImageSurface(cairo.FORMAT_RGB24, 540, 960); c2 = cairo.Context(ph)
    p = panel(540, 960, phone)
    c.save(); c.translate(1370, 760); c.scale(0.5, 0.5); c.set_source_surface(p, 0, 0); c.paint(); c.restore()
    label(c, "4.2 at 270 px: the stain reads", 1370 + 135, 1260, 14)
    rules = ["Rules this sheet keeps",
             "- nothing over his face: the beard sits below his mouth; the hat stops at his brows; the trumpet's bell points down and away",
             "- the vest and the ketchup stain show through the open coat in every Santa drawing: it is how Sofia knows him",
             "- the Santa red is not the accent red: in the dream it goes grey; only Mom's yarn is red",
             "- the cop is Office Noir 4's (on4_cast.don_cop2); the beard travels cap -> glove -> torch -> Sofia's shoulder (6.5)",
             "- pending hand rows: 'trumpet' (both hands); the torch uses 'handle_grip'"]
    for i, r in enumerate(rules):
        c.select_font_face("Inter", 0, 1 if i == 0 else 0); c.set_font_size(16); c.set_source_rgb(*INK)
        c.move_to(40, 1310 + i * 28); c.show_text(r)
    S.write_to_png(out)


if __name__ == "__main__":
    d = sys.argv[1] if len(sys.argv) > 1 else "../characters"
    sheet(d + "/uptimez-don-on5-v1-sheet.png")  # v1, kept as built
    print("ok")
