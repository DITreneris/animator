"""Office Noir v10 covers (13 Dec, /cover): three concepts after the audit of on_cover_v3.png (Don calm, the boss's
shadow at the right edge in the button rail, the conflict not in the picture). Drawn with the film's own rigs at the
540x960 scale and doubled to 1080x1920 (thumb_on.py's route). docs/rules-covers.md; lessons 45-48, 284.
  A  WHO STOLE THE HEART?  shock (face "indignant", picked at 120 px over cynic, frozen, almost, squint): the detective's lens finds the heart on his own lapel; the boss's curlers loom
  B  ONE BOSS.             fear: tiny Don, Mom's curler shadow over the whole lit wall
  C  WHO DID IT?           accusation: his partner points at him, a heart on its face screen
  A2 the same, polished (his notes): slats softer on the face and suit, the heart in the lens clean, the ring 10 %
     lighter, the O mouth 12 % smaller, the hat's rim light softer, the shadow and wall 10 % down, one box width
Usage: python3 thumb_on_v10.py A|A2|B|C out.png      python3 thumb_on_v10.py strip out.png (Don's faces at 120 px)"""
import sys
import math
import cairo
import kit
from kit import Ctx
import don_on as d
import props_on as pr
import on_set as st
import on_sb as sb
import robot_on as ro
import props_sheet_on as psh
import on_film as of

FACES = ("cynic", "frozen", "almost", "squint", "indignant")


def lit_wall(c, x, y, r, a=0.95):
    g = cairo.RadialGradient(x, y, 40, x, y, r)
    g.add_color_stop_rgba(0, 0.97, 0.95, 0.90, a); g.add_color_stop_rgba(1, 0.97, 0.95, 0.90, 0)
    c.set_source(g); c.rectangle(0, 0, 540, 960); c.fill()


def lens(c, base, X, FEET, S, r=80, rot=0.85):
    hx, hy = X + d.LAPEL_HEART[0] * S, FEET + d.LAPEL_HEART[1] * S
    lx, ly = hx + 4, hy - 2
    pr.lens_view(c, base, lx, ly, r, zoom=2.1, rot=rot)
    ex, ey = lx + math.cos(rot) * r * 1.95, ly + math.sin(rot) * r * 1.95
    kit.ellipse(Ctx(c, 0), ex, ey, 9 * S, 8 * S, (0.80, 0.80, 0.80), 980, shadow=False, lw=2.2)


POLISH = [False]           # A2 (13 Dec, his polish of A): every change below is cover-local, no rig file edited


def cap_w(c, s_, x, y, size, w):
    """props_sheet_on.caption with a given width (A2: both headline rows the same box)."""
    c.select_font_face(psh.TYPE, 0, 0); c.set_font_size(size)
    h = size * 1.7
    c.set_source_rgba(0, 0, 0, 0.8); c.rectangle(x + 6, y + 6, w, h); c.fill()
    c.set_source_rgb(0.97, 0.95, 0.90); c.rectangle(x, y, w, h); c.fill()
    c.set_source_rgb(0, 0, 0); c.set_line_width(3); c.rectangle(x, y, w, h); c.stroke()
    c.move_to(x + 17, y + h * 0.68); c.show_text(s_)


def magnifier_thin(c, x, y, r, rot):
    """props_on.magnifier with the ring 10 % lighter (A2)."""
    hx0, hy0 = x + math.cos(rot) * r, y + math.sin(rot) * r
    hx1, hy1 = x + math.cos(rot) * r * 2.3, y + math.sin(rot) * r * 2.3
    c.set_line_cap(1)
    c.set_source_rgb(0, 0, 0); c.set_line_width(r * 0.36 + 4); c.move_to(hx0, hy0); c.line_to(hx1, hy1); c.stroke()
    c.set_source_rgb(0.08, 0.08, 0.09); c.set_line_width(r * 0.36); c.move_to(hx0, hy0); c.line_to(hx1, hy1); c.stroke()
    c.set_line_cap(0)
    rw = r * 0.22 * 0.9
    c.set_source_rgb(0, 0, 0); c.set_line_width(rw + 3.6); c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); c.stroke()
    c.set_source_rgb(*pr.STEEL); c.set_line_width(rw); c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.55); c.set_line_width(r * 0.06)
    c.new_path(); c.arc(x, y, r * 0.78, math.pi * 1.1, math.pi * 1.45); c.stroke()


def title(c, head, size=44):
    psh.caption(c, "OFFICE NOIR", 24, 128, 22)                 # inside the grid crop (y 240-1680 at 1080)
    rows = head.split("\n")
    if POLISH[0]:                                              # A2: one box width, the gap between them 10 % less
        c.select_font_face(psh.TYPE, 0, 0); c.set_font_size(size)
        w = max(c.text_extents(r_).x_advance for r_ in rows) + 34
        for i, row in enumerate(rows):
            cap_w(c, row, 24, 174 + i * size * 1.88, size, w)
        return
    for i, row in enumerate(rows):
        psh.caption(c, row, 24, 174 + i * size * 1.9, size)


def cover(v, face=None):
    X, FEET, S = 222, 1330, 2.9
    if v == "A":
        def scene(kk):
            st.office_back(kk, t=0.6, door_x=700, window_x=-400)               # no window or sign behind the title
            lit_wall(kk.c, 430, 420, 300, 0.85 if POLISH[0] else 0.95)          # her curlers on a lit wall (lesson 47)
            st.mom_shadow(kk, 430, 820, 1.05, skew=-0.10, alpha=0.85 if POLISH[0] else 0.95, head=1.7, big=True)
            d.don_noir(kk, X, FEET, S, face=face or "indignant", look=(0.35, 0.95), brim=0.3, outline=True, heart_on=True)

        neck = FEET + d.BT * S                                                   # face above, suit below

        def light(c, slats=True):
            if slats and POLISH[0]:                                              # A2: the slats -28 % on his face,
                st.blinds(c, 0, 80, 300, neck - 80, angle=-0.30, amount=0.22 * 0.72)   # -18 % on the suit
                st.blinds(c, 0, neck, 300, 840 - neck, angle=-0.30, amount=0.22 * 0.82)
            elif slats:
                st.blinds(c, 0, 80, 300, 760, angle=-0.30, amount=0.22)
            st.key_light(c, X, FEET + d.HY * S, 170, 0.28)
            st.vignette(c, 0.25)
        base = sb.noir(scene, light)
        pic = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960); c = cairo.Context(pic)
        c.set_source_surface(base, 0, 0); c.paint()
        if POLISH[0]:                                                            # A2: the heart in the lens clean,
            clean = sb.noir(scene, lambda c_: light(c_, slats=False))            # no slats across it; a lighter ring
            hx, hy = X + d.LAPEL_HEART[0] * S, FEET + d.LAPEL_HEART[1] * S
            lx, ly, r, rot = hx + 4, hy - 2, 80, 0.85
            c.save(); c.new_path(); c.arc(lx, ly, r, 0, 2 * math.pi); c.clip()
            c.translate(lx, ly); c.scale(2.1, 2.1); c.translate(-lx, -ly)
            c.set_source_surface(clean, 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()
            magnifier_thin(c, lx, ly, r, rot)
            ex, ey = lx + math.cos(rot) * r * 1.95, ly + math.sin(rot) * r * 1.95
            kit.ellipse(Ctx(c, 0), ex, ey, 9 * S, 8 * S, (0.80, 0.80, 0.80), 980, shadow=False, lw=2.2)
            title(c, "WHO STOLE\nTHE HEART?")
            return pic
        lens(c, base, X, FEET, S)
        title(c, "WHO STOLE\nTHE HEART?")
        return pic
    if v == "B":
        X2, FEET2, S2 = 170, 1290, 2.5
        def scene(kk):
            st.office_back(kk, t=0.6, door_x=700, window_x=-400)
            lit_wall(kk.c, 370, 430, 360, 1.0)
            st.mom_shadow(kk, 370, 1010, 1.75, skew=-0.06, alpha=0.96, head=1.5, big=True)
            d.don_noir(kk, X2, FEET2, S2, face=face or "frozen", look=(0.8, -0.7), brim=0.0, outline=False, heart_on=True)

        def light(c):
            st.key_light(c, X2, FEET2 + d.HY * S2, 160, 0.30)
            st.vignette(c, 0.22)
        pic = sb.noir(scene, light)
        title(cairo.Context(pic), "ONE BOSS.", 52)
        return pic
    if v == "C":
        X3, FEET3, S3 = 150, 1330, 2.7
        def scene(kk):
            c = kk.c
            c.set_source_rgb(0.16, 0.16, 0.17); c.rectangle(0, 0, 540, 960); c.fill()
            lit_wall(c, 300, 480, 430, 0.75)
            d.don_noir(kk, X3, FEET3, S3, face=face or "frozen", look=(0.9, 0.1), brim=0.0, outline=False,
                       heart_on=True)
            o = ro.robot_noir(kk, 410, 1230, 2.3, pose=sb.POSE_ACCUSE, side=-1, state="eager", cap=False,
                              partner=True)                                    # in front: his arm points at Don
            x, y = o["screen"]                                                 # a heart on his face, no word
            c.save(); c.translate(x, y); c.scale(2.3, 2.3)
            c.new_path(); c.save(); c.scale(40, 34); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
            c.set_source_rgb(0.10, 0.13, 0.24); c.fill(); c.restore()
            d.heart(c, x, y + 4, 34)

        def light(c):
            st.key_light(c, X3, FEET3 + d.HY * S3, 160, 0.30)
            st.vignette(c, 0.25)
        pic = sb.noir(scene, light)
        title(cairo.Context(pic), "WHO DID IT?", 52)
        return pic


def save(pic, out):
    surf = of.ORIG["surface"](cairo.FORMAT_ARGB32, 1080, 1920)
    cs = cairo.Context(surf); cs.scale(2, 2); cs.set_source_surface(pic, 0, 0); cs.paint()
    surf.write_to_png(out)


def _a2_patches():
    """A2: the O mouth 12 % smaller (don_mf's indignant mouth ellipse) and the hat's grey rim light softer, both patched
    here for the cover only; don_mf.py and don_on.py stay as they are (a shared rig is patched from the user)."""
    import don_mf as dm
    keep = (dm.ellipse, d.fedora, d.FEDORA_RIM)
    MOUTH = (0.35, 0.08, 0.08)

    def ell(k, x, y, rx, ry, col, *a, **kw):
        if tuple(col) == MOUTH:
            rx, ry = rx * 0.88, ry * 0.88
        return keep[0](k, x, y, rx, ry, col, *a, **kw)

    def fed(k, x, y, s=1.0, tilt=0.0, seed=0, **kw):
        d.FEDORA_RIM = False
        r = keep[1](k, x, y, s, tilt=tilt, seed=seed, **kw)
        c = k.c                                                    # the same rim, a darker grey, thinner
        c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s, s)
        c.set_source_rgb(0.40, 0.40, 0.42); c.set_line_width(1.0)
        c.new_path(); c.move_to(-36, -2); c.line_to(-32, -32); c.line_to(-12, -37); c.line_to(0, -31); c.line_to(12, -37)
        c.line_to(32, -32); c.stroke()
        c.new_path(); c.save(); c.scale(61.5, 6.8); c.arc(0, 0, 1, math.pi * 1.05, math.pi * 1.95); c.restore(); c.stroke()
        c.restore()
        d.FEDORA_RIM = True
        return r
    dm.ellipse, d.fedora = ell, fed
    return lambda: (setattr(dm, "ellipse", keep[0]), setattr(d, "fedora", keep[1]))


def main(v, out):
    of.hi_on()
    undo = None
    try:
        d.FEDORA_BAND, d.FEDORA_RIM = (0.42, 0.42, 0.44), True
        st.BLINDS_SCALE = 0.82
        if v == "A2":
            POLISH[0] = True; undo = _a2_patches(); v = "A"
        save(cover(v), out)
    finally:
        POLISH[0] = False
        if undo:
            undo()
        of.hi_off()
        d.FEDORA_BAND, d.FEDORA_RIM = None, False


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
