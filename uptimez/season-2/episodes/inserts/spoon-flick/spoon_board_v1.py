"""The spoon flick (Tomas 27 Dec, 1A): Sofía, alone in the hall, rehearses E03's spoon and its "Oops."; Father sees it through the glass. Stills only.
The cut is E04 motion test v5's (ACTION, NOTICE, EVIDENCE, JUDGMENT; cold test 3/3), her look is season 2's, the hands are Gemini's (library_v3 206, 217, 218; 203 on her hip).
  SOFIA_LIB3=<library_v3> python3 spoon_board_v1.py <out dir>"""
import sys, os; OUT = sys.argv[1]; sys.argv = ["x", "/tmp/e07/mid"]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../07-the-counter")); os.makedirs(OUT, exist_ok=True)
import e07_mid as M, cv2, numpy as np, cairo, math, bp_set as bs
sys.path.insert(0, os.path.join(HERE, "../../../characters")); import sofia_s2 as SS, sofia_fs as sfs, sofia_faces_s2 as SF; SF.FACES[9001] = {'name': 'OOPS', 'lids': (0, 0), 'pupil': 4.6, 'look': (-.2, -.7), 'closed': None, 'brows': ((-30, -24, 5), (-30, -24, 5)), 'mouth': ('o', 11, 0, 0, 0, 0)}; SF.install()
from kit import ellipse, cut, INK
TV, SP, W, H = M.TV, M.SP, 1080, 1920; BROWN = (.33, .20, .10)
SOF = (650, 492, .60); CUP = (563, 416); SPOT = (492, 478)            # Sofía; the cup on the shredder (E04's mark); where the coffee lands
M.GLASS_DAD.update(x=706)                                             # his E04 mark: nearer to her, so one picture holds them both


def source(n):
    """a cut of library_v3 in the rig's own colours (skin, dark red nails), its pale fringe off, any drops painted beside it out; -n: turned over for the other arm"""
    key = "spoon%d" % n
    if key not in SS._CACHE:
        s, wx, wy, top, sw = SS._gem_hand_src(abs(n)); w, h = s.get_width(), s.get_height(); a = np.ndarray((h, w, 4), np.uint8, s.get_data()).copy()
        core = cv2.erode((a[..., 3] > 200).astype(np.uint8), np.ones((5, 5), np.uint8)); q, L, st, _ = cv2.connectedComponentsWithStats(core); big = max(st[1:, 4]); a[cv2.dilate(np.isin(L, [i for i in range(1, q) if st[i, 4] > .04 * big]).astype(np.uint8), np.ones((9, 9), np.uint8)) == 0] = 0
        rgb = a[..., :3].astype(np.float32) / np.maximum(a[..., 3:], 1) * 255; B, G, R = rgb[..., 0], rgb[..., 1], rgb[..., 2]; skin = (R > 205) & (R - B > 40) & (G > 140) & (R - G < 95) & (R - G > 25); red = (R > 150) & (G < 90) & (B < 95)
        rgb[skin] = rgb[skin] * (np.array(sfs.SKIN[::-1]) * 255 / np.median(rgb[skin], 0)); rgb[red] = np.array(SS.NAIL[::-1]) * 255
        z = cv2.erode(a[..., 3], np.ones((3, 3), np.uint8), iterations=max(1, round(sw / 60))); pale = (rgb.min(2) > 150) & (cv2.erode(a[..., 3], np.ones((3, 3), np.uint8), iterations=4) < 128); z[pale & ~skin & (np.arange(h)[:, None] > .35 * h)] = 0
        al = cv2.GaussianBlur(z.astype(np.float32), (3, 3), 0)[..., None]; a = np.dstack([rgb.clip(0, 255) * al / 255, al]).astype(np.uint8)
        if n < 0: a, wx = a[:, ::-1].copy(), w - 1 - wx
        SS._CACHE[key] = (cairo.ImageSurface.create_for_data(bytearray(a.tobytes()), cairo.FORMAT_ARGB32, w, h, w * 4), wx, wy, top, sw)
    return SS._CACHE[key]


def hand(k, n, px, py, w, g):
    surf, wx, wy, ys, sw = source(n); sc = (w + 2.0) / max(sw, 1); c = k.c; c.save(); c.translate(px, py); c.rotate(g + math.pi / 2); c.scale(sc, sc); c.translate(-wx, -ys); c.rectangle(-10, -10, surf.get_width() + 20, ys + 13); c.clip()
    p = cairo.SurfacePattern(surf); p.set_filter(cairo.FILTER_BEST); c.set_source(p); c.paint(); c.restore()


SS.gem_hand = hand; _arm = SS.arm_s2
def arm(k, sx, *a, **kw):
    keep = SS.STATE["hands"]
    if sx > 0 and SS.STATE["gem"][1] is None: SS.STATE["hands"] = (keep[0], "none")
    try:
        out = _arm(k, sx, *a, **kw)
        if sx < 0 and SS.STATE["gem"][0] == -218:          # this cut came without her bracelet; the other has it
            sy, a1, a2 = a[:3]; ln = kw.get("ln", 48); d = lambda q: (math.sin(math.radians(q)), math.cos(math.radians(q))); g = d(a1 + a2); wx, wy = sx + d(a1)[0] * ln + g[0] * ln, sy + d(a1)[1] * ln + g[1] * ln; c = k.c
            for i in range(-2, 3): q = i * 3.5; c.new_path(); c.arc(wx + g[0] * (8 - abs(i) * .5) - g[1] * q, wy + g[1] * (8 - abs(i) * .5) + g[0] * q, 2.5, 0, 7); c.set_source_rgb(.93, .72, .12); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.2); c.stroke()
        return out
    finally: SS.STATE["hands"] = keep


SS.arm_s2 = arm


def sofia(k, arms, hands, face, look=(0, 0)):
    """a hand None: her painted hanging hand (s2-hands-cut, W3), its own arm"""
    out = SS.sofia(k, *SOF, arms, SF.F(face), look, gem=hands)
    if hands[1] is None: c = k.c; c.save(); c.rectangle(SOF[0], 0, 200, 600); c.clip(); SS.pose_hands(k, "W3_spoon", *SOF); c.restore()
    return out


def cup(k):
    x, y = CUP; ellipse(k, x, y - 2, 16, 4, (.95, .95, .93), 9010, shadow=False, lw=1.6); cut(k, [(x - 10, y - 20), (x + 10, y - 20), (x + 8, y - 4), (x - 8, y - 4)], (.97, .97, .95), shadow=False, lw=1.6); ellipse(k, x, y - 20, 10, 2.8, BROWN, 9011, shadow=False, lw=1.3)
def cup_front(k):
    """the near wall of the cup again, over the spoon that stands in it"""
    x, y = CUP; c = k.c; c.save(); c.rectangle(x - 14, y - 18.6, 28, 20); c.clip(); cup(k); c.restore()


def pool(k, cx, cy, lobes, seed):
    """one wet patch with a soft uneven edge"""
    c = k.c; n = len(lobes); P = [(cx + r * math.cos(2 * math.pi * i / n), cy + r * .30 * math.sin(2 * math.pi * i / n)) for i, r in enumerate(lobes)]; mid = lambda p, q: ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2); c.move_to(*mid(P[-1], P[0]))
    for i in range(n): (x0, y0), (x1, y1), (x2, y2) = c.get_current_point(), P[i], mid(P[i], P[(i + 1) % n]); c.curve_to(x0 + (x1 - x0) * 2 / 3, y0 + (y1 - y0) * 2 / 3, x2 + (x1 - x2) * 2 / 3, y2 + (y1 - y2) * 2 / 3, x2, y2)
    c.set_source_rgb(*BROWN); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.4); c.stroke()
def bead(k, x, y, r): c = k.c; c.new_path(); c.arc(x, y, r, 0, 7); c.set_source_rgb(*BROWN); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.1); c.stroke()
def puddles(k, fresh=False):
    """she has been at it for a while: the floor is wet before the film starts (so the loop needs no wiping)"""
    pool(k, 509, 483, (17, 15, 18, 15, 16, 18, 15, 17), 1); pool(k, 498, 497, (6, 7, 6, 7, 6, 7), 2)
    if fresh:
        for x, y, r in ((492, 473, 1.4), (498, 462, 2.3), (524, 468, 1.7)): bead(k, x, y, r)


def flight(k, pts):
    """coffee thrown off the spoon: one curved string, thick at its head, beads behind it"""
    c = k.c
    for col, d in ((INK, 1.2), (BROWN, 0)):
        for i in range(401):
            u = i / 400; x, y = [(1 - u) ** 2 * a + 2 * u * (1 - u) * b + u * u * e for a, b, e in zip(*pts)]; c.new_path(); c.arc(x, y, 1.0 + 2.5 * u ** 1.5 + d, 0, 7); c.set_source_rgb(*col); c.fill()


def room(cam, front, dad=None):
    wall = lambda k: (k.c.set_source_rgb(.50, .54, .57), k.c.rectangle(*bs.OFFICE_GLASS), k.c.fill()); keep = bs.BLINDS[0], bs.INSIDE[0]; chair = bs._chair; bs._chair = lambda *a, **k: None; bs.BLINDS[0], bs.INSIDE[0] = "raised", wall
    try: return SP.render(cam, TV, front, behind=[lambda k: M.in_window(k, dad)] if dad else [])
    finally: bs.BLINDS[0], bs.INSIDE[0] = keep; bs._chair = chair          # Pam is not at work, her empty chair is out: from here its back stood on Sofía's head like a hat


NEAR, CLOSE, WIDE = (597, 393, 2.48), (635, 356, 3.08), (614, 372, 2.12)
DIP, FLICK, UP = (-14, -76), (-56, -72), (-34, -114)    # her spoon arm: in the cup; the flick; held up beside her
REST, OH = (-5, 0), (14, 146)
ARC = ((549, 351), (532, 312), (514, 380)); SPRAY = ((548, 332, 2.2), (533, 338, 1.7), (510, 372, 2.4), (531, 392, 2.0), (514, 400, 1.6))
def throw(k): flight(k, ARC); [bead(k, *b) for b in SPRAY]
ALL = lambda *a: [puddles, cup, *a]


def eyeline(im):
    im = M.RL._glass_over(im, "right"); im[:64] = (56, 60, 66); im[64:70] = (36, 30, 28); return im
def says(im, cam, line, dx=0): x, y = M.S.to540((SOF[0] - 2, SOF[1] - 322 * SOF[2]), cam); return M.S.bubble(im, line, (x, y), "above", dx)


def f1(): return room(NEAR, ALL(lambda k: sofia(k, DIP + REST, (-218, None), 322), cup_front))
def f2(): return room(NEAR, ALL(throw, lambda k: sofia(k, FLICK + REST, (-218, None), 301)))
def f3(): return says(room(CLOSE, ALL(lambda k: sofia(k, UP + OH, (-217, 206), 9001))), CLOSE, "Oops.")
def f4(): return room(CLOSE, ALL(lambda k: sofia(k, UP + REST, (-217, None), 504)))
def f5(): return room(WIDE, ALL(throw, lambda k: sofia(k, FLICK + REST, (-218, None), 301)), dad="ON")
def f6(): return M.shot4a("ON")
def f7(): return eyeline(room((546, 428, 4.1), [lambda k: puddles(k, True), cup, lambda k: sofia(k, UP + REST, (-217, None), 301)]))
def f8(): return M.shot4a("JUDGE")
def f9(): return says(room(WIDE, ALL(lambda k: sofia(k, UP + OH, (-217, 206), 9001)), dad="BACK"), WIDE, "Oops!")
def f10(): return room(WIDE, ALL(lambda k: sofia(k, UP + REST, (-217, None), 323)), dad="BACK")
if __name__ == "__main__":
    for i in map(int, os.environ.get("ONLY", "1 2 3 4 5 6 7 8 9 10").split()): cv2.imwrite("%s/%d.png" % (OUT, i), globals()["f%d" % i]())

    if "ONLY" not in os.environ:
        from PIL import Image, ImageDraw, ImageFont
        T = (("0:00", "Sofía viena, šaukštelis kavoje"), ("0:00.5", "tėkšt: kava lekia ant grindų"), ("0:01", "repetuoja nekaltą veidą"), ("0:02", "ne taip. Dar kartą"), ("0:02.8", "tėkšt. Dad jau stovi už stiklo"), ("0:03.6", "Dad žiūri į ją"), ("0:04.2", "ką jis mato: bala ir jos ranka"), ("0:05", "vokai nusileidžia, veidas nejuda"), ("0:06", "antras „Oops!“, dabar tobulas"), ("0:07–8", "patenkinta, vėl ima kavą → 0:00"))
        w, h, g = 432, 768, 74; S = Image.new("RGB", (5 * w + 60, 2 * (h + g) + 20), "white"); D = ImageDraw.Draw(S); F1 = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 24); F2 = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 21)
        for i, (t, q) in enumerate(T): x, y = 10 + i % 5 * (w + 10), 10 + i // 5 * (h + g); D.text((x, y), "%d · %s" % (i + 1, t), "black", F1); D.text((x, y + 32), q, "black", F2); S.paste(Image.open("%s/%d.png" % (OUT, i + 1)).resize((w, h), Image.LANCZOS), (x, y + g - 6))
        S.save(OUT + "/lenta.png")
