"""Jay's own studio as a wide picture for Dad's TV, 1050x591: his set's drawing (dj-jay/01-corporate-paradise/film/gscene.py), Sofia on the green television, the wall and the desk carried on to the left.
python3 wom_jay_studio_wide.py <Sofia clip.mp4> <seconds,seconds,...> <out dir> [scale] -> back.png (back_NN.png), front.png (the desk and what stands on it, over the people)"""
import sys, os, cv2, numpy as np
clip, ts, out = os.path.abspath(sys.argv[1]), [float(x) for x in sys.argv[2].split(",")], os.path.abspath(sys.argv[3]); Z = float(sys.argv[4]) if len(sys.argv) > 4 else 1; F = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../dj-jay/01-corporate-paradise/film"); os.chdir(F); sys.path.insert(0, ".")
import gscene as g
from PIL import Image
c = cv2.VideoCapture(clip)
def sofia(t): c.set(1, int(t * c.get(5))); g.CL = Image.fromarray(c.read()[1][150:1770, :, ::-1])
sofia(ts[0])
W, H, K, Y0 = int(1050 * Z), int(591 * Z), .455 * Z, 196; GG = g.G
keep = g.G; full = g.wide(on=True, news=False, who=lambda c: None); g.G = lambda n: GG(n) * np.uint8([1, 1, 1, 0]) if n in ("mix", "mic_c", "dry", "plastic") else GG(n); bare = g.wide(on=True, news=False, who=lambda c: None)
m = np.uint8(np.abs(full.astype(int) - bare).max(2) > 40); m[1395:] = 1; m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); m[:] = 0
for q in cs:
    if cv2.contourArea(q) > 4000: cv2.drawContours(m, [q], -1, 1, -1)
L = 1300; left = np.zeros((1920, L, 3), np.float32); w = full[:1395, 2:14].mean(1); w = cv2.GaussianBlur(np.float32(w)[:, None], (1, 0) if 0 else (1, 401), 90); left[:1395] = w; left[1395:] = full[1395:, 60:62].mean(1)[:, None]
p = cv2.imread("studija_C.png"); left[300:1300, 40:540] = left[300:1300, 40:540]; tr = p[352:1232, 538:992]; tm = np.float32(np.abs(p[352:1232, 538:992].astype(int) - np.median(p[600:900, 60:200].reshape(-1, 3), axis=0)).max(2) > 26); tm = cv2.morphologyEx(tm, cv2.MORPH_CLOSE, np.ones((25, 25))); tm = cv2.GaussianBlur(tm, (0, 0), 1)[..., None]
x = 95; left[420:1300, x:x + 454] = left[420:1300, x:x + 454] * (1 - tm) + (tr * .55 + np.float32([150, 160, 166]) * .45) * tm
f = full.astype(np.float32); b = 60; r = np.linspace(0, 1, b)[None, :, None]; f[:1395, :b] = left[:1395, -1:] * (1 - r) + f[:1395, :b] * r * 1; f[1395:, :b] = left[1395:, -1:]
im = np.hstack([left, f]); mm = np.hstack([np.zeros((1920, L), np.uint8), m]); mm[1395:] = 1; x0 = im.shape[1] - int(W / K); S = np.float32([[K, 0, -x0 * K], [0, K, -Y0 * K]])
q = lambda i: cv2.warpAffine((cv2.GaussianBlur(np.float32(i), (0, 0), .8) if Z < 1.5 else np.float32(i)), S, (W, H), flags=cv2.INTER_LINEAR if Z < 1.5 else cv2.INTER_CUBIC); o = np.uint8(q(im).clip(0, 255)); a = np.uint8(q(mm * 255.).clip(0, 255)); os.makedirs(out, exist_ok=True); cv2.imwrite(out + "/back.png", o); cv2.imwrite(out + "/front.png", np.dstack([o, a]))
g.G = keep
for n, t in enumerate(ts if len(ts) > 1 else []):                                                                 # Sofia moves on: only her television changes
    sofia(t); f2 = g.wide(on=True, news=False, who=lambda c: None).astype(np.float32); f2[:, :520] = f[:, :520]; f2[1395:] = f[1395:]; cv2.imwrite(out + "/back_%02d.png" % n, np.uint8(q(np.hstack([left, f2])).clip(0, 255)))
