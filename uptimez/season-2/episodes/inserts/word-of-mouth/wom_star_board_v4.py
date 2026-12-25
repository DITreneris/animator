"""Word of Mouth "A star for you", board v4 (Tomas, 24 Dec 07:18: "what can be improved, more dynamics?" -> all five points "ok"): the call as a split screen over her looping smile, both of them busy;
the final ad (v8) run fast and stopped only on its jokes; the cut-out face falls on the desk; the room answers every blow. From finished drawings, no credits, no new hands.
    RW=/tmp/rw E02_CUT=... AD=/tmp/Vote_for_Cain_final_1080x1920.mp4 python3 wom_star_board_v4.py -> /tmp/A_star_for_you_lenta_v4.png"""
import os, sys, math, cv2, numpy as np
sys.argv = sys.argv[:1]; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import ruby_lipstick as RL, wom_star_cut_v1 as S
from PIL import Image, ImageDraw, ImageFont
C, A, BD = S.C, S.A, S.BD; W, HH, INK = 1080, 1920, A.INK; AD = cv2.VideoCapture(os.environ.get("AD", "/tmp/Vote_for_Cain_final_1080x1920.mp4")); LIP = RL.lipstick()


def ad(t):
    AD.set(cv2.CAP_PROP_POS_FRAMES, round(t * 30)); return AD.read()[1]


# ---- the call: Ruby above, his screen between them (her smile loops), Vale below
SH_ = 48; YA, YB = 652, 882                                                  # the screen's band; the seams are the ink lines of a cut


def cutout(im, x, y, w, h_out):
    k = W / w; return cv2.warpAffine(im, np.float32([[k, 0, -x * k], [0, k, -y * k]]), (W, h_out), flags=cv2.INTER_AREA if w > W else cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)


def call(ruby, mouth, smile, head, sel=None, shut=0, line=None, who=None, lit=None, ry=184):
    o = np.zeros((HH, W, 3), np.uint8); r = cutout(ruby, 0, ry, W, YA); v = C.vale_close(mouth, shut, 0, 860); v = cutout(v, 0, VY, W, HH - YB); q = BD.edit(smile, head, sel, play=True); TH, TW = q.shape[:2]
    b = np.full((YB - YA, W, 3), (38, 30, 28), np.uint8); h = YB - YA; b[:h - SH_] = cutout(smile, 0, 74, 1225, h - SH_); strip = q[int(TH * .74):]; b[h - SH_:] = cv2.resize(strip, (W, SH_), interpolation=cv2.INTER_AREA)
    o[:YA], o[YA:YB], o[YB:] = r, b, v

    def fn(c):
        c.set_source_rgb(*INK); c.rectangle(0, YA - 7, W, 14); c.rectangle(0, YB - 7, W, 14); c.fill()
        if sel:
            x0, y0, x1, y1 = sel; L = 44; c.set_line_width(10); c.set_source_rgb(1, .85, .30)
            for a, b_, sx, sy in ((x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)):
                c.move_to(a + sx * L, YA + b_); c.line_to(a, YA + b_); c.line_to(a, YA + b_ + sy * L); c.stroke()
    o = A.ink(o, fn)
    if lit:
        y, x = np.mgrid[0:YA - 7, 0:W].astype(np.float32); m = (np.exp(-((x - 930) / 420) ** 2 - ((y - 260) / 520) ** 2) * .30)[..., None]; o[:YA - 7] = np.clip(o[:YA - 7] * (1 - m * .5) + np.float32((40, 30, 235)) * m, 0, 255).astype(np.uint8)
    if lit is not None:
        def sign(c):
            c.rectangle(806, 214, 232, 94); c.set_source_rgb(*((.90, .10, .12) if lit else (.34, .13, .14))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke(); A.text(c, "ON AIR", 922, 280, 54, (1, .97, .90) if lit else (.60, .42, .40))
        o = A.ink(o, sign)
    if line:                                                        # px / 2: speech works at 540
        f, m, ch = ((240, 124, 130), (246, 220), (245, 276)) if who == "r" else ((257, 562, 74), (257, 597), (258, 625)); o = C.bubble("b4" + line, o, line, f, m, ch)
    return o


VY = 366


def smile(k):
    return S.hold(k)[98:547, 0:1330]


# ---- the ad runs: torn lines, the mark, the strip of clips racing underneath
def fast(t, u, tear=1):
    im = ad(t).copy(); r = np.random.default_rng(int(t * 30))
    if tear:
        g = ad(t + .13); im = cv2.addWeighted(im, .62, g, .38, 0)
        for y in (330, 720, 1180):
            y += int(r.integers(-60, 60)); im[y:y + 46] = np.roll(im[y:y + 46], int(r.integers(60, 160)) * (-1) ** int(r.integers(2)), 1); im[y + 46:y + 52] = np.clip(im[y + 46:y + 52].astype(int) + 90, 0, 255)

    def fn(c):
        if tear:
            c.set_source_rgba(.10, .07, .06, .72); c.rectangle(52, 214, 152, 92); c.fill(); c.set_source_rgb(1, .95, .85)
            for x in (72, 132):
                c.move_to(x, 230); c.line_to(x, 290); c.line_to(x + 52, 260); c.close_path(); c.fill()
        c.set_source_rgb(*INK); c.rectangle(0, 1424, W * 1., 16); c.fill(); c.set_source_rgb(.95, .20, .20); c.rectangle(0, 1424, W * u, 16); c.fill()
    return A.ink(im, fn)


# ---- the piece of film with her tired face
END = S.end_pic(S.AT["6b"][0] + S.T["pls"][1] - 1); FACE = ad(22.9)[1020:1500, 300:780]


def film(im, x, y, w, deg, curl=0.):
    """three frames of film, the middle one whole: sprocket holes, a torn edge."""
    n, fw, ph = 3, 300, 300; q = np.zeros((ph + 100, fw * n + 40, 4), np.uint8); q[..., 3] = 255; q[..., :3] = (34, 26, 30)
    for i in range(n):
        q[50:50 + ph, 20 + i * fw + 8:20 + (i + 1) * fw - 8, :3] = cv2.resize(FACE, (fw - 16, ph), interpolation=cv2.INTER_AREA)
    for i in range(15):
        cv2.rectangle(q, (22 + i * 62, 13), (52 + i * 62, 35), (225, 235, 240, 255), -1); cv2.rectangle(q, (22 + i * 62, ph + 65), (52 + i * 62, ph + 87), (225, 235, 240, 255), -1)
    h0, w0 = q.shape[:2]; z = np.arange(h0); e = (14 + 12 * np.abs((z / 26.) % 2 - 1)).astype(int)
    for y_ in range(h0):
        q[y_, :e[y_], 3] = 0; q[y_, w0 - e[y_]:, 3] = 0
    m = cv2.copyMakeBorder(q, 60, 60, 20, 20, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0)); yy, xx = np.mgrid[0:m.shape[0], 0:m.shape[1]].astype(np.float32); m = cv2.remap(m, xx, yy + curl * 46 * np.sin(np.pi * xx / m.shape[1]) - curl * 20, cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0)); k = w / m.shape[1]; M = cv2.getRotationMatrix2D((m.shape[1] / 2, m.shape[0] / 2), deg, k); M[0, 2] += x - m.shape[1] / 2; M[1, 2] += y - m.shape[0] / 2
    a = cv2.warpAffine(m, M, (W, HH), flags=cv2.INTER_AREA); al = (cv2.warpAffine(m[..., 3], M, (W, HH)) / 255.)[..., None]; ol = cv2.dilate((al[..., 0] > .5).astype(np.uint8), np.ones((9, 9), np.uint8)).astype(np.float32); ol = cv2.GaussianBlur(ol, (0, 0), .8)[..., None]; im = im * (1 - ol) + np.float32([v * 255 for v in INK[::-1]]) * ol; return (im * (1 - al) + a[..., :3] * al).astype(np.uint8)


# ---- the room answers: the bulb swings on its flex, dust runs out of the crack
def lamp(im, deg):
    """the bulb cut off its place and hung again on a flex that starts at the top of the frame."""
    o = im.copy(); y, x = np.mgrid[750:858, 905:985].astype(np.float32); m = np.maximum(((x - 945) / 31) ** 2 + ((y - 821) / 33) ** 2 < 1, (np.abs(x - 945) < 17) & (y > 758) & (y < 800)).astype(np.float32); m = cv2.GaussianBlur(m, (0, 0), .8); z = im[750:858, 905:985].copy()
    o[750:858, 905:985] = np.repeat(im[866:867, 905:985], 108, 0); o[0:760, 940:951] = o[0:760, 952:953]; o[256:716, 936:940] = im[256:716, 934:935]      # the wall, the window's frame and the edge of the screen behind it
    r = math.radians(deg); sx, sy = 945 - math.sin(r) * 760, math.cos(r) * 760; o = A.ink(o, lambda c: (c.set_source_rgb(*INK), c.set_line_width(9), c.move_to(945, 0), c.line_to(sx, sy + 6), c.stroke()))
    M = cv2.getRotationMatrix2D((945, 0), -deg, 1); L = np.zeros_like(im); L[750:858, 905:985] = z; al = np.zeros(im.shape[:2], np.float32); al[750:858, 905:985] = m; L = cv2.warpAffine(L, M, (W, HH)); al = cv2.warpAffine(al, M, (W, HH))[..., None]; return (o * (1 - al) + L * al).astype(np.uint8)


def dust(im, u=.5, seed=2):
    """plaster out of the crack (u 0..1: how far it has fallen): one soft plume and a few crumbs."""
    r = np.random.default_rng(seed); m = np.zeros(im.shape[:2], np.float32)
    for i in range(46):
        v = r.uniform(); y = 880 + v * 520 * u; cv2.circle(m, (int(690 + r.normal() * (16 + 60 * v * u)), int(y)), int(8 + 26 * v), 1. - .5 * v, -1, cv2.LINE_AA)
    m = cv2.GaussianBlur(m, (0, 0), 9)[..., None] * 1.0 * (1.35 - u); im = (im * (1 - m) + np.float32((205, 216, 224)) * m).astype(np.uint8); return C.bits(im, [(690 + r.normal() * 62, 900 + r.uniform() * 560 * u, r.uniform(.3, .62), r.uniform(0, 6), 0) for _ in range(9)])


def jolt(im, dx, dy, deg=0., z=1.03):
    M = cv2.getRotationMatrix2D((540, 960), deg, z); M[:, 2] += (dx, dy); return cv2.warpAffine(im, M, (W, HH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)


if __name__ == "__main__":
    r = S.room; e = BD.edit; hd = S.HEAD; end = e(END, .985); B1, B2 = C.ART["base_O"], C.ART["onair_E"]; f1 = S.AT["1"][1]; s1, s2, s3 = smile(f1 - 1), smile(f1 - 28), smile(f1 - 52); SEL = (420, 8, 745, 172)
    P = [("0.0", "Reklama", "Galutinė versija.", ad(2.9)),
         ("2.6", "CUT!", "Lempa siūbuoja, byra dulkės.", jolt(dust(lamp(r(e(S.P1, hd), light=S.WARM, cut=True, reach=84), 4.5), .62), -8, 14, -.6)),
         ("3.2", "Suka ratuką", "Suzan šypsosi pirmyn ir atgal.", r(e(s2[:, 60:1140], hd - .03), light=S.WARM, reach=14, jog=3.2, run=.2, play=True, cam=(0, 40, 1040))),
         ("4.0", "Ekranas dalinasi", "Jis kalba, ji dažosi lūpas.", call(LIP, "open", s1, hd, line="I have a star for you.", who="v")),
         ("6.0", "„Who?“", "Lūpdažis nuleistas, Vale žiūri.", call(C.ruby("base_O", 4), "closed", s2, hd - .03, SEL, line="Who?", who="r")),
         ("6.8", "„You'll see.“", "Ruby vėl dažosi.", call(LIP, "mid", s3, hd - .05, SEL, line="You'll see.", who="v")),
         ("7.6", "„I'll return the favor.“", "Šypsosi. Skolos ji nepalieka.", call(C.ruby("onair_E", -4), "closed", s2, hd - .03, SEL, line="I'll return the favor.", who="r")),
         ("8.8", "„Obviously.“", "Ramiai. Ji taisosi lūpas.", call(LIP, "mid", s3, hd - .05, SEL, line="Obviously.", who="v")),
         ("9.4", "„I'm on air.“", "Per akimirką TV šypsena.", call(C.ruby("onair_E", 0), "closed", s1, hd, SEL, shut=1, line="I'm on air.", who="r", lit=True)),
         ("10.6", "Prasuka", "Reklama lekia, garsas cypia.", fast(8.4, .42)),
         ("11.2", "Stop: ranka", "Tik juokai rodomi normaliai.", fast(7.12, .30, 0)),
         ("13.0", "Stop: ugnis", "", fast(15.6, .66, 0)),
         ("14.6", "Stop: vanduo", "Tada „Vote for Cain.“", fast(18.05, .78, 0)),
         ("17.0", "„Please.“", "Jo ekrane. Vale nesišypso.", A.strap(r(end, cam=S.TIGHT, light=S.COLD, play=True, run=.2), "Please.", 1., 772)),
         ("18.6", "CUT stambiai", "Mygtukas įspaustas.", BD.insert(r(end, light=S.COLD, cut=True, reach=84))),
         ("18.9", "Veidas iškrenta", "Lekia žemyn nuo stalo.", film(BD.insert(r(e(S.P1, .985), light=S.WARM, cut=True, reach=84)), 520, 1290, 860, -13, 1.)),
         ("20.0", "Vėl šypsena", "Pabaiga susijungia su pradžia.", r(e(S.P1, .985), body=C.SMIRK[3], cam=S.TIGHT, light=S.WARM))]
    f_ = lambda q, bb=True: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf" % ("-Bold" if bb else ""), q); n = 6; G = Image.new("RGB", (n * 446 + 26, 3 * 850 + 20), "white"); D = ImageDraw.Draw(G); O = os.path.join(H, "board", "star_v4"); os.makedirs(O, exist_ok=True)
    for i, (t, a, b, im) in enumerate(P):
        cv2.imwrite(os.path.join(O, "%02d.png" % (i + 1)), im); x, y = 26 + i % n * 446, 20 + i // n * 850; G.paste(Image.fromarray(cv2.resize(im, (420, 747), interpolation=cv2.INTER_AREA)[..., ::-1]), (x, y)); D.text((x, y + 755), "%d. %s" % (i + 1, a), font=f_(23), fill=(20, 20, 20)); D.text((x, y + 788), b, font=f_(18, False), fill=(90, 90, 90))
    G.save("/tmp/A_star_for_you_lenta_v4.png")
