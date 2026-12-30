"""Her Version (after S2 E03): Ruby and Mr. Vale watch her show in his living room; the screen lies, Ruby says what really happened. Board v2, stills only: his pick A, the blue room with the green sofa (30e), both on one sofa.
Everything is ours: his rooms and seat (location-pack/vale), Ruby's library, the season TV, Tomas's four Gemini takes (Ruby TV terrace v2), E03 v8 for the truth.   python3 board_v2.py <out dir>"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); S2 = os.path.normpath(HERE + "/../../.."); E3 = S2 + "/episodes/03-the-terrace"; OUTD = sys.argv[1]; sys.argv = ["x"]
[sys.path.insert(0, p) for p in (S2 + "/runway/reusable/live-captions", S2 + "/location-pack/vale", E3)]
import cv2, numpy as np
import e03_film_v8 as F8
from e03_film_v8 import *
import ruby_tv_terrace_v2 as TV                       # after the film: it writes its own cut into the shared module
HERE = os.path.dirname(os.path.abspath(__file__))
import vale_people_v1 as VP, rtvcap
from vale_set_v2 import s2_tv
F.HALF[0] = 0; os.makedirs(OUTD, exist_ok=True); LIB = S2 + "/characters/"
# ---------------------------------------------------------------- Ruby off her show
def src(n): return cv2.imread(LIB + "ruby_library/ruby_%s.png" % n)
@once
def ruby(n):
    """a library pose without the studio: whatever is reached from the edges without crossing her outline is background"""
    a = src(n)[:1300].copy()
    if n in ("R15s", "R11"):                                              # these two have no outline at the neck: closed with her own ink
        for p in (((412, 634), (412, 668)), ((519, 634), (521, 664), (588, 668))): cv2.polylines(a, [np.int32(p)], False, (28, 26, 42), 8, cv2.LINE_AA)
    free = cv2.erode((a.max(2) > 96).astype(np.uint8), EL(3)); h, w = free.shape; pad = np.ones((h + 1, w + 2), np.uint8); pad[1:, 1:-1] = free; ff = np.zeros((h + 3, w + 4), np.uint8); cv2.floodFill(pad, ff, (0, 0), 2)
    for q in ((330, 645), (355, 640), (375, 645), (385, 632), (365, 625)):                 # the studio between her hair, chin and shoulder
        if pad[q[1] + 1, q[0] + 1] == 1:
            t = pad.copy(); r_, t, _, _ = cv2.floodFill(t, np.zeros((h + 3, w + 4), np.uint8), (q[0] + 1, q[1] + 1), 2)
            if r_ < 9000: pad = t
    out = cv2.dilate((pad[1:, 1:-1] == 2).astype(np.uint8), EL(5)); m = 1 - out; red = (np.abs(a.astype(int) - (38, 0, 178)).max(2) < 26).astype(np.uint8); k, L, S, _ = cv2.connectedComponentsWithStats(red)      # the studio's red seen between her arm and her waist
    for i in range(1, k): m[cv2.dilate((L == i).astype(np.uint8), EL(5)) > 0] = 0 if S[i, 4] > 900 else 1
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, EL(5)); k, L, S, _ = cv2.connectedComponentsWithStats(m); m = (L == 1 + S[1:, 4].argmax()).astype(np.uint8); return a, cv2.GaussianBlur(m * 255, (0, 0), .8) / 255.
def seat(n, k, x, edge, talk_=None, waist=1215):
    """(picture, mask) on the whole frame: her middle at x, her waist at the table's edge"""
    a, m = ruby(n); a = a.copy()
    if talk_ is not None: a = lips(a, talk_)
    T = np.float32([[k, 0, x - 452 * k], [0, k, edge - waist * k]]); return cv2.warpAffine(a, T, (W, H), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE), cv2.warpAffine(np.float32(m), T, (W, H))
def lips(a, d):
    """her mouth open on a sound, for the still"""
    f = np.full((H, W, 3), 0, np.uint8); f[:1300] = a; o = M.mouth(f, "forgive", d, 465, 560, 212, (334, 486, 598, 655), (300, 520))[:1300]; o[430:503, 432:500] = a[430:503, 432:500]; return o              # her nose stays
STAGE = 4; EDGE = VP.R.EDGE["living"] + 1; XV, XR, KR = 262, 662, .50                                # one sofa: Vale left, Ruby right
@once
def lights():
    """the TV in front of them (cold, from below the lens) and the brass lamp behind Ruby (warm)"""
    g = lambda x, y, a, b: np.exp(-(((XX - x) / a) ** 2 + ((YY - y) / b) ** 2))[..., None].astype(np.float32); return g(500, 1130, 430, 300), g(980, 860, 330, 330)
def dusk(im, tv=1.):
    a, b = lights(); f = im.astype(np.float32); f = f * (.86 + .06 * a * tv + .12 * b) + np.float32((26, 12, 4)) * a * tv + np.float32((2, 10, 16)) * b; return f.clip(0, 255).astype(np.uint8)
def P2(c, x, y): z = W / c[0]; return 540 + (x - c[1]) * z, 960 + (y - c[2]) * z
def say(im, text, head, mth, pin, others=()): return M.bubble(im, "b", text, head, mth, list(others), below=True, chin=(mth[0] / 2, mth[1] / 2 + 38), pin=pin)
# ---------------------------------------------------------------- her show, full screen: the replay and Ruby in the corner, so whoever speaks is in the picture
def host(n="R24", d=None):
    a = cv2.imread(LIB + "ruby_library/ruby_%s.png" % n)
    if d is not None: f = a.copy(); f[:1300] = lips(a[:1300], d); a = f
    return cv2.resize(a[20:790, 60:830], (372, 372), interpolation=cv2.INTER_AREA)
def show(fr, text, d=8, n="R24"):
    im = fr.copy(); x, y = 40, 930; im[y - 10:y + 382, x - 10:x + 382] = (28, 14, 176); im[y:y + 372, x:x + 372] = host(n, d); return rtvcap.cap(im, "", text)
OLD = {"cry": (((404, 1104, 572, 1187),), (817, 1036, 176, 7)), "fist": (((404, 1086, 494, 1156),), (792, 1000, 178, 4)), "hit": ((), (20, 1706, 470, 24))}      # the takes' old papers: wiped, or under our folder
def clean(name, d):
    im = TV.DRAW[name](d)
    if name not in OLD: return im
    wipe, (x, y, w, r) = OLD[name]
    for x0, y0, x1, y1 in wipe: im[y0:y1, x0:x1] = np.median(im[y1 - 30:y1, x1 + 6:x1 + 30].reshape(-1, 3), 0).astype(np.uint8)
    from e03_date_v5 import folder; return folder(im, x, y, w, r)
# ---------------------------------------------------------------- from behind: the two of them and the TV on the wall
def sofa_back(im):
    """the green sofa from behind, across the foot of the frame"""
    s_ = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s_); T = 1500
    c.move_to(-30, H + 30); c.line_to(-30, T + 60); c.curve_to(0, T - 6, 60, T - 4, 110, T); [c.curve_to(110 + q * 124 + 30, T - 20, 110 + q * 124 + 94, T - 20, 110 + (q + 1) * 124, T) for q in range(7)]; c.curve_to(1030, T - 4, 1080, T - 6, 1110, T + 60); c.line_to(1110, H + 30); c.close_path()
    g = cairo.LinearGradient(0, T - 20, 0, H); g.add_color_stop_rgb(0, .16, .42, .30); g.add_color_stop_rgb(.25, .10, .30, .22); g.add_color_stop_rgb(1, .05, .17, .13); c.set_source(g); c.fill_preserve(); c.set_source_rgb(.09, .08, .10); c.set_line_width(11); c.set_line_join(1); c.stroke()
    c.set_line_width(6); c.move_to(-10, T + 92); c.curve_to(300, T + 78, 780, T + 78, 1090, T + 92); c.stroke(); c.set_source_rgb(.80, .62, .28)
    for q in range(14): c.arc(20 + q * 80, T + 112, 7, 0, 7); c.fill()
    s_.flush(); a = np.ndarray((H, W, 4), np.uint8, s_.get_data()).astype(np.float32); return (im * (1 - a[..., 3:] / 255) + a[..., :3]).clip(0, 255).astype(np.uint8)
def back():
    a = cv2.resize(cv2.imread(S2 + "/location-pack/vale/gemini/30e_living_4.jpg"), (W, H), interpolation=cv2.INTER_AREA); wl = cv2.resize(a[90:1090, 140:830], (W, H), interpolation=cv2.INTER_CUBIC); wl = (wl * .86).astype(np.uint8)
    pic = clean("pow", 6)[640:640 + 608]; im = s2_tv.on_plate(wl, pic, hang=False); (ox, oy, ow, oh), (x, y, w, h) = s2_tv.frame_box(W, H); g = np.exp(-(((XX - 540) / 620) ** 2 + ((YY - oy - oh / 2) / 520) ** 2))[..., None].astype(np.float32)
    im = (im.astype(np.float32) * (1 + .35 * g) + np.float32((44, 22, 30)) * g).clip(0, 255).astype(np.uint8); im[int(y):int(y) + int(h), int(x):int(x) + int(w)] = cv2.resize(pic, (int(w), int(h)), interpolation=cv2.INTER_AREA)
    def cut(c, thr=26):
        h_, w_ = c.shape[:2]; ff = np.zeros((h_ + 2, w_ + 2), np.uint8)
        for s in ((8, 8), (w_ - 9, 8), (8, h_ // 2), (w_ - 9, h_ // 2)): cv2.floodFill(c.copy(), ff, s, 0, (thr,) * 3, (thr,) * 3, cv2.FLOODFILL_MASK_ONLY | cv2.FLOODFILL_FIXED_RANGE | (255 << 8))
        m = (ff[1:-1, 1:-1] == 0).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_OPEN, EL(3)); k, L, S, _ = cv2.connectedComponentsWithStats(m); return (L == 1 + S[1:, 4].argmax()).astype(np.uint8)
    def put(im, c, k, x, y):
        m = cut(c); T = np.float32([[k, 0, x], [0, k, y]]); a = cv2.warpAffine(c, T, (W, H), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE); m = cv2.warpAffine(np.float32(m), T, (W, H), flags=cv2.INTER_LINEAR); m = np.clip((cv2.GaussianBlur(m, (0, 0), 1.6) - .55) * 4, 0, 1); d = (a * .8 + np.float32((14, 6, 0))).clip(0, 255).astype(np.uint8); return mix(im, d, m)
    v = cv2.imread(LIB + "new_faces_library/bodies/vale_W_walk.jpg")[1536 + 10:2048 - 30, 1024 + 10:1536 - 10]; t = cv2.imread(LIB + "ruby_library_v2/ruby_library_T_turn.png")[768 + 12:1024 - 10, 768 + 12:1024 - 10]
    t = np.vstack([t[:-14], np.repeat(t[-15:-14], 110, 0)])
    im = put(im, cv2.resize(v[20:330, 120:370], None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC), 2.1, 440, 960); im = put(im, cv2.resize(t, None, fx=3, fy=3, interpolation=cv2.INTER_CUBIC), 1.02, -110, 960); return sofa_back(im)
def nocap(fn):
    b = M.bubble; M.bubble = lambda im, *a, **q: im
    try: return fn()
    finally: M.bubble = b
def e3(n, d): return nocap(lambda: F8.DRAW[n](d))
FR, FV = (XR + 7, EDGE - 785 * KR), (XV, 1060); MR, CR = EDGE - 653 * KR, EDGE - 560 * KR                       # the middles of their faces; her mouth and chin
def line(who, text, vale="vale", rub="R15s", talk_=None, c=(890, 505, 1090), w=(190, 52), extra=None, tv=1.):
    """both on the sofa; the bubble under the chin of whoever speaks"""
    im = VP.scene("living", [(vale, XV, .78)], None, STAGE, extra=extra); p, m = seat(rub, KR, XR, EDGE, talk_); im = mix(im, p, m * (YY < EDGE)); im = cam(dusk(im, tv), *c); z = W / c[0]
    f = FR if who == "ruby" else FV; X, Y = P2(c, *f); my = P2(c, 0, MR if who == "ruby" else 1127)[1]; cy = P2(c, 0, CR if who == "ruby" else 1168)[1]; o = FV if who == "ruby" else FR
    if not text: return im
    x0 = min(max(18, X / 2 - w[0] / 2), 466 - w[0]); y0 = cy / 2 + 14; return M.bubble(im, "b", text, (X, Y, 130 * z), (X, my), [(*P2(c, *o), 130 * z)], below=True, chin=(X / 2, cy / 2), pin=(x0, y0, x0 + w[0], y0 + w[1]))
def remote(img):
    s_ = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s_); c.translate(232, 1486); c.rotate(-.12); c.rectangle(-74, -13, 148, 26); c.set_source_rgb(.16, .16, .2); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke(); c.arc(-50, 0, 7, 0, 7); c.set_source_rgb(.88, .12, .15); c.fill()
    s_.flush(); a = np.ndarray((H, W, 4), np.uint8, s_.get_data()).astype(np.float32); img[:] = (img * (1 - a[..., 3:] / 255) + a[..., :3]).clip(0, 255).astype(np.uint8)
ONE_R, ONE_V = (620, 640, 1090), (620, 300, 1100)
def forgive():
    a = cv2.imread(LIB + "ruby_library/ruby_R24.png"); f = a.copy(); f[:1300] = lips(a[:1300], 8); im = cv2.warpAffine(f, np.float32([[1, 0, 60], [0, 1, 215]]), (W, H), borderMode=cv2.BORDER_REPLICATE); im[:240] = clean("cry", 53)[:240]; return rtvcap.cap(TV.K.live(im, True), "", "I forgive her.")
BOARD = [("0:00 TV", lambda: clean("hit", 4)), ("0:01 NAMIE: žiūri jos laidą", back), ("0:03 TV", lambda: show(clean("fist", 22), "She attacked me!")), ("0:05 NAMIE", lambda: line("ruby", "It was a spoon.", rub="R12", talk_=8, w=(200, 78))), ("0:07 KAIP BUVO", lambda: e3("6", 20)),
 ("0:08 TV", lambda: show(clean("cry", 25), "I stayed calm.")), ("0:10 NAMIE", lambda: line("ruby", "I got her back.", rub="R15s", talk_=8, w=(200, 78))), ("0:12 KAIP BUVO", lambda: e3("13", 16)), ("0:13 TV", lambda: show(clean("cry", 53), "He saved me.")),
 ("0:15 NAMIE", lambda: line("ruby", "He was signing papers.", rub="R11", talk_=8, w=(226, 78))), ("0:17 KAIP BUVO", lambda: e3("sign", 12)), ("0:19 NAMIE: TV nutildytas", lambda: line("vale", "Do you love him?", vale="vale_open", rub="R11", w=(200, 78), tv=.45)),
 ("0:21 po tylos", lambda: line("ruby", "The camera does.", rub="R13", talk_=8, c=ONE_R, w=(212, 78), tv=.45)), ("0:24", lambda: line("vale", "And her?", vale="vale_open", rub="R11", c=ONE_V, w=(150, 52), tv=.45)), ("0:26 pirma tikra šypsena", lambda: line("ruby", "Good aim.", rub="R15s", c=ONE_R, w=(160, 52), tv=.45)),
 ("0:28 TV", forgive), ("0:30 NAMIE", lambda: line("ruby", "Again.", vale="vale_press", rub="R15s", talk_=8, w=(120, 52), extra=remote)), ("0:31 = 0:00 iš naujo", lambda: clean("hit", 4))]
if __name__ == "__main__":
    from PIL import Image, ImageDraw, ImageFont
    w, h, g, t = 480, 853, 22, 52; sh = Image.new("RGB", (6 * (w + g) + g, 3 * (h + t + g) + g), (28, 28, 34)); dr = ImageDraw.Draw(sh); ft = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 27)
    for i, (n, f) in enumerate(BOARD):
        im = f(); cv2.imwrite(OUTD + "/%02d.png" % i, im); x, y = g + i % 6 * (w + g), g + i // 6 * (h + t + g); dr.text((x + 2, y + 6), n, font=ft, fill=(255, 122, 122) if " TV" in n[:8] else (255, 214, 120) if "KAIP" in n else (235, 235, 235)); sh.paste(Image.fromarray(cv2.resize(im, (w, h), interpolation=cv2.INTER_AREA)[..., ::-1]), (x, y + t))
    sh.save(OUTD + "/Her_Version_kadrai_v2.png")
