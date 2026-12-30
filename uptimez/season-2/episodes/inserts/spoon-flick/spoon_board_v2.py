"""The spoon flick, stills v2 (Tomas 27 Dec 20:30, "Taip"): the ending. Father knows her "Oops." by heart: behind the glass he lifts his palm a beat before she does, his face still; then the blinds come down.
One camera for the hall from first picture to last: the blinds are shut, then up with Father in the window, then shut again, which closes the loop. The wet floor is out of that camera; it is first seen, big, in Father's eyeline.
  SOFIA_LIB3=<library_v3> python3 spoon_board_v2.py <out dir>"""
import os, sys; OUT = sys.argv[1]
import spoon_board_v1 as V, cv2, numpy as np, math, cairo
from spoon_board_v1 import M, SF, SS, bs, INK, BROWN, sofia, cup, cup_front, bead, pool, room, says, eyeline, W, H
EN, E = M.EN, M.RL.E; HALL, CLOSE, EYE = (616, 370, 2.20), V.CLOSE, (527, 428, 3.3); M.GLASS_DAD.update(x=708)
SF.FACES.update({9002: dict(SF.FACES[319], name="SIGH", brows=((-24, -17, 1), (-24, -17, 1)), mouth=("smile", 9, -3.0, 0, 0, 0)), 9003: dict(SF.FACES[318], name="BREATH IN", brows=((-28, -26, 4), (-28, -26, 4)), mouth=("line", 6, 0, 0, 0, 0)),
                 9004: {"name": "OOPS, FOR THE BACK ROW", "lids": (0, 0), "pupil": 3.8, "look": (0, -1.1), "closed": None, "brows": ((-37, -28, 7), (-37, -28, 7)), "mouth": ("o", 16, 0, 0, 0, 0)}}); SF.install()
DIP, FLICK, UP, REST, OH = V.DIP, V.FLICK, V.UP, V.REST, V.OH; BIG_S, BIG_P = (-58, -112), (44, 118)      # BIG: the same gesture for a theatre

# Father's raised palm: library D, cell 3,2, by e07_start_end's own cutter (it reads one cell: the sheet is rolled so that this cell lies there)
EN.ARM["wave"] = ([(80, 372), (112, 350), (130, 312), (172, 288), (230, 294), (278, 330), (300, 382), (336, 394), (328, 474), (300, 556), (308, 590), (400, 480), (440, 462), (482, 484), (492, 530), (470, 578), (330, 752), (270, 772), (214, 738), (165, 590), (108, 520)], (440, 520))
def _cut_wave():
    read = EN.cv2.imread
    try: EN.cv2.imread = lambda p, *a: np.roll(read(p, *a), (-314, 0), (0, 1)); EN.arm("wave")
    finally: EN.cv2.imread = read
_cut_wave(); E.STATES["JUDGE"] = (-1.0, 0.0); _blinds = bs.blinds.draw; bs.blinds.draw = lambda k, w, *a, **kw: _blinds(k, w, *a, **dict(kw, cord=kw.get("cord") if w is not bs.OFFICE_GLASS else 0))          # no cord on the office window: its pull hung in his raised palm
PALM = [None]; _lay, _father = EN.lay, EN.DC.father; LID = [None]


def lay(k, head, name, turn=0.0):
    if PALM[0] is not None and name == "hang":                 # in_window lays the screen-left arm first, turned over: here it is the raised one, as painted
        p, PALM[0] = PALM[0], None; c = k.c; c.save(); c.translate(2 * head[0], 0); c.scale(-1, 1); _lay(k, head, "wave", p); c.restore(); return
    _lay(k, head, name, turn)
def father(*a, **kw):
    keep = EN.DC.FATHER_LID[0]
    if LID[0]: EN.DC.FATHER_LID[0] = LID[0]
    try: return _father(*a, **kw)
    finally: EN.DC.FATHER_LID[0] = keep
EN.lay = lay; EN.DC.father = E.dc.father = father


def hall(front, dad=None, palm=None, cam=None):
    """dad None: the blinds are down"""
    cam = cam or HALL
    if dad is None:
        chair = bs._chair; bs._chair = lambda *a, **k: None; keep = bs.BLINDS[0]; bs.BLINDS[0] = "closed"
        try: return M.SP.render(cam, M.TV, front)
        finally: bs._chair = chair; bs.BLINDS[0] = keep
    PALM[0] = palm; LID[0] = 10.3 if dad == "JUDGE" else None
    try: return room(HALL, front, dad)
    finally: PALM[0] = LID[0] = None


def drops(k):
    """thrown off the spoon's tip: seven of them, no two alike, the big ones ahead, each stretched along its way"""
    for x, y, r, a in ((545, 344, 1.5, 40), (538, 332, 2.4, 30), (529, 340, 1.4, 5), (524, 326, 3.4, 5), (513, 336, 2.0, -25), (508, 325, 4.4, -30), (501, 345, 3.0, -55)):
        c = k.c; c.save(); c.translate(x, y); c.rotate(math.radians(a)); c.move_to(r * 2.1, 0); c.curve_to(r * .6, -r * .55, r * .3, -r, -r * .1, -r); c.curve_to(-r * 1.35, -r, -r * 1.35, r, -r * .1, r); c.curve_to(r * .3, r, r * .6, r * .55, r * 2.1, 0); c.close_path(); c.set_source_rgb(*BROWN); c.fill_preserve(); c.restore(); c.set_source_rgb(*INK); c.set_line_width(1.2); c.stroke()


def lake(k):
    """how long she has been at it"""
    pool(k, 486, 485, (33, 34, 30, 33, 37, 34, 31, 35, 38, 35, 31, 34, 37, 33, 30, 32), 1)
    for x, y, r in ((520, 503, 8), (468, 506, 11), (462, 468, 6), (508, 508, 5)): pool(k, x, y, (r, r * .85, r * 1.1, r * .9, r, r * .95), 2)
    for x, y, r in ((478, 462, 2.6), (492, 454, 3.4), (503, 465, 2.0)): bead(k, x, y, r)


def big(k):
    c = k.c; x, y, _ = V.SOF; c.save(); c.translate(x, y); c.rotate(math.radians(-5)); c.translate(-x, -y); sofia(k, BIG_S + BIG_P, (-217, 206), 9004); c.restore()
S = lambda arms, hands, face: lambda k: sofia(k, arms, hands, face)
DIPS = lambda face: [cup, S(DIP + REST, (-218, None), face), cup_front]
def f1(): return hall(DIPS(322))
def f2(): return hall([cup, S(FLICK + REST, (-218, None), 301), drops])
def f3(): return says(hall([cup, S(UP + OH, (-217, 206), 9001)], cam=CLOSE), CLOSE, "Oops.")
def f4(): return hall([cup, S(UP + REST, (-217, None), 9002)], cam=CLOSE)
def f5(): return hall([cup, S(FLICK + REST, (-218, None), 301), drops], "ON")
def f6(): return M.shot4a("ON")
def f7(): return eyeline(room(EYE, [lake, cup, S(UP + REST, (-217, None), 301)]))
def f8(): return M.shot4a("JUDGE")
def f9(): return hall([cup, S(UP + REST, (-217, None), 9003)], "JUDGE")
def f10(): return hall([cup, S(UP + REST, (-217, None), 9003)], "JUDGE", 0.0)
def f11():
    im = hall([cup, big], "JUDGE", 0.0); x, y, s = V.SOF; q = math.radians(-5); r = 322 * s; tip = M.S.to540((x + r * math.sin(q), y - r * math.cos(q)), HALL); return M.S.bubble(im, "Oops!", tip, "above", -26)
def f12(): return hall([cup, S(UP + REST, (-217, None), 323)], "JUDGE")
def f13(): return hall(DIPS(323))
T = (("0:00", "žaliuzės nuleistos, ji viena"), ("0:00.4", "tėkšt! Skirtingi lašai"), ("0:01", "repetuoja nekaltą veidą"), ("0:02", "papurto galvą, atsidūsta"), ("0:02.7", "vėl tėkšt, o už stiklo jau Dad"), ("0:03.5", "Dad žiūri į ją"), ("0:04.2", "ji čia jau seniai (0,5 s)"), ("0:04.7", "nusileidžia vokai"), ("0:05.5", "ji įkvepia, ruošiasi"), ("0:05.8", "Dad pakelia delną PIRMAS"), ("0:06.2", "ji padaro tą patį"), ("0:07", "patenkinta savimi"), ("0:07.5", "žaliuzės žemyn, vėl semia → 0:00"))
if __name__ == "__main__":
    N = list(map(int, os.environ.get("ONLY", " ".join(map(str, range(1, 14)))).split()))
    for i in N: cv2.imwrite("%s/%d.png" % (OUT, i), globals()["f%d" % i]())
    if len(N) == 13:
        from PIL import Image, ImageDraw, ImageFont
        w, h, g, C = 400, 711, 70, 5; B = Image.new("RGB", (C * (w + 10) + 10, 3 * (h + g) + 10), "white"); D = ImageDraw.Draw(B); F = lambda b, z: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf" % b, z)
        for i, (t, q) in enumerate(T): x, y = 10 + i % C * (w + 10), 8 + i // C * (h + g); D.text((x, y), "%d · %s" % (i + 1, t), "black", F("-Bold", 23)); D.text((x, y + 30), q, "black", F("", 20)); B.paste(Image.open("%s/%d.png" % (OUT, i + 1)).resize((w, h), Image.LANCZOS), (x, y + g - 8))
        B.save(OUT + "/lenta.png")
