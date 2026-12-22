"""Season 2 camera ST-BTS v2 (review of v1, 22 Dec, Tomas "improve"): one horizon and a gentler angle (~15 deg, so the
cafe drawn from the front and the three-quarter armchairs belong to one room); the frame lowered (the ceiling out) and the
cast ~30 % bigger; the stagehand moved off Don and out of the Shorts rail; a TV camera with its red tally in the
foreground, a boom mic, a cable with an extension block; the flat built (thickness, a batten behind its edge, a sandbag,
a lifted corner, a seam); real cups; the studio's low table with Ruby's mugs between the chairs; tape on the halo.
Not taken (they undo picks): the sun-on-a-stick in place of the halo (E2-2, E2-32), Ruby catching the stick (E2-31),
the logo and type (studio v3 C is approved), Pam sipping (E2-38). v1 (s2_bts_v1.py) is kept.
Cast are labelled silhouettes (planning; S2 looks are Gemini stills, hands Gemini paints: HANDS.md step 0).
  python3 s2_bts_v2.py <out dir>
"""
import os, sys, subprocess, math
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/s2_bts"
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
import cairo, cv2, numpy as np
import studio_downtime_s2 as SD
import kit

W, H = 1080, 1920
LOC = os.path.join(HERE, "..", "location-code")
CAFE_ZOOM = (1.30, (150, 520), (120, 440))     # scale, cafe point -> frame point (frame units): the ceiling out
HORIZON = 600                                  # the cafe's floor line at the window, frame units (one horizon)
FLAT = [(232, 70), (532, 34), (532, 668), (232, 612)]        # far-top, near-top, near-bottom, far-bottom (~15 deg)
CARPET = [(232, 612), (548, 670), (548, 975), (120, 760)]
CHAIRS = {"ruby": (300, 790, 1.18, 1), "don": (432, 830, 1.24, -1)}
STAGE_TABLE = (372, 826)
HALO = (440, 560, 46)
LADDER = (352, 230, 760)                       # behind and between the chairs: off Don, left of the rail (x < 470)
PAM = (78, 440)
CUPS = [(122, 468), (176, 470)]
INK = (0.13, 0.11, 0.12)


def cafe():
    os.makedirs(OUT, exist_ok=True)
    p = os.path.join(OUT, "_cafe.png")
    subprocess.run([sys.executable, "-m", "s02_locations", "render", "cafe", "--set", "panel=0", "--set", "lunch=0",
                    "-o", p], cwd=LOC, check=True, capture_output=True)
    im = cv2.imread(p)
    s, (ax, ay), (bx, by) = CAFE_ZOOM
    m = np.float32([[s, 0, bx * 2 - ax * 2 * s], [0, s, by * 2 - ay * 2 * s]])
    im = cv2.warpAffine(im, m, (W, H), borderMode=cv2.BORDER_REPLICATE)
    hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV).astype(np.float32)    # the street outside 20 % softer (review)
    win = np.zeros((H, W), bool); win[:HORIZON * 2 - 80, :] = True
    hsv[..., 1][win] *= 0.80; hsv[..., 2][win] = hsv[..., 2][win] * 0.85 + 30
    return cv2.cvtColor(np.clip(hsv, 0, 255).astype(np.uint8), cv2.COLOR_HSV2BGR)


def backdrop():
    SD.V3[0] = True
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    c = cairo.Context(s); c.scale(2, 2)
    SD.studio(kit.Ctx(c, 0), "C", furniture=False)
    a = np.ndarray((H, W, 4), np.uint8, s.get_data())[..., :3].copy()
    a = a[:int(SD.FLOOR_Y * 2)].copy()
    x = a.shape[1] // 2 + 60                                       # the seam between two printed panels
    cv2.line(a, (x, 380), (x, a.shape[0]), (70, 70, 90), 3)
    return a


def paste_quad(dst, src, quad):
    h, w = src.shape[:2]
    q = np.float32([[x * 2, y * 2] for x, y in quad])
    M = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), q)
    warped = cv2.warpPerspective(src, M, (W, H))
    mask = np.zeros((H, W), np.uint8); cv2.fillConvexPoly(mask, q.astype(np.int32), 255)
    dst[mask > 0] = warped[mask > 0]


def poly(c, pts, fill, stroke=INK, lw=3):
    c.move_to(*pts[0])
    for p in pts[1:]:
        c.line_to(*p)
    c.close_path()
    if fill:
        c.set_source_rgb(*fill); c.fill_preserve()
    if stroke:
        c.set_source_rgb(*stroke); c.set_line_width(lw); c.stroke()
    else:
        c.new_path()


def ellipse(c, x, y, rx, ry, fill, stroke=None, lw=2):
    c.save(); c.translate(x, y); c.scale(rx, ry); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(*fill); c.fill_preserve() if stroke else c.fill()
    if stroke:
        c.set_source_rgb(*stroke); c.set_line_width(lw); c.stroke()


def silhouette(c, x, y_head, h, label, seated=False, alpha=0.84):
    r = h * 0.10
    c.set_source_rgba(0.20, 0.22, 0.28, alpha)
    c.arc(x, y_head, r, 0, 2 * math.pi); c.fill()
    body_h = h * (0.36 if seated else 0.80)
    top, bot = y_head + r * 1.05, y_head + r + body_h
    c.new_path(); c.move_to(x - r * 1.25, bot)
    c.curve_to(x - r * 1.45, top + 4, x - r * 1.1, top, x, top); c.curve_to(x + r * 1.1, top, x + r * 1.45, top + 4, x + r * 1.25, bot)
    c.close_path(); c.fill()
    c.set_source_rgb(1, 1, 1); c.select_font_face("DejaVu Sans", 0, 1); c.set_font_size(max(12, r * 0.55))
    e = c.text_extents(label); c.move_to(x - e.width / 2, y_head + e.height / 2); c.show_text(label)


def cup(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    poly(c, [(-11, -22), (11, -22), (9, 0), (-9, 0)], (0.96, 0.94, 0.89), INK, 2)
    c.set_source_rgb(*INK); c.set_line_width(2.2); c.arc(12, -12, 6, -1.3, 1.3); c.stroke()
    ellipse(c, 0, -22, 11, 3, (0.32, 0.20, 0.12, 1), INK, 1.5)
    c.restore()


def draw(out=OUT):
    img = cafe()
    paste_quad(img, backdrop(), FLAT)
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s); c.scale(2, 2); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    k = kit.Ctx(c, 0)
    (fx0, fy0), (fx1, fy1) = FLAT[0], FLAT[3]
    # the flat built: a batten behind its far edge to the floor, the plywood's thickness, a sandbag, a lifted corner
    poly(c, [(fx0 - 4, fy1 - 150), (fx0 + 2, fy1 - 142), (fx0 - 44, fy1 + 22), (fx0 - 54, fy1 + 18)], (0.66, 0.50, 0.33), lw=2.5)   # a short brace (v2b: a long one read as a broom)
    poly(c, [(fx0 - 13, fy0 + 3), (fx0, fy0), (fx1, fy1), (fx1 - 13, fy1 - 2)], (0.80, 0.66, 0.46))
    poly(c, [(fx0 - 100, fy1 + 14), (fx0 - 58, fy1 + 12), (fx0 - 52, fy1 + 32), (fx0 - 104, fy1 + 34)], (0.47, 0.43, 0.36), lw=2)
    poly(c, [(fx1, fy1 - 40), (fx1 + 34, fy1 - 34), (fx1 + 28, fy1 - 6), (fx1, fy1)], (0.86, 0.74, 0.55), lw=2)
    for t, ang in ((0.22, -0.25), (0.52, 0.18)):                       # two mismatched pieces of tape on the seam
        x = fx0 + 4; y = fy0 + (fy1 - fy0) * t
        c.save(); c.translate(x + 10, y); c.rotate(ang)
        poly(c, [(-18, -7), (18, -7), (18, 7), (-18, 7)], (0.76, 0.75, 0.70) if t < .4 else (0.85, 0.72, 0.30), (0.45, 0.44, 0.40), 1.2)
        c.restore()
    # the studio's carpet on the cafe floor, one horizon with the flat's foot
    poly(c, CARPET, (0.62, 0.10, 0.16))
    # Pam at the cafe table behind, two cups, his going cold (no steam)
    silhouette(c, PAM[0], PAM[1] - 40, 250, "PAM", seated=True)
    for x, y in CUPS:
        cup(c, x, y, 1.1)
    # the ladder and the stagehand (behind, between the chairs), the broomstick to the halo
    lx, ltop, lfeet = LADDER
    for dx in (-24, 24):
        c.set_source_rgb(0.56, 0.58, 0.61); c.set_line_width(7); c.move_to(lx + dx * 0.7, ltop); c.line_to(lx + dx * 1.35, lfeet); c.stroke()
    for i in range(1, 7):
        y = ltop + (lfeet - ltop) * i / 7; w = 17 + 16 * i / 7
        c.set_source_rgb(0.56, 0.58, 0.61); c.set_line_width(6); c.move_to(lx - w, y); c.line_to(lx + w, y); c.stroke()
    silhouette(c, lx - 4, ltop - 40, 270, "CREW", alpha=0.9)
    hx, hy, hr = HALO
    c.set_source_rgb(0.62, 0.45, 0.25); c.set_line_width(6)
    c.move_to(lx + 16, ltop + 40); c.line_to(hx - hr * 0.5, hy - hr * 0.6); c.stroke()
    c.set_source_rgb(1.0, 0.80, 0.25); c.arc(hx, hy, hr, 0, 2 * math.pi); c.fill()
    c.set_source_rgba(1, 1, 1, 0.55); c.set_line_width(2)
    for a in range(10, 370, 37):                                        # foil crinkles
        c.move_to(hx + hr * 0.2 * math.cos(math.radians(a)), hy + hr * 0.2 * math.sin(math.radians(a)))
        c.line_to(hx + hr * 0.92 * math.cos(math.radians(a + 9)), hy + hr * 0.92 * math.sin(math.radians(a + 9))); c.stroke()
    c.set_source_rgb(*INK); c.set_line_width(2.5); c.arc(hx, hy, hr, 0, 2 * math.pi); c.stroke()
    c.save(); c.translate(hx - hr * 0.7, hy - hr * 0.55); c.rotate(-0.6)                   # a strip of tape repairing it
    poly(c, [(-14, -5), (14, -5), (14, 5), (-14, 5)], (0.78, 0.77, 0.72), (0.45, 0.44, 0.40), 1.2); c.restore()
    # the chairs, the studio's low table with Ruby's mugs, then Ruby and Don
    for who in ("ruby", "don"):
        x, seat, sc, f = CHAIRS[who]
        ellipse(c, x, seat + 58 * sc, 70 * sc, 10 * sc, (0.35, 0.04, 0.08, 0.55))      # flat dark-red contact shadow
        c.save(); c.translate(x, seat); c.scale(sc, sc); c.translate(-x, -SD.SEAT_Y); SD.armchair(k, x, f); c.restore()
    tx, ty = STAGE_TABLE
    ellipse(c, tx, ty + 46, 52, 8, (0.35, 0.04, 0.08, 0.5))
    c.save(); c.translate(tx, ty); c.scale(0.95, 0.95); c.translate(-tx, -ty); SD.table(k, tx, ty); c.restore()
    x, seat, sc, f = CHAIRS["ruby"]
    silhouette(c, x - 2, seat - 132 * sc, 340 * sc, "RUBY", seated=True)
    x, seat, sc, f = CHAIRS["don"]
    silhouette(c, x + 2, seat - 222 * sc, 360 * sc, "DON", seated=True)
    # the boom mic from the upper right, over the two heads
    c.set_source_rgb(0.30, 0.30, 0.33); c.set_line_width(6); c.move_to(560, 70); c.line_to(392, 360); c.stroke()
    ellipse(c, 382, 378, 26, 12, (0.38, 0.38, 0.40, 1), INK, 2)
    # the cable and its extension block across the carpet's edge
    c.set_source_rgb(*INK); c.set_line_width(3.5)
    c.move_to(-5, 930); c.curve_to(120, 880, 200, 960, 330, 905); c.curve_to(420, 870, 470, 905, 548, 890); c.stroke()
    poly(c, [(318, 896), (352, 890), (356, 906), (322, 912)], (0.95, 0.94, 0.90), INK, 2)
    for dx in (326, 336, 346):
        ellipse(c, dx, 902, 2.6, 2.6, (0.2, 0.2, 0.2, 1))
    # the TV camera on its tripod, lower left, cropped, the red tally lit
    for x0, x1 in ((95, 30), (110, 120), (125, 200)):
        c.set_source_rgb(0.22, 0.22, 0.24); c.set_line_width(8); c.move_to(x0 + 10, 815); c.line_to(x1, 990); c.stroke()
    poly(c, [(-30, 690), (170, 690), (186, 812), (-30, 812)], (0.17, 0.18, 0.21))
    poly(c, [(170, 718), (232, 708), (232, 798), (170, 790)], (0.24, 0.25, 0.28))
    ellipse(c, 236, 753, 10, 40, (0.08, 0.08, 0.10, 1), INK, 2)
    poly(c, [(20, 664), (120, 664), (128, 690), (12, 690)], (0.26, 0.27, 0.30), lw=2)
    ellipse(c, 150, 706, 7, 7, (0.95, 0.12, 0.12, 1), INK, 1.5)
    s.flush()
    ov = np.ndarray((H, W, 4), np.uint8, s.get_data())
    a = ov[..., 3:4].astype(np.float32) / 255.0
    img = (ov[..., :3].astype(np.float32) + img.astype(np.float32) * (1 - a)).astype(np.uint8)
    os.makedirs(out, exist_ok=True)
    cv2.imwrite(os.path.join(out, "cam_ST-BTS_v2.png"), img)
    return img


if __name__ == "__main__":
    draw()
    print("wrote", OUT)
