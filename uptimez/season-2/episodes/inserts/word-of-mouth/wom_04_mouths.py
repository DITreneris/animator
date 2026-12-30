"""The Official Photo: a mouth for every sound (30 Dec 09:32: "burnas visas reikia sutvarkyti"). SAY: one letter per film frame of each line, written from the phoneme times (wom_04_phones.py) and the sound itself (hiss = s, t; hum = m, b, n).
M lips shut (m b p)  F f v  T teeth (t d s z n)  S sh  L l th  H k g ng h  R r er w  O oo  A ah  E eh  I ee  X uh ih  . rest
LIB: which frame of the character's own clip has that mouth. Only the mouth is taken, laid on the skin of the film's frame by the nose."""
import cv2, numpy as np
SAY = dict(
    ruby_pol="LXTTMMAAALLTTXXSSXHHTTTRRHHLXMAAETIII.",
    ruby_who="HXXTTEAAEEIMMM..AAAFFTRRXMMREEIIHH.",
    cain_notme="LAAAATTTTTAAAATMMIIIIX....",
    cain_clear="HHLIIRMAAETTEEIMMMFFAEILL....",
    vale_ok="OOOOOOXHHHEEEEEIIIIXX...",
    vale_red="TTOOOOOORREEEETTTT.....",
    vale_blue="TTOOOOMMLLOOOOOOOX....",
    cain_hair="TTTTAAATTLXXHHEAAAERRX.....",
    vale_forget="TTEEMMMLXXHHHHFFRRHHEEETXXMXLLLL....",
    vale_nice="TTAAEIITTOORXXXXHHHH.....",
    cain_real="XXXXTTTTRRRRIIIIIEEEXL....",
    ruby_name="HXXTTTEAEIMMXXXXTTTT.",
    ruby_vale="MXXTTTRRRFFEAAEEIILL.",
    vale_obv="AAAMMFFIIXXXTTLLIIIII.....")
LIB = dict(
    smug={".": 57, "M": 57, "F": 54, "T": 79, "S": 80, "L": 71, "H": 77, "R": 50, "O": 51, "A": 63, "E": 61, "I": 47, "X": 76},
    wide={".": 105, "M": 105, "F": 102, "T": 93, "S": 99, "L": 98, "H": 103, "R": 100, "O": 100, "A": 95, "E": 97, "I": 93, "X": 98},
    vale={".": 170, "M": 54, "F": 56, "T": 25, "S": 25, "L": 56, "H": 144, "R": 13, "O": 15, "A": 22, "E": 136, "I": 126, "X": 138},
    panic={".": 75, "M": 1075, "F": 74, "T": 75, "S": 75, "L": 69, "H": 66, "R": 72, "O": 72, "A": 49, "E": 57, "I": 73, "X": 64})
RUN = dict(                                                                                          # a held sound opens, holds and closes through his own drawings; the last one stays
    smug=dict(A=(62, 63, 68, 62), E=(61, 62, 71), X=(76, 77, 80), T=(79, 78, 47), I=(47, 72, 54), H=(77, 76), L=(71, 70), R=(50, 53)),
    wide=dict(A=(97, 95, 97, 98), E=(97, 96, 98), X=(98, 103), T=(93, 92, 93), I=(93, 98), R=(100, 101, 99), H=(103, 98), L=(98, 102)),
    vale=dict(O=(12, 14, 15, 15, 13, 12, 144), T=(25, 11, 133, 139), E=(22, 24, 136, 138), A=(22, 20, 24), X=(138, 139, 145, 138), H=(144, 139, 145, 139), I=(126, 133, 138, 139, 145), R=(13, 12), L=(56, 57), F=(56, 145)),
    panic=dict(T=(75, 73, 76, 74, 75), A=(57, 49, 47, 55), I=(73, 71, 73, 74), E=(57, 60, 65), H=(66, 69), X=(64, 69, 72), R=(72, 70), L=(69, 66), F=(74, 72)))
def shapes(st, name, n):
    """the clip frame of the mouth, one per film frame of the line."""
    o = []; k = 0; s = spell(name, n)
    for j, c in enumerate(s): k = k + 1 if j and s[j - 1] == c else 0; r = RUN[st].get(c, (LIB[st][c],)); o.append(r[min(k, len(r) - 1)])
    return o
SETS = dict(pol="smug", name="smug", who="wide", vale="wide")
def spell(name, n):
    """letters for n film frames; a line shorter or longer than its table ends at rest."""
    s = SAY[name]; return (s + "." * n)[:n]
def off(g, t, x, y, wx=60, wy=40): h, w = t.shape; q = cv2.minMaxLoc(cv2.matchTemplate(g[y - wy:y + h + wy, x - wx:x + w + wx], t, cv2.TM_CCOEFF_NORMED))[3]; return q[0] - wx, q[1] - wy
RUB = "wom_zoe/ruby_clip/%03d.jpg"; _r = {}; NOSE = dict(smug=(63, 300, 290, 60, 60), wide=(101, 326, 279, 60, 60)); MID = dict(smug=(341, 408, 88, 57), wide=(354, 399, 90, 62))
def _roff(n, st):
    if (n, st) not in _r: r, x, y, w, h = NOSE[st]; g = lambda k: cv2.imread(RUB % k, 0); _r[n, st] = off(g(n), g(r)[y:y + h, x:x + w], x, y)
    return _r[n, st]
def hush(n):
    """frame n of her clip with her lips shut, for every frame in which she says nothing."""
    n = 90 if n == 89 else n; return n if n in (*range(55, 60), 65, 66, 83, 84, *range(104, 109)) else n * 1000 + (104 if n > 88 else 84)
def ruby(n):
    """n < 1000: her clip; 1000 * n + m: frame n with the mouth of frame m."""
    if n < 1000: return cv2.imread(RUB % n)
    n, m = divmod(n, 1000); st = "wide" if m > 85 and n > 85 else "smug"; f = cv2.imread(RUB % n).astype(np.float32); a, b = _roff(n, st), _roff(m, st); g = cv2.warpAffine(cv2.imread(RUB % m), np.float32([[1, 0, a[0] - b[0]], [0, 1, a[1] - b[1]]]), (f.shape[1], f.shape[0]), borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    w = np.zeros(f.shape[:2], np.float32); cv2.ellipse(w, (MID[st][0] + a[0], MID[st][1] + a[1]), MID[st][2:], -10 if st == "smug" else 0, 0, 360, 1, -1); w = cv2.GaussianBlur(w, (0, 0), 4)[..., None]; return np.uint8((f * (1 - w) + g * w).clip(0, 255))
def cain_shut(c, n=75):
    """clip 54c frame n (jaw up, teeth together) with the shut lips of clip 54d frame 18, the same worried face."""
    d = cv2.imread("/tmp/v54d/f/0018.png"); s = cv2.warpAffine(d, np.float32([[1, 0, -40], [0, 1, 394]]), (720, 1280)).astype(np.float32); w = np.zeros((1280, 720), np.float32); cv2.ellipse(w, (468, 746), (66, 28), 0, 0, 360, 1, -1); w = cv2.GaussianBlur(w, (0, 0), 2.5)[..., None]; o = c.copy(); o[..., :3] = c[..., :3] * (1 - w) + s * w; return o        # by the tip of the nose
REAL = [139, 140, 141, 141, 142, 142, 143, 143, 144157, 145157, 146157, 148157, 163143, 164143, 165143, 164143, 163143, 154, 153, 152, 158, 161]      # "It's REAL!": his own turn of the head; r, ee: the clip's own were a knot of lines
EYE = {143: (-35, -6), 144: (-31, -9), 145: (-23, -8), 146: (-16, -6), 147: (-11, -5), 148: (-7, -4), 157: (-2, -1), 163: (-2, -1), 164: (-2, -1), 165: (-2, -1)}
def angry(cut, n):
    """1000 * b + m: frame b of the offended Cain with the mouth of frame m, laid by his eyes."""
    b, m = divmod(n, 1000); c, s = cut(b), cut(m); a, d = EYE[b], EYE[m]; g = cv2.warpAffine(s, np.float32([[1, 0, a[0] - d[0]], [0, 1, a[1] - d[1]]]), (720, 1280)); r = (56, 37) if m == 157 else (62, 38); w = np.zeros((1280, 720), np.float32); cv2.ellipse(w, (424 + a[0], 689 + a[1]), r, -8, 0, 360, 1, -1); w = cv2.GaussianBlur(w, (0, 0), 2.5)[..., None]; o = c.copy(); o[..., :3] = c[..., :3] * (1 - w) + g[..., :3] * w; return o
