"""Ruby TV "Mom Is Leaving", the stills (30 Dec; Tomas picked idea 1: the guards carry Ruby out). Library parts only.   UPTIMEZ_CANON=<uptimez> python3 board.py <out dir>"""
import sys, os, math; OUT = os.path.abspath(sys.argv[1]); os.makedirs(OUT, exist_ok=True)
import cast as C, parts as PT, cv2, numpy as np, cairo
from cast import D, DC, GA, EN, INK, layer, png, sleeve, FIST, REST, SUIT
S2 = D + "../../"; sys.path.insert(0, S2 + "runway/reusable/live-captions"); import rtvcap; import ctm_big_hands as CB, dh_cast as DH
HEAD = cv2.imread(S2 + "runway/e01_wipe_key_gemini_v1.png")[:241]; CUT = PT.RM + "cutouts/%02d_%s.webp"
def over(im, l): return cv2.add((im * (1 - l[..., 3:] / 255.)).astype(np.uint8), l[..., :3])
def fig(n, who): a = cv2.imread(CUT % (n, who), -1); a[..., :3] = (a[..., :3] * (a[..., 3:] / 255.)).astype(np.uint8); return a
def move(l, dx=0, dy=0, rot=0., piv=(756, 1500)): m = cv2.getRotationMatrix2D(piv, rot, 1.); m[:, 2] += (dx, dy); return cv2.warpAffine(l, m, (1512, 2688), flags=cv2.INTER_CUBIC)
def stack(*ls):
    o = ls[0].copy()
    for l in ls[1:]: o = cv2.add((o * (1 - l[..., 3:] / 255.)).astype(np.uint8), l)
    return o
CL, CR = PT.chair(PT.L_), PT.chair(PT.R_); ROOM = PT.P; NO_R, NO_L = PT.bare(PT.R_), PT.bare(PT.L_)
SG, SD = 3.0, 3.3; COUNT = os.environ["UPTIMEZ_CANON"] + "/the-blueprint/rough_work/pic_hands/father_gemini/money_count_v1/cells/count_%02d.png"
def shadow(im, x, y, w): o = im.copy(); cv2.ellipse(o, (int(x), int(y)), (int(w), 26), 0, 0, 360, (38, 30, 120), -1, cv2.LINE_AA); return cv2.addWeighted(im, .55, o, .45, 0)
U_ = lambda x, feet, s, p, flip: ((p[0] - x) / s * (-1 if flip else 1), (p[1] - feet) / s)
def hand(c, a, at, z, rot=0., flip=False): png(c, a, at, (a.shape[1] / 2, a.shape[0] / 2), z, rot, flip)
def guard(x, feet, hold=None, s=SG, flip=False, clasp=False, lean=0.):
    """hold: where his inner hand holds the armchair (his right in the picture; flip: his left). Returns (the man, the fist that goes in front of the armchair)."""
    if clasp: return layer(lambda k: DC.guard(k, x, feet, s, flip=flip))[0], None
    co = DH.co; hx, hy = U_(x, feet, s, hold, flip); SH = co.SH[0]; pose = DH.ik(-SH, co.BT + 26, -SH - 22, co.HIP + 40, co.LN1, co.LN2, -1) + DH.ik(SH, co.BT + 26, hx, hy, co.LN1, co.LN2, 1); got = {}
    def body(k):
        with CB.no_hands(): got.update(DC.guard(k, x, feet, s, pose=pose, flip=flip))
        h = got["hands"]; hand(k.c, REST["L"], (h[0][0], h[0][1] + 8 * s), .115 * s, flip=flip)
    man, _ = layer(body); h = got["hands"][1]; fist, _ = layer(lambda k: hand(k.c, FIST, hold, .118 * s, flip=flip)); print("guard", x, "wants", hold, "gets", [int(v) for v in h]); return man, fist
def noring(a):
    """his other hand: the same drawing without the ring"""
    a = np.ascontiguousarray(a.copy()); f = 1.9627; P_ = lambda *p: np.int32([(x * f, y * f + 300) for x, y in p]); sk = tuple(int(v) for v in np.median(a[(a[..., 2] > 190) & (a[..., 1] > 130)], 0)); ink = (int(INK[2] * 255), int(INK[1] * 255), int(INK[0] * 255), 255)
    cv2.rectangle(a, tuple(int(v) for v in P_((932, 893))[0]), tuple(int(v) for v in P_((990, 950))[0]), (0, 0, 0, 0), -1); cv2.fillPoly(a, [P_((925, 885), (980, 885), (977, 925), (968, 960), (925, 960))], sk, cv2.LINE_AA)
    cv2.polylines(a, [P_((982, 890), (981, 915), (975, 940), (969, 958))], False, ink, 19, cv2.LINE_AA); cv2.polylines(a, [P_((943, 912), (940, 935), (940, 955))], False, ink, 17, cv2.LINE_AA); return a
def dad(x, feet, s=SD, look=(0, 0), lips=None, point=None):
    def f(k):
        c = k.c; keep, DC.RING_ON[0] = DC.RING_ON[0], False
        try:
            with GA.armless(): hx, hy = DC.father(k, x, feet, s, look=look)["head"]
            if lips: import iwry_mouths as IM; c.save(); c.translate(hx, hy + 16.4 * s / EN.DAD["s"]); z = .37 * s / EN.DAD["s"]; c.scale(z, z); IM.mouth(k, 0, 0, lips, DC.SKIN_F, erase=(23, 11)); c.restore()
            q = EN.DAD["s"]; EN.DAD["s"] = s
            try: EN.lay(k, (hx, hy), "hang"); c.save(); c.translate(2 * hx, 0); c.scale(-1, 1); EN._C["bare"] = noring(EN.arm("hang")); EN.ARM["bare"] = EN.ARM["hang"]; EN.lay(k, (hx, hy), "bare"); c.restore()
            finally: EN.DAD["s"] = q
        finally: DC.RING_ON[0] = keep
    return layer(f)[0]
def lens(im, z=1., cx=540, top=167):
    """the studio through the show's camera, its band on top; top: how far the picture is lifted (1080 units)"""
    k = z / 1.4; im = im.copy(); im[2200:] = np.median(im[2150:2200], (0, 1)); o = cv2.warpAffine(im, np.float32([[k, 0, 540 - cx * z], [0, k, -top]]), (1080, 1920), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE); o[:241] = HEAD; return o
def live(im, x=40, y=262):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920); c = cairo.Context(s); c.rectangle(x, y, 150, 62); c.set_source_rgb(.83, .10, .14); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke(); c.select_font_face("Lilita One"); c.set_font_size(42); c.move_to(x + 33, y + 46); c.set_source_rgb(1, 1, 1); c.show_text("LIVE")
    s.flush(); q = np.ndarray((1920, 1080, 4), np.uint8, s.get_data()); return over(im, q)
say = lambda im, who, t: rtvcap.cap(np.ascontiguousarray(im), who, t) if t else im
def carried(im, chair, who, dx, dy, rot, piv, feet, gl, gr, hl, hr, last=None):
    """two men behind, the armchair with its sitter, their fists on its legs"""
    a, fa = guard(gl, feet, hl); b, fb = guard(gr, feet, hr, flip=True); im = shadow(im, piv[0] + dx, feet - 60, 330)
    for l in (a, b, move(stack(chair, who), dx, dy, rot, piv), fa, fb): im = over(im, l)
    return im

def club(pic, cells=True, cast=True, note=None):
    """Father's club (warm): he counts; the show is on his television"""
    sys.path.insert(0, S2 + "split"); av = sys.argv; sys.argv = ["x", "", "/tmp/e07/mid"]; import club_s2_v1 as CB2; sys.argv = av; dc = CB2.dc; keep = dc.father, CB2.ruby_call_pic, CB2.GEMINI_FATHER[0]
    a = note if isinstance(note, np.ndarray) else cv2.imread(COUNT % (note or 1), -1)
    def f(k, x, feet, s, **kw): png(k.c, a, (x, CB2.TABLE_Y + 6), (256, 500), .44)
    dc.father, CB2.ruby_call_pic = f, lambda: pic
    try: q = CB2.render("V1", "warm", cast=cast)
    finally: dc.father, CB2.ruby_call_pic = keep[:2]
    if not cast:                                                             # what he was counting stays on the table
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, q.shape[1], q.shape[0]); c = cairo.Context(s); c.scale(2, 2)
        for i, (x, r) in enumerate(((378, -2), (381, 3), (375, -4), (379, 1), (384, 9))):
            c.save(); c.translate(x, CB2.TABLE_Y + 1 - 5.5 * i); c.rotate(math.radians(r)); c.rectangle(-33, -9, 66, 10); c.set_source_rgb(*((.50, .66, .42) if i % 2 else (.60, .75, .51))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2); c.stroke(); c.restore()
        s.flush(); q = over(q, np.ndarray(q.shape[:2] + (4,), np.uint8, s.get_data()))
    return q
def onair(im, band):
    """what his television shows: the studio, 16:9, the show's red band with the news"""
    p = cv2.resize(im[560:1410], (1080, 607), interpolation=cv2.INTER_AREA).copy(); s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 607); c = cairo.Context(s); c.rectangle(0, 487, 1080, 120); c.set_source_rgb(.86, .12, .14); c.fill(); c.select_font_face("Lilita One"); c.set_font_size(92); e = c.text_extents(band); c.move_to(540 - e.width / 2 - e.x_bearing, 580); c.set_source_rgb(1, 1, 1); c.show_text(band)
    s.flush(); return over(p, np.ndarray((607, 1080, 4), np.uint8, s.get_data())).copy()
money = None
def f1(): return carried(over(over(NO_R, CL), fig(16, "ruby")), CR, fig(15, "mom"), 0, -140, -5, (1180, 1600), 2060, 735, 1475, (922, 1600), (1424, 1612))
def f2(): return over(over(NO_R, CL), fig(8, "ruby"))
def two(r, m): return over(over(ROOM, fig(m, "mom")), fig(r, "ruby"))
def f7():
    im = ROOM.copy()
    for l in (guard(545, 1895, clasp=True)[0], guard(985, 1895, clasp=True, flip=True)[0], CL, CR, fig(6, "mom"), fig(4, "ruby")): im = over(im, l)
    im = shadow(im, 756, 2050, 220); return over(im, dad(756, 2060, lips="A"))
def f8():
    im = over(over(NO_L, CR), fig(16, "mom") if 0 else fig(12, "mom")); return carried(im, CL, fig(6, "ruby"), 95, -80, 5, (330, 1600), 2060, 80, 840, (152, 1655), (637, 1655))
def f9():
    im = over(over(NO_L, CR), fig(4, "mom")); im = shadow(im, 420, 2050, 220); return over(im, dad(420, 2060, look=(1, 0), lips="A"))
def f10():
    im = PT.bare(PT.L_, PT.R_); a, fa = guard(870, 2010, (902, 1700)); b_, fb = guard(1480, 2010, (1440, 1690), flip=True)
    for l in (a, b_, CR, fig(6, "mom"), fa, fb): im = over(im, l)
    im = shadow(im, 330, 2050, 220); return over(im, dad(330, 2060, look=(1, 0)))
FR = [("sargybiniai neša Mamą", lambda: live(lens(f1())), "MOM", "Put me down!"), ("Ruby atsikvepia. Fotelio nėra", lambda: live(lens(f2())), None, "Finally."), ("Mama vėl sėdi", lambda: live(lens(two(7, 11))), "MOM", "One more thing."), ("ir vėl", lambda: live(lens(two(15, 1))), "MOM", "Take a coat."),
      ("Dad savo klube tai mato per TV", lambda: club(onair(two(15, 1), "MOM IS NOT LEAVING")), None, None), ("pinigai lieka, jų nebėra", lambda: club(onair(two(15, 1), "MOM IS NOT LEAVING"), cast=False), None, None), ("Dad studijoje", lambda: live(lens(f7())), "DAD", "Take her out."),
      ("jie išneša RUBY. Mama atsisveikina", lambda: live(lens(f8())), "MOM", "Call your mother!"), ("Dad: ne ją", lambda: live(lens(f9())), "DAD", "Not her."), ("jie grįžta prie Mamos → 1 kadras", lambda: live(lens(f10())), None, None)]
if __name__ == "__main__":
    want = [int(v) for v in sys.argv[2:]] or range(1, 11)
    for i in want: _, f, w, t = FR[i - 1]; cv2.imwrite(OUT + "/%d.png" % i, say(f(), w, t))
    from PIL import Image, ImageDraw, ImageFont
    w, h, g, N = 540, 960, 44, 5; I = Image.new("RGB", (N * (w + 10) + 10, 2 * (h + g) + 10), "white"); d = ImageDraw.Draw(I); F = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 22)
    for i, q in enumerate(FR): x, y = 10 + i % N * (w + 10), 8 + i // N * (h + g); d.text((x, y), "%d. %s" % (i + 1, q[0]), "black", F); I.paste(Image.open(OUT + "/%d.png" % (i + 1)).resize((w, h), Image.LANCZOS), (x, y + g - 14))
    I.save(OUT + "/Mom_Is_Leaving_kadrai.png")
