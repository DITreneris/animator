"""The bridge into the night (2 Jan 11:11, Tomas: show that night has come). Stills: python3 night.py"""
import where as WH
import sys; sys.path.insert(0, WH.E); sys.argv = ["x"]
import angles as A, film as F, stills6 as T, stills4 as S, key as Q, tv_asset as TV, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
import glob
W, H = 1080, 1920; E = WH.E; N = np.float32((.62, .44, .36)); FT = [f for f in glob.glob("/usr/share/fonts/**/*.ttf", recursive=True) if "DejaVuSansMono-Bold" in f][0]
def clock(s):
    h, w = F.club().shape[:2]; i = Image.new("RGB", (w, h), (30, 32, 44)); d = ImageDraw.Draw(i); f = ImageFont.truetype(FT, int(w * .20)); b = d.textbbox((0, 0), s, font=f); d.text(((w - b[2] - b[0]) / 2, (h - b[3] - b[1]) / 2 - h * .03), s, font=f, fill=(214, 240, 255)); return cv2.cvtColor(np.array(i), 4)
def hall(s, u):
    """the cardboard alone; u 0 = day, 1 = night: the light goes, the window turns blue, the clock on the TV keeps shining"""
    r = Q.hall().copy(); f = r.astype(np.float32); k = 1 - u * (1 - N * .62); win = np.zeros((H, W), np.float32); cv2.rectangle(win, (25, 840), (430, 1455), 1, -1); m = (win[..., None] * (f.min(2, keepdims=True) > 150)); f = f * k * (1 - m * u) + np.float32((120, 74, 44)) * m * u; r = np.uint8(np.clip(f, 0, 255)); p = clock(s); r = TV.on_hall(p) if u == 0 else r
    if u > 0: q = TV.on_hall(p); z = np.zeros((H, W), np.float32); cv2.rectangle(z, (207, 190), (948, 594), 1, -1); z = z[..., None]; r = np.uint8(r * (1 - z) + q * z); g = cv2.GaussianBlur(z[..., 0], (0, 0), 90)[..., None] * (1 - z); r = np.uint8(np.clip(r + g * u * np.float32((70, 52, 34)), 0, 255))
    c = S.Cam(1.05, 514, 191, 540, 262); o = c.room(r); kd = .76; X = 560; L = np.float32((1, 1, 1)) * (1 - u) + u * N * .8; base = Q.cairo_base(W, H, X, 1759).astype(np.float32); base[..., :3] *= L; b = Q.border(Q.clean(Q.smiling())).astype(np.float32); b[..., :3] *= L; o = S.shadow(o, c, X, 1765, 200, 14); o = c.put(o, np.uint8(base), 0, 0, 1); return c.put(o, np.uint8(b), X - 368 * kd, 1759 - 1060 * kd, kd)
def sneak():
    """the two of them in the dark, sunglasses on, one torch from below"""
    o = F.pair(1, None).astype(np.float32); g = o * N * .55; yy, xx = np.mgrid[0:H, 0:W]; l = np.exp(-(((xx - 540) / 380.) ** 2 + ((yy - 1120) / 430.) ** 2))[..., None]; o = np.uint8(np.clip(g * (1 - l * .85) + o * l * np.float32((.66, .86, .98)), 0, 255)); return A.turn(o, -7, 1.14)
def monster():
    """the torch from the floor: his shadow on the wall is a giant"""
    b = Q.border(Q.clean(Q.smiling())); o = np.float32(A.below()) * N * .55; yy, xx = np.mgrid[0:H, 0:W]; l = np.clip(np.exp(-(((xx - 560) / 470.) ** 2 + ((yy - 720) / 620.) ** 2)) * 1.25, 0, 1)[..., None]; o = np.uint8(np.clip(o * (1 - l) + np.float32(A.below()) * l * np.float32((.62, .84, .97)), 0, 255)); k = Q.clean(Q.smiling()).copy(); k[..., :3] = (44, 26, 20); k[..., 3] = np.uint8(k[..., 3] * .82); z = A.fig(np.zeros((H, W, 3), np.uint8) + 255, k, 640, 1530, 1270, 1.22, .86, 3); m = cv2.GaussianBlur(z, (0, 0), 5).astype(np.float32) / 255; o = np.uint8(o * m); f = b.astype(np.float32); hh = np.linspace(.55, 1.0, f.shape[0])[:, None, None]; f[..., :3] = f[..., :3] * hh * np.float32((.70, .88, 1.)); base = Q.cairo_base(W, H, 540, 1362).astype(np.float32); base[..., :3] *= .8; bb = T.box(np.uint8(base)); o = A.fig(o, np.uint8(base), 420, 1540, (bb[1] - bb[0]) * 400 / (bb[3] - bb[2]), .9, 1.2); return A.fig(o, np.uint8(np.clip(f, 0, 255)), 420, 1500, 820, .84, 1.14)
if __name__ == "__main__":
    for n, q in dict(n1=hall("18:30", 0), n2=hall("22:47", .55), n3=hall("02:14", 1), n4=sneak(), n5=T.s4a(), n6=monster(), n7=A.k4b()).items(): cv2.imwrite(E + "st/%s.png" % n, q)
