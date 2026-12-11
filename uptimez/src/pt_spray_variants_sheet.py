import sys, math, cairo
sys.path.insert(0, '/tmp/cw/uptimez/src')
import kit, canon_hands, pt_spray_variants as V
import numpy as np
canon_hands.setup(edition="2026-12-10")
VARS = (("A  finger pump (two hands)", V.variant_a, (170, 580)), ("B  trigger (pistol grip)", V.variant_b, (90, 420)),
        ("C  aerosol (thumb)", V.variant_c, (150, 420)))

def head(c, x, y, r, sil):
    c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgb(*((0, 0, 0) if sil else (0.96, 0.78, 0.66))); c.fill_preserve()
    c.set_source_rgb(0, 0, 0); c.set_line_width(3); c.stroke()

def tile(fn, pos, p, sil, W=540, H=720):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    if not sil:
        c.set_source_rgb(1, 1, 1); c.paint()
    k = kit.Ctx(c, 0)
    press, js = V.phase_state(p)
    face_x = 420
    nz = fn(k, pos[0], pos[1], 80, press, None, face_x, V.hover(p))
    head(c, face_x + 50, nz[1], 50, sil)
    if sil:                                                          # everything drawn so far to black
        a = np.ndarray((H, W, 4), np.uint8, s.get_data())
        m = a[:, :, 3] > 0
        a[m, :3] = 0; a[m, 3] = 255
        a[~m] = 255
        s.mark_dirty()
    if js:
        V.jet(c, nz[0], nz[1], face_x - nz[0], 0, js[0], js[1], face_x - nz[0], 2.4)
    return s

# 1. silhouettes, the pressed moment (phase 3), each at 540 and at 270 px
out = cairo.ImageSurface(cairo.FORMAT_RGB24, 3 * 540 + 3 * 270, 780); oc = cairo.Context(out); oc.set_source_rgb(1, 1, 1); oc.paint()
for i, (name, fn, pos) in enumerate(VARS):
    t = tile(fn, pos, 3, True)
    oc.set_source_surface(t, i * 540, 50); oc.paint()
    oc.save(); oc.translate(3 * 540 + i * 270, 50 + 180); oc.scale(0.5, 0.5); oc.set_source_surface(t, 0, 0); oc.paint(); oc.restore()
    oc.set_source_rgb(0, 0, 0); oc.select_font_face("Sans"); oc.set_font_size(24); oc.move_to(i * 540 + 20, 36); oc.show_text(name)
oc.move_to(3 * 540 + 20, 36); oc.show_text("the same at 270 px")
out.write_to_png("/tmp/ptl/av/av_4_silhouettes.png")

# 2. the 8 phases, in colour, one row per variant
PH = ["01 hold", "02 finger on", "03 head down", "04 jet out", "05 release", "06 head back", "07 droplets away", "08 gone"]
out = cairo.ImageSurface(cairo.FORMAT_RGB24, 8 * 270, 3 * 430 + 20); oc = cairo.Context(out); oc.set_source_rgb(1, 1, 1); oc.paint()
for r, (name, fn, pos) in enumerate(VARS):
    for p in range(8):
        t = tile(fn, pos, [0, 1, 2, 3, 4, 5, 6, 7][p] if p != 3 else 3, False)
        oc.save(); oc.translate(p * 270, 40 + r * 430); oc.scale(0.5, 0.5); oc.set_source_surface(t, 0, 0); oc.paint(); oc.restore()
        oc.set_source_rgb(0, 0, 0); oc.select_font_face("Sans"); oc.set_font_size(16)
        oc.move_to(p * 270 + 8, 40 + r * 430 + 375); oc.show_text(PH[p])
    oc.set_font_size(20); oc.move_to(8, 28 + r * 430); oc.show_text(name)
out.write_to_png("/tmp/ptl/av/av_5_phases.png")
