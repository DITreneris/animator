"""Vote for Cain v4, the board (23 Dec 16:36): Tomas's six drawings in order; the kiss lights the fire.   RW=/tmp/rw E02_CUT=... python3 wom_cain_board_v4.py -> board/cain_v4/*.png"""
import os, math, cv2, numpy as np
import wom_cain_ad_v3 as A
V = A.V; G = lambda n: cv2.imread(os.path.join(V.H, "gemini_cain", "43_%s.jpg" % n)); O = os.path.join(V.H, "board", "cain_v4"); os.makedirs(O, exist_ok=True); INK = A.INK
HOLD, SAD, KISS, RALLY = G("a_holding"), G("b_empty_sad"), G("d_kiss"), G("e_rally")


def wide(im, cx=1395., w=1600.):
    return A.panel(im, cx, w)


def heart_rgba():
    k, s = KISS[325:455, 1195:1325], SAD[325:455, 1195:1325]; m = (np.abs(k.astype(int) - s).max(2) > 26).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); n, l, st, _ = cv2.connectedComponentsWithStats(m); m = (l == 1 + int(np.argmax(st[1:, 4]))).astype(np.uint8) * 255; return np.dstack([k, cv2.GaussianBlur(m, (0, 0), .8)])


def flying():
    """the heart has passed the candle: it burns, and it is about to land in his hair."""
    im = KISS.copy(); im[300:470, 1080:1330] = SAD[300:470, 1080:1330]; im = V.ink(im, lambda c: ([V.flame(c, x, y, h, i * 3, 10) for i, (x, y, h) in enumerate(((1520, 330, 150), (1482, 345, 95), (1556, 345, 95)))], [V.ell(c, 1545 - 14 * j, 800 - 105 * j, 7, 7, (1, .62, .15, .9)) for j in range(1, 4)]))
    h = heart_rgba().astype(np.float32); y, x = 290, 1455; a = h[..., 3:] / 255; im[y:y + 130, x:x + 130] = im[y:y + 130, x:x + 130] * (1 - a) + h[..., :3] * a; return im


def paper():
    """our own front page: no real paper, no nonsense letters."""
    o = np.full((1920, 1080, 3), (52, 74, 104), np.uint8)

    def fn(c):
        c.translate(540, 940); c.rotate(-.035); c.translate(-540, -940); c.rectangle(74, 190, 960, 1540); c.set_source_rgba(0, 0, 0, .30); c.fill(); c.rectangle(56, 170, 960, 1540); c.set_source_rgb(.955, .935, .885); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
        A.text(c, "THE MORNING PAPER", 536, 286, 72, INK, face="DejaVu Serif"); c.set_source_rgb(*INK)
        for y, h in ((322, 5), (333, 2)):
            c.rectangle(100, y, 872, h); c.fill()
        A.text(c, "HE SAID YES.", 536, 500, 158, INK); A.text(c, "To everyone.", 536, 578, 54, INK, face="DejaVu Serif")
        for q in range(3):
            for r in range(13):
                c.rectangle(100 + 300 * q, 1420 + 20 * r, 268 - (70 if r == 12 else 0), 7); c.set_source_rgb(.62, .60, .57); c.fill()
    im = A.ink(o, fn); ph = RALLY[95:1235, 660:1960]; g = cv2.cvtColor(ph, cv2.COLOR_BGR2GRAY)[..., None]; ph = np.clip(ph * .55 + g * .45 + 14, 0, 255).astype(np.uint8); w, h = 872, int(872 * 1140 / 1300); ph = cv2.resize(ph, (w, h), interpolation=cv2.INTER_AREA); a = -.035; ca, sa = math.cos(a), math.sin(a); M = np.float32([[ca, -sa, 540 + ca * (100 - 540) - sa * (620 - 940)], [sa, ca, 940 + sa * (100 - 540) + ca * (620 - 940)]]); m = cv2.warpAffine(np.full((h, w), 255, np.uint8), M, (1080, 1920), flags=cv2.INTER_LINEAR)[..., None] / 255.; return (im * (1 - m) + cv2.warpAffine(ph, M, (1080, 1920), flags=cv2.INTER_LINEAR) * m).astype(np.uint8)


if __name__ == "__main__":
    V.plan(); T = V.T; ex = lambda f: A.frame(f)
    S = [("1", A.strap(wide(HOLD), "And his lovely wife, Suzan.")), ("2", A.strap(wide(SAD), "Mike listens to both sides.")), ("3", wide(RALLY, 1330, 1520)), ("4", paper()), ("5", A.strap(V.crop(SAD, 470, 90, 760), "He says yes to everyone.")), ("6", wide(KISS)), ("7", wide(flying())), ("8", ex(T["4"][2] + 45)), ("9", ex(T["5"][0] + 32)), ("10", ex(T["6b"][2] + 6))]; P = []
    for n, i in S:
        cv2.imwrite(os.path.join(O, n + ".png"), i); t = cv2.copyMakeBorder(cv2.resize(i, (400, 711), interpolation=cv2.INTER_AREA), 54, 10, 8, 8, cv2.BORDER_CONSTANT, value=(255, 255, 255)); cv2.putText(t, n, (12, 42), 0, 1.2, (20, 20, 20), 3, cv2.LINE_AA); P.append(t)
    cv2.imwrite("/tmp/Vote_for_Cain_v4_lenta.png", np.vstack([np.hstack(P[:5]), np.hstack(P[5:])]))
