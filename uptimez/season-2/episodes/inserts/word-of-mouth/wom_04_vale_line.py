"""The Official Photo, the painting piece, layout 4 (grill of 29 Dec): one unbroken line (down the red, along the foot of the picture, up the blue to the hair),
no crouch (the photo is cut where he reaches standing, TV and Vale stand lower), a clean scarf in one line, then tap, tap, tap ... tap."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cv2, numpy as np
import wom_04_vale_paint as P
T = P.T; D = 116; P.TY += D; P.Yp += D; P.TV = (60, 262, 817, 1330); LEFT, RIGHT = P.LEFT, P.RIGHT; st, band, mix, under, frame = P.st, P.band, P.mix, P.under, P.frame
YEL = (62, 208, 250)
_u = P.under
def under(n, ox, dy): return cv2.dilate(np.uint8(_u(n, ox, dy)), np.ones((61, 61), np.uint8)) > 0                    # the hand wipes the sleeve a little wider than itself
P.under = under
def pics():
    S0, RED, S1, S2 = P.pics(); z = S2[1215:1610, 675:865].astype(int); y = np.uint8((z[..., 2] > 170) & (z[..., 1] > 140) & (z[..., 0] < 130)); n, _, s, c = cv2.connectedComponentsWithStats(y)
    dots = sorted([(c[k][0] + 675, c[k][1] + 1215, s[k][4]) for k in range(1, n) if s[k][4] > 40], key=lambda d: d[1]); C = S2.copy(); y[:95] = 0; m = cv2.dilate(y, np.ones((9, 9), np.uint8)); C[1215:1610, 675:865] = cv2.inpaint(C[1215:1610, 675:865], m, 5, cv2.INPAINT_TELEA)
    return S0, RED, S1, C, S2, dots
SPOTS = [(760, 1350), (786, 1400), (762, 1450), (800, 1283)]                                # his three, and the one too many, on the collar
def dot(i, p, r=9): o = i.copy(); cv2.circle(o, (int(p[0] * 16), int(p[1] * 16)), int(r * 16), YEL, -1, cv2.LINE_AA, 4); return o
MARK = {}
def plan():
    S0, RED, S1, C, _, _ = pics(); L = []; R = RIGHT; e = lambda t: t * t * (3 - 2 * t); Z = P.F.Z
    def go(ns, ox, a, b, r=0, dy=0, hand=False, col=None, snd=False):
        o0, d0 = (L[-1][1], L[-1][2]) if L else (ox, dy); ns = list(ns)
        for i, n in enumerate(ns): t = e((i + 1) / len(ns)); L.append([n, o0 + (ox - o0) * t, d0 + (dy - d0) * t, a, b, r, hand, col, n if snd else None])
    def at(n, p): x, y = st(n, 0); return (p[0] - x) * Z, (p[1] - y) * Z                                   # where he stands for the tip of frame n to be on p
    go(range(107, 101, -1), LEFT + 22, S0, S1); MARK["red"] = len(L); go(range(101, 79, -1), LEFT + 22, S0, S1); go(range(80, 88), LEFT + 22, S0, S1)      # he looks, "Too red.", silence (30 Dec: a verdict first, the brush after it)
    go(range(9, 13), LEFT + 22, S0, S1); go(range(13, 22), LEFT - 25, S0, S1, 74); go([40, 41, 41, 42], LEFT - 25 - (st(42, 0)[0] - st(21, 0)[0]) * Z, S0, S1, 104)                   # down the red
    go([41, 40, 39, 38, 37, 36], LEFT + 12, S0, S1); go(range(169, 180, 2), LEFT + 40, S0, S1); go(range(180, 186), LEFT + 40, S0, S1); MARK["blue"] = len(L); go(range(182, 204), LEFT + 40, S0, S1); go(range(204, 212), LEFT + 40, S0, S1)      # steps back, looks, "Too blue.", silence
    go([36, 38, 40, 41, 42], LEFT - 25 - (st(42, 0)[0] - st(21, 0)[0]) * Z, S0, S1); go([42, 42, 43, 43, 43, 43, 44, 44, 44], R - 14, S0, S1, 82, hand=True)   # along the foot of the picture
    go(range(45, 54), R - 2, S0, S1, 76, hand=True); go([54, 55, 57, 59, 60, 61], R - 9, S1, S1)  # up the blue to the hair: "Too blue."
    go([31] * 18, R - 9, S1, S1); go([32, 33] + list(range(68, 82)), R, S1, S1); go(range(112, 128), R, S1, S1)   # STOP (Cain comes in from the left), the hand goes down, he sees his own scarf
    go(range(128, 149), 26, S1, C, 46, 8, col=T.TEAL, snd=True); go(range(149, 158), R - 58, S1, C, 46, 30, col=T.TEAL, snd=True)       # "Something forgettable.": round the neck
    go([36, 37, 37, 38, 38, 38, 39, 39, 39, 40, 40, 41, 41, 42, 42, 43], R - 45, S1, C, 58, 6, col=T.TEAL)                                # and down, slowly
    pic = [C];
    for p in SPOTS: pic.append(dot(pic[-1], p))
    go([42, 41, 40, 39], R, pic[0], pic[0], col=T.TEAL); go([38, 37, 36], R, pic[0], pic[0], col=T.YEL)
    for k, n, back in ((0, 38, 37), (1, 39, 38), (2, 41, 40)):
        x, y = at(n, SPOTS[k]); go([back, back, n], x, pic[k], pic[k], 0, y, col=T.YEL); go([n, n, n], x, pic[k + 1], pic[k + 1], 0, y, col=T.YEL); go([back, back], x + 34, pic[k + 1], pic[k + 1], 0, y - 6, col=T.YEL)   # tap
    q = pic[3]; go([39, 38, 37, 36], R, q, q, col=T.YEL); go(range(169, 180), R, q, q, col=T.YEL); go([179] * 9, R, q, q, col=T.YEL)      # steps back, thinks
    x, y = at(168, SPOTS[3]); go(range(178, 167, -1), x, q, q, 0, y, col=T.YEL); go([168] * 4, x, pic[4], pic[4], 0, y, col=T.YEL)       # ... tap
    go(range(169, 180), R, pic[4], pic[4], col=T.YEL); go(range(204, 217), R, pic[4], pic[4], col=T.YEL); return L
if __name__ == "__main__":
    import glob, subprocess, soundfile as sf
    L = plan(); V = P.states(L); print(len(L), round(len(L) / 24, 2), "hair at", round(next(i for i, l in enumerate(L) if l[0] == 31) / 24, 2))
    O = "/tmp/v54/all"; [os.remove(x) for x in glob.glob(O + "/*")]
    for i, (l, p) in enumerate(zip(L, V)): cv2.imwrite("%s/%04d.png" % (O, i), frame(l[0], p, l[1], l[2], l[7]), [cv2.IMWRITE_PNG_COMPRESSION, 1])
    a, r = sf.read("/tmp/v54/a48.wav"); w = np.zeros(len(L) * 2000); s = 0
    for i in range(1, len(L) + 1):
        if i == len(L) or L[i][8] is None or L[i - 1][8] is None or L[i][8] != L[i - 1][8] + 1:
            if L[s][8] is not None: x = a[(L[s][8] - 1) * 2000:(L[s][8] - 1 + i - s) * 2000].copy(); w[s * 2000:s * 2000 + len(x)] = x * np.minimum(1, np.minimum(np.arange(len(x)), np.arange(len(x))[::-1]) / 400.)
            s = i
    sf.write("/tmp/v54/cut.wav", w, r); subprocess.run('ffmpeg -v error -y -framerate 24 -i %s/%%04d.png -i /tmp/v54/cut.wav -vf scale=720:-2 -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a aac /tmp/v54/new.mp4' % O, shell=True, check=True)
