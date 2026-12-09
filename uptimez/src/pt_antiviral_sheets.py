import sys, math, cairo
sys.path.insert(0, '/tmp/cw/uptimez/src')
import kit, canon_hands, pt_antiviral as av
SK = kit.PEOPLE["RUSH"]["skin"]; BG = (0.91, 0.88, 0.80)

def sheet(name, W, H):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s); c.set_source_rgb(*BG); c.paint()
    return s, c, kit.Ctx(c, 0)

def lab(c, t, x, y, size=22):
    c.select_font_face("Sans"); c.set_font_size(size); c.set_source_rgb(0.1, 0.1, 0.1)
    e = c.text_extents(t); c.move_to(x - e.x_advance / 2, y); c.show_text(t)

def forearm(c, cx, cy, w, ang, side):
    """a sleeve stub out of the wrist anchor, away from the fist centre (the forearm the canon hand expects)"""
    ax, ay = av.wrist_anchor(cx, cy, w, ang, side)
    n = math.hypot(ax - cx, ay - cy); d = ((ax - cx) / n, (ay - cy) / n)
    d = (d[0] * 0.8, d[1] * 0.8 + 0.6)                      # the forearm drops a little toward its elbow
    n = math.hypot(*d); d = (d[0] / n, d[1] / n)
    ex, ey = ax + d[0] * w * 2.8, ay + d[1] * w * 2.8
    for col, lw in ((av.INK, w * 0.70), (SK, w * 0.56)):
        c.set_source_rgb(*col); c.set_line_width(lw); c.set_line_cap(0); c.move_to(ax - d[0] * w * 0.3, ay - d[1] * w * 0.3); c.line_to(ax + d[0] * w * 1.2, ay + d[1] * w * 1.2); c.stroke()
    for col, lw in ((av.INK, w * 0.86), ((0.93, 0.93, 0.95), w * 0.72)):
        c.set_source_rgb(*col); c.set_line_width(lw); c.set_line_cap(0)
        c.move_to(ax + d[0] * w * 1.1, ay + d[1] * w * 1.1); c.line_to(ex, ey); c.stroke()

# 1 the prop
s, c, k = sheet("prop", 1500, 900)
lab(c, "ANTI-VIRAL · the prop (pt_antiviral.antiviral)", 750, 50, 30)
for x, w, t in ((300, 150, "w 150 (study)"), (700, 90, "w 90 (insert)"), (1000, 31, "w 31 = RUSH's fist in bar 3"), (1250, 15.5, "the same at 270 feed")):
    c.save(); c.translate(x, 600); av.antiviral(k, w, 0.0, 1); c.restore(); lab(c, t, x, 820, 20)
c.save(); c.translate(300 + 0, 600); c.restore()
s.write_to_png("/tmp/ptl/av/av_1_prop.png")

# 2 the hold: canon fist, thumb toward the pump; the forearm crosses the bottle (a fist holds across)
s, c, k = sheet("hold", 1500, 900)
lab(c, "the hold · canon wrap_palm, thumb toward the pump (as Pam's marker v10c)", 750, 50, 30)
for x, w, ang, t in ((330, 110, -math.pi / 2, "upright"), (820, 110, -math.pi / 2 - 0.35, "tilted toward the target"),
                     (1250, 31, -math.pi / 2 - 0.35, "film size")):
    forearm(c, x, 600, w, ang, 1)
    av.hold(k, x, 600, w, ang, SK, 1, 0.0, 1)
    lab(c, t, x, 850, 20)
s.write_to_png("/tmp/ptl/av/av_2_hold.png")

# 3 the spray moment: the pump pressed, the mist out of the nozzle
s, c, k = sheet("spray", 1500, 900)
lab(c, "the spray · the pump down, the puff out and thinning", 750, 50, 30)
for i, u in enumerate((0.0, 0.2, 0.45, 0.8)):
    x = 200 + i * 370; w = 80; ang = -math.pi / 2 - 0.35
    press = min(1.0, u / 0.15) if u < 0.6 else 1.0 - (u - 0.6) / 0.4
    forearm(c, x, 640, w, ang, 1)
    av.hold(k, x, 640, w, ang, SK, 1, press, 1)
    nx, ny = av.nozzle_world(x, 640, w, ang, press, 1)
    if u > 0:
        av.mist(k, nx, ny, 1.0, -0.15, u, 240)
    lab(c, "u %.2f" % u, x, 860, 20)
s.write_to_png("/tmp/ptl/av/av_3_spray.png")
