"""Stuck Don as layers for the film: his upper body cut from Kick_05 (no bar, no frame), the legs as tapered shapes keyed on his six Kick pictures."""
import cv2, numpy as np, cairo, math
import ny_scene_v7_grab as P
N, S, V, GA = P.N, P.S, P.V, P.GA
POLY = [(307, 160), (314, 153), (352, 153), (366, 166), (363, 182), (338, 190), (289, 267), (340, 330), (334, 310), (336, 294), (345, 285), (345, 232), (350, 220), (362, 211), (386, 206), (386, 196), (398, 187), (415, 188), (428, 200), (424, 211), (437, 216), (447, 232), (450, 234), (470, 234), (476, 250), (540, 270), (540, 620), (270, 620), (300, 520), (329, 382), (334, 368), (245, 285), (241, 268), (249, 254), (309, 186)]
def upper():
    o = N.don(5).astype(np.float32); m = np.zeros((1920, 1080), np.uint8); cv2.fillPoly(m, [np.int32([[x * 32, y * 32] for x, y in POLY])], 255, cv2.LINE_AA, 4)
    b, g, r = o[..., 0], o[..., 1], o[..., 2]; yel = np.clip((r - b - 100) / 40, 0, 1) * (g > .5 * r) * (r > 120) * (np.arange(1920)[:, None] < 735); yel[:, 900:] = 0; yel[400:, 712:] = 0; yel[588:650, 684:] = 0
    al = (m / 255.) * (1 - yel); Y, X = np.mgrid[0:1920, 0:1080].astype(np.float32); al *= np.clip(1037.5 + (X - 630) * .1 - Y, 0, 1); al[(Y > 925) & (X > 901.5 - (Y - 930) * .085)] = 0; al[930:, :624] = 0;          # legs off below the hem line
    return (o * al[..., None]).clip(0, 255).astype(np.uint8)
K = np.float32([[[467, 925], [500, 1028], [775, 800], [800, 898]], [[445, 845], [478, 950], [712, 938], [800, 990]], [[425, 790], [375, 880], [705, 948], [800, 910]], [[438, 822], [332, 857], [747, 918], [787, 1022]], [[470, 915], [378, 980], [762, 862], [738, 972]], [[485, 942], [466, 1050], [765, 808], [740, 905]]]) * .625      # Kick 5 6 1 2 3 4: knee, ankle, knee, ankle
def pose(p):
    i = int(math.floor(p)); u = p - i; a, b, c, d = (K[(i + q) % 6] for q in (-1, 0, 1, 2)); return .5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3)
def leg(c, h, k, a, turn=None):
    def seg(p, q, w0, w1, e): n = math.hypot(q[0] - p[0], q[1] - p[1]) or 1; nx, ny = -(q[1] - p[1]) / n, (q[0] - p[0]) / n; c.new_path(); c.move_to(p[0] + nx * (w0 + e), p[1] + ny * (w0 + e)); c.line_to(q[0] + nx * (w1 + e), q[1] + ny * (w1 + e)); c.line_to(q[0] - nx * (w1 + e), q[1] - ny * (w1 + e)); c.line_to(p[0] - nx * (w0 + e), p[1] - ny * (w0 + e)); c.close_path(); c.fill()
    for e, col in ((1.9, S.INK), (0, (.776, .702, .522))):
        c.set_source_rgb(*col); seg(h, k, 18, 19, e); seg(k, a, 19, 15, e); c.new_path(); c.arc(*h, 18 + e, 0, 7); c.fill(); c.new_path(); c.arc(*k, 19 + e, 0, 7); c.fill()
    t = math.atan2(a[1] - k[1], a[0] - k[0]) - math.pi / 2 if turn is None else turn
    if turn is None: t *= .55 + .45 * min(1, abs(t) / 1.1)
    c.save(); c.translate(*a); c.rotate(t); c.new_path(); c.move_to(-16, -2); c.line_to(16, -2); c.line_to(20, 15); c.line_to(-20, 15); c.close_path(); c.set_source_rgb(.29, .19, .14); c.fill_preserve(); S.ink(c, 2.4); c.restore()
def legs(c, p, dx=0):
    q = pose(p); f = lambda v: (float(v[0]) + dx * (float(v[1]) - 345) / 180, float(v[1]))
    ha, hb = f((349, 516)), f((409, 520))
    def hips(e, col): c.new_path(); c.move_to(ha[0] - 22, ha[1] - 12); c.line_to(hb[0] + 22, hb[1] - 12); c.curve_to(hb[0] + 18, hb[1] + 18, hb[0] - 8, hb[1] + 20, (ha[0] + hb[0]) / 2, ha[1] + 15); c.curve_to(ha[0] + 8, ha[1] + 20, ha[0] - 18, ha[1] + 18, ha[0] - 22, ha[1] - 12); c.set_source_rgb(*col); c.set_line_width(2 * e); c.stroke_preserve() if e else None; c.fill()
    hips(1.9, S.INK); leg(c, hb, f(q[2]), f(q[3])); leg(c, ha, f(q[0]), f(q[1])); hips(0, (.776, .702, .522)); c.new_path(); c.move_to((ha[0] + hb[0]) / 2, ha[1]); c.line_to((ha[0] + hb[0]) / 2, ha[1] + 15); S.ink(c, 1.6)
