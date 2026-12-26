"""Be My Guest: Father counts his money while the receipt grows (24 Dec 14:02, Tomas: "A pinigai ir cekis"). His counting cells (bloopers/dad_money/sheet_v1.jpg, season 2's constant Dad gag) at the table of this film. Four stills.
    RW=/tmp/rw E02_CUT=... python3 wom_guest_board_v4.py -> /tmp/Be_My_Guest_tevo_pinigai.png"""
import os, sys, math; ARGS = sys.argv[1:]; sys.argv = sys.argv[:1]
import cv2, numpy as np, wom_guest_board_v3 as Q
G, S, E, B3, C0, INK, paint, W, HH, V = Q.G, Q.S, Q.E, Q.B3, Q.C0, Q.INK, Q.paint, Q.W, Q.HH, Q.V
UZ = os.path.abspath(os.path.join(Q.G.H, "..", "..", "..", "..")); MS = cv2.imread(os.path.join(UZ, "bloopers", "dad_money", "sheet_v1.jpg")); FA = G._fa; EDGE, K, CX = 1746, 1.60, 540
OUT, BACK = (0, 1, 2, 3, 4), (8, 9, 10, 11)                         # a note goes out; the empty hand comes back
# the same wall without him: every column is one plank all the way down; the light falls off as painted at the edge
wall = np.repeat(FA[60:200].mean(0, keepdims=True), EDGE - 4, 0); fall = FA[:EDGE - 4, 10:60].mean((1, 2)); fall = cv2.GaussianBlur((fall / fall[60:200].mean()).astype(np.float32).reshape(-1, 1), (1, 0), 0, sigmaY=30) if 0 else (fall / fall[60:200].mean()).reshape(-1, 1); EMPTY = FA.copy(); EMPTY[:EDGE - 4] = np.clip(wall * fall[:, :, None], 0, 255); EMPTY[EDGE - 4:EDGE + 60, 200:880] = FA[EDGE - 4:EDGE + 60, 60:61]


def cell(i):
    c = MS[i // 4 * 512 + 3:i // 4 * 512 + 509, i % 4 * 512 + 3:i % 4 * 512 + 509]; g = c.astype(np.float32); m = np.minimum(g[..., 0], g[..., 2]) - g[..., 1]; a = 1 - np.clip((m - 45) / 130, 0, 1); f = np.clip(np.clip(g - (1 - a[..., None]) * np.float32([255, 0, 255]), 0, 255) / np.maximum(a, .05)[..., None], 0, 255).astype(np.uint8)
    h = cv2.cvtColor(f, cv2.COLOR_BGR2HSV); r = ((h[..., 0] < 8) | (h[..., 0] > 174)) & (h[..., 1] > 190) & (h[..., 2] > 175); r[:400] = False; r = cv2.dilate(r.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0; h[r, 0] = 22; h[r, 1] = 190; v = h[..., 2].astype(int); v[r] = np.clip(v[r] + 25, 0, 235); h[..., 2] = v; g2 = cv2.cvtColor(h, cv2.COLOR_HSV2BGR); f[r] = g2[r]; return f, a                       # his ring is gold in this room


PT = lambda x, y: (CX + (x - 257) * K, EDGE + 8 - (506 - y) * K)
_c = {}
def counting(i, brow=0):
    if (i, brow) not in _c:
        f, a = cell(i); M = np.float32([[K, 0, PT(0, 0)[0]], [0, K, PT(0, 0)[1]]]); f = cv2.warpAffine(f, M, (W, HH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); a = cv2.warpAffine(a.astype(np.float32), M, (W, HH)); a[EDGE + 6:] = 0
        if brow:
            x0, y0 = [int(v) for v in PT(260, 130)]; x1, y1 = [int(v) for v in PT(346, 156)]; r = f[y0:y1, x0:x1].copy(); sk = np.median(f[y0 - 14:y0 - 6, x0:x1].reshape(-1, 3), 0); m = np.abs(r.astype(int) - sk).sum(2) > 26; m = cv2.dilate(m.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0; f[y0:y1, x0:x1][m] = sk; yy, xx = np.nonzero(m); f[yy + y0 - brow, xx + x0] = r[yy, xx]
        o = EMPTY * (1 - a[..., None]) + f * a[..., None]; o = np.clip(o, 0, 255).astype(np.uint8); o[EDGE + 6:] = EMPTY[EDGE + 6:]; _c[(i, brow)] = o
    return _c[(i, brow)]


MOUTH = PT(257, 235)
def money(i, words, u=1., code=None, text=None, key=("A", 13200, 0), brow=0):
    im = counting(i, brow)
    if code: sk = np.median(im[int(MOUTH[1]) + 26:int(MOUTH[1]) + 40, 500:580].reshape(-1, 3), 0); im = G.LO(im, MOUTH[0], MOUTH[1], 104, 40, 2.4, code, sk, None, .8)
    keep, lap, S.LAP, S.FA, B3.bill = S.FA, S.LAP, None, im, lambda c, *a: Q.receipt(c, words, 12, u)
    try: o = E.room("none", None, None, G.tv(*key), Q.FAR)
    finally: S.FA = keep; S.LAP = lap; B3.bill = Q._bill
    z = W / Q.FAR[2]; D = S.B4.DROP; t = lambda x, y: ((x - Q.FAR[0]) * z / 2, (y - D - Q.FAR[1]) * z / 2); return C0.bubble("mon" + text, o, text, t(CX, PT(0, 175)[1]) + (100 * z,), t(*MOUTH), t(CX, PT(0, 268)[1])) if text else o


def stack(c, x0, y, n=6, w=150, k=1.2):
    """the club report's own banded stack (follow-the-money/club/ftm_club_stack_v1.py, his yes 24 Dec)."""
    O, L, D, B, th, dp = (.16, .10, .10), (.70, .78, .56), (.45, .62, .44), (.93, .86, .62), 11, 26; c.save(); c.translate(x0, y); c.scale(k, k); c.set_line_width(3.5); st = lambda q: (c.set_source_rgb(*q), c.fill_preserve(), c.set_source_rgb(*O), c.stroke())
    for i in range(n): t = -(i + 1) * th; c.move_to(0, t); c.line_to(w, t); c.line_to(w + 18, t - dp); c.line_to(18, t - dp); c.close_path(); st(L); c.rectangle(0, t, w, th); st(D)
    t = -n * th; q = w * .42; c.rectangle(q, t, 26, n * th); st(B); c.move_to(q, t); c.line_to(q + 26, t); c.line_to(q + 44, t - dp); c.line_to(q + 18, t - dp); c.close_path(); st(B); c.restore()


_st = []
def last(code="C", text="How much for silence?", eyes=0):
    keep = S.FA, G._fa
    if not _st: _st.append(paint(FA, lambda c: stack(c, 112, EDGE + 30, 6, 128, 1.1)))
    S.FA = G._fa = _st[0]
    try: return Q.father(["ANOTHER", "THING"], near=True, text=text, code=code, total="$13,500", eyes=eyes)
    finally: S.FA, G._fa = keep


if __name__ == "__main__":
    WD = ["MY", "DAD", "AND", "ANOTHER", "THING"]
    P = [("1. „What am I paying for?“", "Skaičiuoja, akys nuleistos.", money(1, WD[:2], code="O", text="What am I paying for?")), ("2. „And…“", "Žodis: banknotas ir langelis.", S.tvline(money(3, WD[:3], .7, key=("A", 13300, 1)), "And another thing!")), ("3. „…another thing!“", "Ranka sustoja, antakis kyla.", S.tvline(money(4, WD, key=("E", 13500, 0), brow=26), "And another thing!")), ("4. „How much for silence?“", "Pinigai padėti, suma ir telefonas.", last())]
    Q.sheet(P, "/tmp/Be_My_Guest_tevo_pinigai.png", 4, 500); print([(k, [round(v) for v in b[1]]) for k, b in C0.BUB.items() if k.startswith("mon")])
