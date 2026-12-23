"""E04 twist proof v1 (Tomas 21 Dec: "proceed" on the problems list, item 1-2: test one twist before the reaction library).
D66: Sofía, alone in the hall, rehearses the spoon flick on her cup and smiles; Father, behind the CEO office glass,
sees it and his face does not move. D51: two shots. Shot 1 the hall (the action; Father small in the glass behind
her), shot 2 the reaction framing locked 21 Dec (split/reaction_glass_v2.py, camera A) with Father on his mark.

Hands (rules-hands-and-phones, canon main): Sofía's screen-left hand holds the spoon in `pinch` v9.1 (grip, then
hold: the wrist turned), the spoon starting at the contact point and running on along the forearm; her other hand
`quiet` on her hip. The cup stands on the shredder (no hold). Father: the rig's own hanging hands.
Proof stills only: Sofía is the season 1 rig (sofia_fs); her S2 look is on the E01 track.
  python3 e04_twist_proof_v1.py <out dir>"""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "..", "..", "src")
sys.path.insert(0, SRC)
OUT = sys.argv[1]
import cairo
import canon_enforce as CE
CE.setup()
import canon_hands as CH
CH.setup()
import kit
from kit import Ctx, cut, ellipse
import hands_ps as hp
import bp_set as bs
import pt_room as R
import sofia_fs as sfs
import dh_cast as dc

W, H = 1080, 1920
SOF = (624, 476, 0.54)                      # Sofía: right of the shredder (ARCHIVE, top ~413), facing it
CUP = (543, 413)                            # the cup on the shredder's top (its base's middle)
FATHER = (700, 212, 0.28)                   # his head on the locked mark (reaction_glass_v2.MARKS)
THRONE = (754, 226, 0.36)
CAM1 = (640, 330, 1.45)                     # shot 1: the hall, the office glass behind her
CAM2 = (754, 259, 3.20)                     # shot 2: reaction framing A (locked)
HEAD_OFF = -302.0                           # father(): head y = feet + HEAD_OFF * s (measured)

# shot 1 beats: her arm (screen-left upper, fore), the spoon's pinch pose, her face, the drop's flight 0..1
BEATS = {
    "1a": dict(arm=(-33, -38), pinch="grip", face="sideeye", look=(-1, 0.2), drop=None),   # spoon in the cup, aiming
    "1b": dict(arm=(-60, -75), pinch="hold", face="deadpan", look=(-1, -0.4), drop=0.55),  # the flick: the drop flies
    "1c": dict(arm=(-60, -75), pinch="hold", face="better", look=(-1, -0.4), drop=1.0),    # it lands; she smiles
}
SPOON = 30                                  # world units in her local frame (rig scale applies)


def _spoon(k, x, y, d, ln):
    """from the contact point along d: the handle, then the bowl."""
    c = k.c
    ex, ey = x + d[0] * ln, y + d[1] * ln
    c.set_line_cap(1)
    c.set_source_rgb(*kit.INK); c.set_line_width(5.2); c.move_to(x, y); c.line_to(ex, ey); c.stroke()
    c.set_source_rgb(0.80, 0.82, 0.86); c.set_line_width(2.8); c.move_to(x, y); c.line_to(ex, ey); c.stroke()
    a = math.atan2(d[1], d[0])
    c.save(); c.translate(ex + d[0] * 5, ey + d[1] * 5); c.rotate(a)
    c.scale(1.0, 0.62); c.arc(0, 0, 7, 0, 2 * math.pi); c.restore()
    c.set_source_rgb(0.80, 0.82, 0.86); c.fill_preserve(); c.set_source_rgb(*kit.INK); c.set_line_width(2.0); c.stroke()
    return ex + d[0] * 10, ey + d[1] * 10


STATE = {}


def sofia_arm(k, sx, sy, a1, a2, seed, ln=48, w=15):
    """sofia_fs.arm_long's sleeve and cuff; the hand from the canon: pinch v9.1 (spoon) or quiet."""
    d_ = lambda a: (math.sin(math.radians(a)), math.cos(math.radians(a)))
    ex, ey = sx + d_(a1)[0] * ln, sy + d_(a1)[1] * ln
    hx, hy = ex + d_(a1 + a2)[0] * ln, ey + d_(a1 + a2)[1] * ln
    for (ax, ay, bx, by), ww in (((sx, sy, ex, ey), w), ((ex, ey, hx, hy), w * 0.92)):
        g = math.atan2(by - ay, bx - ax)
        nx, ny = -math.sin(g) * ww / 2, math.cos(g) * ww / 2
        cut(k, [(ax + nx, ay + ny), (bx + nx, by + ny), (bx - nx, by - ny), (ax - nx, ay - ny)], sfs.FUCHSIA,
            shadow=False, lw=2)
    g = math.atan2(hy - ey, hx - ex)
    nx, ny = -math.sin(g) * (w / 2 + 1.5), math.cos(g) * (w / 2 + 1.5)
    cx, cy = hx - math.cos(g) * 9, hy - math.sin(g) * 9
    cut(k, [(cx + nx, cy + ny), (hx - math.cos(g) * 3 + nx, hy - math.sin(g) * 3 + ny),
            (hx - math.cos(g) * 3 - nx, hy - math.sin(g) * 3 - ny), (cx - nx, cy - ny)], sfs.SLEEVE_CUFF,
        shadow=False, lw=1.8)
    d = (math.cos(g), math.sin(g))
    px, py = hx + d[0] * 3, hy + d[1] * 3
    if sx < 0:                                              # her screen-left arm: the spoon
        import hands_v9_pinch as h9
        cxp, cyp = px + d[0] * h9.RIM_X * w * 1.25 / 20.0, py + d[1] * h9.RIM_X * w * 1.25 / 20.0
        STATE["tip"] = _spoon(k, cxp, cyp, d, SPOON)
        STATE["tip_dev"] = k.c.user_to_device(*STATE["tip"]); STATE["hand_dev"] = k.c.user_to_device(px, py)
        CH.pinch(k, px, py, w * 1.25, sfs.SKIN, d, -1, STATE["pinch"])
    else:
        hp.draw(k, "quiet", px, py, w * 1.25, sfs.SKIN, d, 1)
    return px, py


def father_in(k):
    x, y, w, h = bs.OFFICE_GLASS
    c = k.c
    c.set_source_rgb(*[v * 0.70 for v in bs.WALL]); c.rectangle(x, y, w, h); c.fill()
    import da_s8 as S8
    S8.chair(k, *THRONE, "D")
    fx, hy, s = FATHER
    STATE["father"] = dc.father(k, fx, hy - HEAD_OFF * s, s, "stand", "hard", (-1, 0.35))


def cup(k):
    """a white cup on its saucer (da_cups pulls in da_sheets, whose arm setup clashes with canon_hands)."""
    x, y = CUP
    ellipse(k, x, y - 2, 17, 4.2, (0.95, 0.95, 0.93), 9010, shadow=False, lw=1.8)            # the saucer
    cut(k, [(x - 10, y - 20), (x + 10, y - 20), (x + 8, y - 4), (x - 8, y - 4)], (0.97, 0.97, 0.95), shadow=False, lw=1.8)
    ellipse(k, x, y - 20, 10, 2.6, (0.36, 0.22, 0.12), 9011, shadow=False, lw=1.4)            # coffee at the rim
    c = k.c
    c.set_source_rgb(*kit.INK); c.set_line_width(1.8); c.arc(x + 11, y - 13, 4.5, -1.4, 1.4); c.stroke()  # the handle


def sofia(k, beat):
    x, feet, s = SOF
    pose = (beat["arm"][0], beat["arm"][1], 30, -110)
    STATE["pinch"] = beat["pinch"]
    old = sfs.arm_long
    sfs.arm_long = sofia_arm
    try:
        STATE["sofia"] = sfs.sofia(k, x, feet, s, pose, beat["face"], beat["look"])
    finally:
        sfs.arm_long = old


def drop(k, u):
    """one coffee drop from the cup, up and left over the files; at u = 1 a dark splash on the floor beyond."""
    c = k.c
    x0, y0 = CUP[0] - 2, CUP[1] - 16
    x1, y1 = 470, 452                                   # the floor, left of the shredder
    pts = [(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t - 150 * math.sin(math.pi * t) * (1 - 0.35 * t)) for t in
           [i / 24 * u for i in range(25)]]
    c.save(); c.set_dash([3, 5]); c.set_line_width(1.6); c.set_source_rgba(0.30, 0.18, 0.10, 0.55)
    c.move_to(*pts[0])
    for p in pts[1:]:
        c.line_to(*p)
    c.stroke(); c.restore()
    if u < 1.0:
        ellipse(k, pts[-1][0], pts[-1][1], 4.5, 5.5, (0.33, 0.20, 0.10), 9001, shadow=False, lw=1.4)
    else:
        ellipse(k, x1, y1, 13, 4.2, (0.33, 0.20, 0.10), 9002, shadow=False, lw=1.4)


def render(cam, beat=None):
    keep = (bs.BLINDS[0], bs.INSIDE[0])
    bs.BLINDS[0], bs.INSIDE[0] = "raised", father_in
    try:
        surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
        c = cairo.Context(surf); k = Ctx(c, 0)
        c.set_source_rgb(1, 1, 1); c.paint()
        c.save(); c.scale(2, 2); R.view(c, *cam)
        front = []
        if beat:
            front = [cup, lambda k_: sofia(k_, beat)]
            if beat["drop"]:
                front.append(lambda k_: drop(k_, beat["drop"]))
        R.room(k, front=front, chairs=(False, False))
        c.restore()
    finally:
        bs.BLINDS[0], bs.INSIDE[0] = keep
    return surf


def main():
    os.makedirs(OUT, exist_ok=True)
    for name, beat in BEATS.items():
        render(CAM1, beat).write_to_png(os.path.join(OUT, "%s.png" % name))
        print(name, "spoon tip", tuple(round(v) for v in STATE.get("tip_dev", (0, 0))),
              "father head", STATE["father"]["head"])
    for name in ("2a", "2b"):
        render(CAM2).write_to_png(os.path.join(OUT, "%s.png" % name))
    fx, fy = STATE["father"]["head"]
    z = CAM2[2] * 2
    px, py = (fx - CAM2[0]) * z + W / 2, (fy - CAM2[1]) * z + H / 2
    r = 50 * FATHER[2] * z
    print("shot 2 father head px (%.0f, %.0f) r %.0f; rail %s" % (px, py, r,
          "OK" if not (px + r > 940 and 760 < py + r and py - r < 1720) else "FAIL"))


if __name__ == "__main__":
    main()
