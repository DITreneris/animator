"""Word of Mouth "Be My Guest", loop sheet (Tomas, 25 Dec 07:15 "how to make seamless loop"): the seam as it is (backdrop wipe), A a match cut on the press, B the studio's screen shows the opening and the camera goes in. Stills only.
    RW=/tmp/rw E02_CUT=... python3 wom_guest_board_v8.py out.png"""
import sys; ARGS = sys.argv[1:]; sys.argv = sys.argv[:1]
import cv2, numpy as np, wom_guest_cut_v11 as c
from PIL import Image, ImageDraw, ImageFont
G, S, B1, T, N = c.G, c.S, c.B1, c.T, c.N; F = c.F; END = N - 13; e3 = c.e3
def studio(vp, pose, card, cam, smk=2, head="PAID"):
    G.vale(vp, smk=smk); c._don(pose, ""); im = c._scene([("@v", B1.XV, B1.KV), ("don_@d", B1.XD, B1.KD)], card, True); im = G.fee(im, head, False, 1.); im = G.offair(im) if card is c.DARK else im; return im if cam is None else G.crop(im, *cam)


def screen():
    """where the screen is in the room."""
    G.vale("vale"); c._don("calm"); m = c._scene([], np.full((608, 1080, 3), (255, 0, 255), np.uint8), True).astype(int); y, x = np.where((m[..., 0] > 225) & (m[..., 1] < 40) & (m[..., 2] > 225)); return x.min(), y.min(), x.max() + 1, y.max() + 1


K0 = c.frame(0)
def tv():
    h = 608; w = round(h * 1080 / 1920.); bg = cv2.GaussianBlur(cv2.resize(K0[600:1208], (1080, 608)), (0, 0), 22); bg = (bg * .55).astype(np.uint8); x = (1080 - w) // 2; bg[:, x:x + w] = cv2.resize(K0, (w, h), interpolation=cv2.INTER_AREA); return bg


def push(u):
    """the camera goes from the desk into the picture on the screen; at u = 1 it is picture 0 itself."""
    x0, y0, x1, y1 = R; h = y1 - y0; w = h * 1080 / 1920.; a = G.ENDC; b = ((x0 + x1) / 2. - w / 2, float(y0), w); k = (b[2] / a[2]) ** u; W = a[2] * k; t = (a[2] - W) / (a[2] - b[2]); cam = (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, W); im = studio("vale_press", "point", TV, None); z = 1080. / W; M = np.float32([[z, 0, -cam[0] * z], [0, z, -cam[1] * z]]); o = cv2.warpAffine(im, M, (1080, 1920), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    s = z * w / 1080.; cv2.warpAffine(K0, np.float32([[s, 0, (b[0] - cam[0]) * z], [0, s, (b[1] - cam[1]) * z]]), (1080, 1920), o, flags=cv2.INTER_AREA if s < 1 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_TRANSPARENT); return o


if __name__ == "__main__":
    c.frame(END - 24); R = screen(); print("screen", R, "ENDC", G.ENDC); TV = tv(); fee = T["fee"][0]
    rows = [("DABAR: studija nuslenka kaip dekoracija", [(c.frame(END - 12), "Burbulas sprogo"), (c.frame(END + 3), "Užslenka kraštas"), (c.frame(END + 7), "Slenka toliau"), (c.frame(N - 1), "Paskutinis kadras"), (c.frame(0), "0:00, tas pats"), (c.frame(4), "0,17 s: vis dar stovi"), (c.frame(18), "Beigelis ant akies")]),
            ("A. Antras paspaudimas = beigelio spragtelėjimas", [(c.frame(END - 18), "Tuščias burbulas"), (studio("vale", "point", c.DARK, G.ENDC), "Vale atitraukia ranką"), (studio("vale_press", "point", c.DARK, G.ENDC), "Paspaudžia. Paskutinis"), (c.frame(6), "0:00, beigelis lekia"), (c.frame(10), "0,13 s: skrenda"), (c.frame(16), "0,3 s: ant akies"), (c.frame(34), "„Benny, you need an ad.“")]),
            ("B. Kamera įvažiuoja į ekraną", [(c.frame(END - 18), "Tuščias burbulas"), (push(0), "Ekranas vėl įsijungia"), (push(.35), "Kamera juda artyn"), (push(.7), "Dar arčiau"), (push(1), "Paskutinis kadras"), (c.frame(0), "0:00, tas pats kadras"), (c.frame(18), "Beigelis ant akies")])]
    print("B last vs 0", abs(rows[2][1][4][0].astype(int) - K0).mean()); w, h = 330, 587; W = 7 * (w + 16) + 16; ff = lambda s, b=1: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf" % ("-Bold" if b else ""), s); out = Image.new("RGB", (W, 3 * (h + 122) + 10), (250, 246, 236)); d = ImageDraw.Draw(out)
    for r, (t, P) in enumerate(rows):
        y = 12 + r * (h + 122); d.text((16, y), t, (40, 26, 30), ff(34))
        for i, (p, q) in enumerate(P):
            x = 16 + i * (w + 16); out.paste(Image.fromarray(cv2.resize(p, (w, h), interpolation=cv2.INTER_AREA)[..., ::-1]), (x, y + 50)); d.text((x, y + 54 + h), q, (40, 26, 30), ff(21, 0))
        s = [4, 3, 5][r]; x = 16 + s * (w + 16) - 8; d.line([(x, y + 50), (x, y + 50 + h)], (214, 40, 40), 8)
    out.save(ARGS[0])
