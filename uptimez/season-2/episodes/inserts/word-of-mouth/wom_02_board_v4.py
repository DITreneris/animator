"""Toothgate, board v4 (Tomas 26 Dec 14:43: the kiosk stays, "A REPEAT CUSTOMER!", the same walkers but spread).
    E02_CUT=<E02 cut> python3 wom_02_board_v4.py [n ...] -> board/toothgate/b4_NN.png, board_v4.png, board_v4_zones.png"""
import os, sys, cv2, numpy as np
ARGS4 = [int(a) for a in sys.argv[1:] if a.isdigit()]; sys.argv = sys.argv[:1]
import wom_02_board_v3 as B
import wom_01_fix_v8 as X
U, V, Q, OLD, TV, Rig, W, HH, OUT, S2, BACK, KIOSK = B.U, B.V, B.Q, B.OLD, B.TV, B.Rig, B.W, B.HH, B.OUT, B.S2, B.BACK, B.KIOSK
def mouth():
    """Ruby's own drawn mouth (ruby-tv/01-otto/film/lips.py), without that film's whole import chain."""
    import types, re
    if "lips" not in sys.modules:
        t = open(os.path.join(S2, "ruby-tv", "01-otto", "film", "lips.py")).read(); m = types.ModuleType("lips"); exec(t[t.index("LINE_, LIPC"):t.index("def draw_otto")], m.__dict__); sys.modules["lips"] = m


Z = [1.]; _head = V.head


def head(im): return _head(cv2.warpAffine(im, np.float32([[Z[0], 0, 660 * (1 - Z[0])], [0, Z[0], 700 * (1 - Z[0])]]), (W, HH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE) if Z[0] != 1 else im)


def cap(im, who, s, y=0, z=68):
    """the show's caption, a quarter bigger; two rows when one would reach the app's buttons."""
    col = {"suzan": (.55, .95, .78), "otto": (.62, .86, 1.)}.get(who, (1, 1, 1))
    def f(c):
        c.select_font_face("Lilita One", 0, 0); c.set_font_size(z); w = lambda t: c.text_extents(t).width; T = s.split(); R = [s]
        if w(s) > 740: i = min(range(1, len(T)), key=lambda i: max(w(" ".join(T[:i])), w(" ".join(T[i:])))); R = [" ".join(T[:i]), " ".join(T[i:])]
        b = max(map(w, R)) + 70; h = 76 * len(R) + 34; c.rectangle(540 - b / 2, 1430 - h, b, h); c.set_source_rgba(.07, .05, .08, .82); c.fill(); [TV.C.text(c, t, 540, 1430 - h + 76 * (i + 1) - 2, z, col) for i, t in enumerate(R)]
    return TV.C.ink(im, f)


V.head, TV.cap = head, cap


def near_in(f):
    def g():
        Z[0] = 1.15
        try: return f()
        finally: Z[0] = 1.
    return g


LOW = 1440      # the counter's edge in the near shots: lower, so he is bigger and there is less red (audit 26 Dec 16:19)


def proud():
    """pose 2 (he points) with the glad head of pose 9: both are his own drawings, same size, same view."""
    a, g = OLD.benny(2).copy(), OLD.benny(9); t = g[4:98, 110:285, :3]; q = cv2.matchTemplate(a[:140, 180:430, :3], t, cv2.TM_SQDIFF); _, _, (x, y), _ = cv2.minMaxLoc(q); dx, dy = x + 180 - 110, y - 4
    h = g[:226 - max(dy, 0), 90:306]; m = np.ones(h.shape[:2], np.float32); m[-6:] = np.linspace(1, 0, 6)[:, None]; y0 = max(dy, 0); h = h[max(-dy, 0):]; m = m[max(-dy, 0):][..., None]; z = a[y0:y0 + h.shape[0], 90 + dx:306 + dx]; z[:] = (z * (1 - m) + h * m).astype(z.dtype); return a


def like_ours(c, line=2, k=2.0):
    """a passer-by in our drawing: few flat colours, the inner lines thicker, one thick outline round the figure."""
    c = cv2.resize(c, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC); c = np.pad(c, ((14, 14), (14, 14), (0, 0))); al = c[..., 3]; bg = np.zeros_like(c[..., :3]); bg[:] = (36, 30, 34); f = np.where(al[..., None] > 128, c[..., :3], bg).astype(np.uint8)
    g = f.max(2); lines = ((cv2.morphologyEx(g, cv2.MORPH_BLACKHAT, np.ones((15, 15), np.uint8)) > 46) & (g < 120)).astype(np.uint8); q = cv2.pyrMeanShiftFiltering(f, 14, 34, maxLevel=1); q = cv2.medianBlur(q, 7); e = cv2.GaussianBlur(cv2.dilate(lines, np.ones((line + 1, line + 1), np.uint8)).astype(np.float32), (5, 5), 0)[..., None]; e = np.clip(e * 1.4, 0, 1); q = q * (1 - e) + np.float32((36, 30, 34)) * e
    b = (al > 128).astype(np.uint8); o = cv2.dilate(b, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15))); i = cv2.GaussianBlur(b.astype(np.float32), (3, 3), 0)[..., None]; q = q * i + np.float32((36, 30, 34)) * (1 - i); return np.dstack([np.clip(q, 0, 255), cv2.GaussianBlur(o.astype(np.float32) * 255, (3, 3), 0)]).astype(np.uint8)


def walker(im, who, x, y, h, ours=True):
    c = OLD.rd("characters", "npc_walkers", "crowd", who + ".png"); a = np.nonzero(c[..., 3].max(1) > 128)[0]; c = c[a[0]:a[-1] + 1]; c = like_ours(c) if ours else c; return OLD.put(im, c, h / c.shape[0], c.shape[1] / 2, c.shape[0], (x, y))


def b1():
    """as U.a, the bagel further back on the counter: the caption must not cover its tag."""
    im = U.behind(B.back(), 15, 660, 400, 1.62, 1230); im = Q.bagel(im, 770, 1010, 158, tag=True); im = Rig().frame(5., im, target=(560, 800), k=1.05, talk=.1, hold=20., mic_angle=-24, clear=(-150, 60)); return cap(head(im), "ruby", "Whose tooth is this?")


def b4():
    c = cv2.VideoCapture(os.path.join(B.RB, "bagel_sale_zoom.webm")); f = None
    while True:
        ok, q = c.read()
        if not ok: break
        f = q
    return B.replay(cv2.resize(f, (W, HH), interpolation=cv2.INTER_CUBIC))


def b9():
    im = U.counter(OLD.zoom(tvset(WALL, 700, 392, 240, up=286), *SIGNZ), LOW); b = proud(); l = OLD.put(im, b, 1.8, 505 / 2, 0, (766, 500)); l[LOW:] = im[LOW:]; im = lay(l, goods(SIGNZ[0], W / SIGNZ[2], LOW, bits=False)); x, y = TIP; f = im.copy(); s = tuple(int(v) for v in np.median(im[y - 4:y + 4, x + 14:x + 40].reshape(-1, 3), 0)); cv2.ellipse(f, (x, y), (24, 25), 0, 90, 270, (36, 30, 34), -1, cv2.LINE_AA); cv2.ellipse(f, (x + 2, y), (17, 18), 0, 90, 270, s, -1, cv2.LINE_AA); im[:, :x + 4] = f[:, :x + 4]
    return cap(head(U.sticker(im, *STK)), "benny", "Fantastic! I pay UptimeZ!")


SIGNZ = (20, -110, 800); TIP = (330, 976); STK = (560, 684, .66)


BENNY, PASS = 352, 896      # Tomas 26 Dec 17:01: he was a fifth bigger than people nearer to us; both changed 12 %


def street(q, text=None):
    e = OLD.EXT.copy(); p = OLD.benny(9); k = BENNY / (p.shape[0] * .74); l = OLD.put(e, p, k, p.shape[1] / 2, p.shape[0] * .74, (560, 1118)); l[1118:] = e[1118:]; l = U.sticker(l, 440, 610, .42); im = cv2.resize(l[260:260 + 1500, 118:962], (W, HH), interpolation=cv2.INTER_CUBIC)
    for who, x in q: im = walker(im, who, x, 1590, PASS)
    im = head(im); return cap(im, "benny", text) if text else im


def b8():
    im = U.behind(B.back(), 1, 800, 560, 1.36, 1230); mouth(); cv2.fillPoly(im, [np.int32([(26, 1700), (452, 1700), (474, 1930), (-20, 1930)])], (42, 37, 38), cv2.LINE_AA)      # her skirt goes on below the rig's cut
    im = Rig().frame(0., im, target=(900, 900), at=(-746, 1720), k=1.2, gaze="camera", lips=lambda t: (100, 20, 13, 38, 24, 22, 0, 12, 0)); return cap(head(im), "ruby", "And how's business?")


def b10(): return street([("hipster/walk_L_02", 215)], "There's one!")


def b11(): return street([("pink_sweater_girl/walk_R_01", 790)], "And there goes another!")


def b12():
    mouth()
    e = OLD.EXT.copy(); p = OLD.benny(9); k = BENNY / (p.shape[0] * .74); l = OLD.put(e, p, k, p.shape[1] / 2, p.shape[0] * .74, (560, 1118)); l[1118:] = e[1118:]; l = U.sticker(l, 440, 610, .42); im = cv2.resize(l[260:260 + 1500, 0:844], (W, HH), interpolation=cv2.INTER_CUBIC); im = Rig().frame(0., im, target=(900, 900), at=RUBY, k=.86, gaze="guest", lips=lambda t: (84, 12, -7, 0, 20, 0, 0, 0, 8)); return head(im)      # the smile is gone: a flat closed mouth


RUBY = (-560, 1920)


def tvset(im, x, y, w, pic=None, up=None):
    """his kiosk's TV (Tomas 26 Dec 14:50: the Client is in the television): on two rods from the ceiling, over the right-hand shelf; `pic` None = switched off."""
    h = int(round(w * 9 / 16)); b = w * .028; up = y - w * .3 if up is None else up
    def f(c):
        for sx in (.28, .72): c.rectangle(x + w * sx - w * .009, up, w * .018, y - up); c.set_source_rgb(*Q.INK); c.fill()
        c.rectangle(x - b + w * .02, y - b + w * .025, w + 2 * b, h + 2 * b); c.set_source_rgba(.25, .12, .02, .28); c.fill(); c.rectangle(x - b, y - b, w + 2 * b, h + 2 * b); c.set_source_rgb(.16, .15, .18); c.fill_preserve(); c.set_source_rgb(*Q.INK); c.set_line_width(max(3, w * .011)); c.stroke(); c.rectangle(x, y, w, h); c.set_source_rgb(.13, .17, .23); c.fill()
    im = Q.ink(im, f)
    if pic is not None: im[y:y + h, x:x + w] = cv2.resize(pic, (w, h), interpolation=cv2.INTER_AREA)
    def g(c):
        c.move_to(x + w * .62, y); c.line_to(x + w * .82, y); c.line_to(x + w * .62, y + h); c.line_to(x + w * .42, y + h); c.close_path(); c.set_source_rgba(1, 1, 1, .07); c.fill(); c.arc(x + w - b, y + h + b * .5, b * .3, 0, 6.3); c.set_source_rgb(*((.3, .9, .4) if pic is not None else (.85, .2, .2))); c.fill()
    return Q.ink(im, g)


PLATE = KIOSK.copy(); KIOSK = tvset(PLATE, 700, 392, 240, up=286); B.KIOSK = U.KIOSK = KIOSK; OLD.EXT = tvset(OLD.EXT, 668, 624, 166, up=553)      # switched off in every wide shot, in the same place
TVK, TVX, TVY = 3.4, 130, 374


# ONE COUNTER (Tomas 26 Dec 16:30: "two counters in some pictures"). The plate has its own painted counter; the near shots put a second one in front. Now the near shots stand on WALL, the plate without
# its counter and goods, and the goods stand on the one counter in front of him, as in the wide shot.
def bare(p):
    q = p.copy(); q[742:, 100:336] = q[742:, 344:352].mean(1, keepdims=True); q[1010:1084, 728:950] = q[930:1004, 728:950]; q[1080:] = q[1076:1080].mean(0, keepdims=True); m = cv2.GaussianBlur(q, (0, 0), 7); q[745:, 100:960] = m[745:, 100:960]; return q


CASE = [[(47, 859), (313, 859), (331, 1074), (306, 1116), (31, 1116)], [(125, 864), (125, 800), (138, 772), (171, 757), (169, 746), (191, 746), (189, 757), (222, 772), (235, 800), (235, 864)]]
BITS = [[(738, 1107), (741, 1033), (765, 1023), (828, 1026), (827, 1106)], [(836, 1106), (838, 1070), (846, 1046), (876, 1046), (884, 1070), (884, 1106)], [(892, 1106), (897, 1038), (934, 1038), (938, 1106)]]
WALL = bare(PLATE); ONCE = {}
RED, TOP = [tuple(float(v) / 255 for v in np.median(PLATE[a:b, 300:380].reshape(-1, 3), 0)[::-1]) for a, b in ((1230, 1600), (1112, 1132))]


def counter(im, y):
    def f(c):
        for y0, h, col in ((y, 80, TOP), (y + 80, 900, RED)): c.rectangle(-12, y0, 1104, h); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*Q.INK); c.set_line_width(10); c.stroke()
        for x in range(90, 1080, 180): c.move_to(x, y + 84); c.line_to(x, 1930); c.set_line_width(7); c.stroke()
    return Q.ink(im, f)


def goods(x0, z, edge, case=True, bits=True):
    """the glass case and the small things, cut from the plate, standing on the front counter at `edge`; x0, z as in the wall behind."""
    m = np.zeros(PLATE.shape[:2], np.uint8); [cv2.fillPoly(m, [np.int32(q)], 255, cv2.LINE_AA) for q in (CASE if case else []) + (BITS if bits else [])]; b, gr, rd = cv2.split(PLATE.astype(int)); m[(rd > 222) & (gr > 165) & (b < 135) & (rd - b > 100)] = 0; m = cv2.GaussianBlur(m, (3, 3), 0); M = np.float32([[z, 0, -x0 * z], [0, z, edge + 22 - 1112 * z]]); return np.dstack([cv2.warpAffine(PLATE, M, (W, HH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE), cv2.warpAffine(m, M, (W, HH))])


def lay(im, g): a = g[..., 3:] / 255.; return (im * (1 - a) + g[..., :3] * a).astype(np.uint8)


def back(edge=1230, at=(150, 420, 760), **kw):
    z = W / at[2]; g = goods(at[0], z, edge, **kw); im = lay(counter(cv2.GaussianBlur(OLD.zoom(WALL, *at), (0, 0), 3), edge), g); ONCE["g"] = g; return im


_behind = U.behind
def behind(bg, *a): return lay(_behind(bg, *a), ONCE["g"]) if ONCE.get("g") is not None else _behind(bg, *a)


U.counter, U.behind, B.back = counter, behind, back


def on_tv(pic, pose, who, text, y=862, k=1.72):
    """the camera is near the TV: the same corner of the kiosk, Benny in front of it below."""
    ONCE["g"] = None; bg = cv2.GaussianBlur(OLD.zoom(WALL, 700 - TVX / TVK, 392 - TVY / TVK, W / TVK), (0, 0), 3); im = U.counter(tvset(bg, TVX, TVY, int(240 * TVK), pic, up=0), LOW); return cap(head(U.behind(im, pose, 540, y, k, LOW)), who, text)


def sick(f): u = cv2.imread(os.path.join(BACK, f)); return u[455:455 + int(u.shape[1] * 9 / 16)]


def b6(): return on_tv(sick("39c_3_teeth.jpg"), 5, "benny", "I'll replace it.")      # "Sir, I'm SO sorry!" is on just before it, a caption of its own


def b7a(): return on_tv(sick("39c_5_hope.jpg"), 13, "client", "My tooth?")


def b7b(): return on_tv(sick("39c_5_hope.jpg"), 6, "benny", "The bagel.")


def lying(mad):
    """the Client in Otto's chair: 40c calm, 40d furious (Gemini, 26 Dec 16:29, picture B). One grey watch in both: 40d's wrist is laid on 40c."""
    g = os.path.join(BACK, "40d_mad_B.jpg"); b = cv2.resize(cv2.imread(g), (W, HH), interpolation=cv2.INTER_AREA)
    if mad: return b
    a = cv2.resize(cv2.imread(os.path.join(BACK, "40c_phone_A.jpg")), (W, HH), interpolation=cv2.INTER_AREA); m = np.zeros((HH, W), np.float32); m[676:828, 796:876] = 1; m = cv2.GaussianBlur(m, (0, 0), 3)[..., None]; return (a * (1 - m) + b * m).astype(np.uint8)


CALL = 505


def call(pose, text, mad=False): return on_tv(lying(mad)[CALL:CALL + 608], pose, "client", text)


def b15():
    """the trophy: the bagel over his head, his own two hands (pose 7) at its sides."""
    bg = B.back(LOW, (250, 380, 600)); k, x, y = 1.78, 122, 440; im = Q.bagel(bg, int(x + 236 * k), int(y + 90 * k), int(176 * k), deg=-4, tag=False); im = OLD.put(im, OLD.benny(7), k, 0, 0, (x, y)); im[LOW:] = bg[LOW:]; im = lay(im, ONCE["g"]); return cap(head(im), "benny", "MY FIRST REPEAT CUSTOMER!")


S = [("1  0:00 Whose tooth is this?", near_in(b1)), ("2  It was soft yesterday!", near_in(B.b2)), ("3  TOK!", near_in(B.b3)), ("4  replay, short", b4), ("5  CRACK", B.b5), ("6  I'll replace it.", b6), ("7a  My tooth?", b7a), ("7b  The bagel.", b7b), ("8  And how's business?", b8), ("9  Fantastic! I pay UptimeZ!", b9), ("10  There's one!", b10),
     ("11  And there goes another!", b11), ("12  silence, 0.8 s", b12), ("13  I'm coming back!", lambda: call(12, "I'm coming back!")), ("14  FOR MY TOOTH!", lambda: call(14, "FOR MY TOOTH!", True)), ("15  MY FIRST REPEAT CUSTOMER!", b15)]


def sheet(z):
    T = []
    for n, (t, _) in enumerate(S, 1):
        im = cv2.imread(os.path.join(OUT, "b4_%02d.png" % n))
        if z: o = im.copy(); [cv2.rectangle(o, a, b, (60, 60, 230), -1) for a, b in (((0, 0), (1080, 192)), ((940, 760), (1080, 1720)), ((0, 1440), (1080, 1920)))]; im = cv2.addWeighted(im, .6, o, .4, 0)
        q = np.vstack([cv2.resize(im, (315, 560), interpolation=cv2.INTER_AREA), np.full((40, 315, 3), 255, np.uint8)]); cv2.putText(q, t, (4, 587), 0, .52, (20, 20, 20), 2, cv2.LINE_AA); T.append(np.pad(q, ((6, 4), (4, 4), (0, 0)), constant_values=255))
    cv2.imwrite(os.path.join(OUT, "board_v4%s.png" % ("_zones" if z else "")), np.vstack([np.hstack(T[:8]), np.hstack(T[8:])]))


if __name__ == "__main__":
    for n in ARGS4 or range(1, len(S) + 1): cv2.imwrite(os.path.join(OUT, "b4_%02d.png" % n), S[n - 1][1]())
    sheet(0); sheet(1)
