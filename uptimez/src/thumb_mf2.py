"""Cover v4 for "Mandatory Fun" (1080x1920), after the v6 film (11 Dec; v2 -> v3 -> v4 on two reviews). docs/rules-covers.md:
one emotion (Don's panic against Pam's bliss), one conflict (chained to her), one object (the chain from his raised
wrist to hers), one headline (MANDATORY FUN.). No slide, no FUN DETECTED words, no laser over a face, no table band:
the film's own rigs, canon hands (mf_canon) and canon cuffs (mf_cuffs), the film's set without its wall sign behind
the title. Don panic_o (eyes on the cuff), Pam quiet (smug), his fist up, the chain straight down to her wrist on the table
(her elbow low by her side, so nothing covers the chain). Usage: python3 thumb_mf2.py out.png [don_face pam_face]"""
import sys
import math
import cairo
import kit
import mf_canon
import mf_sb as sb
import mf_set as ms
import don_mf as dm
import pam_mf as pm

mf_canon.enable()
mf_canon.enable_batch2()
sb.CUFF_CANON[0] = True

PAM_X, PAM_DY = -90, 2
CAM = (782, 482, 1.82)          # v3: 6 % closer, the group a little left, less table, the chain inside the grid          # Pam clear of the right-hand button rail
DON_LOOK = (0.8, 0.6)


def low_elbow(side, tx, ty, ln=48):
    """pm.ik's two-bone solve, but the elbow down beside her ribs (Tomas 11 Dec, A): the canon's "elbow out" put her
    upper arm across the gap and over the chain. The elbow still bends the right way."""
    sx, sy = side * 40, pm.BT + 14
    vx, vy = tx - sx, ty - sy
    D = min(math.hypot(vx, vy), 2 * ln - 0.5)
    angD = math.degrees(math.atan2(vx, vy)); al = math.degrees(math.acos(D / (2 * ln)))
    sols = [(angD + sg * al, -2 * sg * al) for sg in (1, -1)]
    return max(sols, key=lambda p: sy + math.cos(math.radians(p[0])) * ln)


PAM_CUFF = low_elbow(-1, PAM_X, ms.TABLE_TOP - PAM_DY - sb.SEAT)   # v4: her forearm on the table, toward him
DON_UP = dm.ik(1, 62, dm.BT + 8)            # v3: wrist above the elbow, so the hand shows over the cuff          # his cuffed wrist held up in front of his chest: "look at this"


def headline(c, txt, cx, y, size, sx=1.0):
    c.select_font_face("Lilita One"); c.set_font_size(size)
    while c.text_extents(txt).width * sx > 960:
        size -= 4; c.set_font_size(size)
    e = c.text_extents(txt)
    c.save(); c.translate(cx, y); c.scale(sx, 1.0)
    x = -e.width / 2 - e.x_bearing
    c.move_to(x + 6, 8); c.text_path(txt); c.set_source_rgba(0, 0, 0, 0.25); c.fill()
    c.move_to(x, 0); c.text_path(txt)
    c.restore()
    c.set_source_rgb(0.12, 0.16, 0.30); c.set_line_width(20); c.set_line_join(1)
    c.stroke_preserve()
    c.set_source_rgb(1.0, 0.84, 0.08); c.fill()


def picture(c, don_face, pam_face):
    k = kit.Ctx(c, 0)
    sign0 = ms.pt42.wall_sign
    ms.pt42.wall_sign = lambda *a, **kw: None          # no wall sign behind the title (rules-covers 1.6), cover only
    try:
        sb.PANEL_DUR["s12"] = 1.0
        sb.S12_OVR.clear(); sb.S12_OVR.update(look=DON_LOOK, don_hand="fist", pam_cuff=PAM_CUFF)   # v4
        sb.cuffed_pair(k, 0.0, CAM, "s12", don_face=don_face, pam_face=pam_face, don_cuff=DON_UP)
    finally:
        ms.pt42.wall_sign = sign0
        sb.S12_OVR.clear()


def render(out, don_face="panic_o", pam_face="quiet", title=True):   # v3 picks: see the face strip
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920)
    c = cairo.Context(surf)
    c.save(); c.scale(2, 2)
    picture(c, don_face, pam_face)
    c.restore()
    if title:
        headline(c, "MANDATORY", 540, 395, 190, sx=0.95)      # v3: 35 px higher, lines 10 % closer, 5 % narrower
        headline(c, "FUN.", 540, 557, 190)
    surf.write_to_png(out)


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    out = a[0] if a else "mf_cover_v2.png"
    render(out, *(a[1:3] if len(a) >= 3 else ()))
