"""The Official Photo: the sheet of two new states, the wig on Vale and bald Cain with free arms (Tomas 29 Dec 09:54). No shot is changed.
The wig is the library's: wig_front lying and hopping, wig_side in the air. One size: as wide as on Cain's own head in the same picture (hug_32), measured there.
    CLIP=/tmp/g python3 wom_04_wig_sheet_v1.py -> /tmp/plan/The Official Photo peruko lapas.png"""
import wom_04_board_v2 as Q, cv2, numpy as np, subprocess
from PIL import Image, ImageDraw, ImageFont
V, WIG = Q.V, Q.WIG; SIDE = cv2.imread(Q.CAN + "/cain_gemini/debate_v1/wig_side.png", -1)
span = lambda a: (lambda x: (int(x[0]), int(x[-1])))(np.where((a > 60).any(0))[0])
def own():
    """how wide his own wig is in hug_32, and both heads there with the ears."""
    f = V.hug(32); z = f[..., :3].astype(int); g = np.uint8((z.min(2) > 110) & (z.max(2) - z.min(2) < 60) & (f[..., 3] > 200)); g[470:] = 0; g[:, :570] = 0; a = span(g * 255); s = np.uint8((z[..., 2] > 170) & (z[..., 2] - z[..., 0] > 40) & (f[..., 3] > 200))[530:560]
    return a[1] - a[0], span(s[:, :540] * 255), span(s[:, 560:] * 255)
OW, VH, CH = own(); FW = span(WIG[..., 3]); K1 = OW / (FW[1] - FW[0]) / (VH[1] - VH[0])                       # wig scale per pixel of Vale's head width
print("Cain's wig", OW, "Vale's head", VH[1] - VH[0], "Cain's head", CH[1] - CH[0], "wig scale in the hug", K1 * (VH[1] - VH[0]))
b = cv2.imread(Q.os.path.join(V.S2, "characters/new_faces_library/vale/25.png"), -1); yy, xx = np.where(b[..., 3] > 60); b = b[yy.min():yy.max() + 1, xx.min():xx.max() + 1]   # his library head, whole hair
HW = span(b[-int(b.shape[0] * .5):-int(b.shape[0] * .3), :, 3]); HWd = b.shape[1]; Z = 330. / HWd; KW = K1 * HWd * Z; TOP = 346


def base(w=620, h=700): return np.zeros((h, w, 4), np.float32)
def over(o, f, k, x, y, a=0., piv=(0, 0)):
    M = cv2.getRotationMatrix2D((0, 0), a, k); p = M[:, :2] @ np.float64(piv); M[:, 2] = (x - p[0], y - p[1]); g = f.astype(np.float32); g[..., :3] *= g[..., 3:] / 255.; g = cv2.warpAffine(g, M, (o.shape[1], o.shape[0]), flags=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC).clip(0, 255); q = g[..., 3:] / 255.
    o[..., :3] = o[..., :3] * (1 - q) + g[..., :3]; o[..., 3:] = o[..., 3:] * (1 - q) + g[..., 3:]; return o                                # premultiplied
def vale(kind):
    o = over(base(), b, Z, 270, TOP, piv=(HWd / 2, 0)); X, Y = 270, TOP + .37 * b.shape[0] * Z
    if kind == "lies": over(o, WIG, KW, X, Y - 20, 0, Q.WP)
    if kind == "hop": over(o, WIG, KW, X, Y - 128, 0, Q.WP)
    if kind == "falls": m = SIDE[:, ::-1]; u = span(m[..., 3]); over(o, m, KW * (FW[1] - FW[0]) / (u[1] - u[0]), X + 30, 140, 12, (m.shape[1] / 2, m.shape[0] / 2))
    if kind == "falls2": over(o, WIG, KW, X + 16, 176, -10, Q.WP)
    return o
def cain(n, box, k): f = Q.bald(n).astype(np.float32); f[:, :box[0]] = 0; f = f[box[1]:box[3], box[0]:box[2]]; o = base(); f = np.uint8(f); return over(o, f, k, 0, 0)


if __name__ == "__main__":
    fp = subprocess.run(["fc-match", "-f", "%{file}", "DejaVu Sans:bold"], capture_output=True, text=True).stdout; F, G = ImageFont.truetype(fp, 26), ImageFont.truetype(fp, 20); BG = np.float32([214, 206, 200])
    flat = lambda o: np.uint8((o[..., :3] + BG * (1 - o[..., 3:] / 255.)).clip(0, 255)); sil = lambda o: np.uint8(BG * (1 - o[..., 3:] / 255.) + np.float32([26, 20, 24]) * (o[..., 3:] / 255.))
    C = [("Vale: guli", vale("lies")), ("Vale: pašoka", vale("hop")), ("Vale: krenta", vale("falls2")), ("Cain: apkabina", cain(12, (520, 300, 940, 774), 1.476)), ("Cain: nykštys", cain(32, (560, 300, 980, 774), 1.476))]
    S = Image.new("RGB", (5 * 636 + 16, 1620), "white"); d = ImageDraw.Draw(S); p = lambda a, x, y, w: S.paste(Image.fromarray(cv2.resize(a, (w, int(a.shape[0] * w / a.shape[1])), interpolation=cv2.INTER_AREA)[..., ::-1]), (x, y))
    for i, (t, o) in enumerate(C): x = 16 + i * 636; d.text((x, 12), t, "black", font=F); p(flat(o), x, 56, 620); p(sil(o), x, 776, 400); p(flat(o), x + 420, 776, 150); d.text((x + 420, 950), "telefone", (90, 90, 90), font=G)
    for i, (n, x0) in enumerate(((12, 540), (12, 780), (32, 575), (32, 815))): e = Q.bald(n)[500:620, x0:x0 + 120].astype(np.float32); e[..., :3] *= e[..., 3:] / 255.; X = 16 + 3 * 636 + i * 318; p(cv2.resize(flat(e), (300, 300), interpolation=cv2.INTER_CUBIC), X, 1300, 300)
    d.text((16 + 3 * 636, 1262), "Ausys iš arti: apkabina (2), nykštys (2)", "black", font=G); S.save("/tmp/plan/The Official Photo peruko lapas.png")
