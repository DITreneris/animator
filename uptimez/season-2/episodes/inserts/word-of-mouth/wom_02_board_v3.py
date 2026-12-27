"""Toothgate, the whole board after next/2-toothgate-v3.md (Tomas 26 Dec 14:06 "Proceed": lines A, A).
    E02_CUT=<E02 cut> python3 wom_02_board_v3.py [n ...] -> board/toothgate/b3_NN.png, board_v3.png, board_v3_zones.png"""
import os, sys, cv2, numpy as np
ARGS = [int(a) for a in sys.argv[1:] if a.isdigit()]; sys.argv = sys.argv[:1]
import wom_02_stills_v2 as U
V, Q, OLD, TV, Rig, W, HH, OUT, S2, BACK, KIOSK = U.V, U.Q, U.OLD, U.TV, U.Rig, U.W, U.HH, U.OUT, U.S2, U.BACK, U.KIOSK
RB = os.path.join(S2, "runway", "reusable", "bagel-sale")


def thin(r, n):
    """the cut's white rim off: the picture's own outline becomes the edge."""
    r = r.copy(); a = cv2.erode(np.pad(r[..., 3], 4), np.ones((n, n), np.uint8))[4:-4, 4:-4]; r[..., 3] = cv2.GaussianBlur(a, (3, 3), 0); return r


def one(r):
    """only the figure: what flies beside it in the cell goes."""
    r = r.copy(); n, l, st, _ = cv2.connectedComponentsWithStats((r[..., 3] > 100).astype(np.uint8)); r[..., 3] = np.where(l == 1 + int(np.argmax(st[1:, 4])), r[..., 3], 0); return r


_b = OLD.benny; OLD.benny = lambda i: thin(one(_b(i)) if i == 7 else _b(i), 5)
_rd = OLD.rd; OLD.rd = lambda *p: thin(_rd(*p), 7) if "crowd" in p else _rd(*p)


def back(edge=1230): return U.counter(cv2.GaussianBlur(OLD.zoom(KIOSK, 150, 420, 760), (0, 0), 3), edge)


def split(up, low, who, text):
    u = cv2.resize(up[425:425 + int(1449 * 660 / 1080)], (W, 660), interpolation=cv2.INTER_AREA); im = np.vstack([low[:240], u, low[760:760 + 1020]]); im = Q.ink(im, lambda c: (c.rectangle(0, 893, W, 14), c.set_source_rgb(.93, .76, .40), c.fill())); return TV.cap(V.head(im), who, text, 40)


_r = {}


def ruby(im, x, top, k, away=False):
    if away not in _r: _r[away] = floor(V.R05()) if away else ruby0()                        # once: the old cut wears thinner each time it is asked for
    r = _r[away]; return OLD.put(im, r, k, r.shape[1] / 2, 0, (x, top))


def floor(r):
    """the studio carpet beside her skirt is not hers."""
    m = (np.abs(r[..., :3].astype(int) - (37, 14, 172)).max(2) < 34).astype(np.uint8); m[:760] = 0; n, l, st, _ = cv2.connectedComponentsWithStats(m); g = np.isin(l, [i for i in range(1, n) if st[i, 4] > 500]).astype(np.uint8); r[..., 3] = np.where(cv2.dilate(g, np.ones((5, 5), np.uint8)) > 0, 0, r[..., 3]); return one(r)


def ruby0():
    e = V.EYES; V.EYES = ()
    try: return floor(V.R05())
    finally: V.EYES = e


def replay(im):
    def f(c): c.rectangle(40, 268, 250, 72); c.set_source_rgb(.10, .10, .14); c.fill_preserve(); c.set_source_rgb(1, 1, 1); c.set_line_width(5); c.stroke(); c.select_font_face("Lilita One"); c.set_font_size(48); e = c.text_extents("REPLAY"); c.move_to(165 - e.width / 2 - e.x_bearing, 321); c.show_text("REPLAY")
    im = im.copy(); im[:240] = TV.HEAD; return Q.ink(im, f)


def still(name, i):
    c = cv2.VideoCapture(os.path.join(RB, name)); f = None
    for _ in range(i + 1): f = c.read()[1]
    return cv2.resize(f, (W, HH), interpolation=cv2.INTER_CUBIC)


def b2():
    im = U.behind(back(), 6, 600, 420, 1.62, 1230); q = Q.bagel(im, *HELD, tag=True); x, y, n = HELD; b = im.astype(int); m = ((b[..., 2] > 205) & (b[..., 0] > 95) & (b[..., 0] < 185) & (b[..., 1] < 200)).astype(np.uint8); m[:y - 20] = 0; m[:, x + n:] = 0; k, l, st, _ = cv2.connectedComponentsWithStats(m); m = np.isin(l, [i for i in range(1, k) if st[i, 4] > 700]).astype(np.uint8); m = cv2.GaussianBlur(cv2.dilate(cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)), np.ones((11, 11), np.uint8)).astype(np.float32), (3, 3), 0)[..., None]; im = (q * (1 - m) + im * m).astype(np.uint8); return TV.cap(V.head(im), "benny", "It was soft yesterday!", 40)


HELD = (345, 670, 135)


def b3():
    im = back(1130); im = Q.ink(im, lambda c: [(c.save(), c.translate(560, 1120), c.rotate(a), c.move_to(0, -300), c.line_to(-26, -400), c.line_to(26, -400), c.close_path(), c.set_source_rgb(1, .86, .25), c.fill_preserve(), c.set_source_rgb(*Q.INK), c.set_line_width(8), c.stroke(), c.restore()) for a in np.linspace(-1.35, 1.35, 7)]); im = Q.bagel(im, 560, 900, 235, deg=8, tag=True)
    def f(c): c.select_font_face("Lilita One"); c.set_font_size(210); e = c.text_extents("TOK!"); c.move_to(540 - e.width / 2 - e.x_bearing, 520); c.text_path("TOK!"); c.set_source_rgb(*Q.INK); c.set_line_width(34); c.stroke_preserve(); c.set_source_rgb(1, .86, .25); c.fill()
    return V.head(Q.ink(im, f))


def b4(): f = still("bagel_sale.webm", 40); return replay(cv2.resize(f[250:250 + 1280, 0:720], (W, HH), interpolation=cv2.INTER_CUBIC))


def b5(): p = cv2.imread(os.path.join(BACK, "39b_client_crack_B.jpg")); h, w = p.shape[:2]; n = int(h * 9 / 16); x = max(0, min(w - n, 60)); return replay(cv2.resize(p[:, x:x + n], (W, HH), interpolation=cv2.INTER_CUBIC) if n <= w else cv2.resize(p, (W, HH), interpolation=cv2.INTER_CUBIC))


def b7(): l = U.behind(back(1290), 15, 540, 740, 1.55, 1290); return split(cv2.imread(os.path.join(BACK, "39c_5_hope.jpg")), l, "client", "Do you have another one?")


def b8(): im = U.behind(back(), 13, 800, 560, 1.36, 1230); im = ruby(im, 330, 470, .92); return TV.cap(V.head(im), "ruby", "Will anybody buy here again?", 40)


def b9():
    im = U.c(); f = im.copy(); cv2.ellipse(f, TIP[0], TIP[1], 0, 90, 270, (36, 30, 34), -1, cv2.LINE_AA); s = tuple(int(v) for v in np.median(im[TIP[0][1] - 4:TIP[0][1] + 4, TIP[0][0] + 14:TIP[0][0] + 40].reshape(-1, 3), 0)); cv2.ellipse(f, (TIP[0][0] + 2, TIP[0][1]), (TIP[1][0] - 8, TIP[1][1] - 8), 0, 90, 270, s, -1, cv2.LINE_AA); im[:, :TIP[0][0] + 4] = f[:, :TIP[0][0] + 4]; return im


TIP = ((240, 850), (26, 27))


def b11():
    e = V.OLD.EXT.copy(); p = OLD.benny(9); k = 400 / (p.shape[0] * .74); l = OLD.put(e, p, k, p.shape[1] / 2, p.shape[0] * .74, (560, 1118)); l[1118:] = e[1118:]; l = U.sticker(l, 440, 610, .42); im = cv2.resize(l[260:260 + 1500, 0:844], (W, HH), interpolation=cv2.INTER_CUBIC); im = ruby(im, 225, 640, .80); return TV.cap(V.head(im), "ruby", "We can see that.", 40)


def b12():
    here = os.getcwd(); sys.path.insert(0, os.path.join(S2, "location-pack", "vale")); import vale_sting_phone_v1 as P
    live = b11()[240:240 + 608]; P.room = P.V.s2_tv.on_plate(P.base.copy(), live, hang=True, std=P.V.s2_tv.STD); P.cache.clear(); os.chdir(here); im = P.frame(37); im = cv2.resize(im[250:1850, 60:960], (W, HH), interpolation=cv2.INTER_CUBIC); return OLD.say(im, "Benny. You have a crisis.", *VBUB)


VBUB = ((292, 950, 168), (295, 1060), (292, 1100))


def b13():
    bg = back(); bg[:1100] = cv2.GaussianBlur(OLD.zoom(KIOSK, 150, 560, 760), (0, 0), 3)[:1100]; im = U.behind(bg, 7, 600, 560, 1.35, 1230); x, y, r = AIR; im = Q.bagel(im, x, y, r, deg=-20, tag=True); return OLD.say(im, "Somebody called me!", *BBUB)


AIR = (500, 470, 150); BBUB = ((650, 870, 150), (640, 938), (645, 1002))
S = [("1  0:00 Whose tooth is this?", U.a), ("2  It was soft yesterday!", b2), ("3  TOK!", b3), ("4  replay: he doesn't pay", b4), ("5  CRACK", b5), ("6  Sir, I am SO sorry!", U.b), ("7  Do you have another one?", b7), ("8  Will anybody buy again?", b8), ("9  But I pay UptimeZ!", b9), ("10  I'm FULL of customers!", U.d), ("11  We can see that.", b11), ("12  Benny. You have a crisis.", b12), ("13  Somebody called me!", b13)]


def sheet(z):
    T = []
    for n, (t, _) in enumerate(S, 1):
        im = cv2.imread(os.path.join(OUT, "b3_%02d.png" % n))
        if z:
            o = im.copy(); [cv2.rectangle(o, a, b, (60, 60, 230), -1) for a, b in (((0, 0), (1080, 192)), ((940, 760), (1080, 1720)), ((0, 1440), (1080, 1920)))]; im = cv2.addWeighted(im, .6, o, .4, 0)
        q = np.vstack([cv2.resize(im, (360, 640), interpolation=cv2.INTER_AREA), np.full((42, 360, 3), 255, np.uint8)]); cv2.putText(q, t, (4, 669), 0, .68, (20, 20, 20), 2, cv2.LINE_AA); T.append(np.pad(q, ((6, 4), (5, 5), (0, 0)), constant_values=255))
    T.append(np.full_like(T[0], 255)); cv2.imwrite(os.path.join(OUT, "board_v3%s.png" % ("_zones" if z else "")), np.vstack([np.hstack(T[:7]), np.hstack(T[7:])]))


if __name__ == "__main__":
    for n in ARGS or range(1, len(S) + 1): cv2.imwrite(os.path.join(OUT, "b3_%02d.png" % n), S[n - 1][1]()); print(n, flush=True)
    sheet(0); sheet(1)
