"""Ruby, reusable Runway shot: three start frames to pick from, all from her own library art (Tomas, 24 Dec 19:19).   RW=/tmp/rw python3 runway_ruby/keys_v1.py -> /tmp/Ruby_Runway_kadrai.png"""
import os, sys, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(H)); import ruby_lipstick as RL
def key(im, x, y, w): return cv2.resize(im[y:y + w * 16 // 9, x:x + w], (1080, 1920), interpolation=cv2.INTER_LANCZOS4)


def mend(k, src):
    """the joins of the two library poses redrawn, for Runway copies what it is given. Coordinates: from (280, 820) of the A frame."""
    o = k[820:1420, 280:1000]; q = src[820:1420, 280:1000]; m = np.zeros(o.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32([(372, 66), (470, 66), (470, 200), (420, 330), (330, 500), (300, 470), (372, 220)])], 255); a = cv2.GaussianBlur(m, (0, 0), .8)[..., None] / 255.; o[:] = (o * (1 - a) + q * a).astype(np.uint8)
    skin = tuple(int(v) for v in np.median(o[200:260, 290:330].reshape(-1, 3), 0)); cream = tuple(int(v) for v in np.median(o[200:260, 60:110].reshape(-1, 3), 0)); wall = tuple(int(v) for v in np.median(o[52:64, 110:180].reshape(-1, 3), 0)); ink = (18, 28, 42); P = lambda c, *p: cv2.fillPoly(o, [np.int32(p)], c, cv2.LINE_AA); L = lambda w, *p: cv2.polylines(o, [np.int32(np.float32(p) * 16)], False, ink, w, cv2.LINE_AA, 4)
    P(skin, (219, 100), (272, 150), (266, 190), (241, 168)); P(skin, (340, 176), (383, 96), (383, 165), (352, 200))
    P(wall, (82, 60), (128, 60), (128, 80), (82, 94)); P(cream, (82, 96), (128, 84), (128, 112), (82, 112)); L(13, (60, 98), (92, 93), (118, 81), (150, 76)); return k


a = RL.lipstick(); b = RL.R16; A_ = mend(key(a, 36, 0, 810), key(b, 36, 0, 810)); K = {"A": A_, "B": key(b, 10, 0, 810), "C": cv2.resize(A_[24:24 + 1451, 98:98 + 816], (1080, 1920), interpolation=cv2.INTER_CUBIC)}
for n, i in K.items(): cv2.imwrite("%s/key_%s.png" % (H, n), i)
T = {"A": ("A. Telefonas ir lūpdažis", "Iki juosmens. Tinka abiem scenoms."), "B": ("B. Veidrodis ir lūpdažis", "Be telefono: šiam filmui netinka."), "C": ("C. Stambus veidas", "Stipriausia emocija, mažiau rankų.")}
f = lambda z, q="-Bold": ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf" % q, z); g = Image.new("RGB", (3 * 564 + 24, 1090), "white"); d = ImageDraw.Draw(g)
for i, n in enumerate("ABC"): x = 24 + i * 564; g.paste(Image.fromarray(cv2.resize(K[n], (540, 960), interpolation=cv2.INTER_AREA)[..., ::-1]), (x, 20)); d.text((x, 992), T[n][0], font=f(28), fill=(20, 20, 20)); d.text((x, 1036), T[n][1], font=f(22, ""), fill=(90, 90, 90))
g.save("/tmp/Ruby_Runway_kadrai.png")
