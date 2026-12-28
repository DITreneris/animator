"""The spoon flick, stills v3 (Tomas 28 Dec 07:15, "A", after the second outside audit): Father does her whole number first, both hands and the word, with his own spoon and a face of stone; then she does it.
Nearer cameras (v2's hall stood too far back), no half sign in the corner, a wind-up before the splash, a flood in Father's eyeline with old rings round it.
  SOFIA_LIB3=<library_v3> python3 spoon_board_v3.py <out dir>"""
import os, sys; OUT = sys.argv[1]
import spoon_board_v2 as B, cv2, numpy as np, math, cairo
from spoon_board_v2 import V, M, EN, E, SF, SS, bs, S, INK, BROWN, cup, cup_front, pool, bead, DIP, FLICK, UP, REST, OH
NEAR, WIDE, CLOSE, DUO, EYE = (604, 372, 2.68), (625, 366, 2.26), V.CLOSE, (660, 332, 2.88), (517, 428, 3.25)
WIND = (-30, -128); M.GLASS_DAD.update(x=710)
_window = M.in_window
for _m in list(sys.modules.values()):          # OUR FIRST CLIENT is off this wall: every camera here cut it in half
    if getattr(_m, "__name__", "") == "fs_set": _m.portrait = lambda *a, **k: None


PALM = [True]; ARMS, LIPS = [1.0], [None]          # how far his arms are up; the sound on his lips (nothing else in his face moves)
def twin(k, state="JUDGE"):
    """Father behind the glass in her very pose, seen as in a mirror: his palm (library D 3,2) and his own spoon in his fist (library C 3,3)"""
    gx, gy, gw, gh = bs.OFFICE_GLASS; c = k.c; c.save(); c.rectangle(gx + 1, M.STACK, gw - 2, gy + gh - M.STACK - 1); c.clip(); who = dict(E.WHO["father"]); E.WHO["father"].update(M.GLASS_DAD); s = M.GLASS_DAD["s"]; G = M.GRIP; ring, EN.DC.RING_ON[0] = EN.DC.RING_ON[0], False
    try:
        with M.GA.armless(): hx, hy = E.watcher(k, "father", state, "b")["head"]
        big, EN.DAD["s"] = EN.DAD["s"], s; B._lay(k, (hx, hy), "wave", -.95 * (1 - ARMS[0])) if PALM[0] else (c.save(), c.translate(2 * hx, 0), c.scale(-1, 1), B._lay(k, (hx, hy), "hang"), c.restore())
        if LIPS[0] is not None: import iwry_mouths as IM; c.save(); c.translate(hx, hy + 16.4 * s / big); z = .37 * s / big; c.scale(z, z); IM.mouth(k, 0, 0, LIPS[0], EN.DC.SKIN_F, erase=(23, 11)); c.restore(); EN.DAD["s"] = big
        z = s / G["u"]; low = 26 * (1 - ARMS[0]); at = lambda p: (hx + (p[0] - G["head"][0]) * z, hy + low + (p[1] - G["head"][1]) * z); sh, el = (hx + 40 * s, hy + 57 * s), at((775, 720)); c.set_line_cap(1)
        for w, col in ((33, INK), (26, EN.DC.VELVET)): c.set_line_width(w * s); c.set_source_rgb(*col); c.move_to(*sh); c.line_to(*el); c.stroke()
        X, Y = at((672, 250)); steel = (.80, .81, .83)
        for w, col in ((3.4, INK), (1.7, steel)): c.set_line_width(w); c.set_source_rgb(*col); c.move_to(X, Y + 14); c.line_to(X, Y - 15); c.stroke()
        c.save(); c.translate(X, Y - 21); c.scale(1, 1.5); c.new_path(); c.arc(0, 0, 4.6, 0, 7); c.restore(); c.set_source_rgb(*steel); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.4); c.stroke()
        a = M.grip(); c.save(); c.translate(hx, hy + low); c.scale(z / 2, z / 2); c.set_source_surface(cairo.ImageSurface.create_for_data(a, cairo.FORMAT_ARGB32, a.shape[1], a.shape[0]), -G["head"][0] * 2, -G["head"][1] * 2); c.get_source().set_filter(cairo.FILTER_GOOD); c.paint(); c.restore(); EN.DC.ring(k, *at(G["ring"]), .5 * s)
    finally: E.WHO["father"].update(who); EN.DC.RING_ON[0] = ring
    c.rectangle(gx, gy, gw, gh); c.clip(); c.set_source_rgba(.80, .86, .92, .08); c.paint(); c.restore()


def hall(front, dad=None, cam=NEAR):
    """dad: None (blinds down), a state, or "TWIN" """
    M.in_window = (lambda k, st, hand=None: twin(k)) if dad == "TWIN" else _window
    try: return B.hall(front, dad, cam=cam) if dad is None else _up(front, dad, cam)
    finally: M.in_window = _window
def _up(front, dad, cam):
    B.LID[0] = 10.3 if dad in ("JUDGE", "TWIN") else None
    try: return V.room(cam, front, dad)
    finally: B.LID[0] = None


def drops(k):
    """seven, no two alike, the big ones ahead"""
    for x, y, r, a in ((547, 341, 1.9, 40), (540, 325, 3.4, 30), (533, 340, 2.0, 5), (531, 303, 5.0, 5), (519, 334, 2.8, -25), (511, 312, 5.6, -30), (520, 352, 3.8, -60)):
        c = k.c; c.save(); c.translate(x, y); c.rotate(math.radians(a)); c.move_to(r * 2.1, 0); c.curve_to(r * .6, -r * .55, r * .3, -r, -r * .1, -r); c.curve_to(-r * 1.35, -r, -r * 1.35, r, -r * .1, r); c.curve_to(r * .3, r, r * .6, r * .55, r * 2.1, 0); c.close_path(); c.set_source_rgb(*BROWN); c.fill_preserve(); c.restore(); c.set_source_rgb(*INK); c.set_line_width(1.3); c.stroke()


DROP = [None]          # None: the still; n: the drop falls (0-2), lands on 3, its ring runs out
def flood(k):
    """how long she has been at it: dried rings, the lake, one more drop on its way"""
    c = k.c
    def oval(x, y, rx, ry, fill=None, line=None, w=1.0):
        c.save(); c.translate(x, y); c.scale(rx, ry); c.new_path(); c.arc(0, 0, 1, 0, 7); c.restore()
        if fill: c.set_source_rgba(*fill); c.fill_preserve()
        if line: c.set_source_rgba(*line); c.set_line_width(w); c.stroke()
        c.new_path()
    for x, y, rx in ((449, 455, 15), (497, 449, 11), (515, 530, 20), (452, 536, 17), (562, 533, 13), (478, 552, 10)): oval(x, y, rx, rx * .32, (.45, .30, .17, .30), (.36, .22, .11, .60), 2.0); oval(x + rx * .2, y, rx * .5, rx * .15, (.45, .30, .17, .22))
    pool(k, 477, 491, (52, 54, 49, 52, 57, 53, 49, 54, 58, 55, 50, 53, 57, 52, 48, 51), 1); pool(k, 527, 512, (9, 8, 10, 8, 9, 8), 2)
    flood_rings(k)
def flood_rings(k):
    c = k.c
    def oval(x, y, rx, ry, fill=None, line=None, w=1.0): c.save(); c.translate(x, y); c.scale(max(rx, .01), max(ry, .01)); c.new_path(); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgba(*line); c.set_line_width(w); c.stroke()
    n = DROP[0]; w = 1 if n is None else (.0, .0, .0, .55, 1, 1.4)[n]
    for rx, a in ((9, .75), (17, .5), (26, .3)): w and oval(481, 491, rx * w, rx * w * .30, None, (.72, .52, .34, a), 1.5)
    if n is not None and n > 2: return
    c.save(); c.translate(481, 466 if n is None else (432, 455, 480)[n]); c.rotate(math.radians(-90)); r = 4.2; c.move_to(r * 2.1, 0); c.curve_to(r * .6, -r * .55, r * .3, -r, -r * .1, -r); c.curve_to(-r * 1.35, -r, -r * 1.35, r, -r * .1, r); c.curve_to(r * .3, r, r * .6, r * .55, r * 2.1, 0); c.set_source_rgb(*BROWN); c.fill_preserve(); c.restore(); c.set_source_rgb(*INK); c.set_line_width(1.3); c.stroke()


OOPS = S(UP + OH, (-217, 206), 9001)          # her number: one drawing, both times
def her(im, cam, dx=0): return V.says(im, cam, "Oops.", dx)
def f1(): return hall(B.DIPS(322))
def f2(): return hall([cup, S(FLICK + REST, (-218, None), 301), drops])
def f3(): return her(hall([cup, OOPS], cam=CLOSE), CLOSE)
def f4(): return hall([cup, S(UP + REST, (-217, None), 9002)], cam=CLOSE)
def f5(): return hall([cup, S(FLICK + REST, (-218, None), 301), drops], "ON", WIDE)
def f6(): return M.shot4a("TO")
def f7(): return V.eyeline(V.room(EYE, [flood, cup, S(UP + REST, (-217, None), 301)]))
def f8(): return M.shot4a("JUDGE")
def f9(): return hall([cup, S(UP + REST, (-217, None), 9003)], "JUDGE", DUO)
def f10():
    im = hall([cup, S(UP + REST, (-217, None), 9003)], "TWIN", DUO); return M.side(im, "Oops.", M.S.to540((694, 231), DUO), *(int(v) for v in M.S.to540((688, 203), DUO)))
def f11(): return her(hall([cup, OOPS], "TWIN", DUO), DUO, -70)
def f12(): return hall([cup, S(UP + REST, (-217, None), 323)], "JUDGE", DUO)
def f13(): return hall([cup, S(UP + REST, (-217, None), 323)], None, DUO)
def f14(): return f1()
T = (("0:00", "šaukštelis kavoje, užsimoja"), ("0:00.3", "TĖKŠT"), ("0:00.6", "repetuoja nekaltą veidą"), ("0:01.4", "papurto galvą, atsidūsta"), ("0:02.0", "vėl tėkšt, o už stiklo jau Dad"), ("0:02.6", "Dad pažiūri žemyn"), ("0:03.2", "PLIUKT: ji čia jau seniai"), ("0:03.8", "nusileidžia vokai"), ("0:04.4", "ji įkvepia, ruošiasi"), ("0:04.8", "Dad suvaidina ją PIRMAS"), ("0:05.3", "ji padaro lygiai tą patį"), ("0:06.0", "laiminga. Dad akmeninis"), ("0:06.5", "žaliuzės žemyn"), ("0:07.0", "vėl semia = pirmas kadras"))
if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True); L = len(T); N = list(map(int, os.environ.get("ONLY", " ".join(map(str, range(1, L + 1)))).split()))
    for i in N: cv2.imwrite("%s/%d.png" % (OUT, i), globals()["f%d" % i]())
    if len(N) == L:
        from PIL import Image, ImageDraw, ImageFont
        w, h, g, C = 400, 711, 70, 5; O = Image.new("RGB", (C * (w + 10) + 10, 3 * (h + g) + 10), "white"); D = ImageDraw.Draw(O); F = lambda b, z: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf" % b, z)
        for i, (t, q) in enumerate(T): x, y = 10 + i % C * (w + 10), 8 + i // C * (h + g); D.text((x, y), "%d · %s" % (i + 1, t), "black", F("-Bold", 23)); D.text((x, y + 30), q, "black", F("", 20)); O.paste(Image.open("%s/%d.png" % (OUT, i + 1)).resize((w, h), Image.LANCZOS), (x, y + g - 8))
        O.save(OUT + "/lenta.png")
