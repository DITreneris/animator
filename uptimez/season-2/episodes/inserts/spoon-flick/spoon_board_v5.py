"""The spoon flick, stills v5 (Tomas 28 Dec 07:50): the lines ("ok") and Sofía's memory of E03, where she has already done it to Ruby. The memory is E03's own three pictures (memory/), inside a cloud's edge.
  SOFIA_LIB3=<library_v3> python3 spoon_board_v5.py <out dir>"""
import os, sys; OUT = sys.argv[1]
import spoon_board_v4 as Q, cv2, numpy as np, math
from spoon_board_v4 import A, V, M, H, IN, P, drops, cup, NEAR, WIDE, CLOSE, DUO, EYE
HERE = os.path.dirname(os.path.abspath(__file__)); SP = M.S.speech
def warp(f, x, y, w):
    a = cv2.imread("%s/memory/%s.png" % (HERE, f)); s = a.shape[1] / 1080.; x, y, w = x * s, y * s, w * s; z = 1080 / w; return cv2.warpAffine(a, np.float32([[z, 0, -x * z], [0, z, -y * z]]), (1080, 1920), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
def cloud(im):
    """a thought: the picture inside a scalloped white edge"""
    m = np.zeros((1920, 1080), np.uint8); cv2.rectangle(m, (92, 110), (988, 1810), 255, -1)
    for (x0, y0), (x1, y1), n in (((92, 110), (988, 110), 6), ((988, 110), (988, 1810), 10), ((988, 1810), (92, 1810), 6), ((92, 1810), (92, 110), 10)):
        for i in range(n): u = (i + .5) / n; cv2.circle(m, (round(x0 + (x1 - x0) * u), round(y0 + (y1 - y0) * u)), 88 if i % 2 else 76, 255, -1, cv2.LINE_AA)
    e = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))); m, e = m[..., None] / 255., e[..., None] / 255.; paper, ink = np.array((250, 250, 252.)), np.array((28, 30, 36.)); return ((im * m + ink * (1 - m)) * e + paper * (1 - e)).clip(0, 255).astype(np.uint8)
def her(im, cam, line, dx=0): return V.says(im, cam, line, dx)
def dad(im, line): return M.side(im, line, M.S.to540((694, 231), DUO), *(int(v) for v in M.S.to540((688, 203), DUO)))
FR = [("0:00", "šaukštelis puodelyje", lambda: H(IN(1), cam=NEAR)), ("0:00.15", "užsimoja", lambda: H([cup, P(5)], cam=NEAR)), ("0:00.3", "TĖKŠT", lambda: H([cup, P(7), drops], cam=NEAR)),
      ("0:00.7", "vaidina", lambda: V_says(13, "Oops! Your dress!")),
      ("0:01.9", "PRISIMENA E03: šaukštelis", lambda: cloud(warp("1_spoon", 20, 225, 760))), ("0:02.3", "vynas ant Ruby", lambda: cloud(warp("2_splash", 0, -60, 1080))), ("0:02.7", "pavyko, bet...", lambda: cloud(warp("3_after", 0, 200, 960))),
      ("0:03.2", "papurto galvą", lambda: H([cup, P(20)], cam=CLOSE)), ("0:03.7", "nepatenkinta savimi", lambda: V_says(18, "Too fake. Again.")), ("0:04.7", "tėkšt, už stiklo jau Dad", lambda: H([cup, P(7), drops], "ON", WIDE)),
      ("0:05.3", "Dad pažiūri žemyn", lambda: M.shot4a("TO")), ("0:05.8", "PLIUKT: ji čia jau seniai", lambda: V.eyeline(V.room(EYE, [A.flood, cup, P(10)]))), ("0:06.4", "nusileidžia vokai", lambda: M.shot4a("JUDGE")),
      ("0:07.0", "ji įkvepia", lambda: H([cup, P(25)], "JUDGE", DUO)), ("0:07.4", "Dad pasako PIRMAS", lambda: dad(H([cup, P(25)], "TWIN", DUO), "I'm so sorry.")), ("0:08.3", "ji suvaidina tą patį", lambda: her(H([cup, P(28)], "TWIN", DUO), DUO, "I'm so sorry!", -78)),
      ("0:09.2", "patenkinta. Dad akmeninis", lambda: her(H([cup, P(30)], "JUDGE", DUO), DUO, "Perfect.", -74)), ("0:09.9", "žaliuzės žemyn", lambda: H([cup, P(31)], None, DUO)), ("0:10.3", "vėl semia = pirmas kadras", lambda: H(IN(1), cam=NEAR))]
def V_says(n, line): return her(H([cup, P(n)], cam=CLOSE), CLOSE, line)
if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True); L = len(FR); N = list(map(int, os.environ.get("ONLY", " ".join(map(str, range(1, L + 1)))).split()))
    for i in N: cv2.imwrite("%s/%d.png" % (OUT, i), FR[i - 1][2]())
    if len(N) == L:
        from PIL import Image, ImageDraw, ImageFont
        w, h, g, C = 400, 711, 70, 5; R = -(-L // C); S = Image.new("RGB", (C * (w + 10) + 10, R * (h + g) + 10), "white"); D = ImageDraw.Draw(S); F = lambda b, z: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf" % b, z)
        for i, (t, q, _) in enumerate(FR): x, y = 10 + i % C * (w + 10), 8 + i // C * (h + g); D.text((x, y), "%d · %s" % (i + 1, t), "black", F("-Bold", 23)); D.text((x, y + 30), q, "black", F("", 20)); S.paste(Image.open("%s/%d.png" % (OUT, i + 1)).resize((w, h), Image.LANCZOS), (x, y + g - 8))
        S.save(OUT + "/lenta.png")
