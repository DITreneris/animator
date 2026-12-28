"""Step 4 sheet: Pam takes Don out. Frames 1-2 are ny_film_v15 itself (grab, stretch); 3-6 are composed here from Tomas's own "Pam holds Don" frames (ny_pamdon) on our Pam: pop, the swing out, the swing back, the hang.   python3 ny_sheet_v15_pull.py <out.png>"""
import sys; OUT = sys.argv[1]; sys.argv = ["x", "/dev/null", "1080"]
import ny_film_v15 as M, ny_pamdon as PD, cv2, numpy as np, cairo, kit, math
from PIL import Image, ImageDraw, ImageFont
M.AV = ["x", "1080"]; S, V, F, F1, GA = M.S, M.V, M.F, M.F1, M.GA; FONT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 26)
def pam_mask():
    L, c, k = S.layer(); by = F1.pam(k, PD.PAM[0], PD.PAM[1], M.PS, (1, -.7), None); GA.lay(k, "pam", "rest/none", PD.PAM[0], by, M.PS, (0, 0)); GA.lay(k, "pam", "none/grip", PD.PAM[0], by, M.PS, (0, S.TURN)); L.flush()
    return cv2.dilate((S.arr(L)[..., 3] > 60).astype(np.uint8), np.ones((7, 7), np.uint8)) > 0
PD.MASK[0] = pam_mask(); PIV = (488., 1112.)
def hang(n, px, deg=0., sx=1., sy=1., dy=0.):
    """his frame n on our Pam standing at px: the layer moves with her, turned about her wrist"""
    o = np.array([2 * (px - PD.PAM[0]), 2 * (M.PF - PD.PAM[1]) + dy]); return PD.place(n, np.array(PIV) + o, deg, sx, sy, pivot=PIV)
def scene(px, d, don, x1=440, words="100%", look=(1, -.7), pop=False):
    img = M.BASE.copy(); base = cairo.ImageSurface.create_for_data(img, cairo.FORMAT_RGB24, 1080, 1920); c = cairo.Context(base); c.scale(2, 2); k = kit.Ctx(c, 0); xm = (V.X0 + V.X1) / 2
    c.save(); c.translate(M.GX / 2, M.GY / 2); c.scale(M.G, M.G)
    if words == "2027": F1.word(c, "HAPPY NEW YEAR", xm, 148, 50, (.122, .165, .267), 1, track_=.02, word=.18)
    else: S.text(c, "2027 LOADING", xm, 147, 42, (.122, .165, .267), w=11, track_=.05, word=.12)
    V.track(c); F.bar(c, x1)
    if words == "2027": F1.word(c, "2027", xm, V.TY + V.TH / 2 + 43, 124, S.INK, 1, (1, .97, .88), 13, track_=.02)
    elif words: F1.word(c, words, xm, V.TY + V.TH / 2 + 100 * .345, 100, S.INK, 1, (1, .97, .88), 9, track_=.02)
    c.restore(); S.SP.R.contact(k, px, M.PF, 58); by = F1.pam(k, px, M.PF, M.PS, look, None); GA.lay(k, "pam", "rest/none", px, by, M.PS, (0, 0)); F.paint(c, don)
    if pop:
        for q in (-2.7, -2.1, -1.57, -1.0, -.4): c.new_path(); c.move_to(410 + 44 * math.cos(q), 268 + 44 * math.sin(q)); c.line_to(410 + 86 * math.cos(q), 268 + 86 * math.sin(q)); c.set_line_cap(1); c.set_line_width(5); c.set_source_rgb(1, .97, .88); c.stroke()
    GA.lay(k, "pam", "none/grip", px, by, M.PS, (0, S.TURN + d)); base.flush(); return img[..., :3].copy()
t0 = M.POP - .001; p0 = M.pam_x(t0); print("Pam at pop: px %.1f" % p0)
T = [(M.frame(round((M.GRAB + .14) * 30)), "1. Pam suima liemenę"), (M.frame(round((M.POP - .04) * 30)), "2. Tempia: kūnas išsitempia"),
     (scene(p0 - 6, 0, hang(1, p0 - 6, 0, .92, 1.20), words="", pop=True), "3. POP: galva iššoka"),
     (scene(p0 - 46, 0, hang(2, p0 - 46, -8)), "4. Krenta, kojos nulekia į šoną"),
     (scene(p0 - 86, 0, hang(3, p0 - 86, 6), look=(0, .05)), "5. Atsvyruoja atgal"),
     (scene(p0 - 96, 0, hang(5, p0 - 96, 0), words="2027", look=(0, .05)), "6. Kabo, kojos pakeltos")]
W, H = 540, 960; s = Image.new("RGB", (6 * (W + 10) + 10, H + 60), (245, 243, 238)); dr = ImageDraw.Draw(s)
for i, (a, lab) in enumerate(T): s.paste(Image.fromarray(cv2.resize(a, (W, H), interpolation=cv2.INTER_AREA)[..., ::-1].copy()), (10 + i * (W + 10), 50)); dr.text((14 + i * (W + 10), 10), lab, fill=(40, 30, 20), font=FONT)
s.save(OUT); [cv2.imwrite("/tmp/k7/pull_%d.png" % i, a) for i, (a, _) in enumerate(T)]
