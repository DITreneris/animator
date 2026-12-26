"""Word of Mouth "A star for you": three covers (Tomas 24 Dec 08:30 "/cover"), each its own emotion / conflict / object. Drawn from the film's figures and its own prop, no film frame.
  A "A STAR FOR YOU."  smug: he offers her, and the film shows how tired she is; the strip of film
  B "JUST SMILE."      the same woman twice: on the screen and in the piece that was cut out
  C "WHO?"             Ruby has no idea, he enjoys it; the phones
    RW=/tmp/rw E02_CUT=... python3 cover_star_v1.py -> covers/cover_star_{A,B,C}_v1.png + the checks"""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.argv = sys.argv[:1]; sys.path.insert(0, H)
import cv2, numpy as np, subprocess
import cover_wom00_v2 as CV, wom_star_board_v5 as K
F, HC, C, S = CV.F, CV.HC, K.C, K.S; W, HH, OUT, INK = 1080, 1920, CV.OUT, K.INK; HC.OUT = OUT
B = "/tmp/rw/star_bust.png"
if not os.path.exists(B):                                           # her tired bust; its module must load alone
    subprocess.run([sys.executable, "-c", "import sys, cv2; sys.argv = ['x']; sys.path.insert(0, %r); import wom_cain_ad_v7 as Y; cv2.imwrite(%r, Y.BUST0['_'])" % (H, B)], check=True, cwd=H)
BUST = cv2.imread(B, -1)


def still(fw, bg=((190, 80, 30), (35, 32, 216))):
    """one frame of the film: her bust on the campaign's two colours."""
    q = np.empty((fw, fw, 3), np.uint8); q[:, :fw // 2] = bg[0]; q[:, fw // 2:] = bg[1]; k = fw * 1.02 / BUST.shape[1]; r = cv2.resize(BUST, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC); y0 = int(fw * .05); h = min(fw - y0, r.shape[0]); x = (fw - r.shape[1]) // 2; r = r[:h]; sx = max(0, -x); r = r[:, sx:sx + fw]; x = max(0, x); a = r[..., 3:] / 255.; q[y0:y0 + h, x:x + r.shape[1]] = (q[y0:y0 + h, x:x + r.shape[1]] * (1 - a) + r[..., :3] * a).astype(np.uint8); return q


def strip(im, cx, cy, fw, n, deg, curl=30, frame=None, torn=True):
    """the piece he cut out: n frames, the holes, a torn edge on each side, a shadow; frame: the yellow corners on that one."""
    e, g = int(fw * .19), int(fw * .035); w, h = n * fw + 40, fw + 2 * e; q = np.zeros((h, w, 4), np.uint8); q[...] = (34, 26, 30, 255); f = still(fw - 2 * g)
    for i in range(n):
        x = 20 + i * fw + g; q[e + g:e + g + f.shape[0], x:x + f.shape[1], :3] = f
        if i == frame:
            L, t = int(fw * .20), max(8, fw // 26); x0, y0, x1, y1 = x + 4, e + g + 4, x + f.shape[1] - 5, e + g + f.shape[0] - 5
            for a, b, sx, sy in ((x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)):
                cv2.rectangle(q, (a, b), (a + sx * L, b + sy * t), (60, 215, 255, 255), -1); cv2.rectangle(q, (a, b), (a + sx * t, b + sy * L), (60, 215, 255, 255), -1)
    p = fw / 5.; hw, hh = int(p * .52), int(e * .46)
    for i in range(int(w / p)):
        for y in (int(e * .27), h - int(e * .27) - hh):
            cv2.rectangle(q, (int(i * p + p * .24), y), (int(i * p + p * .24) + hw, y + hh), (225, 236, 242, 255), -1, cv2.LINE_AA)
    if torn:
        z = (10 + 20 * np.abs((np.arange(h) / (fw * .09)) % 2 - 1)).astype(int)
        for y in range(h):
            q[y, :z[y], 3] = 0; q[y, w - z[y]:, 3] = 0
    m = cv2.copyMakeBorder(q, 80, 80, 20, 20, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0)); yy, xx = np.mgrid[0:m.shape[0], 0:m.shape[1]].astype(np.float32); m = cv2.remap(m, xx, yy + curl * np.sin(2 * np.pi * xx / m.shape[1]), cv2.INTER_CUBIC, borderValue=(0, 0, 0, 0))
    M = cv2.getRotationMatrix2D((m.shape[1] / 2, m.shape[0] / 2), deg, 1); M[0, 2] += cx - m.shape[1] / 2; M[1, 2] += cy - m.shape[0] / 2; c = cv2.warpAffine(m[..., :3], M, (W, HH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); a = cv2.warpAffine(m[..., 3], M, (W, HH), flags=cv2.INTER_AREA) / 255.; ol = cv2.GaussianBlur(cv2.dilate((a > .5).astype(np.uint8), cv2.getStructuringElement(2, (15, 15))).astype(np.float32), (0, 0), .9); sh = cv2.GaussianBlur(np.roll(ol, (26, 14), (0, 1)), (0, 0), 14) * .38
    o = im * (1 - sh[..., None]); o = o * (1 - ol[..., None]) + np.float32([v * 255 for v in INK[::-1]]) * ol[..., None]; return (o * (1 - a[..., None]) + c * a[..., None]).astype(np.uint8)


def vale(im, z, at, smk=3, phone=True):
    return CV.put(im, C.PH.patch(C.PH.body if phone else F.flat[0], C.SMIRK[smk], (440, 384, 592, 466)) if phone else C.SMIRK[smk], z, 512, 330, at)


def tv(im, x, y, w, h, scr):
    def fn(c):
        c.set_source_rgba(0, 0, 0, .25); c.rectangle(x - 6, y + 4, w + 34, h + 36); c.fill(); c.set_source_rgb(.09, .09, .11); c.rectangle(x - 18, y - 18, w + 36, h + 36); c.fill()
    im = CV.ink(im, fn); im[y:y + h, x:x + w] = scr; return im


WARM = (120, 176, 206)
def a():
    """him behind his own desk, the smirk in the clear, the strip in front of the desk."""
    im = CV.plain(WARM); z, y0 = 1.42, 962; T = C.PH.T; im = vale(im, z, (540, y0)); d = int(round(y0 + (T - 330) * z)); k = z / F.K; desk = cv2.warpAffine(F.base, np.float32([[k, 0, 540 - k * 430], [0, k, d - k * F.E]]), (W, HH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); im[d:] = desk[d:];
    im = strip(im, 540, 1462, 408, 3, -4, 22, 1); return HC.title(HC.title(im, "A STAR", size=218, y=404), "FOR YOU.", size=196, y=596)


def b():
    im = CV.plain(WARM); s = S.hold(S.F1 if hasattr(S, "F1") else S.AT["1"][1] - 1)[96:556, 300:1020]; im = tv(im, 90, 560, 900, 575, cv2.resize(s, (900, 575), interpolation=cv2.INTER_CUBIC)); im = strip(im, 540, 1420, 400, 3, 8, 24); return HC.title(im, "JUST SMILE.", size=184, y=430)


def c():
    im = CV.plain((92, 104, 214)); im = CV.put(im, CV.ruby_cut("base_O"), 1.16, 480, 400, (430, 905)); im = vale(im, 1.30, (640, 1420)); return HC.title(im, "WHO?", size=290, y=462)


if __name__ == "__main__":
    for n, f in (("A", a), ("B", b), ("C", c)):
        im = f(); cv2.imwrite("%s/cover_star_%s_v1.png" % (OUT, n), im); HC.checks("star_%s_v1" % n, im)
    q = [cv2.imread("%s/cover_star_%s_v1.png" % (OUT, n)) for n in "ABC"]; cv2.imwrite("/tmp/rv/cs.png", np.hstack([cv2.resize(i, (540, 960), interpolation=cv2.INTER_AREA) for i in q] + [np.vstack([cv2.resize(i, (120, 213), interpolation=cv2.INTER_AREA) for i in q] + [np.full((321, 120, 3), 255, np.uint8)])]))
