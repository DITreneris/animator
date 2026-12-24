"""Season 2: Don's press conference in the club (the club set's open item; grill 20 Dec 3A: a separate shot in the same
set, the other rooms' TVs show it). Concept stills v1. The club in its noir state (from E12, Pam-Cat; D24, D26), the
stage end: Ruby's brand on the backdrop (D25: "GOOD MORNING, RUBY! Fight Night"), the human-versus-robot fight
(D28: the big fight, the Client against the robot). Don at a lectern: it hides the hands (no new hand job).
  A  the face-off: the Client left, Don at the lectern, the robot right (a weigh-in line-up)
  B  Don alone, closer: the lectern, the mics, the backdrop whole
Each also as broadcast: a 16:9 window of the frame (faces and title) on the hall TV (split layout D).
  python3 press_s2_v1.py <ruby still png> <out dir>"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
STILL, OUT = sys.argv[1], sys.argv[2]
sys.argv = [sys.argv[0], STILL, OUT]
import rv_poses                                            # first: its rv_hands.setup() runs da_arms.setup() (Approved's order)
import split_s2_v1 as SP                                   # the hall TV, CE.setup()
import club_s2_v1 as CL                                    # the club room, neon, sign, haze
import host_s2 as Hs
import s2_hands as SH                                      # the Gemini hands (opt-in; v1b switches them on)
import client_ps as cps
import kit
from kit import Ctx
import math, cairo, cv2, numpy as np

W, H = 540, 960
NAVY, NAVY_D = (0.10, 0.10, 0.20), (0.06, 0.06, 0.13)
# v1c variants (20 Dec, Tomas: "labai tamsus vaizdas už nugaros žmonėms", "plakatą įtraukti?"; measured: the wall behind the
# heads L 38, the robot's head 53, Don's vest 67): the wall's colour, the Office Noir 3 fight bill (poster_on3.bill) on
# the lectern, and the HUMAN vs ROBOT strip off the wall when the bill carries it
LOOK = {"wall": "pool", "bill": "wall"}                      # Tomas 20 Dec: "B" (the pool, the two bills on the wall)
WALLS = {"navy": NAVY, "cream": (0.93, 0.89, 0.80), "steel": (0.60, 0.65, 0.76), "pool": NAVY}
GOLD, RUBY_R, CREAM = Hs.RUBY["gold"], Hs.RUBY["red"], (1.0, 0.93, 0.80)
SHOTS = {
    # cast: (who, x, feet, scale); lectern: (x, top, width); broadcast window top (frame units, 304 tall = 16:9)
    "A": dict(cast=[("client", 104, 862, 0.78), ("don", 272, 866, 0.95), ("robot", 424, 862, 1.0)],
              lectern=(272, 716, 160), bcam=(-216, 190, 972)),          # broadcast: the band, the title, the three
    "B": dict(cast=[("don", 270, 1060, 1.47)], lectern=(270, 790, 248), bcam=(-280, 190, 1100)),  # v1b: +18 %; the band too
}


def txt(c, cx, y, s, size, col, stroke=None, font="Lilita One"):
    c.select_font_face(font, 0, 0); c.set_font_size(size); e = c.text_extents(s)
    c.move_to(cx - e.width / 2 - e.x_bearing, y); c.text_path(s)
    if stroke:
        c.set_source_rgb(*stroke[0]); c.set_line_width(stroke[1]); c.set_line_join(1); c.stroke_preserve()
    c.set_source_rgb(*col); c.fill()


def backdrop(k):
    """the step-and-repeat wall: navy, small sunrises in a grid, the show's name, FIGHT NIGHT, HUMAN vs ROBOT."""
    c = k.c
    x0, y0, x1, y1 = (30, 170, 510, 760) if not WIDE[0] else (-200, 170, 740, 760)
    c.set_source_rgb(*WALLS[LOOK["wall"]]); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.fill()
    if LOOK["wall"] == "pool":                                  # a spotlight's warm pool on the wall behind the three
        g = cairo.RadialGradient(270, 600, 20, 270, 600, 330)
        g.add_color_stop_rgba(0, 1.0, 0.92, 0.75, 0.62); g.add_color_stop_rgba(0.6, 1.0, 0.92, 0.75, 0.30)
        g.add_color_stop_rgba(1, 1.0, 0.92, 0.75, 0.0)
        c.set_source(g); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.fill()
    c.save(); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.clip()
    for j, yy in enumerate(range(y0 + 30, y1, 64)):
        for xx in range(x0 + (20 if j % 2 else 58), x1, 76):
            c.save(); c.translate(xx, yy); c.scale(0.55, 0.55)
            c.push_group(); Hs.sunrise_logo(k, 0, 0, 14, ink=False); c.pop_group_to_source(); c.paint_with_alpha(0.22)
            c.restore()
    c.restore()
    c.set_source_rgb(*GOLD); c.set_line_width(4); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.stroke()
    c.set_source_rgb(*RUBY_R); c.rectangle(x0 + 40, 196, x1 - x0 - 80, 62); c.fill()             # the show's band
    Hs.sunrise_logo(k, 112, 238, 17)
    txt(c, 300, 240, "GOOD MORNING, RUBY!", 27, CREAM)
    txt(c, 270, 330, "FIGHT NIGHT", 70, GOLD, stroke=(kit.INK, 7))
    if not LOOK["bill"]:                                        # with the bills, the strip goes
        c.set_source_rgb(*NAVY_D); c.rectangle(110, 352, 320, 52); c.fill()
        txt(c, 270, 392, "HUMAN  vs  ROBOT", 34, (1, 1, 1))
    elif LOOK["bill"] == "wall":                                # two Office Noir 3 bills pasted on the wall, over the
        import poster_on3 as po                                 # two fighters (the lectern's front is caption zone)
        bs = 0.70
        for bx, rot in ((104, -0.04), (420, 0.035)):
            c.save(); c.translate(bx, 418); c.rotate(rot); c.translate(-bx, -418)
            po.bill(k, bx - po.W * 1.3 * bs / 2 + 14, 352 + 34, bs, 21 + bx)
            c.restore()


def curtains(k):
    c = k.c
    for x0, x1 in (((0, 34), (506, 540)) if not WIDE[0] else ((-230, -196), (736, 770))):
        c.set_source_rgb(*cps.VELVET); c.rectangle(x0, 120, x1 - x0, 760); c.fill()
        c.set_source_rgb(*cps.VELVET_D); c.set_line_width(3)
        for xx in range(x0 + 8, x1, 12):
            c.move_to(xx, 120); c.line_to(xx, 880); c.stroke()


def stage(k):
    c = k.c
    c.set_source_rgb(0.16, 0.10, 0.08); c.rectangle(-300, 760, W + 600, 200); c.fill()        # the stage floor
    c.set_source_rgb(0.72, 0.55, 0.20); c.rectangle(-300, 760, W + 600, 3); c.fill()


def lectern(k, x, top, w):
    c = k.c
    kit.rect(k, x - w / 2 - 8, top - 12, w + 16, 16, (0.22, 0.14, 0.09), 4601, shadow=False, lw=2.2)
    c.move_to(x - w / 2, top + 4); c.line_to(x + w / 2, top + 4); c.line_to(x + w / 2 - 14, H); c.line_to(x - w / 2 + 14, H)
    c.close_path(); c.set_source_rgb(*cps.TABLE); c.fill_preserve(); c.set_source_rgb(*kit.INK); c.set_line_width(2.4); c.stroke()
    if LOOK["bill"] == "lectern":                               # the Office Noir 3 bill, its real colours, on the front
        import poster_on3 as po
        bs = w * 0.66 / (po.W * 1.3)
        bx, by = x - po.W * 1.3 * bs / 2, top + 18
        po.bill(k, bx + 14, by + 34, bs, 21)
    else:
        c.set_source_rgb(*RUBY_R); c.rectangle(x - w * 0.36, top + 26, w * 0.72, w * 0.36); c.fill()
        c.set_source_rgb(*GOLD); c.set_line_width(2); c.rectangle(x - w * 0.36, top + 26, w * 0.72, w * 0.36); c.stroke()
        Hs.sunrise_logo(k, x, top + 26 + w * 0.24, w * 0.10)
    for i, (dx, col) in enumerate(((-30, (0.2, 0.4, 0.8)), (-10, RUBY_R), (10, (0.9, 0.9, 0.9)), (30, (0.25, 0.6, 0.35)))):
        bx, by = x + dx * w / 150, top - 14                                                    # the mics: plain flags
        c.set_source_rgb(0.12, 0.12, 0.13); c.set_line_width(3); c.move_to(bx, by); c.line_to(bx + dx * 0.25, by - 38); c.stroke()
        c.set_source_rgb(*col); c.rectangle(bx + dx * 0.25 - 7, by - 34, 14, 12); c.fill()
        c.set_source_rgb(0.25, 0.25, 0.27); c.arc(bx + dx * 0.25, by - 42, 6, 0, 6.3); c.fill()


def flashes(k, seed):
    c = k.c
    rng = np.random.default_rng(seed)
    for _ in range(3):
        fx, fy = float(rng.uniform(40, 500)), float(rng.uniform(800, 930))
        g = cairo.RadialGradient(fx, fy, 0, fx, fy, 60); g.add_color_stop_rgba(0, 1, 1, 1, 0.55); g.add_color_stop_rgba(1, 1, 1, 1, 0)
        c.set_source(g); c.arc(fx, fy, 60, 0, 6.3); c.fill()
    c.set_source_rgba(0.02, 0.02, 0.04, 0.95)                          # the press in silhouette (v1b: varied, review)
    rs = np.random.default_rng(seed + 100)
    hx = -10.0
    while hx < W + 20:
        r = float(rs.uniform(20, 31)); hy = float(rs.uniform(888, 922)); sh = float(rs.uniform(1.0, 1.25))
        c.save(); c.translate(hx, hy); c.scale(1, sh); c.arc(0, 0, r, 0, 6.3); c.restore(); c.fill()
        c.move_to(hx - r * 1.7, H); c.curve_to(hx - r * 1.6, hy + r, hx + r * 1.6, hy + r, hx + r * 1.7, H); c.fill()
        hx += float(rs.uniform(52, 84))


def figure(k, who, x, f, s):
    if who == "don":
        import don_ps as dp
        dp.don(k, x, f, s, "stand", "smug", (0, 0))
    elif who == "client":
        if SH.ON[0]:                                           # v1b: his pre-E16 look, "stand", Gemini K1 hands
            SH.client(k, x, f, s, face="confident", look=(0.4, 0))
        else:
            cps.client(k, x, f, s, "open", "bored", look=(0.4, 0))
    elif who == "robot":
        import robot_ps as rp
        rp.robot(k, x, f, s, arms=((-8, 0), (8, 0)), look=(-0.4, 0))   # arms down: clear of the rail


def render(name, cast=True):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W * 2, H * 2)
    c = cairo.Context(s); k = Ctx(c, 0); c.scale(2, 2)
    _draw(k, name, cast)
    return np.ndarray((H * 2, W * 2, 4), np.uint8, s.get_data())[..., :3].copy()


def _draw(k, name, cast=True, flash=True):
    sh = SHOTS[name]
    c = k.c
    CL.room(k, "noir")
    CL.neon_line(k, 98, a=0.55)
    CL.neon_text(k, "PAM-CAT", 236, 150, 30); CL.cat_ears(k, 330, 136, 0.62)
    backdrop(k); curtains(k); stage(k)
    if cast:
        for who, x, f, sc in sh["cast"]:
            if who != "don":
                figure(k, who, x, f, sc)
        for who, x, f, sc in sh["cast"]:
            if who == "don":
                figure(k, who, x, f, sc)
    lectern(k, *sh["lectern"])
    CL.haze(k)
    if flash:
        flashes(k, 7 if name == "A" else 11)


WIDE = [False]


def render16(name):
    """the same set through the broadcast camera: wider, 16:9, the title and the faces whole (1080x608)."""
    x0, y0, w = SHOTS[name]["bcam"]
    z = 1080 / w
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, 1080, 608)
    c = cairo.Context(s); c.set_source_rgb(0.04, 0.02, 0.05); c.paint()
    c.scale(z, z); c.translate(-x0, -y0)
    WIDE[0] = True
    try:
        _draw(Ctx(c, 0), name, flash=False)
    finally:
        WIDE[0] = False
    return np.ndarray((608, 1080, 4), np.uint8, s.get_data())[..., :3].copy()


def broadcast(img, name):
    """the hall TV (split D) showing the broadcast camera."""
    pic = render16(name)
    keep = SP.ruby_16x9
    SP.ruby_16x9 = lambda: pic
    try:
        L = SP.LAYOUTS["D"]
        return SP.render(L["cam"], L["tv"], L["cast"], L.get("behind", ()))
    finally:
        SP.ruby_16x9 = keep


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    SH.install()                                               # v1b: the Gemini hands
    tiles = []
    for n in SHOTS:
        img = render(n)
        cv2.imwrite(os.path.join(OUT, f"press_s2_v1_{n}.png"), img)
        b = broadcast(img, n)
        cv2.imwrite(os.path.join(OUT, f"press_s2_v1_{n}_on_hall_tv.png"), b)
        cv2.imwrite(os.path.join(OUT, f"press_s2_v1_{n}_16x9.png"), render16(n))
        tiles += [cv2.resize(SP.checks(img), (540, 960)), cv2.resize(b, (540, 960))]
    cv2.imwrite(os.path.join(OUT, "press_s2_v1_checks.png"), np.hstack(tiles))
    print("wrote", OUT)
