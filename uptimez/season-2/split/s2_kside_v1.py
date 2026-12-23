"""Season 2 camera K-SIDE v1 (E02 4b; camera map E2-39; concept v7 E2-30): the CEO office from the side. A new angle
drawn as its own background, not a crop of V1: the office glass at the left (blinds raised, the hall bright beyond;
as from H-DOOR, the chair's back is to it), the CEO chair D facing the room, the desk in profile with its kneehole
toward the chair, the TV hung on rods in front of the glass (the locked office V1, ceo-office-set-v1.md). v1b (22 Dec
review): the camera a little above (the desk's top shows), a dark foreground cut-in at the right. OPEN (E02, Tomas):
with the TV at the glass, the Client's chair back to the glass (H-DOOR) means he does not face the TV. The bag goes in under the desk at
the Client's feet, legible at 270 px. Cast are labelled silhouettes (planning; S2 looks and hands are Gemini paints).
  python3 s2_kside_v1.py <out dir>
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
import cairo, cv2, numpy as np
import kit

W, H = 540, 960
INK = (0.13, 0.11, 0.12)
WALL = tuple(v * 0.86 for v in kit.WALL)                 # the office one plane deeper than the hall (da_set IN_WALL)
FLOOR = tuple(v * 0.85 for v in kit.FLOOR)
WOOD, WOOD_DK = (0.47, 0.30, 0.18), (0.33, 0.21, 0.12)
CHAIR = (0.30, 0.19, 0.12)                                # chair D, Don's brown executive chair (D47)
GLASS = (0, 0, 150, 690)                                  # the office glass at the left: x, y, w, h
FLOOR_Y = 690
DESK = (238, 560, 260, 26)                                # top: x, y, w, h (profile)
TV = (58, 236, 160, 98)                                   # as the locked office V1: hung in front of the glass
BAG = (188, 632, 112, 56) 
ZOOM, ZC = 1.3, (262, 510)                                # the floor line at y ~717: the bag above the caption zone (G3)
                                 # half in under the desk at his feet


def poly(c, pts, fill, stroke=INK, lw=3):
    c.move_to(*pts[0])
    for p in pts[1:]:
        c.line_to(*p)
    c.close_path()
    c.set_source_rgb(*fill); c.fill_preserve()
    if stroke:
        c.set_source_rgb(*stroke); c.set_line_width(lw); c.stroke()
    else:
        c.new_path()


def silhouette(c, x, y_head, h, label, seated=False, face=1, alpha=0.86, bend=0.0):
    r = h * 0.10
    c.save(); c.translate(x, y_head + h * 0.95); c.rotate(bend); c.translate(-x, -(y_head + h * 0.95))   # bends at the feet
    c.set_source_rgba(0.20, 0.22, 0.28, alpha)
    c.arc(x + face * r * 0.2, y_head, r, 0, 2 * math.pi); c.fill()
    body_h = h * (0.40 if seated else 0.80)
    top, bot = y_head + r * 1.05, y_head + r + body_h
    c.move_to(x - r * 1.2, bot); c.curve_to(x - r * 1.4, top + 4, x - r, top, x, top)
    c.curve_to(x + r, top, x + r * 1.4, top + 4, x + r * 1.2, bot); c.close_path(); c.fill()
    if seated:                                                                         # the thighs to the desk
        c.rectangle(x - r * 0.9, bot - r * 0.9, face * r * 3.6, r * 0.9); c.fill()
    c.set_source_rgb(1, 1, 1); c.select_font_face("DejaVu Sans", 0, 1); c.set_font_size(max(11, r * 0.5))
    e = c.text_extents(label); c.move_to(x - e.width / 2, y_head + e.height / 2); c.show_text(label)
    c.restore()


def draw(out):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W * 2, H * 2)
    c = cairo.Context(s); c.scale(2, 2); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_source_rgb(*FLOOR); c.paint()
    c.translate(270, 480); c.scale(ZOOM, ZOOM); c.translate(-ZC[0], -ZC[1])                # the camera (v1b: tighter)
    # back wall, floor, skirting
    c.set_source_rgb(*WALL); c.rectangle(0, 0, W, FLOOR_Y); c.fill()
    c.set_source_rgb(*FLOOR); c.rectangle(0, FLOOR_Y, W, H - FLOOR_Y); c.fill()
    poly(c, [(0, FLOOR_Y - 10), (W, FLOOR_Y - 10), (W, FLOOR_Y), (0, FLOOR_Y)], WOOD_DK, lw=2)
    # the office glass at the left: the hall bright beyond, the blinds raised in a bundle at the top
    gx, gy, gw, gh = GLASS
    c.set_source_rgb(0.93, 0.90, 0.82); c.rectangle(gx, gy, gw, gh); c.fill()
    c.set_source_rgba(0.55, 0.72, 0.80, 0.18); c.rectangle(gx, gy, gw, gh); c.fill()
    for i in range(6):
        poly(c, [(gx, 28 + i * 7), (gx + gw, 28 + i * 7), (gx + gw, 34 + i * 7), (gx, 34 + i * 7)], (0.86, 0.84, 0.78), lw=1.2)
    poly(c, [(gx + gw, 0), (gx + gw + 10, 0), (gx + gw + 10, FLOOR_Y), (gx + gw, FLOOR_Y)], (0.62, 0.60, 0.56), lw=2)
    # the TV, hung in front of the glass on two rods, its screen to the room (Ruby, haloed: a warm glow)
    tx, ty, tw, th = TV
    for rx in (tx + 30, tx + tw - 30):
        c.set_source_rgb(0.25, 0.25, 0.27); c.set_line_width(3); c.move_to(rx, 0); c.line_to(rx, ty); c.stroke()
    poly(c, [(tx, ty), (tx + tw, ty), (tx + tw, ty + th), (tx, ty + th)], (0.10, 0.10, 0.12), lw=3)
    c.set_source_rgb(0.98, 0.72, 0.52); c.rectangle(tx + 8, ty + 8, tw - 16, th - 16); c.fill()
    c.set_source_rgb(0.93, 0.74, 0.30); c.arc(tx + tw * 0.55, ty + th * 0.42, 26, 0, 2 * math.pi); c.fill()       # the halo
    c.set_source_rgba(0.20, 0.22, 0.28, 0.85); c.arc(tx + tw * 0.55, ty + th * 0.46, 15, 0, 2 * math.pi); c.fill()  # Ruby
    # the desk in profile: top, the modesty panel at the far end, the kneehole toward the chair
    dx, dy, dw, dh = DESK
    poly(c, [(dx + 10, dy - 16), (dx + dw - 4, dy - 16), (dx + dw, dy), (dx, dy)], (0.58, 0.39, 0.24), lw=2)  # its top (v1b)
    poly(c, [(dx, dy), (dx + dw, dy), (dx + dw, dy + dh), (dx, dy + dh)], WOOD)
    poly(c, [(dx + dw - 70, dy + dh), (dx + dw, dy + dh), (dx + dw, FLOOR_Y), (dx + dw - 70, FLOOR_Y)], WOOD_DK)   # drawers
    poly(c, [(dx + 6, dy + dh), (dx + 16, dy + dh), (dx + 16, FLOOR_Y), (dx + 6, FLOOR_Y)], WOOD_DK, lw=2)       # its leg
    c.set_source_rgba(0, 0, 0, 0.22); c.rectangle(dx + 16, dy + dh, dw - 86, FLOOR_Y - dy - dh); c.fill()      # the kneehole's shade
    # the sports bag, half in under the desk, the zip open on banded bundles
    bx, by, bw, bh = BAG
    poly(c, [(bx, by + 10), (bx + 8, by), (bx + bw - 8, by), (bx + bw, by + 10), (bx + bw, by + bh), (bx, by + bh)], (0.12, 0.32, 0.20))
    for i in range(4):
        poly(c, [(bx + 12 + i * 18, by - 6), (bx + 26 + i * 18, by - 6), (bx + 26 + i * 18, by + 4), (bx + 12 + i * 18, by + 4)], (0.62, 0.78, 0.52), lw=1.4)
        poly(c, [(bx + 17 + i * 18, by - 6), (bx + 21 + i * 18, by - 6), (bx + 21 + i * 18, by + 4), (bx + 17 + i * 18, by + 4)], (0.86, 0.10, 0.20), stroke=None)
    # the CEO chair D, swivelled to the TV (seen from its side), the Client in it
    poly(c, [(150, 440), (180, 430), (190, 610), (156, 616)], CHAIR)                    # its back
    poly(c, [(150, 600), (250, 600), (250, 624), (150, 624)], CHAIR)                    # the seat
    c.set_source_rgb(0.25, 0.25, 0.27); c.set_line_width(6); c.move_to(198, 624); c.line_to(198, 670); c.stroke()
    for fx in (162, 234):
        c.move_to(198, 670); c.line_to(fx, FLOOR_Y - 4); c.stroke()
    silhouette(c, 205, 470, 300, "CLIENT", seated=True, face=1)
    # Father standing at the glass end, behind the chair, both on the TV
    silhouette(c, 96, 360, 330, "FATHER", face=-1)
    # the bodyguard bending at the desk's end, his hand on the bag (planning: Gemini paints the hands)
    silhouette(c, 392, 452, 250, "GUARD", face=-1, bend=-0.30)
    # v1b: a dark foreground cut-in at the right edge, in the button rail (no story there): leaves out of focus
    c.identity_matrix(); c.scale(2, 2)
    for (lx, ly, a, rr) in ((520, 420, 2.2, 70), (548, 560, 2.6, 90), (500, 690, 2.0, 64), (556, 300, 2.5, 60)):
        c.save(); c.translate(lx, ly); c.rotate(a); c.scale(1.0, 0.42)
        c.arc(0, 0, rr, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(0.09, 0.14, 0.10, 0.92); c.fill()
    os.makedirs(out, exist_ok=True)
    p = os.path.join(out, "cam_K-SIDE.png")
    s.write_to_png(p)
    return p


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/tmp/s2_kside"
    p = draw(out)
    im = cv2.imread(p)
    cv2.imwrite(os.path.join(out, "k_side_v1.png"), np.hstack([cv2.resize(im, (540, 960)), np.full((960, 20, 3), 255, np.uint8),
                np.vstack([cv2.resize(im, (270, 480)), np.full((480, 270, 3), 255, np.uint8)])]))
    print("wrote", out)
