"""Office Noir 5: Father and the Client from behind, turned to the stage (Tomas 30 Nov, /grill-me: "profiles more like
the originals"). Built from the rigs' OWN parts and measures (lesson 87), not drawn from nothing as backs v9 were:

  Father: kit.person's head (ellipse r 50), his ears (kit's bald tufts in skin), his grey hair cut (dh_cast's one-piece
          slicked shape, its comb lines), his face (dh_cast._father_face), the velvet, black and skin of _father_costume.
  Client: client_ob._head_pts (x HEAD), his ears (r 7.5 x 12 at +-48), the "swept" hair, the grey temples, his face
          (client_ob._face, the stubble), the jacket's puffed shoulders (SH, r 23 x 20) and the cord collar.

The turn is the series' own (dh_cast.GUARD_TURN, Pick a Side 4.3b): the face slides inside the head's outline toward
the side he looks to, clipped by it, and the hair is drawn again over the back of the head. Seen from behind only the
face's edge stays: a brow's end, an eye's outer corner, the cheek. sd: +1 he looks to screen right, -1 left. up: the
chin lifted (the head tilted back a little, the face's edge higher).

New file, opt-in: nothing that exists calls it. (x, y) is the head's centre in the frame; s is the rig's own scale.
"""
import math
import cairo
import kit
from kit import INK, cut, ellipse
import dh_cast as dh
import client_ob as co

SLIDE = [0.80]                    # how far the face slides toward sd, x the head's radius (GUARD_TURN-like)
UP = [0.30]                       # the head's tilt back (radians) at up=1


def _clip_pts(c, pts):
    c.new_path(); c.move_to(*pts[0])
    for q in pts[1:]:
        c.line_to(*q)
    c.close_path(); c.clip()


def _circle_pts(cx, cy, r, n=40):
    return [(cx + r * math.cos(2 * math.pi * i / n), cy + r * math.sin(2 * math.pi * i / n)) for i in range(n)]


# ---- Father ----------------------------------------------------------------------------------------------------------
def father_back(k, x, y, s=1.0, sd=1, up=1.0, seed=1500):
    """Father seated, from behind, his head turned toward sd and up. Order from behind (lesson of sheet round 1: "no
    neck, the skin under the hair reads as a chin"): the head, then his neck OVER its lower part (from behind the neck
    is nearer us than the jaw), then the collars over the neck. The velvet jacket with his rig's sloped shoulders and
    sleeves; the black shirt's collar; his grey slicked hair round the back of the head from a crown; his ears (kit's
    pointed tufts); of his face only the edge beyond the near ear (an eye's corner, the cheek's lines)."""
    c = k.c
    c.save(); c.translate(x, y); c.scale(s, s)
    bt = 44                                                                 # kit: hy = body_top - 44
    for side in (-1, 1):                                                    # the sleeves (the arms forward, to the table)
        cut(k, [(side * 34, bt + 4), (side * 56, bt + 14), (side * 64, bt + 40), (side * 62, bt + 150), (side * 40, bt + 150)],
            dh.VELVET_D, lw=2.0)
    cut(k, [(-50, bt + 12), (-38, bt + 2), (-16, bt - 4), (16, bt - 4), (38, bt + 2), (50, bt + 12), (52, bt + 150), (-52, bt + 150)],
        dh.VELVET, lw=2.2)                                                  # the jacket's back, the shoulders sloping
    c.set_source_rgba(*dh.VELVET_L, 0.9); c.set_line_width(2.0)
    c.move_to(0, bt + 14); c.line_to(0, bt + 150); c.stroke()               # the back seam
    c.set_source_rgba(*dh.VELVET_L, 0.5); c.set_line_width(5); c.set_line_cap(1)
    c.move_to(-sd * 28, bt + 30); c.curve_to(-sd * 32, bt + 60, -sd * 34, bt + 90, -sd * 32, bt + 130); c.stroke()
    c.save(); c.translate(0, 30); c.rotate(-sd * UP[0] * up); c.translate(0, -30)
    ear_near, ear_far = sd * 33, -sd * 50
    ear = lambda ex, sd_: cut(k, [(ex - sd_ * 2, -6), (ex + sd_ * 8, -12), (ex + sd_ * 7, 6), (ex + sd_ * 3, 22), (ex - sd_ * 4, 18)],
                              dh.SKIN_F, shadow=False, lw=2)               # kit's pointed tuft, as an ear seen from behind
    ear(ear_far, -sd)
    ellipse(k, 0, 0, 50, 50, dh.SKIN_F, seed + 20)
    head = _circle_pts(0, 0, 50)
    c.save(); _clip_pts(c, head); c.rectangle(sd * 34 if sd > 0 else -60, 6, 26, 20); c.clip()   # only the cheek beyond the ear (round 2: an eye read as a glance back)
    c.translate(sd * SLIDE[0] * 50, -up * 3)
    dh._father_face(k, 0, 4, "hard", (sd * 1.0, -0.8), seed=seed + 30)
    c.restore()
    arc = [(-sd * 55 * math.cos(math.radians(a_)), -8 - 49 * math.sin(math.radians(a_))) for a_ in range(0, 136, 15)]
    hair_pts = arc + [(sd * 38, -40), (sd * 35, -26), (sd * 31, -10), (sd * 28, 6), (sd * 22, 20), (sd * 8, 28), (-sd * 10, 30),
                      (-sd * 30, 26), (-sd * 46, 14), (-sd * 53, 2)]
    cut(k, hair_pts, dh.GREY_HAIR, shadow=False, lw=2)
    c.save(); _clip_pts(c, hair_pts)
    c.set_source_rgba(*dh.GREY_HAIR_L, 0.95); c.set_line_width(2.2); c.set_line_cap(1)     # the comb's lines: from the
    for t in (0.10, 0.26, 0.42, 0.58, 0.74, 0.90):                                             # brow back over the head,
        a0 = math.radians(140 - 120 * t)                                                       # gathering to the nape
        x0, y0 = sd * 52 * math.cos(a0), -8 - 48 * math.sin(a0)
        x1, y1 = sd * (-6 + (t - 0.5) * 54), 30
        c.move_to(x0, y0); c.curve_to(x0 * 0.7 - sd * 4, y0 + 18, x1 * 1.2, y1 - 30, x1, y1); c.stroke()
    c.restore()
    ear(ear_near, sd)
    c.set_source_rgba(0.55, 0.38, 0.32, 0.7); c.set_line_width(1.6)
    c.move_to(ear_near + sd * 1, -2); c.curve_to(ear_near + sd * 5, 4, ear_near + sd * 5, 10, ear_near + sd * 2, 15); c.stroke()
    c.restore()
    neck = [(-21, 30), (-18, 24), (-10, 21), (0, 20), (10, 21), (18, 24), (21, 30), (20, bt - 8), (-20, bt - 8)]   # the nape, over the head's lower part
    cut(k, neck, dh.SKIN_F, shadow=False, lw=1.8)
    c.set_source_rgba(0.50, 0.34, 0.30, 0.45); c.set_line_width(1.6)       # the neck's two cords, a crease
    for sx in (-1, 1):
        c.move_to(sx * 9, 18); c.line_to(sx * 11, bt - 10); c.stroke()
    cut(k, [(-22, bt - 12), (22, bt - 12), (20, bt - 4), (-20, bt - 4)], dh.BLACK, shadow=False, lw=1.4)   # the shirt's collar
    cut(k, [(-30, bt + 2), (-24, bt - 10), (-18, bt - 6), (18, bt - 6), (24, bt - 10), (30, bt + 2), (18, bt + 6), (-18, bt + 6)],
        dh.VELVET_D, shadow=False, lw=1.8)                                  # the jacket's collar, standing round the neck
    c.restore()


# ---- the Client ------------------------------------------------------------------------------------------------------
def client_back(k, x, y, s=1.0, sd=1, up=1.0, seed=900, variant="B"):
    """The Client seated, from behind, turned toward sd and up: the jacket's broad back and its puffed shoulders (SH),
    the cord collar, the white shirt's collar, his thick neck; his head as client_ob draws it (_head_pts x HEAD); the
    swept hair over the back of the head, grey at the temples; on sd's side the face's edge with its stubble."""
    v = co.LOOKS[variant]
    J, JD, COL = v["jacket"], v["dark"], v["collar"]
    c = k.c
    c.save(); c.translate(x, y); c.scale(s, s)
    hy = 0
    sy = 78                                                                 # client_ob: SH y = BT + 26, HY = BT - 52
    for side in (-1, 1):
        cut(k, [(side * 66, sy + 6), (side * 94, sy + 20), (side * 92, sy + 150), (side * 66, sy + 150)], JD, shadow=False, lw=2)
        ellipse(k, side * 74, sy + 2, 20, 17, J, seed + 14 + side, shadow=False, lw=2)       # the shoulder, puffed (under the back)
    cut(k, [(-74, sy + 6), (-62, sy - 14), (-40, sy - 22), (40, sy - 22), (62, sy - 14), (74, sy + 6), (80, sy + 150), (-80, sy + 150)], J, lw=2.2)
    c.set_source_rgba(*JD, 0.9); c.set_line_width(2.0)
    c.move_to(0, sy - 8); c.line_to(0, sy + 150); c.stroke()                                 # the back seam
    c.move_to(-60, sy + 60); c.line_to(60, sy + 60); c.stroke()                              # the yoke
    c.save(); c.translate(0, hy + 55); c.rotate(-sd * UP[0] * up); c.scale(co.HEAD, co.HEAD); c.translate(0, -(hy + 55))
    pts = co._head_pts(k, hy, seed + 20)
    ear_near, ear_far = sd * 38, -sd * 48
    ellipse(k, ear_far, hy + 2, 7.5, 12, co.SKIN, seed + 26, shadow=False, lw=2)
    cut(k, pts, co.SKIN)
    c.save(); _clip_pts(c, pts); c.rectangle(sd * 38 if sd > 0 else -70, hy - 30, 32, 52); c.clip()   # only beyond the ear
    c.translate(sd * SLIDE[0] * 48, -up * 3)
    f = dict(co.FACES["plain"]); co.FACES["_back"] = f
    co._face(k, hy + 4, "_back", (sd * 1.0, -0.8), None, seed + 30, "none")
    del co.FACES["_back"]
    c.restore()
    c.save(); _clip_pts(c, pts)                                             # the stubble on the near jaw, beyond the ear
    c.new_path(); c.rectangle(sd * 36 if sd > 0 else -60, hy + 10, 24, 40); c.clip()
    c.set_source_rgba(0.20, 0.15, 0.13, 0.17); c.paint()
    r = k.rng(seed + 27)
    c.set_source_rgba(0.16, 0.11, 0.10, 0.42); c.set_line_width(1.3); c.set_line_cap(1)
    for _ in range(8):
        qx = sd * r.uniform(38, 54); qy = hy + r.uniform(14, 40)
        c.move_to(qx, qy); c.line_to(qx + r.uniform(-1, 1), qy + 2.6); c.stroke()
    c.restore()
    # the swept hair from behind: client_ob's crown (rounded, its strand), round the back to the nape line
    hair_pts = [(-sd * 47, hy - 2), (-sd * 50, hy - 30), (-sd * 40, hy - 54), (-sd * 14, hy - 66), (sd * 18, hy - 64),
                (sd * 38, hy - 50), (sd * 42, hy - 36), (sd * 36, hy - 22), (sd * 31, hy - 4), (sd * 28, hy + 14),
                (sd * 18, hy + 28), (0, hy + 32), (-sd * 22, hy + 30), (-sd * 40, hy + 18)]
    cut(k, hair_pts, co.HAIR, shadow=False, lw=2)
    c.save(); _clip_pts(c, hair_pts)
    c.set_source_rgba(1, 1, 1, 0.20); c.set_line_width(2.6); c.set_line_cap(1)          # client_ob's sheen, swept back
    for dx in (30, 14, -2, -18, -34):
        c.move_to(sd * dx, hy - 58); c.curve_to(sd * (dx - 6), hy - 30, sd * (dx - 10), hy, sd * (dx - 8), hy + 36); c.stroke()
    c.restore()
    cut(k, [(sd * 40, hy - 34), (sd * 44, hy - 22), (sd * 36, hy + 4), (sd * 30, hy - 10)], co.GREY, shadow=False, lw=1.6)   # the grey temple
    ellipse(k, ear_near, hy + 6, 7.5, 12, co.SKIN, seed + 27, shadow=False, lw=2)
    c.set_source_rgba(0.55, 0.38, 0.32, 0.7); c.set_line_width(1.6)
    c.move_to(ear_near - sd * 1, hy + 1); c.curve_to(ear_near + sd * 3, hy + 5, ear_near + sd * 3, hy + 11, ear_near - sd * 1, hy + 14); c.stroke()
    c.restore()
    cut(k, [(-28, hy + 34), (-20, hy + 28), (20, hy + 28), (28, hy + 34), (26, sy - 28), (-26, sy - 28)], co.SKIN, shadow=False, lw=1.8)   # the thick neck, over the head
    c.set_source_rgba(0.50, 0.34, 0.30, 0.45); c.set_line_width(1.6)
    for sx in (-1, 1):
        c.move_to(sx * 11, hy + 32); c.line_to(sx * 13, sy - 30); c.stroke()
    cut(k, [(-24, sy - 34), (24, sy - 34), (22, sy - 26), (-22, sy - 26)], co.SHIRT, shadow=False, lw=1.4)   # the shirt's collar
    cut(k, [(-56, sy - 6), (-46, sy - 26), (-26, sy - 36), (0, sy - 38), (26, sy - 36), (46, sy - 26), (56, sy - 6),
            (30, sy - 14), (0, sy - 20), (-30, sy - 14)], co.CORD, shadow=False, lw=1.8)   # the cord collar (his rig's CORD), turned up
    c.set_source_rgba(0.30, 0.19, 0.11, 0.8); c.set_line_width(1.2)
    for dx in range(-40, 41, 8):
        c.move_to(dx * 1.05, sy - 32 + abs(dx) * 0.12); c.line_to(dx * 1.12, sy - 16 + abs(dx) * 0.1); c.stroke()
    c.restore()


def sheet(out, scale=2):
    """The new view beside the old one (lesson 86): each man's front rig, and from behind turned right and left, one
    scale; the bottom row black shapes (the silhouette test)."""
    W, H = 1500, 1000
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W * scale, H * scale)
    c = cairo.Context(surf); c.scale(scale, scale); c.set_source_rgb(0.42, 0.42, 0.44); c.paint()
    k = kit.Ctx(c, 0)
    c.select_font_face("Inter", 0, 1); c.set_font_size(20); c.set_source_rgb(0.95, 0.95, 0.95)
    c.move_to(20, 34); c.show_text("FATHER and THE CLIENT: the front rig | from behind, turned right (to the stage) | turned left  (same scale)")
    fo = dh.father(k, 140, 470, 1.0, (-20, 30, 20, -30), "hard", (0.35, -0.35))
    fh = fo["head"]
    father_back(k, 400, fh[1], 1.0, sd=1)
    father_back(k, 620, fh[1], 1.0, sd=-1)
    co.client(k, 900, 920, 0.92, "open", "plain", look=(0, 0), roll=False, badge=False)
    ch_y = 920 + (co.HY + 4) * 0.92
    client_back(k, 1150, 920 + co.HY * 0.92 - 4, 0.92, sd=1)
    client_back(k, 1380, 920 + co.HY * 0.92 - 4, 0.92, sd=-1)
    surf.write_to_png(out)


if __name__ == "__main__":
    import sys
    sheet(sys.argv[1] if len(sys.argv) > 1 else "/tmp/backs_sheet.png")


# ---- v2 (outside review of sheet v1, 30 Nov; Tomas: "tvarkom") -------------------------------------------------------
# What correlated: the head was built from the rig, the body was not (a rectangle, no arms); the front view's straight
# lines were carried round to the back (a striped helmet, a cross of seams, a grey patch); the grey pass eats volume.
# v2: the body from the rig's measures too (shoulder points, arm lengths and widths, the watch on his left wrist), the
# sleeves apart from the back, the arms hanging bent; curved strands over the skull, an occiput, the hair narrowing to
# the nape; a real neck; folds at the shoulder blades and elbows; a light rim on every top edge (tone steps the grey
# pass keeps). Father upright; the Client's shoulders a little up, his back rounded.

def _tube(k, a, b, w0, w1, col, lw=2.0):
    """A sleeve segment a->b, w0 wide at a, w1 at b (rounded joint at a)."""
    c = k.c
    ang = math.atan2(b[1] - a[1], b[0] - a[0]); nx, ny = -math.sin(ang), math.cos(ang)
    cut(k, [(a[0] + nx * w0 / 2, a[1] + ny * w0 / 2), (b[0] + nx * w1 / 2, b[1] + ny * w1 / 2),
            (b[0] - nx * w1 / 2, b[1] - ny * w1 / 2), (a[0] - nx * w0 / 2, a[1] - ny * w0 / 2)], col, shadow=False, lw=lw)


def _arm_back(k, sh, side, ln1, ln2, w1, w2, col, col_d, rim, cuff=None, watch=None, hand=None, skin=None):
    """A seated man's arm from behind: the upper arm down and a little out to the elbow, the forearm forward (into the
    picture) and in, foreshortened: we see the elbow's point and the sleeve's fold, the cuff, a little of the wrist."""
    c = k.c
    ex, ey = sh[0] + side * 10, sh[1] + ln1 * 0.95                      # the elbow, under the shoulder, a little out
    hx, hy = ex - side * 8, ey + ln2 * 0.34                             # the forearm goes forward: short on the screen
    _tube(k, (ex, ey), (hx, hy), w2 * 1.05, w2 * 0.9, col_d)            # the forearm, behind the elbow
    if cuff:
        _tube(k, (hx - side * 1, hy - 2), (hx - side * 2, hy + 6), w2 * 0.9, w2 * 0.86, cuff, lw=1.6)
    if watch:
        _tube(k, (hx - side * 2, hy + 6), (hx - side * 2, hy + 11), w2 * 0.6, w2 * 0.6, watch, lw=1.4)
    _tube(k, sh, (ex, ey), w1, w2 * 1.08, col)                           # the upper arm
    ellipse(k, ex, ey + 2, w2 * 0.56, w2 * 0.5, col, 7, shadow=False, lw=2)    # the elbow's point
    c.set_source_rgba(*col_d, 0.95); c.set_line_width(1.6); c.set_line_cap(1)  # the folds at the elbow
    for dy in (-10, -4):
        c.move_to(ex - side * w2 * 0.35, ey + dy); c.curve_to(ex, ey + dy + 4, ex + side * w2 * 0.2, ey + dy + 2, ex + side * w2 * 0.4, ey + dy - 1); c.stroke()
    c.set_source_rgba(*rim, 0.7); c.set_line_width(2.6)                  # the rim along the arm's outer top
    c.move_to(sh[0] + side * w1 * 0.42, sh[1] - 2); c.line_to(ex + side * w2 * 0.5, ey - 6); c.stroke()
    c.set_line_cap(0)


def _hair_back(k, sd, top_y, occ_w, nape_w, nape_y, hair, hair_d, hair_l, ear_edge, strands=6, seed=0, temple=None):
    """The hair from behind, turned toward sd: a crown, the occiput bulging widest a little above the ear's top, then
    narrowing to the nape; its edge on sd's side runs down the temple to behind the near ear. Strands: curved, following
    the skull from the crown down to the nape, of different lengths. Returns the outline."""
    c = k.c
    pts = []
    for i in range(0, 13):                                              # the back side (-sd), crown to the occiput's bulge
        a = math.radians(90 + 90 * i / 12)
        pts.append((-sd * occ_w * math.cos(a) * -1 * -1 if False else sd * occ_w * math.cos(a), top_y * 0.98 + (-top_y) * (1 - math.sin(a)) * 0.82))
    pts = [(sd * occ_w * math.cos(math.radians(90 + 90 * i / 12)), -8 + (top_y + 8) * math.sin(math.radians(90 + 90 * i / 12))) for i in range(13)]
    pts += [(-sd * (occ_w - 3), 8), (-sd * (nape_w + 10), nape_y - 10), (-sd * nape_w, nape_y), (0, nape_y + 3), (sd * nape_w * 0.7, nape_y)]
    pts += [(sd * (ear_edge - 6), 14), (sd * (ear_edge - 3), -8), (sd * (ear_edge + 2), -28), (sd * (ear_edge + 8), -40)]
    pts += [(sd * occ_w * 0.8, top_y * 0.75), (sd * occ_w * 0.45, top_y * 0.95)]
    cut(k, pts, hair_d, shadow=False, lw=2)
    c.save(); _clip_pts(c, pts)
    c.save(); c.translate(sd * 4, -5); _clip_pts(c, pts); c.set_source_rgb(*hair); c.paint(); c.restore()   # base to the light
    if temple:                                                          # the grey from the temple down the side to the nape
        c.set_source_rgb(*temple); c.new_path(); c.move_to(sd * (ear_edge + 10), -44); c.curve_to(sd * (ear_edge - 4), -20, sd * (ear_edge - 10), 10, sd * nape_w * 0.6, nape_y + 4)
        c.line_to(sd * (ear_edge + 30), nape_y + 4); c.line_to(sd * (ear_edge + 30), -44); c.close_path(); c.fill()
        c.new_path(); c.move_to(-sd * (occ_w + 4), -4); c.curve_to(-sd * (occ_w - 10), 14, -sd * (nape_w + 4), nape_y - 6, -sd * nape_w, nape_y + 4)
        c.line_to(-sd * (occ_w + 10), nape_y + 4); c.close_path(); c.fill()
    r = __import__("random").Random(seed)
    c.set_line_cap(1)
    for i in range(strands):                                            # strands as meridians over the skull: apart at the
        t = (i + 0.5) / strands - 0.5                                   # crown, widest at the occiput, closing at the nape,
        xs = sd * t * occ_w * 1.3 - sd * 6                              # each its own length
        x_mid = xs * 1.12
        x_end = xs * 0.42
        y0 = top_y + 6 + abs(t) * 18
        y_end = nape_y - 4 - r.uniform(0, 14) if abs(t) < 0.4 else nape_y - 18 - r.uniform(0, 10)
        c.set_source_rgba(*hair_l, 0.8); c.set_line_width(2.0)
        c.new_path(); c.move_to(xs, y0); c.curve_to(x_mid, y0 + 22, x_mid * 1.02, y_end - 26, x_end, y_end); c.stroke()
        c.set_source_rgba(*hair_d, 0.9); c.set_line_width(1.4)
        c.new_path(); c.move_to(xs + 4, y0 + 4); c.curve_to(x_mid + 4, y0 + 26, x_mid * 1.02 + 3, y_end - 22, x_end + 3, y_end - 2); c.stroke()
    c.set_line_cap(0)
    c.set_source_rgba(*hair_l, 0.5); c.set_line_width(3.0); c.new_path()      # the stage's rim over the crown, inside the hair
    c.arc(-sd * 2, -6, occ_w - 4, math.pi * 1.25, math.pi * 1.75); c.stroke()
    c.restore()
    return pts


def father_back2(k, x, y, s=1.0, sd=1, up=1.0, seed=1500):
    """Father v2, seated, from behind, upright: his rig's measures (kit: body 86 wide, shoulders at +-40 at bt + 14,
    arms 48 + 48; the velvet jacket out to +-50), the head (r 50), ears, grey hair."""
    c = k.c
    c.save(); c.translate(x, y); c.scale(s, s)
    bt = 44
    rim = (0.92, 0.86, 0.82)
    for side in (-1, 1):                                                # the arms first: the back's edge laps them
        _arm_back(k, (side * 44, bt + 20), side, 48 * 1.1, 48 * 1.1, 26, 24, dh.VELVET, dh.VELVET_D, rim,
                  cuff=dh.BLACK)
    back = [(-46, bt + 150), (-44, bt + 60), (-40, bt + 24), (-36, bt + 8), (-16, bt - 2), (16, bt - 2), (36, bt + 8),
            (40, bt + 24), (44, bt + 60), (46, bt + 150)]
    cut(k, back, dh.VELVET, lw=2.2)
    c.save(); _clip_pts(c, back)
    c.set_source_rgba(*dh.VELVET_D, 0.9); c.set_line_width(2.4); c.set_line_cap(1)   # the shoulder blades, a fold between
    for sx in (-1, 1):
        c.move_to(sx * 30, bt + 34); c.curve_to(sx * 18, bt + 44, sx * 16, bt + 64, sx * 22, bt + 80); c.stroke()
    c.set_source_rgba(*dh.VELVET_D, 0.6); c.set_line_width(1.4)
    c.move_to(0, bt + 40); c.line_to(0, bt + 150); c.stroke()                        # the centre seam, faint
    c.set_source_rgba(*dh.VELVET_D, 0.8); c.new_path()                             # the shade low on the back
    c.rectangle(-60, bt + 110, 120, 60); c.fill()
    c.restore()
    c.set_source_rgba(*rim, 0.75); c.set_line_width(3); c.set_line_cap(1)          # the rim on the shoulders' slope
    c.move_to(-38, bt + 10); c.curve_to(-30, bt + 3, -20, bt, -14, bt); c.stroke()
    c.move_to(38, bt + 10); c.curve_to(30, bt + 3, 20, bt, 14, bt); c.stroke(); c.set_line_cap(0)
    c.save(); c.translate(0, 30); c.rotate(-sd * UP[0] * up); c.translate(0, -30)
    ear_near, ear_far = sd * 36, -sd * 49
    ear = lambda ex, sd_: cut(k, [(ex - sd_ * 2, -8), (ex + sd_ * 8, -14), (ex + sd_ * 8, 4), (ex + sd_ * 4, 20), (ex - sd_ * 3, 16)],
                              dh.SKIN_F, shadow=False, lw=2)
    ear(ear_far, -sd)
    ellipse(k, 0, 0, 50, 50, dh.SKIN_F, seed + 20)
    c.save(); _clip_pts(c, _circle_pts(0, 0, 50)); c.rectangle(sd * 36 if sd > 0 else -60, 6, 24, 20); c.clip()
    c.translate(sd * SLIDE[0] * 50, -up * 3)
    dh._father_face(k, 0, 4, "hard", (sd * 1.0, -0.8), seed=seed + 30)
    c.restore()
    _hair_back(k, sd, -58, 54, 22, 26, dh.GREY_HAIR, (0.48, 0.48, 0.50), dh.GREY_HAIR_L, 34, strands=6, seed=seed)
    ear(ear_near, sd)
    c.set_source_rgba(0.55, 0.38, 0.32, 0.7); c.set_line_width(1.6)
    c.move_to(ear_near + sd * 1, -4); c.curve_to(ear_near + sd * 5, 2, ear_near + sd * 5, 8, ear_near + sd * 2, 13); c.stroke()
    c.restore()
    neck = [(-20, 30), (-16, 23), (-8, 20), (0, 19), (8, 20), (16, 23), (20, 30), (19, bt - 6), (-19, bt - 6)]
    cut(k, neck, dh.SKIN_F, shadow=False, lw=1.8)
    c.set_source_rgba(0.45, 0.30, 0.26, 0.35); c.new_path(); c.rectangle(-19, 26, 38, 6); c.fill()   # the skull's shadow
    c.set_source_rgba(0.50, 0.34, 0.30, 0.45); c.set_line_width(1.6)
    for sx in (-1, 1):
        c.move_to(sx * 8, 30); c.line_to(sx * 10, bt - 8); c.stroke()
    cut(k, [(-21, bt - 10), (21, bt - 10), (19, bt - 3), (-19, bt - 3)], dh.BLACK, shadow=False, lw=1.4)
    cut(k, [(-30, bt + 4), (-24, bt - 8), (-17, bt - 4), (17, bt - 4), (24, bt - 8), (30, bt + 4), (18, bt + 7), (-18, bt + 7)],
        dh.VELVET_D, shadow=False, lw=1.8)
    c.restore()


def client_back2(k, x, y, s=1.0, sd=1, up=1.0, seed=900, variant="B"):
    """The Client v2, seated, from behind, his shoulders a little up and his back rounded (uneasy): his rig's measures
    (SH at +-86, LN1 63, LN2 60, sleeves 47 and 39 wide, the watch on his LEFT wrist: screen left from behind); the
    jacket's back with one seam and a vent, the cord collar turned up; his head (_head_pts x HEAD), ears, swept hair with
    the grey running from the temples down the sides."""
    v = co.LOOKS[variant]
    J, JD = v["jacket"], v["dark"]
    c = k.c
    c.save(); c.translate(x, y); c.scale(s, s)
    hy, sy = 0, 70                                                      # v1 78: the shoulders up (hunched a little)
    rim = (0.90, 0.92, 0.80)
    for side in (-1, 1):
        _arm_back(k, (side * 74, sy + 6), side, 63 * 0.95, 60, 44, 38, J, JD, rim, cuff=co.SHIRT,
                  watch=(0.80, 0.80, 0.82) if side == -1 else None)
    back = [(-78, sy + 160), (-80, sy + 70), (-76, sy + 24), (-64, sy - 6), (-40, sy - 18), (-18, sy - 24), (18, sy - 24),
            (40, sy - 18), (64, sy - 6), (76, sy + 24), (80, sy + 70), (78, sy + 160)]
    cut(k, back, J, lw=2.2)
    c.save(); _clip_pts(c, back)
    c.set_source_rgba(*JD, 0.9); c.set_line_width(2.4); c.set_line_cap(1)        # the rounded back: the blades, a fold
    for sx in (-1, 1):
        c.move_to(sx * 50, sy + 20); c.curve_to(sx * 30, sy + 34, sx * 26, sy + 60, sx * 34, sy + 84); c.stroke()
    c.set_source_rgba(*JD, 0.7); c.set_line_width(1.6)
    c.move_to(0, sy - 20); c.line_to(0, sy + 160); c.stroke()                     # one seam, down to a vent
    c.set_source_rgba(*JD, 0.8); c.new_path(); c.rectangle(-90, sy + 120, 180, 60); c.fill()
    c.restore()
    c.set_source_rgba(*rim, 0.7); c.set_line_width(3); c.set_line_cap(1)
    c.move_to(-70, sy - 2); c.curve_to(-56, sy - 14, -36, sy - 20, -20, sy - 22); c.stroke()
    c.move_to(70, sy - 2); c.curve_to(56, sy - 14, 36, sy - 20, 20, sy - 22); c.stroke(); c.set_line_cap(0)
    c.save(); c.translate(0, hy + 55); c.rotate(-sd * UP[0] * up); c.scale(co.HEAD, co.HEAD); c.translate(0, -(hy + 55))
    pts = co._head_pts(k, hy, seed + 20)
    ear_near, ear_far = sd * 38, -sd * 47
    ellipse(k, ear_far, hy + 2, 7.5, 12, co.SKIN, seed + 26, shadow=False, lw=2)
    cut(k, pts, co.SKIN)
    c.save(); _clip_pts(c, pts); c.rectangle(sd * 40 if sd > 0 else -70, hy + 4, 30, 30); c.clip()   # the cheek beyond the ear
    c.set_source_rgba(0.20, 0.15, 0.13, 0.17); c.paint()
    r = k.rng(seed + 27)
    c.set_source_rgba(0.16, 0.11, 0.10, 0.42); c.set_line_width(1.3); c.set_line_cap(1)
    for _ in range(8):
        qx = sd * r.uniform(40, 54); qy = hy + r.uniform(10, 32)
        c.move_to(qx, qy); c.line_to(qx + r.uniform(-1, 1), qy + 2.6); c.stroke()
    c.restore()
    _hair_back(k, sd, -64, 50, 24, 30, co.HAIR, (0.14, 0.10, 0.08), (0.42, 0.34, 0.27), 36, strands=7, seed=seed, temple=co.GREY)
    ellipse(k, ear_near, hy + 4, 7.5, 12, co.SKIN, seed + 27, shadow=False, lw=2)
    c.set_source_rgba(0.55, 0.38, 0.32, 0.7); c.set_line_width(1.6)
    c.move_to(ear_near - sd * 1, hy - 1); c.curve_to(ear_near + sd * 3, hy + 3, ear_near + sd * 3, hy + 9, ear_near - sd * 1, hy + 12); c.stroke()
    c.restore()
    neck = [(-26, 40), (-20, 33), (-10, 30), (0, 29), (10, 30), (20, 33), (26, 40), (25, sy - 26), (-25, sy - 26)]
    cut(k, neck, co.SKIN, shadow=False, lw=1.8)
    c.set_source_rgba(0.45, 0.30, 0.26, 0.35); c.new_path(); c.rectangle(-25, 33, 50, 6); c.fill()
    cut(k, [(-24, sy - 32), (24, sy - 32), (22, sy - 24), (-22, sy - 24)], co.SHIRT, shadow=False, lw=1.4)
    cut(k, [(-58, sy - 4), (-48, sy - 24), (-26, sy - 34), (0, sy - 36), (26, sy - 34), (48, sy - 24), (58, sy - 4),
            (30, sy - 12), (0, sy - 18), (-30, sy - 12)], co.CORD, shadow=False, lw=1.8)
    c.set_source_rgba(0.30, 0.19, 0.11, 0.8); c.set_line_width(1.2)
    for dx in range(-40, 41, 8):
        c.move_to(dx * 1.05, sy - 30 + abs(dx) * 0.12); c.line_to(dx * 1.12, sy - 14 + abs(dx) * 0.1); c.stroke()
    c.restore()


def sheet2(out, scale=2):
    """v2 sheet: each man's front rig | from behind turned right | the same after the film's grey pass (as in the shot)."""
    import on5_board as ob
    W, H = 1500, 1000
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W * scale, H * scale)
    c = cairo.Context(surf); c.scale(scale, scale); c.set_source_rgb(0.42, 0.42, 0.44); c.paint()
    k = kit.Ctx(c, 0)
    fo = dh.father(k, 140, 470, 1.0, (-20, 30, 20, -30), "hard", (0.35, -0.35))
    father_back2(k, 420, fo["head"][1], 1.0, sd=1)
    co.client(k, 900, 920, 0.92, "open", "plain", look=(0, 0), roll=False, badge=False)
    client_back2(k, 1160, 920 + co.HY * 0.92 - 4, 0.92, sd=1)
    g = cairo.ImageSurface(cairo.FORMAT_ARGB32, W * scale, H * scale); cg = cairo.Context(g); cg.scale(scale, scale)
    kg = kit.Ctx(cg, 0)
    father_back2(kg, 640, fo["head"][1], 1.0, sd=1)
    client_back2(kg, 1380, 920 + co.HY * 0.92 - 4, 0.92, sd=1)
    ob.grey_layer(g, ob.CHAR_G)
    c2 = cairo.Context(surf); c2.set_source_surface(g, 0, 0); c2.paint()
    surf.write_to_png(out)
