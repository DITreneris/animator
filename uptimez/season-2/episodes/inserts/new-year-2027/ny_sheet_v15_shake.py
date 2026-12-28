"""Step 4b sheet (Tomas 10:57-11:00, pick A): he comes out with the head still flat; Pam shakes him, the head springs back; she holds him up beside the screen; she shoves him back in, the first time there is no room, the second he is in. One grip from the grab to the end: the vest's side.   python3 ny_sheet_v15_shake.py <out.png>"""
import sys; OUT = sys.argv[1]; sys.argv = ["x", "/dev/null", "1080"]
import ny_film_v15 as M, cv2, numpy as np, cairo, kit, math
from PIL import Image, ImageDraw, ImageFont
M.AV = ["x", "1080"]; S, V, F, F1, GA = M.S, M.V, M.F, M.F1, M.GA; FONT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 24)
def don(n, f, deg=0., q=1., dl=10, dr=12, bend=0.):
    d = M.D("R", n); return d.draw(M.pin(d.grip, (2 * f[0], 2 * f[1]), math.radians(deg)), dl, dr, bend=bend, q=q)
def scene(f, lay, x1=440, words="100%", look=(1, -.7), fx=None, px=None, lean=0.):
    img = M.BASE.copy(); base = cairo.ImageSurface.create_for_data(img, cairo.FORMAT_RGB24, 1080, 1920); c = cairo.Context(base); c.scale(2, 2); k = kit.Ctx(c, 0); xm = (V.X0 + V.X1) / 2
    if lean:                                                    # she leans into it: the whole rig turned about her feet; her fist still on f
        px = f[0] - 100
        for _ in range(8): ca, sa = math.cos(-lean), math.sin(-lean); ux, uy = f[0] - px, f[1] - M.PF; f0 = (px + ux * ca - uy * sa, M.PF + ux * sa + uy * ca); rx, d = M.reach(f0[1]); px = px + (f0[0] - rx - px)
    else: rx, d = M.reach(f[1]); px = f[0] - rx if px is None else px
    def tilt(): c.save(); c.translate(px, M.PF); c.rotate(lean); c.translate(-px, -M.PF)
    c.save(); c.translate(M.GX / 2, M.GY / 2); c.scale(M.G, M.G)
    if words == "2027": F1.word(c, "HAPPY NEW YEAR", xm, 148, 50, (.122, .165, .267), 1, track_=.02, word=.18)
    else: S.text(c, "2027 LOADING", xm, 147, 42, (.122, .165, .267), w=11, track_=.05, word=.12)
    V.track(c); F.bar(c, x1)
    if words == "2027": F1.word(c, "2027", xm, V.TY + V.TH / 2 + 43, 124, S.INK, 1, (1, .97, .88), 13, track_=.02)
    elif words == "67%": F1.word(c, words, (V.X0 + 6 + x1) / 2, V.TY + V.TH / 2 + 78 * .345, 78, S.INK, 1, (1, .97, .88), 9, track_=.02)
    elif words: F1.word(c, words, xm, V.TY + V.TH / 2 + 100 * .345, 100, S.INK, 1, (1, .97, .88), 9, track_=.02)
    if fx == "star": F.star(c, x1, 262, 44, 110, 9, .3, (1, .97, .88)); F.star(c, x1, 262, 26, 68, 9, .3, (1., .45, .13))
    c.restore(); S.SP.R.contact(k, px, M.PF, 58); tilt(); by = F1.pam(k, px, M.PF, M.PS, look, None); GA.lay(k, "pam", "rest/none", px, by, M.PS, (0, 0)); c.restore(); F.paint(c, lay)
    if fx == "pop":
        for q in (-2.7, -2.1, -1.57, -1.0, -.4): c.new_path(); c.move_to(398 + 40 * math.cos(q), 262 + 40 * math.sin(q)); c.line_to(398 + 80 * math.cos(q), 262 + 80 * math.sin(q)); c.set_line_cap(1); c.set_line_width(5); c.set_source_rgb(1, .97, .88); c.stroke()
    if fx and fx[0] == "boing":
        hx, hy = fx[1]
        for q in np.arange(0, 6.28, .785): c.new_path(); c.move_to(hx + 70 * math.cos(q), hy + 70 * math.sin(q)); c.line_to(hx + 90 * math.cos(q), hy + 90 * math.sin(q)); c.set_line_cap(1); c.set_line_width(5); c.set_source_rgb(*S.INK); c.stroke()
    tilt(); GA.lay(k, "pam", "none/grip", px, by, M.PS, (0, S.TURN + d)); c.restore(); base.flush(); return img[..., :3].copy()
def box(lay): y, x = np.where(lay[..., 3] > 100); return x.min(), x.max(), y.min(), y.max()
if __name__ == "__main__":
    GI = M.GI; HOLD = (388., 466.); print("GI", GI, "hold box", box(don(9, HOLD)), box(don(10, (388, 468), 0, 1.13)))
    hc = M.ap(M.pin(M.D("R", 10).grip, (2 * 388, 2 * 468)), M.D("R", 10).head)
    T = [(scene((372, 503), don(10, (372, 503), 2, .42, 16, 6), words="", fx="pop"), "1. POP: galva dar plona"),
         (scene((380, 468), don(7, (380, 468), -5, .58, 4, 28, 14)), "2. Purto aukštyn"),
         (scene((384, 522), don(8, (384, 522), 4, .80, 26, 6, -16), look=(1, -.3)), "3. Purto žemyn"),
         (scene((388, 468), don(10, (388, 468), 0, 1.13, 10, 14), fx=("boing", (hc[0] / 2, hc[1] / 2))), "4. Galva atšoka apvali"),
         (scene(HOLD, don(9, HOLD, 0, 1., 12, 14), words="2027", look=(0, .05)), "5. Laiko iškėlusi"),
         (scene((GI[0] + 6, GI[1] + 26), don(5, (GI[0] + 6, GI[1] + 26), 0, 1., 16, 18), x1=426, words="2027", look=(1, -.75)), "6. Grūda: netelpa"),
         (scene(GI, don(7, GI, 0, 1., 26, 30), x1=M.X_R, words="67%", look=(1, -.75), fx="star"), "7. Įgrūsta")]
    W, H = 472, 840; s = Image.new("RGB", (7 * (W + 8) + 8, H + 56), (245, 243, 238)); dr = ImageDraw.Draw(s)
    for i, (a, lab) in enumerate(T): s.paste(Image.fromarray(cv2.resize(a[:1680], (W, H), interpolation=cv2.INTER_AREA)[..., ::-1].copy()), (8 + i * (W + 8), 48)); dr.text((12 + i * (W + 8), 10), lab, fill=(40, 30, 20), font=FONT)
    s.save(OUT); [cv2.imwrite("/tmp/k7/sh_%d.png" % i, a) for i, (a, _) in enumerate(T)]
