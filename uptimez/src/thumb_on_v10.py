"""Office Noir v10 covers (13 Dec, /cover): three concepts after the audit of on_cover_v3.png (Don calm, the boss's
shadow at the right edge in the button rail, the conflict not in the picture). Drawn with the film's own rigs at the
540x960 scale and doubled to 1080x1920 (thumb_on.py's route). docs/rules-covers.md; lessons 45-48, 284.
  A  WHO STOLE THE HEART?  shock (face "indignant", picked at 120 px over cynic, frozen, almost, squint): the detective's lens finds the heart on his own lapel; the boss's curlers loom
  B  ONE BOSS.             fear: tiny Don, Mom's curler shadow over the whole lit wall
  C  WHO DID IT?           accusation: his partner points at him, a heart on its face screen
Usage: python3 thumb_on_v10.py A|B|C out.png      python3 thumb_on_v10.py strip out.png (Don's faces at 120 px)"""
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


def title(c, head, size=44):
    psh.caption(c, "OFFICE NOIR", 24, 128, 22)                 # inside the grid crop (y 240-1680 at 1080)
    rows = head.split("\n")
    for i, row in enumerate(rows):
        psh.caption(c, row, 24, 174 + i * size * 1.9, size)


def cover(v, face=None):
    X, FEET, S = 222, 1330, 2.9
    if v == "A":
        def scene(kk):
            st.office_back(kk, t=0.6, door_x=700, window_x=-400)               # no window or sign behind the title
            lit_wall(kk.c, 430, 420, 300)                                      # her curlers on a lit wall (lesson 47)
            st.mom_shadow(kk, 430, 820, 1.05, skew=-0.10, alpha=0.95, head=1.7, big=True)
            d.don_noir(kk, X, FEET, S, face=face or "indignant", look=(0.35, 0.95), brim=0.3, outline=True, heart_on=True)

        def light(c):
            st.blinds(c, 0, 80, 300, 760, angle=-0.30, amount=0.22)
            st.key_light(c, X, FEET + d.HY * S, 170, 0.28)
            st.vignette(c, 0.25)
        base = sb.noir(scene, light)
        pic = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960); c = cairo.Context(pic)
        c.set_source_surface(base, 0, 0); c.paint()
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


def main(v, out):
    of.hi_on()
    try:
        d.FEDORA_BAND, d.FEDORA_RIM = (0.42, 0.42, 0.44), True
        st.BLINDS_SCALE = 0.82
        save(cover(v), out)
    finally:
        of.hi_off()
        d.FEDORA_BAND, d.FEDORA_RIM = None, False


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
