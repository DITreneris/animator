"""Season 2: Ruby's studio at DOWNTIME, the interview re-dress (Tomas 20 Dec: base = the library / HERO SAVES TWO
studio, host_s2.studio_ruby2; DOWNTIME re-dressed, asset plan build step 1). The studio as approved, its two side
chairs and side table replaced by the interview furniture of the Ruby-Pam I sheet (pairs_gemini/library_v2) and the
P5 key: two cream club armchairs turned to each other and a low light-wood round table with two white mugs. Variants for the DOWNTIME name:
  A  DOWNTIME in gold neon on the window glass, over the city
  B  DOWNTIME on a red plaque on the low wall under the window
  C  no sign: DOWNTIME is the place in the script only; the show stays GOOD MORNING, RUBY!
Opt-in: host_s2 is unchanged.
  python3 studio_downtime_s2.py <out dir>"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
import cairo
import canon_enforce as CE
CE.setup()
import kit
import host_s2 as Hs
from host_s2 import RUBY, smooth, ruby_mug
from kit import INK, ellipse

W, H = 540, 960
FLOOR_Y = H * 0.64
CHAIRS = ((122, 1), (418, -1))                             # x, which way the chair turns (to the table)
SEAT_Y = H * 0.705                                        # props out of the caption zone (y > 720)
TABLE = (270, H * 0.725)


WOOD, WOOD_SH = (0.80, 0.66, 0.50), (0.62, 0.48, 0.34)  # the I sheet's light wood (legs, the table)
MUG_W = (0.97, 0.96, 0.93)


def armchair(k, x, flip, seat_y=SEAT_Y):
    """the I sheet's club armchair (Tomas 20 Dec: "mes jau turime fotelius"): low, boxy, cream; square arms, a deep
    seat cushion, short wooden legs; three-quarter, its front turned toward the table (flip: +1 faces right)"""
    c = k.c
    f = flip
    for lx in (-38, 34):                                                                  # the legs
        kit.cut(k, [(x + lx * f - 3, seat_y + 30), (x + lx * f + 3, seat_y + 30), (x + lx * f + 2, seat_y + 44),
                    (x + lx * f - 2, seat_y + 44)], WOOD_SH, shadow=False, lw=1.6)
    smooth(k, [(x - 50 * f, seat_y + 30), (x - 54 * f, seat_y - 58), (x - 30 * f, seat_y - 72), (x + 26 * f, seat_y - 68),
               (x + 34 * f, seat_y - 40), (x + 36 * f, seat_y + 30)], RUBY["cream"], lw=2.4)              # the back
    kit.cut(k, [(x - 58 * f, seat_y - 24), (x - 36 * f, seat_y - 28), (x - 34 * f, seat_y + 32), (x - 56 * f, seat_y + 32)],
            RUBY["cream_sh"], shadow=False, lw=2.2)                                                         # the far arm
    smooth(k, [(x - 40, seat_y - 4), (x + 40, seat_y - 4), (x + 44, seat_y + 14), (x - 44, seat_y + 14)],
           RUBY["cream_sh"], lw=2.2)                                                                        # the cushion
    kit.cut(k, [(x - 46, seat_y + 12), (x + 46, seat_y + 12), (x + 46, seat_y + 32), (x - 46, seat_y + 32)],
            RUBY["cream"], shadow=False, lw=2.2)                                                            # its front
    kit.cut(k, [(x + 30 * f, seat_y - 30), (x + 56 * f, seat_y - 34), (x + 58 * f, seat_y + 32), (x + 32 * f, seat_y + 32)],
            RUBY["cream"], shadow=False, lw=2.2)                                                            # the near arm


def mug(k, x, y, s=1.0):
    c = k.c
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgb(*INK); c.set_line_width(2); c.arc(7, 0, 4, -1.4, 1.4); c.stroke()
    kit.cut(k, [(-6, -8), (6, -8), (6, 7), (-6, 7)], MUG_W, shadow=False, lw=1.6)
    c.set_source_rgb(0.30, 0.18, 0.10); c.rectangle(-5, -7, 10, 2.5); c.fill()
    c.restore()


def table(k, x, y, seed=0):
    """the I sheet's low round table, light wood, two white mugs"""
    c = k.c
    for dx in (-26, 0, 26):
        kit.cut(k, [(x + dx - 3, y + 4), (x + dx + 3, y + 4), (x + dx * 1.1 + 2, y + 40), (x + dx * 1.1 - 2, y + 40)],
                WOOD_SH, shadow=False, lw=1.6)
    ellipse(k, x, y + 4, 58, 9, WOOD_SH, seed, shadow=False, lw=2.0)
    ellipse(k, x, y, 58, 10, WOOD, seed, shadow=False, lw=2.2)
    mug(k, x - 20, y - 6, 1.1)
    mug(k, x + 22, y - 6, 1.1)


def sign(k, variant):
    c = k.c
    if variant == "A":                                     # neon on the glass, over the sky
        x, y, size = W / 2, H * 0.43, 46
        c.select_font_face("Lilita One", 0, 0); c.set_font_size(size)
        e = c.text_extents("DOWNTIME"); tx = x - e.width / 2 - e.x_bearing
        for lw, a in ((14, 0.16), (8, 0.30)):
            c.move_to(tx, y); c.text_path("DOWNTIME"); c.set_source_rgba(1.0, 0.86, 0.50, a); c.set_line_width(lw)
            c.stroke()
        c.move_to(tx, y); c.text_path("DOWNTIME"); c.set_source_rgb(1.0, 0.93, 0.70); c.fill_preserve()
        c.set_source_rgb(0.86, 0.55, 0.20); c.set_line_width(1.6); c.stroke()
    elif variant == "B":                                   # a red plaque on the low wall
        pw, ph = 230, 46
        x0, y0 = W / 2 - pw / 2, H * 0.555
        kit.cut(k, [(x0, y0), (x0 + pw, y0), (x0 + pw, y0 + ph), (x0, y0 + ph)], RUBY["red"], shadow=False, lw=2.4)
        c.set_source_rgb(*RUBY["gold"]); c.set_line_width(2); c.rectangle(x0 + 6, y0 + 6, pw - 12, ph - 12); c.stroke()
        c.select_font_face("Lilita One", 0, 0); c.set_font_size(30)
        e = c.text_extents("DOWNTIME")
        c.move_to(W / 2 - e.width / 2 - e.x_bearing, y0 + ph / 2 + e.height / 2 - 1); c.set_source_rgb(*RUBY["gold"])
        c.show_text("DOWNTIME")


TV_PIC = [None]                                            # opt-in: a picture for the studio's news screen (Tomas 20 Dec:
#                                                            "TV kadras turi rodyti kažką iš UptimeZ"); None = as approved
UPTIMEZ_HQ = ("bld_set", (150, 380, 1050, 725))            # the UptimeZ building (day), its roof terrace and top floors


def uptimez_hq():
    import bld_set as B, numpy as np
    s = B.render("day")
    a = np.ndarray((s.get_height(), s.get_width(), 4), np.uint8, s.get_data())
    x0, y0, x1, y1 = UPTIMEZ_HQ[1]
    return np.ascontiguousarray(a[y0:y1, x0:x1])


def tv_picture(k, pic):
    """the picture into the news screen's picture box (host_s2.studio_ruby2's geometry), cover-fitted"""
    c = k.c
    tx0, ty0, tw, th = W * 0.03, H * 0.14, W * 0.36, H * 0.12
    bx, by, bw, bh = tx0 + 4, ty0 + 4, tw - 8, th * 0.62
    ph, pw = pic.shape[:2]
    surf = cairo.ImageSurface.create_for_data(pic, cairo.FORMAT_RGB24, pw, ph)
    sc = max(bw / pw, bh / ph)
    c.save(); c.rectangle(bx, by, bw, bh); c.clip()
    c.translate(bx + (bw - pw * sc) / 2, by + (bh - ph * sc) / 2); c.scale(sc, sc)
    c.set_source_surface(surf, 0, 0); c.paint(); c.restore()


def studio(k, variant="A", live=True, screens=True, furniture=True):
    c = k.c
    Hs.studio_ruby2(k, live=live, screens=screens, picture=TV_PIC[0] is None)
    if screens and TV_PIC[0] is not None:
        tv_picture(k, TV_PIC[0])
    c.set_source_rgb(*RUBY["red"]); c.rectangle(0, FLOOR_Y + 2, W, H * 0.90 - FLOOR_Y - 2); c.fill()   # its side chairs off
    c.set_source_rgb(*RUBY["red_sh"]); c.rectangle(0, H * 0.90, W, H * 0.10); c.fill()
    sign(k, variant)
    if furniture and V3[0]:
        interview_v3(k)
    elif furniture:
        for x, f in CHAIRS:
            c.save(); c.translate(x, SEAT_Y); c.scale(1.15, 1.15); c.translate(-x, -SEAT_Y)
            armchair(k, x, f); c.restore()
        table(k, *TABLE)


# ---- v3 (outside review 20 Dec, Tomas "tobulinam C"): the interview layer grounded; the approved studio untouched ----
V3 = [False]                                               # opt-in: v1/v2 sheets draw as before
RUG = (270, H * 0.745, 238, 44)                            # centre x, y, half width, half height (frame units)
RUG_COL, RUG_EDGE = (0.95, 0.88, 0.74), (0.80, 0.70, 0.55)
BURGUNDY = (0.46, 0.06, 0.12)
SHADOW_DX = -8                                             # the light from the right (the sunrise): shadows go left
CHAIR_SCALE3, CHAIR_TURN3 = 1.2, 13                       # bigger, turned to each other (degrees)
TABLE3 = (270, H * 0.745)


def rug(k):
    c = k.c
    x, y, rx, ry = RUG
    def oval(dx, dy, sx, sy):
        c.save(); c.translate(x + dx, y + dy); c.scale(sx, sy); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    oval(0, 6, rx, ry); c.set_source_rgb(*RUG_EDGE); c.fill()                                   # its thickness
    oval(0, 0, rx, ry); c.set_source_rgb(*RUG_COL); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(2.2); c.stroke()
    for (ix, iy), col, lw in (((rx - 10, ry - 4), BURGUNDY, 2.6), ((rx - 16, ry - 7), RUBY["gold"], 1.8)):
        oval(0, 0, ix, iy); c.set_source_rgb(*col); c.set_line_width(lw); c.stroke()


def shadow(k, x, y, rx, ry, a):
    c = k.c
    c.save(); c.translate(x + SHADOW_DX, y); c.scale(rx, ry); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(0.10, 0.02, 0.04, a); c.fill()


def plant(k, x, y):
    """a tall plant in a burgundy pot (left, the wide shot only)"""
    c = k.c
    shadow(k, x, y + 2, 26, 6, 0.30)
    for i, (dx, top, w) in enumerate(((-14, -150, 16), (6, -175, 18), (20, -130, 14), (-24, -110, 13), (0, -120, 15))):
        g = (0.24 + 0.04 * (i % 2), 0.48 + 0.05 * (i % 3), 0.30)
        smooth(k, [(x + dx * 0.3, y - 40), (x + dx - w, y + top * 0.6), (x + dx, y + top), (x + dx + w, y + top * 0.6)],
               g, lw=1.8)
    kit.cut(k, [(x - 22, y - 44), (x + 22, y - 44), (x + 17, y), (x - 17, y)], BURGUNDY, shadow=False, lw=2.2)
    c.set_source_rgb(*RUBY["gold"]); c.rectangle(x - 21, y - 40, 42, 3); c.fill()


def lamp(k, x, y):
    """a studio light on a stand (right, the wide shot only), turned to the chairs"""
    c = k.c
    shadow(k, x, y + 2, 24, 5, 0.30)
    c.set_source_rgb(*INK); c.set_line_width(3.6)
    c.move_to(x, y - 150); c.line_to(x, y - 8); c.stroke()
    for d in (-18, 0, 18):
        c.move_to(x, y - 20); c.line_to(x + d, y); c.stroke()
    kit.cut(k, [(x - 22, y - 176), (x + 12, y - 184), (x + 16, y - 146), (x - 18, y - 140)], (0.18, 0.18, 0.20),
            shadow=False, lw=2)
    kit.cut(k, [(x - 22, y - 172), (x - 30, y - 168), (x - 26, y - 144), (x - 18, y - 142)], (1.0, 0.93, 0.72),
            shadow=False, lw=1.6)


def interview_v3(k):
    """rug, shadows, bigger turned armchairs, the table nearer the camera, the plant and the light"""
    c = k.c
    plant(k, 30, H * 0.665)
    lamp(k, 512, H * 0.70)
    rug(k)
    for x, f in CHAIRS:
        shadow(k, x, SEAT_Y + 50, 64, 13, 0.18)
    tx, ty = TABLE3
    for x, f in CHAIRS:
        c.save(); c.translate(x, SEAT_Y); c.rotate(math.radians(-CHAIR_TURN3 * f * 0.35)); c.scale(CHAIR_SCALE3 * (1 - 0.08),
                                                                                                    CHAIR_SCALE3)
        c.translate(-x, -SEAT_Y)
        for lx in (-38, 34):
            shadow(k, x + lx * f, SEAT_Y + 45, 6, 2.5, 0.40)
        armchair(k, x, f)
        c.set_source_rgba(0.25, 0.10, 0.06, 0.55); c.set_line_width(2)                                     # under the cushion
        c.move_to(x - 44, SEAT_Y + 16); c.line_to(x + 44, SEAT_Y + 16); c.stroke()
        c.restore()
    shadow(k, tx, ty + 54, 64, 11, 0.16)
    c.save(); c.translate(tx, ty); c.scale(1.3, 1.3); c.translate(-tx, -ty)
    table(k, tx, ty); c.restore()


def render(variant, scale=2):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W * scale, H * scale)
    c = cairo.Context(s); c.scale(scale, scale)
    studio(kit.Ctx(c, 0), variant)
    s.flush()
    return s


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    if len(sys.argv) > 2 and sys.argv[2] == "v3":
        V3[0] = True
        os.makedirs(out, exist_ok=True)
        s = render("C"); s.write_to_png(os.path.join(out, "studio_downtime_C_v3.png"))
        print("wrote v3", out); sys.exit(0)
    os.makedirs(out, exist_ok=True)
    sheet = cairo.ImageSurface(cairo.FORMAT_RGB24, 3 * 540 + 4 * 20, 960 + 80)
    sc = cairo.Context(sheet); sc.set_source_rgb(0.93, 0.89, 0.82); sc.paint()
    for i, v in enumerate("ABC"):
        s = render(v); s.write_to_png(os.path.join(out, f"studio_downtime_{v}_v1.png"))
        x = 20 + i * 560
        sc.save(); sc.translate(x, 60); sc.scale(0.5, 0.5); sc.set_source_surface(s, 0, 0); sc.paint(); sc.restore()
        sc.select_font_face("Inter", 0, 1); sc.set_font_size(28); sc.set_source_rgb(0.15, 0.15, 0.18)
        sc.move_to(x, 42); sc.show_text({"A": "A  neon on the glass", "B": "B  plaque under the window",
                                          "C": "C  no sign"}[v])
    sheet.write_to_png(os.path.join(out, "studio_downtime_sheet_v1.png"))
    print("wrote", out)
