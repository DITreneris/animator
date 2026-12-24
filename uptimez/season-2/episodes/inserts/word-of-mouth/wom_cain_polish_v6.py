"""Vote for Cain, the polish round after v5 (Tomas, 23 Dec 19:55): stills of the proposed changes; no render before his word.
    RW=/tmp/rw python3 wom_cain_polish_v6.py -> /tmp/Vote_for_Cain_poliravimas_v6.png"""
import cv2, numpy as np
from scipy.interpolate import PchipInterpolator
import wom_cain_ad_v5 as P
A, V, W, HH, FPS = P.A, P.V, P.W, P.HH, P.FPS
KEY = A.K.key


def spring(g):
    """0:00: his wet hair hangs over his eyes (the film's own last joke), then springs up: the take of the water, backwards, close on the head."""
    n = [112, 112, 108, 100, 92, 84, 78, 74, 70, 68, 66, 66][min(11, g // 2)]; return A.crop(A.rd(n), 1370, 40, 440)


HEART = [(8, 640, 0, 600), (22, 690, 0, 600), (34, 1000, 60, 560), (46, 1150, 160, 500), (58, 1235, 60, 520), (67, 1290, 0, 540), (76, 1290, 0, 540)]


CAM = PchipInterpolator([h[0] for h in HEART], [h[1:] for h in HEART])


def chase(n, cam=None):
    """the camera goes with the heart: her lips, the candle, his hair. The drawing n holds two frames, the camera (cam) moves on every one."""
    c = n if cam is None else cam; x, y, w = [float(v) for v in CAM(min(HEART[-1][0], max(HEART[0][0], c)))]; return A.crop(P.kiss(n), x, min(y, max(0, 1080 - w * 16 / 9)), w)


def flipped(m):
    """the burning man turned, so the flame starts at the same tip of the hair as in the kiss; his colours changed back."""
    z = KEY(m)[:, ::-1].copy(); h = cv2.cvtColor(z[..., :3].astype(np.uint8), cv2.COLOR_BGR2HSV); al = z[..., 3] > 20; yy = np.nonzero(al)[0]; y = np.mgrid[:z.shape[0], :z.shape[1]][0]; body = al & (y > yy.min() + .42 * (yy.max() - yy.min()))
    b = body & (h[..., 0] > 98) & (h[..., 0] < 126) & (h[..., 1] > 90); r = body & ((h[..., 0] < 8) | (h[..., 0] > 170)) & (h[..., 1] > 150); q = h.copy(); q[b, 0] = 2; q[b, 1] = np.clip(h[b, 1] * 1.02, 0, 255); q[b, 2] = np.clip(h[b, 2] * 1.25, 0, 255); q[r, 0] = 109; q[r, 2] = np.clip(h[r, 2] * .78, 0, 255); o = cv2.cvtColor(q, cv2.COLOR_HSV2BGR); z[..., :3][b | r] = o[b | r]; return z


def fire_a(f):
    A.K.key = flipped
    try:
        return P.frame(f)
    finally:
        A.K.key = KEY


def flames(n, w=560, clean=[None]):
    """the flames alone, from the burning take (r2), turned to his side."""
    z = KEY(n)[:640].astype(np.float32); h = cv2.cvtColor(z[..., :3].astype(np.uint8), cv2.COLOR_BGR2HSV); z[..., 3] *= (h[..., 0] < 32) & (h[..., 1] > 190) & (h[..., 2] > 190); m = (z[..., 3] > 60).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((4, 4), np.uint8)); c, lb, st, _ = cv2.connectedComponentsWithStats(m); keep = np.isin(lb, [k for k in range(1, c) if st[k, 4] > 90]); z[..., 3] *= cv2.GaussianBlur(keep.astype(np.float32), (0, 0), .8); return z[:, ::-1]


BASE = P.TK(5, 97)                                                 # he goes on shaking hands: the kiss's own last picture, the small flame under the big one


HX, HB = (1178, 1240, 1310, 1400, 1470, 1505), (158, 128, 106, 100, 112, 134)      # where the fire stands on his hair: x, y


def fire_b(g, d, cam=None):
    """the same man, the picture the kiss ends on: the fire grows from the tip along the top of the hair, he smiles on."""
    u = min(1, g / (.45 * d)); z = flames(min(121, 62 + int(g / 30 * 24) % 58)); ys, xs = np.nonzero(z[..., 3] > 60); x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max(); X, Y = np.meshgrid(np.arange(1920, dtype=np.float32), np.arange(260, dtype=np.float32)); b = np.interp(X[0], HX, HB)[None]
    grow = np.clip((HX[0] + 60 + 330 * u - X) / 110, 0, 1); grow = grow * grow * (3 - 2 * grow); hgt = 122 * np.maximum(grow, .01); sx = x0 + (X - HX[0] + 6) / (HX[-1] - HX[0] + 12) * (x1 - x0); sy = y1 - (b + 16 - Y) / hgt * (y1 - y0); a = z[..., 3:] / 255; L = cv2.remap(np.dstack([z[..., :3] * a, z[..., 3]]).astype(np.float32), sx.astype(np.float32), sy.astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT); on = (grow > .06)[..., None]; L = L * on
    q = (g if cam is None else cam) / d; q = q * q * (3 - 2 * q); o = BASE.astype(np.float32).copy(); o[:260] = o[:260] * (1 - L[..., 3:] / 255) + L[..., :3]; return A.crop(np.clip(o, 0, 255).astype(np.uint8), 1290 + 50 * q, 0, 540 - 10 * q)


def strap(im, s, u=1., y=1330, z=66):
    """the same caption, a third bigger: it has to read on a phone."""
    def fn(c):
        c.select_font_face("Inter", 0, 1); c.set_font_size(z); e = c.text_extents(s); x = 540 - e.width / 2; c.rectangle(x - 40, y - 68, (e.width + 70) * u, 96); c.clip(); c.set_source_rgb(.98, .96, .92); c.rectangle(x - 26, y - 68, e.width + 54, 96); c.fill(); c.set_source_rgb(.68, .06, .15); c.rectangle(x - 40, y - 68, 15, 96); c.fill(); c.set_source_rgb(*A.INK); c.move_to(x - e.x_bearing, y); c.show_text(s)
    return A.ink(im, fn)


if __name__ == "__main__":
    from PIL import Image, ImageDraw, ImageFont
    P.plan(); T = V.T; f4, fs = T["4"][0], P.SAY["everyone"] + 27; old = P.frame(f4 + 50); old2 = P.frame(T["k"][0] + 34); A.strap = strap; tx = V.LINES["fire"][0]
    S = [(spring(0), "1. Naujas 0:00", "Šlapi plaukai ant akių..."), (spring(22), "2. 0:01", "...ir ŠPOKŠT, vėl stovi."), (P.frame(P.SAY["meet"] + 8), "3. Titrai didesni", "Trečdaliu, visame filme."), (old2, "4. Bučinys: v5", "Širdelė telefone nematoma."), (chase(36), "5. Bučinys: dabar", "Kamera skrenda su širdele."), (chase(47), "6. Pro žvakę", "Širdelė užsidega."),
         (chase(68), "7. Į plaukus", "Priežastis aiški."), (old, "8. Ugnis: v5", "Kitas veidas, ugnis iš kitos pusės."), (strap(fire_b(12, 87), tx), "9. Ugnis: dabar", "Tas pats Mike'as, ta pati vieta."), (strap(fire_b(50, 87), tx), "10. Dega visas", "Ir toliau spaudžia rankas."), (P.frame(fs), "11. Suzan", "Tik didesni titrai."), (P.frame(P.SAY["please"] + 9), "12. Pabaiga", "Po jos vėl šlapi plaukai: kilpa.")]
    f = lambda z, b=True: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf" % ("-Bold" if b else ""), z); G = Image.new("RGB", (6 * 446 + 26, 2 * 850 + 20), "white"); d = ImageDraw.Draw(G)
    for i, (im, a, b) in enumerate(S):
        x, y = 26 + i % 6 * 446, 20 + i // 6 * 850; G.paste(Image.fromarray(cv2.resize(im, (420, 747), interpolation=cv2.INTER_AREA)[..., ::-1]), (x, y)); d.text((x, y + 755), a, font=f(23), fill=(20, 20, 20)); d.text((x, y + 788), b, font=f(18, False), fill=(90, 90, 90))
    G.save("/tmp/Vote_for_Cain_poliravimas_v6.png"); cv2.imwrite("/tmp/rv/f1.png", np.hstack([S[8][0], S[9][0]])[:1300])
