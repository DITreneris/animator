"""Season 2 camera ST-BTS v1 (concept E02 v6, E2-37/38/39; camera review 22 Dec): Ruby's studio is a paper set inside the
DOWNTIME cafe. A new angle, not a crop: the cafe of the location pack (location-code `cafe`, its rolling studio flat is
the canon idea) with the approved studio backdrop (studio_downtime_s2 v3 "C", furniture off) standing in it as a flat on
braces, seen from the cafe side; the interview furniture on a red carpet in front; the stagehand on a stepladder with a
cardboard-and-foil halo on a broomstick; Pam at a cafe table behind, two cups. Cast are labelled silhouettes (planning;
the S2 looks are Gemini stills, hands are Gemini paints: HANDS.md step 0).
  python3 s2_bts_v1.py <out dir>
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
CAFE_SHIFT = -150                       # frame units: the cafe's table to the left, its window behind the flat
FLAT = [(250, 140), (532, 60), (532, 770), (250, 640)]       # far-top, near-top, near-bottom, far-bottom (frame units)
CARPET = [(250, 640), (560, 772), (560, 960), (60, 720)]
CHAIRS = {"ruby": (300, 722, 0.85, 1), "don": (420, 800, 1.0, -1)}
HALO = (418, 600, 38)                   # the foil disc behind Don's head (frame units)
LADDER = (452, 330, 800)               # x, top, feet
PAM = (64, 470)                         # Pam at the cafe table (seated)
MUGS = [(118, 530), (168, 532)]


def cafe():
    os.makedirs(OUT, exist_ok=True)
    p = os.path.join(OUT, "_cafe.png")
    subprocess.run([sys.executable, "-m", "s02_locations", "render", "cafe", "--set", "panel=0", "--set", "lunch=0",
                    "-o", p], cwd=LOC, check=True, capture_output=True)
    im = cv2.imread(p)
    dx = CAFE_SHIFT * 2
    m = np.float32([[1, 0, dx], [0, 1, 0]])
    return cv2.warpAffine(im, m, (W, H), borderMode=cv2.BORDER_REPLICATE)


def backdrop():
    """the approved studio, furniture off: the flat's painted face (above the studio floor)"""
    SD.V3[0] = True
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    c = cairo.Context(s); c.scale(2, 2)
    SD.studio(kit.Ctx(c, 0), "C", furniture=False)
    a = np.ndarray((H, W, 4), np.uint8, s.get_data())[..., :3].copy()
    return a[:int(SD.FLOOR_Y * 2)]


def paste_quad(dst, src, quad):
    h, w = src.shape[:2]
    q = np.float32([[x * 2, y * 2] for x, y in quad])
    M = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), q)
    warped = cv2.warpPerspective(src, M, (W, H))
    mask = np.zeros((H, W), np.uint8); cv2.fillConvexPoly(mask, q.astype(np.int32), 255)
    dst[mask > 0] = warped[mask > 0]


def overlay():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s); c.scale(2, 2); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    INK = (0.13, 0.11, 0.12)

    def poly(pts, fill, stroke=INK, lw=3):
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

    # the flat's edge (plywood thickness) and its brace, the far side
    (fx0, fy0), (fx1, fy1) = FLAT[0], FLAT[3]
    poly([(fx0 - 9, fy0 + 4), (fx0, fy0), (fx1, fy1), (fx1 - 9, fy1 - 2)], (0.80, 0.66, 0.46))
    poly([(fx1 - 82, fy1 - 4), (fx1 - 50, fy1 - 4), (fx1 - 46, fy1 + 12), (fx1 - 86, fy1 + 12)], (0.45, 0.42, 0.36), lw=2)  # sandbag
    # gaffer tape along the flat's seam (the sunrise is a card taped on)
    for t in (0.18, 0.45, 0.72):
        x = fx0 + 2; y = fy0 + (fy1 - fy0) * t
        c.save(); c.translate(x + 10, y); c.rotate(-0.25)
        poly([(-16, -6), (16, -6), (16, 6), (-16, 6)], (0.75, 0.74, 0.70), (0.45, 0.44, 0.40), 1.2); c.restore()
    # the studio's red carpet on the cafe floor, its edge curling
    poly(CARPET, (0.62, 0.10, 0.16))
    c.set_source_rgba(0, 0, 0, 0.18); c.set_line_width(2)
    c.move_to(70, 726); c.line_to(250, 646); c.stroke()
    # cables across the floor
    c.set_source_rgb(*INK); c.set_line_width(3)
    c.move_to(-5, 900); c.curve_to(160, 860, 300, 930, 545, 905); c.stroke()
    c.move_to(545, 905); c.curve_to(560, 870, 600, 860, 620, 880); c.stroke()
    return s, c, None


def silhouette(c, x, y_head, h, label, seated=False, alpha=0.82, face=-1):
    """a labelled stand-in (planning): a head and a torso; the chair hides a seated figure's legs"""
    r = h * 0.10
    c.set_source_rgba(0.20, 0.22, 0.28, alpha)
    c.arc(x, y_head, r, 0, 2 * math.pi); c.fill()
    body_h = h * (0.36 if seated else 0.80)
    top, bot = y_head + r * 1.05, y_head + r + body_h
    c.new_path(); c.move_to(x - r * 1.25, bot)
    c.curve_to(x - r * 1.45, top + 4, x - r * 1.1, top, x, top); c.curve_to(x + r * 1.1, top, x + r * 1.45, top + 4, x + r * 1.25, bot)
    c.close_path(); c.fill()
    c.set_source_rgb(1, 1, 1); c.select_font_face("DejaVu Sans", 0, 1); c.set_font_size(15)
    e = c.text_extents(label); c.move_to(x - e.width / 2, y_head + 5); c.show_text(label)


def draw(out=OUT):
    img = cafe()
    paste_quad(img, backdrop(), FLAT)
    s, c, k = overlay()
    # Pam at the cafe table, two cups (his going cold: no steam)
    silhouette(c, PAM[0], PAM[1], 300, "PAM", seated=True, face=1)
    for mx, my in MUGS:
        c.set_source_rgb(0.95, 0.93, 0.88); c.rectangle(mx - 11, my - 22, 22, 24); c.fill()
        c.set_source_rgb(0.13, 0.11, 0.12); c.set_line_width(2); c.rectangle(mx - 11, my - 22, 22, 24); c.stroke()
    # the ladder and the stagehand behind Don's chair, then the broom, the halo, the chairs, Ruby and Don
    INK = (0.13, 0.11, 0.12)
    lx, ltop, lfeet = LADDER
    for dx in (-26, 26):
        c.set_source_rgb(0.55, 0.57, 0.60); c.set_line_width(7)
        c.move_to(lx + dx * 0.7, ltop); c.line_to(lx + dx * 1.3, lfeet); c.stroke()
    for i in range(1, 6):
        y = ltop + (lfeet - ltop) * i / 6; w = 18 + 16 * i / 6
        c.set_source_rgb(0.55, 0.57, 0.60); c.set_line_width(6); c.move_to(lx - w, y); c.line_to(lx + w, y); c.stroke()
    silhouette(c, LADDER[0] + 6, LADDER[1] - 20, 330, "CREW", alpha=0.88)
    hx, hy, hr = HALO
    c.set_source_rgb(1.0, 0.78, 0.20); c.arc(hx, hy, hr, 0, 2 * math.pi); c.fill()
    c.set_source_rgba(1, 1, 1, 0.55); c.set_line_width(2)
    for a in range(0, 360, 40):
        c.move_to(hx, hy); c.line_to(hx + hr * 0.9 * math.cos(math.radians(a)), hy + hr * 0.9 * math.sin(math.radians(a))); c.stroke()
    c.set_source_rgb(0.13, 0.11, 0.12); c.set_line_width(2.5); c.arc(hx, hy, hr, 0, 2 * math.pi); c.stroke()
    c.set_source_rgb(0.62, 0.45, 0.25); c.set_line_width(6)            # the broomstick, to the stagehand's hands
    c.move_to(hx + hr * 0.5, hy - hr * 0.6); c.line_to(LADDER[0] - 4, LADDER[1] + 70); c.stroke()
    k = kit.Ctx(c, 0)
    for who, (x, seat, sc, f) in CHAIRS.items():
        c.save(); c.translate(x, seat); c.scale(sc, sc); c.translate(-x, -SD.SEAT_Y)
        SD.armchair(k, x, f); c.restore()
    x, seat, sc, f = CHAIRS["ruby"]
    silhouette(c, x - 2, seat - 118 * sc, 330 * sc, "RUBY", seated=True, face=1)
    x, seat, sc, f = CHAIRS["don"]
    silhouette(c, x + 2, seat - 200 * sc, 360 * sc, "DON", seated=True, face=-1)
    s.flush()
    ov = np.ndarray((H, W, 4), np.uint8, s.get_data())
    a = ov[..., 3:4].astype(np.float32) / 255.0
    img = (ov[..., :3].astype(np.float32) + img.astype(np.float32) * (1 - a)).astype(np.uint8)
    os.makedirs(out, exist_ok=True)
    cv2.imwrite(os.path.join(out, "cam_ST-BTS.png"), img)
    return img


if __name__ == "__main__":
    draw()
    print("wrote", OUT)
