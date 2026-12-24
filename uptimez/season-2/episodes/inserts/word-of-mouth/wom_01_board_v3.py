"""Word of Mouth #1 "Dr. Otto": v3: the short version (Tomas 23 Dec, "A") after the outside audit and his tooth trophy: seven beats as 1080x1920 sketches from what we have, big figures, the call and the room of #0.
Every hand that does not exist yet is left out and named in HANDS (order 39).      E02_DIR=... python3 wom_01_board_v3.py -> board/wom01/*.png, board/wom01/board.png"""
import os, sys, subprocess
H = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(H, "board", "wom01"); os.makedirs(OUT, exist_ok=True); sys.argv = sys.argv[:1]
import cv2, cairo, numpy as np
import cover_wom00_v1 as CV
import wom_board_v1 as B1
F, P = CV.F, CV.F.P; put, ink, W, HH = CV.put, CV.ink, 1080, 1920; sys.path.insert(0, os.path.join(F.S2, "fx")); import sparkle
DENT = B1.DENT; D = os.environ.get("E02_DIR", os.path.join(F.S2, "episodes", "02-risen")); ART = F.ART; TOOTH = cv2.imread(os.path.join(DENT, "props", "tooth_model.png"), -1); jar = lambda n: cv2.imread(os.path.join(DENT, "props", "jar_%s.png" % n), -1)
OT = lambda n: cv2.imread(os.path.join(F.S2, "characters", "new_faces_library", "otto", "%02d.png" % n), -1); otto_b = B1.cell(B1.OTTO, 2, 4, 0); TABLE = B1.cell(os.path.join(P.G, "31d_otto_table.jpg"), 2, 2, 0)
CS = os.path.join(F.S2, "gemini-orders", "s2-cast-sheets")


def say(im, text, face, mouth, chin, below=True):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, HH); c = cairo.Context(s); c.scale(2, 2); F.speech.draw(c, text, tuple(v / 2 for v in face), mouth=tuple(v / 2 for v in mouth), chin=tuple(v / 2 for v in chin), below=below); s.flush(); return F.over(im, np.ndarray((HH, W, 4), np.uint8, s.get_data()).copy())


def zoom(path, x, y, w, soft=0):
    i = cv2.imread(path) if isinstance(path, str) else path; k = i.shape[1] / 1080; s = W / w / k; r = cv2.warpAffine(i, np.float32([[s, 0, -x * W / w], [0, s, -y * W / w]]), (W, HH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT); return cv2.GaussianBlur(r, (0, 0), soft) if soft else r


def hat(z, cx, cy, at):
    return lambda x, y: (at[0] + z * (x - cx), at[1] + z * (y - cy))


def otto(im, face, z, at):
    """his bust from the basic sheet; another face = the library's eyes and mouth on the same head. at = the middle of the head."""
    b = otto_b.copy(); h, w = b.shape[:2]; cx, cy = w / 2, h * .235
    if face != 1:
        f = OT(face); g = OT(1); k = .415 * w / (f.shape[1] * .56); f = cv2.resize(f, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); y0, y1 = int(f.shape[0] * .37), int(f.shape[0] * .86); x0, x1 = int(f.shape[1] * .16), int(f.shape[1] * .84); q = f[y0:y1, x0:x1]; ty, tx = int(h * .163), int(cx - q.shape[1] / 2); m = np.zeros(q.shape[:2], np.float32); m[3:-3, 3:-3] = 1; m = cv2.GaussianBlur(m, (5, 5), 0)[..., None]
        b[ty:ty + q.shape[0], tx:tx + q.shape[1], :3] = (b[ty:ty + q.shape[0], tx:tx + q.shape[1], :3] * (1 - m) + q[..., :3] * m).astype(np.uint8)
    return put(im, b, z, cx, cy, at)


# 1 ---------------------------------------------------------------- the surgery, dark, then lit by her teeth
def s1(lit):
    base = cv2.imread(os.path.join(DENT, "gemini", "27c_surgery_patient.jpg")); empty = cv2.imread(os.path.join(DENT, "gemini", "27d2_surgery_empty.jpg")); B1.clear_old_tv(base); B1.clear_old_tv(empty); m = np.zeros(base.shape[:2], np.uint8); cv2.circle(m, (316, 1486), 84, 255, -1); base[m > 0] = empty[m > 0]
    im = zoom(base, 0, 640, 560)
    im = otto(im, 35 if lit else 1, 2.1, (800, 640))
    sh = zoom(base, 0, 640, 560); hsv = cv2.cvtColor(sh, cv2.COLOR_BGR2HSV); q = ((hsv[..., 0] > 98) & (hsv[..., 0] < 116) & (hsv[..., 1] > 120)).astype(np.uint8); q = cv2.morphologyEx(q, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8)); q = cv2.dilate(q, np.ones((9, 9), np.uint8)); q[:800] = 0; q[1050:] = 1; im = np.where(q[..., None] > 0, sh, im)      # the sheet and the chair in front of him
    r = B1.cell_ruby("R24" if lit else "R11"); n = int(r.shape[0] * .345); r = r[:n].copy(); r[-40:, :, 3] = (r[-40:, :, 3] * np.linspace(1, 0, 40)[:, None]).astype(np.uint8); r = np.pad(r, ((120, 120), (120, 120), (0, 0))); h, w = r.shape[:2]; r = cv2.warpAffine(r, cv2.getRotationMatrix2D((w / 2, h / 2), 16, 1), (w, h)); im = put(im, r, .92, w / 2, h / 2, (320, 990))
    if not lit:
        return np.clip(im.astype(np.float32) * np.float32((.62, .42, .33)) + np.float32((36, 18, 12)), 0, 255).astype(np.uint8)
    yy, xx = np.mgrid[0:HH, 0:W].astype(np.float32); g = np.clip(1 - np.hypot(xx - 400, yy - 1080) / 1300, 0, 1)[..., None] ** 2; im = np.clip(im + g * np.float32((70, 80, 90)), 0, 255).astype(np.uint8); return sparkle.draw(im, 395, 1130, 150, .45)


# 2 ---------------------------------------------------------------- the call
def s2a():
    im = F.crop(ART["onair_E"], 40, 0, 1000).copy(); im = sparkle.draw(im, 545, 585, 62, .5); return say(im, "Everyone's asking about my teeth.", (232 * 2, 227 * 2, 260), (480, 620), (476, 690))


def s2b():
    b = F.idea(1.); PH = F.PH; body = PH.body.copy(); m = np.zeros((1024, 1024), np.float32); m[225:462, 380:650] = 1; m = cv2.GaussianBlur(m, (15, 15), 0)[..., None]; body[..., :3] = (body[..., :3] * (1 - m) + b[..., :3] * m).astype(np.uint8)
    return F.crop(F.sit(body, PH.hand, PH.T, x=300, ck=0), 305 - 514 * 560 / 1080, 1026 - 550 * 560 / 1080, 560)


# 3 ---------------------------------------------------------------- the empty waiting room, over the counter
def counter(im, y=1330):
    def fn(c):
        for y0, y1, col in ((y, y + 62, (.95, .95, .93)), (y + 62, 1930, (.17, .50, .49))):
            c.rectangle(-10, y0, 1100, y1 - y0); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(.13, .09, .09); c.set_line_width(9); c.stroke()
        c.set_source_rgb(.12, .40, .40); c.rectangle(-10, y + 71, 1100, 34); c.fill()
    return ink(im, fn)


ROOM3 = lambda: B1.front("half")
def s3(paid):
    """20 % nearer than v2; the tooth statuette stands by Otto, then he slides it over: that is the price."""
    im = zoom(cv2.resize(cv2.imread(os.path.join(DENT, "gemini", "27b_front_room.jpg")), (1080, 1920), interpolation=cv2.INTER_AREA), 0, 800, 620, 1.4); y = 1360
    v = P.who("vale"); t = P.who("otto_price" if paid else "otto_talk"); k = 1.22; im = put(im, v[0], k, 512, v[2], (270, y + 4)); im = put(im, t[0], k, 512, t[2], (815, y + 4)); im = counter(im, y); im = put(im, v[1], k, 512, v[2], (270, y + 4)); im = put(im, t[1], k, 512, t[2], (815, y + 4))
    return put(im, TOOTH, .62, TOOTH.shape[1] / 2, TOOTH.shape[0], (300 if paid else 565, y + 190))


# 4, 5 ------------------------------------------------------------- the office, from E02's own set
def ad():
    im = cv2.imread(os.path.join(F.S2, "characters", "ruby_library", "ruby_R04.png")); bg = cv2.GaussianBlur(cv2.imread(os.path.join(F.S2, "location-pack", "dentist", "tv", "tv_ruby_don.png")), (0, 0), .1); p = cv2.resize(im[0:300, 780:1080], (1080, 608)); ru = B1.cell_ruby("R04"); o = B1.cell(B1.OTTO, 2, 4, 3); big = np.zeros((HH, W, 3), np.uint8); big[:608] = p; big = put(big, ru, .62, ru.shape[1] / 2, 0, (360, 40)); big = put(big, o, 1.75, o.shape[1] / 2, 0, (775, 70)); big = sparkle.draw(sparkle.draw(big, 385, 385, 44, .5), 905, 452, 40, .5); p = big[:608].copy(); s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 608); c = cairo.Context(s); c.select_font_face("Inter", 0, 1); c.set_font_size(44); t = "This man changed my life!"; w = c.text_extents(t).x_advance
    c.set_source_rgb(.78, .06, .15); c.rectangle(34, 28, 128, 54); c.fill(); c.set_source_rgb(1, 1, 1); c.set_font_size(38); c.move_to(52, 69); c.show_text("LIVE"); c.set_font_size(44); c.set_source_rgb(.99, .98, .94); c.rectangle(30, 526, w + 52, 66); c.fill(); c.set_source_rgb(.78, .06, .15); c.rectangle(30, 526, 10, 66); c.fill(); c.set_source_rgb(.1, .08, .1); c.move_to(58, 574); c.show_text(t); s.flush()
    return F.over(p, np.ndarray((608, 1080, 4), np.uint8, s.get_data()).copy())


def office():
    a, b = os.path.join(OUT, "_off_wide.png"), os.path.join(OUT, "_off_cu.png"); t = os.path.join(OUT, "_ad.png"); cv2.imwrite(t, ad())
    code = "import sys, cv2, numpy as np; sys.argv = ['x', '/tmp/e2/sk']; sys.path.insert(0, %r); import e02_sketches_v2 as E; tv = np.zeros((1920, 1080, 3), np.uint8); tv[470:1078] = cv2.imread(%r); cv2.imwrite(E.STILL, tv); E.dc.father = lambda *a, **q: None; E.OH.O3_BOXES.pop('father', None); w = E.CM.frame_units_crop(E.office(), 270, 322, 1.32)[0]; cv2.imwrite(%r, cv2.resize(w[..., :3], (1080, 1920))); cv2.imwrite(%r, cv2.resize(E.K_(E.office(face='warm'), 'K5')[..., :3], (1080, 1920)))" % (D, t, a, b)
    subprocess.run([sys.executable, "-c", code], check=True); return cv2.imread(a), cv2.imread(b)


def sore(im):
    """a sketch of order 39c: one eye squeezed, a crooked mouth, a swollen cheek (the hand comes from Gemini)."""
    def fn(c):
        sk = (.905, .690, .545); ink_ = (.13, .09, .08); c.set_line_cap(1); c.save(); c.translate(395, 790); c.scale(92, 100); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgb(.93, .66, .53); c.fill()
        c.save(); c.translate(397, 664); c.scale(66, 48); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgb(*sk); c.fill(); c.set_source_rgb(*ink_); c.set_line_width(13); c.move_to(346, 642); c.line_to(440, 672); c.line_to(350, 694); c.stroke()
        c.save(); c.translate(545, 872); c.scale(165, 66); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgb(.80, .60, .47); c.fill(); c.set_source_rgb(*ink_); c.move_to(440, 905); c.curve_to(480, 850, 520, 905, 560, 868); c.curve_to(590, 842, 620, 868, 650, 850); c.stroke()
    return ink(im, fn)


# 6 ---------------------------------------------------------------- the side story (Tomas 23 Dec): the Client's bagel, from the kiosk library (E04, E10)
KIOSK = os.path.join(F.S2, "kiosk-pay-library")


def star(im, x, y, text="CRACK!"):
    def fn(q):
        q.translate(x, y); q.rotate(-.10); n = 13
        for i in range(2 * n):
            r = (330 if i % 2 == 0 else 215); a = i * np.pi / n; (q.line_to if i else q.move_to)(r * np.cos(a), r * .62 * np.sin(a))
        q.close_path(); q.set_source_rgb(1, .80, .22); q.fill_preserve(); q.set_source_rgb(.13, .09, .09); q.set_line_width(12); q.stroke(); q.select_font_face("Lilita One"); q.set_font_size(118); e = q.text_extents(text); q.move_to(-e.width / 2, 42); q.set_source_rgb(.72, .10, .12); q.show_text(text)
    return ink(im, fn)


def k1():
    return cv2.imread(os.path.join(KIOSK, "back_bagel", "12.png"))[..., :3]


def k2(crack):
    im = zoom(cv2.imread(os.path.join(KIOSK, "client_eat", "01.png"))[..., :3], 0, 130, 900)
    if not crack:
        return im
    k = 1080 / 900
    def fn(c):
        for x, y in ((398, 570), (538, 570)):
            x, y = x * k, (y - 130) * k; c.save(); c.translate(x, y); c.scale(56, 50); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgb(.95, .70, .52); c.fill(); c.arc(x, y, 43, 0, 7); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(.13, .09, .09); c.set_line_width(8); c.stroke(); c.arc(x, y, 11, 0, 7); c.fill()
    def tooth(c):
        c.translate(318, 712); c.rotate(-.5); c.move_to(-26, -24); c.curve_to(-14, -38, 14, -38, 26, -24); c.curve_to(34, 0, 20, 14, 16, 40); c.curve_to(8, 44, 6, 18, 0, 18); c.curve_to(-6, 18, -8, 44, -16, 40); c.curve_to(-20, 14, -34, 0, -26, -24); c.close_path(); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(.13, .09, .09); c.set_line_width(7); c.stroke()
    return star(ink(ink(im, fn), tooth), 800, 330)


BADGE = {("23a", 1): (.64, .57, .88, .71), ("23c", 12): (.74, .84, 1., 1.), ("23a", 15): (.60, .52, .84, .70)}


def client(i, sheet="23a_client_D_basic.png"):
    """a cell of the Client's sheet with the VISITOR badge painted over in his jacket's green (D81)."""
    c = B1.cell(os.path.join(CS, sheet), 4, 4, i); h, w = c.shape[:2]; b = BADGE.get((sheet[:3], i))
    if b:
        x0, y0, x1, y1 = int(b[0] * w), int(b[1] * h), int(b[2] * w), int(b[3] * h); r = c[y0:y1, x0:x1, :3]; hsv = cv2.cvtColor(r, cv2.COLOR_BGR2HSV); green = (hsv[..., 0] > 28) & (hsv[..., 0] < 50) & (hsv[..., 1] > 60) & (hsv[..., 2] > 70); g = np.median(r[green], 0)
        lite = ((r.min(2) > 140) | ((hsv[..., 0] < 14) & (hsv[..., 1] > 130) & (hsv[..., 2] > 170))).astype(np.uint8); n, l, st, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(lite, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8)))
        if n > 1:
            k = 1 + int(np.argmax(st[1:, 4])); X, Y, A, B = st[k, :4]; e = max(3, int(.015 * w)); r[max(0, Y - e):Y + B + e, max(0, X - e):X + A + e] = g
    return c



# 7 ---------------------------------------------------------------- the chair
def s7a():
    i = cv2.imread(os.path.join(F.S2, "characters", "new_faces_library", "bodies_v2", "otto_pov_01-08.jpg")); h, w = i.shape[:2]; c = i[8:h // 2 - 8, 8:w // 4 - 8]; k = 1920 / c.shape[0]; c = cv2.resize(c, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC); x = (c.shape[1] - 1080) // 2; return c[:, x:x + 1080].copy()


def s7b():
    base = cv2.imread(os.path.join(DENT, "gemini", "27c_surgery_patient.jpg")); empty = cv2.imread(os.path.join(DENT, "gemini", "27d2_surgery_empty.jpg")); B1.clear_old_tv(base); B1.clear_old_tv(empty); m = np.zeros(base.shape[:2], np.uint8); cv2.circle(m, (316, 1486), 84, 255, -1); base[m > 0] = empty[m > 0]
    tv = cv2.imread(os.path.join(DENT, "tv", "tv_ruby_don.png")); im = zoom(base, 0, 640, 560); im = F.V.s2_tv.on_plate(im, tv, hang=True)
    c = client(13, "23c_client_T_turn.png"); a = c.copy(); n = int(c.shape[0] * .74); a = a[:n]; a[-30:, :, 3] = (a[-30:, :, 3] * np.linspace(1, 0, 30)[:, None]).astype(np.uint8); M = cv2.getRotationMatrix2D((a.shape[1] / 2, a.shape[0] / 2), 14, .92); a = cv2.warpAffine(a, M, (a.shape[1], a.shape[0])); im = put(im, a, 520 / a.shape[0], a.shape[1] / 2, a.shape[0] / 2, (345, 1060))
    return say(im, "Sell him.", (345, 1040, 200), (380, 1150), (380, 1235))


def s7c():
    im = zoom(cv2.imread(os.path.join(DENT, "gemini", "27d2_surgery_empty.jpg")), 380, 900, 560, 2); o = B1.cell(B1.OTTO, 2, 4, 0); return sparkle.draw(put(im, o, 3.0, o.shape[1] / 2, o.shape[0] * .235, (540, 800)), 655, 1010, 90, .5)


# 8, 9 ------------------------------------------------------------- his room: the first trophy
def s8(shine):
    """the first trophy on the cardboard table: it flashes as Ruby did, one eye shuts, the face does not move, and the light goes (= 1a)."""
    b = F.flat[0].copy()
    if shine:
        q = F.BLINK; m = np.zeros((1024, 1024), np.float32); m[300:372, 516:636] = 1; m = cv2.GaussianBlur(m, (9, 9), 0)[..., None]; b[..., :3] = (b[..., :3] * (1 - m) + q[..., :3] * m).astype(np.uint8)
    im = F.sit(b, F.flat[1], F.flat[2], ck=0); im = put(im, TOOTH, .52, TOOTH.shape[1] / 2, TOOTH.shape[0], (690, F.E + 40)); im = F.crop(im, 60, 640, 760)
    return sparkle.draw(im, 860, 800, 190, .45) if shine else im


if __name__ == "__main__":
    wide, cu = office(); wide = F.crop1(wide, 60, 60, 960) if hasattr(F, "crop1") else F.crop(wide, 60, 60, 960)
    a = say(s3(0), "How much?", (815, 850, 260), (800, 960), (800, 1030)); b = say(s3(0), "Less than an empty chair.", (270, 850, 260), (300, 975), (330, 1060))
    S = [("1a dark", s1(0)), ("1b the smile", s1(1)), ("2a", s2a()), ("2b the idea", s2b()), ("3a", a), ("3b", b), ("3c the price", s3(1)), ("4a the bagel", k1()), ("4b bliss", k2(0)), ("4c", k2(1)), ("5a the ad", wide), ("5b", say(sore(cu), "I need that.", (540, 760, 300), (540, 980), (540, 1090))), ("6a", s7a()), ("6b", s7b()), ("6c", s7c()), ("7 the trophy", s8(1))]
    T = []
    for i, (n, im) in enumerate(S):
        cv2.imwrite(os.path.join(OUT, "%02d_%s.png" % (i + 1, n.split()[0])), im); t = cv2.resize(im, (360, 640), interpolation=cv2.INTER_AREA); t = np.vstack([np.full((40, 360, 3), 255, np.uint8), t]); cv2.putText(t, n, (8, 28), 0, .8, (0, 0, 0), 2, cv2.LINE_AA); T.append(np.pad(t, ((4, 4), (4, 4), (0, 0)), constant_values=255))
    cv2.imwrite(os.path.join(OUT, "board.png"), np.vstack([np.hstack(T[:8]), np.hstack(T[8:16])]))
