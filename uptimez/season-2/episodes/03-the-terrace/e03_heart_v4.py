"""E03 v4, the heart (9 s, 135 drawings): LIVE goes out on Ruby's face -> "How thoughtful." -> the napkin -> three stains, three smiles.  python3 e03_heart_v4.py <dir> [shots] | list"""
import e03_keys_v4 as K
from e03_keys_v4 import *
CU = [("off", 45), ("12", 21), ("13", 25), ("14", 9), ("trio", 35)]; a_ = 0; C_ = []
for n_, k_ in CU: C_.append((n_, a_, k_)); a_ += k_
M.CUTS[:] = C_; assert a_ == 135
body0 = K.body
@once
def body():
    """5b_3 enlarged; the places where an earlier cut left no outline or a patch of another purple are mended"""
    b = body0().copy(); q = cv2.cvtColor(b, cv2.COLOR_BGR2HSV).astype(int); pur = (q[..., 0] > 118) & (q[..., 0] < 165) & (q[..., 1] > 40) & (q[..., 2] > 72) & (q[..., 2] < 160); dk = b[985, 728].copy()
    z = np.zeros((H, W), np.uint8); z[560:664, 280:700] = 1; z[832:1078, 652:716] = 1; z = cv2.dilate((pur & (z > 0)).astype(np.uint8), np.ones((3, 3), np.uint8)); b = mix(b, np.full_like(b, dk), cv2.GaussianBlur(z * 255, (0, 0), .8) / 255.)
    Lf, Rt = [], []
    for y in range(812, 1046, 6):
        r = np.flatnonzero(pur[y, 100:212]) + 100
        if len(r) > 3:
            k = np.split(r, np.flatnonzero(np.diff(r) > 3) + 1); k = max(k, key=len); Lf.append((k[0], y)); Rt.append((k[-1], y))
    def f(c):
        c.move_to(654, 841); [c.line_to(*v) for v in ((683, 851), (679, 884), (671, 862), (665, 857))]; c.close_path(); c.set_source_rgb(*[v / 255. for v in dk[::-1]]); c.fill(); c.set_source_rgb(*INK); c.set_line_width(8); c.move_to(668, 862); c.line_to(658, 838); c.stroke()
        for P_ in (Lf, [v for v in Rt if v[1] < 990]):
            c.move_to(*P_[0]); [c.line_to(*v) for v in P_[1:]]; c.set_line_width(9); c.stroke()
    return draw(b, f)
@once
def face():
    """his painting stays whole (hair, neck, outline, earring). Only the skin inside the face outline is ours: (its mask, the skin colour)"""
    b = body(); t = np.median(b[460:480, 300:340].reshape(-1, 3), 0); k = (np.abs(b.astype(int) - t).max(2) < 26).astype(np.uint8); k[:225] = 0; k[665:] = 0; k = cv2.morphologyEx(k, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)); _, L, S, _ = cv2.connectedComponentsWithStats(k); k = (L == L[470, 320]).astype(np.uint8)
    c, _ = cv2.findContours(k, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); h = cv2.convexHull(max(c, key=cv2.contourArea)); m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [h], 255); m = cv2.erode(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))); m[251:275, 262:690] = 255; m[:251] = 0; m = cv2.GaussianBlur(m, (0, 0), 1.2); m[:250] = 0; return m / 255., t
@once
def feats():
    """smile, dead, off: eyes, brows, nose and mouth of the library on plain skin of this painting"""
    _, t = face(); a, o = cv2.imread(R + "ruby_R01.png"), cv2.imread(R + "ruby_R11.png")
    def al(h, box):
        s0 = np.median(h[460:480, 300:340].reshape(-1, 3), 0); d = np.abs(h.astype(int) - s0).max(2); k = np.zeros((H, W), np.float32); x0, y0, x1, y1 = box; k[y0:y1, x0:x1] = np.clip((d[y0:y1, x0:x1] - 16) / 26., 0, 1); f = (k > .5).astype(np.uint8); n = cv2.bitwise_not(f * 255); ff = n.copy(); cv2.floodFill(ff, None, (0, 0), 0); return np.maximum(k, (ff > 0) * 1.) if box[1] > 480 else k
    E_, N_, M_ = (285, 246, 668, 432), (430, 432, 545, 490), (330, 490, 630, 612); fl = np.full((H, W, 3), np.uint8(t)); g = lambda e, l: mix(mix(mix(fl, e, al(e, E_ if e is a else (285, 268, 668, 432))), e, al(e, N_)), l, al(l, M_)); return g(a, a), g(o, a), g(o, o)
def look(f, dy, rot): T = cv2.getRotationMatrix2D((475, 470), rot, 1); T[1, 2] += dy; return cv2.warpAffine(f, T, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
@once
def cut():
    """his painting as a paper doll: head (face, all her hair, the lock, the earring) | body (neck, dress, arms) | the terrace without her.  head(face picture) and body are (picture, alpha)"""
    b = body(); q = cv2.cvtColor(b, cv2.COLOR_BGR2HSV).astype(int); h_, s_, v_ = q[..., 0], q[..., 1], q[..., 2]; el = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (r, r)); u8 = lambda m: m.astype(np.uint8); ink = np.uint8([v * 255 for v in INK[::-1]])
    def big_(m, a): n, L, S, _ = cv2.connectedComponentsWithStats(u8(m), connectivity=4); return u8(np.isin(L, [k for k in range(1, n) if S[k, 4] > a]))
    def solid(m, a): f = big_(1 - m, a); return u8(cv2.GaussianBlur((1 - f) * 255, (0, 0), 2) > 127)
    m0 = face()[0] > .5; hr = (h_ >= 2) & (h_ <= 13) & (s_ > 140) & (v_ > 80) & (v_ < 235); hr[1060:] = False; hr[:, 790:] = False; hr[780:, 170:] = False; hr[650:, 260:] = False; hr &= ~m0; hr = big_(cv2.morphologyEx(u8(hr), cv2.MORPH_CLOSE, el(15)), 2500)
    z = np.zeros((H, W), np.uint8); e = (((h_ >= 14) & (h_ <= 27) & (s_ > 165)) | ((h_ > 160) & (s_ > 130) & (v_ > 90))); z[455:690, 672:785] = e[455:690, 672:785]; z = cv2.morphologyEx(z, cv2.MORPH_CLOSE, el(13)); z = big_(z, 1500)
    fc = cv2.dilate(u8(m0), el(13)); hc = solid(hr | fc, 1200); hole = np.zeros_like(hc)
    bc = ((h_ < 34) & (s_ > 50) & (v_ > 95) | ((h_ > 165) & (s_ > 110) & (v_ > 70))); bc[:655] = False; bc[:, 905:] = False; bc[655:760, 832:] = False; bc[:, :150] = False; bc[655:1075, 100:230] &= ~((h_ <= 13) & (s_ > 140))[655:1075, 100:230]; bc &= ~(cv2.dilate(hr | z, el(5)) > 0); bc = solid(big_(cv2.morphologyEx(u8(bc), cv2.MORPH_CLOSE, el(15)), 6000), 1500)
    bc[700:1050, 100:270] = cv2.morphologyEx(bc, cv2.MORPH_OPEN, el(45))[700:1050, 100:270]
    ho, bo = cv2.dilate(hc, el(19)), cv2.dilate(bc, el(19)); hp, bp = b.copy(), b.copy(); hp[(ho > 0) & (hc == 0)] = ink; bp[(bo > 0) & (bc == 0)] = ink; sk = face()[1]
    ex = np.zeros((H, W), np.uint8); cv2.fillPoly(ex, [np.int32([(120, 560), (250, 560), (215, 690), (175, 800), (140, 830), (120, 760)])], 1); ex &= 1 - ho; hp[ex > 0] = (46, 68, 145); ho |= ex                                          # the lock goes on behind the sleeve
    xs = np.r_[618:660, 792:812]; tp = np.array([np.flatnonzero(bo[640:900, x])[0] + 640 + 5.5 for x in xs]); cf = np.polyfit((xs - 700) / 100., tp, 3); arc = [(x, np.polyval(cf, (x - 700) / 100.)) for x in range(640, 806, 5)]; dr = b[720, 700][::-1] / 255.   # the sleeve's top, whole again under the earring
    def sleeve(c): c.move_to(*arc[0]); [c.line_to(*v) for v in arc]; c.line_to(790, arc[-1][1] + 8); c.line_to(740, 735); c.line_to(660, 715); c.close_path(); c.set_source_rgb(*dr); c.fill(); c.move_to(*arc[0]); [c.line_to(*v) for v in arc]; c.set_source_rgb(*INK); c.set_line_width(11); c.stroke()
    bp = draw(bp, sleeve); sm_ = np.zeros((H, W), np.uint8); cv2.fillPoly(sm_, [np.int32([(x, y - 5) for x, y in arc] + [(790, 740), (660, 720)])], 1); up = np.zeros_like(bo); up[600:720, 664:786] = 1; bo &= 1 - up * (1 - sm_); bo |= sm_
    def ear(c):
        gold, ruby = (.96, .72, .16), (.66, .13, .30); x, y = 735, 564
        for q_ in (-1, 0, 1): c.move_to(x, y + 46); c.line_to(x + 33 * q_, y + (84 if q_ == 0 else 74)); c.set_source_rgb(*INK); c.set_line_width(13); c.stroke_preserve(); c.set_source_rgb(*gold); c.set_line_width(5); c.stroke()
        for q_ in (-1, 0, 1): c.new_path(); c.arc(x + 33 * q_, y + (92 if q_ == 0 else 80), 8, 0, 7); c.set_source_rgb(*gold); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4.5); c.stroke()
        for r_, co in ((1, gold), (.52, ruby)): c.move_to(x, y - 54 * r_); c.line_to(x + 45 * r_, y); c.line_to(x, y + 54 * r_); c.line_to(x - 45 * r_, y); c.close_path(); c.set_source_rgb(*co); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7 if r_ == 1 else 5); c.stroke()
        c.new_path(); c.arc(x, 489, 17, 0, 7); c.set_source_rgb(*gold); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    e0 = np.full_like(b, 255); e1 = draw(np.zeros_like(b), ear); e2 = draw(e0, ear); ea = u8(cv2.absdiff(e1, e2).max(2) < 128); hp = draw(hp, ear); ho0 = ho.copy(); ho |= ea
    def neck(c): c.move_to(398, 560); c.line_to(398, 672); c.line_to(556, 672); c.line_to(556, 560); c.close_path(); c.set_source_rgb(*[v * .93 / 255. for v in sk[::-1]]); c.fill(); c.set_source_rgb(*INK); c.set_line_width(9); [(c.move_to(x, 560), c.line_to(x, 668), c.stroke()) for x in (398, 556)]
    nk = draw(bp, neck); nm = np.zeros((H, W), np.uint8); nm[560:676, 393:561] = 1; nm &= 1 - bo; bp[nm > 0] = nk[nm > 0]; bo |= nm
    g = cv2.dilate(ho | bo | z, el(45)); g[780:1040, 24:240] = 1; g[1040:, 180:] = 0; g[1090:] = 0; g[:, 905:] = 0; bg = b.copy()
    for x0, x1, xs in ((0, 475, slice(24, 30)), (475, 905, slice(830, 838))):
        col = b[:, xs].astype(np.float32).mean(1); yy = np.arange(H); good = ~(((yy > 425) & (yy < 475)) | (yy > (700 if x0 else 1060))); col = np.stack([np.interp(yy, yy[good], col[good, n_]) for n_ in range(3)], 1); bg[:, x0:x1] = col[:, None].round().astype(np.uint8)
    A = lambda m: np.float32(cv2.GaussianBlur(m * 255, (0, 0), 1) / 255.); return (hp, A(ho)), (bp, A(bo)), mix(b, bg, cv2.GaussianBlur(g * 255, (0, 0), 2) / 255.)
EYR = [(376, 392, 58, 34), (562, 392, 58, 34)]
def nod(d):
    """(down, tilt, shoulders down): poses, not sway. The smile's fall drags the head down; the idea lifts it; before the lamp she dips, and pops up on air"""
    if d < 4: return 0., 0., 0.
    if d < 34: return keys(d, (5, 0), (6, -4), (9, 9), (13, 10), (14, 9), (17, 27), (18, 24), (22, 24), (24, 6), (26, 9), (31, 9), (33, 22)), keys(d, (5, 0), (9, -.6), (13, -.6), (17, 3.6), (18, 3.), (22, 3.), (25, -3.), (26, -2.5), (31, -2.5), (33, 0)), keys(d, (6, 0), (9, 5), (14, 5), (17, 13), (22, 13), (25, 6), (31, 6), (33, 11))
    k = d - 34; return -settle(k, 13, 1.5, .42), settle(k, 1.6, 1.5, .4), -settle(k, 6, 1.5, .45)
@once
def weights(): x = np.clip((265 - XX) / 90, 0, 1); x = x * x * (3 - 2 * x); c = np.clip((1010 - YY) / 330, 0, 1); return np.float32(x * np.clip((YY - 330) / 620, 0, 1) ** 1.4), np.float32(c * c * (3 - 2 * c))
@once
def chin():
    """what hangs in front of the body: the face with its outline, and the earring"""
    m = cv2.dilate((face()[0] > .5).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (33, 33))); m[465:700, 680:800] = 1; return cv2.GaussianBlur(np.float32(m), (0, 0), 1)
@once
def back_(): T = cv2.invertAffineTransform(close_base()); v = np.full((H, W), 255, np.uint8); v[:8] = v[-8:] = 0; v[:, :8] = v[:, -8:] = 0; return T, cv2.GaussianBlur(cv2.warpAffine(v, T, (W, H)), (0, 0), 1.5) / 255.
def wide_(im): T, m = back_(); return mix(rd0(P + "5b_3.png"), cv2.warpAffine(im, T, (W, H), flags=cv2.INTER_AREA), m)
def opcam(on, z=1.7, top=1086, cx=540):
    """the operator from behind; the lamp's top at `top`: the whole lamp stays over the apps' captions (y < 1300)"""
    a = rd0(P + ("6a_off.png" if on is False else "6a_on.png")).copy()
    if on is not False: x0, y0, x1, y1 = SCR; h_ = int(W * (y1 - y0) / (x1 - x0)); a[y0:y1, x0:x1] = cv2.resize(on[260:260 + h_], (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA)
    T = np.float32([[z, 0, cx - 418 * z], [0, z, top - 1201 * z]]); return cv2.warpAffine(a, T, (W, H), flags=cv2.INTER_CUBIC), cv2.warpAffine(np.float32(cam_mask()), T, (W, H)).clip(0, 1)
def d_off(d):
    s, de, o = feats(); on = d < 4 or d >= 33; f = s if d < 8 or d >= 34 else de if d < 14 else o; mv = []; k = {7: .7, 21: .6, 22: 1., 32: 1., 33: 1.}.get(d, 0)
    if d == 14: mv.append((ell(475, 552, 110, 60, 20), 475, 552, 0, 0, 6, 1.16, 1.12))
    q = {23: .35, 24: .9, 25: 1.25, 26: 1.05}.get(d, 1. if 26 < d < 33 else 0)                         # the idea: one brow, one corner of the mouth
    if q: mv += [(ell(590, 300, 104, 18, 13), 0, 0, 0, 0, -20 * q), (ell(365, 302, 90, 16, 12), 0, 0, 0, 0, 5 * q), (ell(540, 560, 26, 26, 40), 0, 0, 0, 7 * q, -13 * q)]
    if 34 <= d < 38: mv.append((ell(475, 548, 160, 78, 20), 475, 548, 0, 0, 0, 1 + settle(d - 34, .07, 2.2, .7), 1 + settle(d - 34, .10, 2.2, .7)))
    f = bend(f, *mv) if mv else f; m, sk = face(); t = tuple(sk[::-1] / 255.); f = lid(f, EYR, k, t)
    (hp, ha), (bp, ba), bg = cut(); f = mix(hp, f, m); A_, R_, C_ = nod(d); l1, l2 = nod(d - 1), nod(d - 3); sw = float(np.clip((R_ - l2[0 + 1]) * 5 + (A_ - l1[0]) * .3, -16, 16)); wl, wc = weights()
    if abs(sw) > .3: f, ha = bend(f, (wl, 0, 0, 0, sw, 0)), bend(ha, (wl, 0, 0, 0, sw, 0)).clip(0, 1)                              # the lock is late
    T = cv2.getRotationMatrix2D((470, 670), -R_, 1); T[1, 2] += A_; f, ha = [cv2.warpAffine(v, T, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE) for v in (f, ha)]; ha = ha.clip(0, 1)
    if C_: bp, ba = bend(bp, (wc, 0, 0, 0, 0, C_)), bend(ba, (wc, 0, 0, 0, 0, C_)).clip(0, 1)
    top = cv2.warpAffine(chin(), T, (W, H)); im = mix(mix(mix(bg, f, ha), bp, ba), f, ha * top); im = cam(wide_(im), 900, 530, 716); l, a = opcam(im if on else False); im = mix(im, l, a)
    if on: g = K.redglow(); im = cv2.addWeighted(im, 1, g, .46 if d in (33, 34) else .33, 0)
    else: im = cv2.addWeighted(im, .9, np.full_like(im, (62, 40, 40)), .1, 0)
    return im
@once
def redglow(): g = np.zeros((H, W, 3), np.uint8); cv2.ellipse(g, (540, 1170), (420, 250), 0, 0, 360, (40, 40, 235), -1); return cv2.resize(cv2.GaussianBlur(cv2.resize(g, (270, 480)), (0, 0), 26), (W, H))
K.redglow = redglow
@once
def base3():
    """T.png with the evening on it: Sofia's body, the open jacket, the empty place of the fallen glass from the napkin take (64); the stain on Ruby; wine on his cuffs"""
    im = trio_base(); t = cv2.resize(HF.fixed(64), (W, H), interpolation=cv2.INTER_LANCZOS4); z = 1.42105; t = cv2.warpAffine(t, np.float32([[1 / z, 0, 400 - 540 / z], [0, 1 / z, 850 - 960 / z]]), (W, H), flags=cv2.INTER_AREA)
    im = mix(im, t, poly(((52, 722), (118, 706), (170, 700), (330, 700), (405, 740), (452, 868), (452, 926), (545, 930), (545, 1000), (52, 1000)), 3))
    q = cv2.cvtColor(im, cv2.COLOR_BGR2HSV).astype(int); x0, x1, y0, y1 = 596, 730, 850, 956; k = np.zeros((H, W), np.uint8); hd = ((q[..., 0] < 18) & (q[..., 1] > 50) & (q[..., 2] > 150)) | ((q[..., 0] > 165) & (q[..., 1] > 120)); k[y0:y1, 634:712] = hd[y0:y1, 634:712]; k = cv2.morphologyEx(k, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); _, L, S, _ = cv2.connectedComponentsWithStats(k); k = (L == 1 + S[1:, 4].argmax()).astype(np.uint8); k = cv2.dilate(k, np.ones((7, 7), np.uint8)); hand, km = im.copy(), cv2.GaussianBlur(k * 255, (0, 0), .7) / 255.
    im = patch(im, [((598, 884), (727, 884), (727, 952), (598, 952))], im[970, 620])                       # the card is long gone: under her hand lies the napkin she used
    def nap(c):
        c.move_to(594, 902); [c.line_to(*v) for v in ((622, 884), (652, 892), (690, 878), (716, 896), (708, 918), (726, 944), (690, 940), (664, 956), (640, 942), (608, 950), (614, 924))]; c.close_path(); c.set_source_rgb(.96, .96, .96); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
        c.set_source_rgb(*WINE); [(c.save(), c.translate(x, y), c.scale(a, b), c.arc(0, 0, 1, 0, 7), c.restore(), c.fill()) for x, y, a, b in ((646, 924, 24, 13), (630, 910, 9, 6), (672, 938, 12, 7), (700, 926, 8, 5), (622, 936, 5, 4))]
    im = mix(draw(im, nap), hand, km)
    g = t.copy(); b = np.float32(t[1000:1006, 620:640].reshape(-1, 3).mean(0)); k = np.zeros((H, W), np.uint8); k[914:996, 596:779] = (np.abs(t[914:996, 596:779] - b).max(2) > 26); k[:946, :648] = 0; k[:936, :727] = 0; k[:922] = 0; k[:939, 766:] = 0; k = cv2.morphologyEx(k, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); _, L, S, _ = cv2.connectedComponentsWithStats(k); k = np.isin(L, [n for n in range(1, len(S)) if S[n, 4] > 700]).astype(np.uint8); A = np.float32([[1, 0, -8], [0, 1, 48]])
    im = mix(im, cv2.warpAffine(g, A, (W, H)), cv2.GaussianBlur(cv2.warpAffine(k * 255, A, (W, H)), (0, 0), .7) / 255.)
    def f(c):
        for x, y, r, a, b in ((948, 902, .3, 15, 8), (930, 914, -.4, 9, 5)): c.save(); c.translate(x, y); c.rotate(r); c.scale(a, b); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgb(*WINE); c.fill()
    return draw(im, f)
def shut(c, x, y, r, skin): c.arc(x, y, r, 0, 7); c.set_source_rgb(*skin); c.fill(); c.move_to(x - r * .92, y + 2); c.curve_to(x - r * .4, y + r * .5, x + r * .4, y + r * .5, x + r * .92, y + 2); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
def d_trio(d):
    im = base3(); fc, cl = im[660, 160], im[560, 860]; FC, CL = [tuple(np.float32(v)[::-1] / 255.) for v in (fc, cl)]; im = patch(im, [((190, 648), (312, 648), (304, 706), (200, 706))], fc)
    if d >= 10: im = patch(im, [((800, 584), (926, 584), (926, 628), (800, 628))], cl)
    if d >= 12: im = patch(im, [((800, 660), (922, 660), (922, 706), (800, 706))], im[712, 850] * 0 + im[650, 800]) if 0 else im
    pop = settle(d - 11, .22, 1.7, .5) if d >= 11 else 0; pc = settle(d - 13, .2, 1.7, .5) if d >= 13 else 0; tw = d in (22, 23, 25, 26)
    def f(c):
        gx, gy = (0, 12) if d < 5 else (0, 4) if d == 5 else (0, 0)
        if d == 10: [shut(c, x, 607, 29, FC) for x in (215, 289)]
        else:
            r = 31 if d < 10 else 29; [eye(c, x, 607, r, r + 2, gx, gy, 0, 11 if d < 6 else 10, 4) for x in (215, 289)]
            if tw: c.save(); c.arc(289, 607, 29, 0, 7); c.clip(); c.rectangle(255, 575, 70, 21); c.set_source_rgb(*FC); c.fill(); c.restore(); c.move_to(262, 596); c.curve_to(276, 599, 302, 599, 316, 595); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
        if d < 11:
            q = (.86, 1.08, 1., 1., 1., .96, 1., 1.05, 1., .9, .6)[d]; c.save(); c.translate(252, 676); c.scale(27, 21 * q); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgb(.23, .03, .07); c.fill_preserve(); c.set_source_rgb(.86, .08, .12); c.set_line_width(7); c.stroke()
        else: grin(c, 252, 664, 44 * (1 + pop), 29 * (1 + pop), 3, 4, (.86, .08, .12), 6)
        if d == 10: [shut(c, x, 607, 23, CL) for x in (827, 895)]
        elif d > 10: g = -8 if 26 <= d < 32 else 0; eye(c, 827, 606, 21, 23, g, 1, 10.5, 5.5, 3.6); eye(c, 895, 608, 21, 23, g, 1, 10.5, 5.5, 3.6)
        if d >= 13: grin(c, 861, 666, 50 * (1 + pc), 33 * (1 + pc), 4, 4.5, None, 6)
        fall(c, 975, 1070, d + 4, 13, 8, 3.8, 3)
    im = draw(im, f)
    if d in (29, 30): im = lid(im, [(483, 545, 27, 15), (561, 545, 27, 15)], 1., px(im, 522, 572))
    im = over_cam(im); im = glow(im, 3 + d); w = 920 if d < 10 else 920 - 70 * ss((d - 10) / 3.) - 14 * (d - 13) / 22. * (d > 13)
    if 6 <= d < 10: im = cv2.addWeighted(im, 1, lampflare(), (.75, 1., .7, .35)[d - 6], 0)
    return cam(im, w, 510, 1000 + 30 * ss((d - 10) / 3.))
@once
def lampflare(): g = np.zeros((H, W, 3), np.uint8); cv2.ellipse(g, (418, 1246), (230, 130), 0, 0, 360, (60, 60, 255), -1); return cv2.resize(cv2.GaussianBlur(cv2.resize(g, (270, 480)), (0, 0), 16), (W, H))
@once
def cam_mask():
    on = rd0(P + "6a_on.png"); m = np.zeros((H, W), np.uint8); m[1190:, :] = ((cv2.absdiff(on, rd0(T3)).max(2) > 12)[1190:]) * 255; m[:, 672:] = 0; m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8)); m[1190:1345] = 0; cv2.rectangle(m, (286, 1201), (551, 1297), 255, -1); cv2.fillPoly(m, [np.int32([(330, 1296), (508, 1296), (520, 1332), (556, 1346), (232, 1346), (318, 1332)])], 255); return cv2.GaussianBlur(m, (0, 0), 1) / 255.
def over_cam(im): on = rd0(P + "6a_on.png").copy(); x0, y0, x1, y1 = SCR; h_ = int(W * (y1 - y0) / (x1 - x0)); on[y0:y1, x0:x1] = cv2.resize(im[400:400 + h_], (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA); return mix(im, on, cam_mask())
@once
def doll12(): from e03_film_v3 import open_jacket; return doll_(open_jacket())
def doll_(b):
    """shot 12, the same paper doll: head with all her hair, the lock and the earring | her front (dress, arms) | the terrace behind the head.  the picture is n7b with the open jacket"""
    q = cv2.cvtColor(b, cv2.COLOR_BGR2HSV).astype(int); h_, s_, v_ = q[..., 0], q[..., 1], q[..., 2]; el = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (r, r)); u8 = lambda m: m.astype(np.uint8); ink = np.uint8([v * 255 for v in INK[::-1]])
    def big_(m, a): n, L, S, _ = cv2.connectedComponentsWithStats(u8(m), connectivity=4); return u8(np.isin(L, [k for k in range(1, n) if S[k, 4] > a]))
    box = np.zeros((H, W), bool); box[450:1010, 497:898] = True; hr = (h_ >= 2) & (h_ <= 14) & (s_ > 135) & (v_ > 80) & (v_ < 235) & box; hr[850:, 596:] = False; hr[790:, 640:] = False
    f = np.zeros((H, W), np.uint8); cv2.ellipse(f, (728, 663), (126, 108), 0, 0, 360, 1, -1); f[:560] = 0; hr &= f == 0; hr = big_(cv2.morphologyEx(u8(hr), cv2.MORPH_CLOSE, el(9)), 400)
    sk = b[600:612, 640:660].reshape(-1, 3).mean(0); fc = u8(np.abs(b.astype(int) - sk).max(2) < 34); fc[:565] = 0; fc[776:] = 0; _, L = cv2.connectedComponents(fc, connectivity=4); fc = u8(L == L[606, 650]); c_, _ = cv2.findContours(fc, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); fc[:] = 0; cv2.fillPoly(fc, [cv2.convexHull(max(c_, key=cv2.contourArea))], 1)
    e = u8((((h_ >= 14) & (h_ <= 27) & (s_ > 165)) | ((h_ > 145) & (s_ > 110) & (v_ > 70)))); z = np.zeros_like(e); z[680:785, 842:898] = e[680:785, 842:898]; z = big_(cv2.morphologyEx(z, cv2.MORPH_CLOSE, el(7)), 200)
    hc = cv2.morphologyEx(hr | fc, cv2.MORPH_CLOSE, el(7)); hc = 1 - big_(1 - hc, 900); hc = u8(cv2.GaussianBlur(hc * 255, (0, 0), 1.4) > 127); ho = cv2.dilate(hc, el(13)); zo = cv2.dilate(z, el(9)); hp = b.copy(); hp[(ho > 0) & (hc == 0)] = ink; hp[(zo > 0) & (z == 0) & (ho == 0)] = ink; al = ho | zo
    fr = u8(((h_ < 34) & (s_ > 45) & (v_ > 120)) | (((h_ > 160) | (h_ < 3)) & (s_ > 110))); fr[:782] = 0; fr[:, :560] = 0; fr[:, 905:] = 0; fr[1010:] = 0; fr &= 1 - cv2.dilate(hr | z, el(5)); fr = big_(cv2.morphologyEx(fr, cv2.MORPH_CLOSE, el(9)), 4000); fo = cv2.dilate(fr, el(13)) & (1 - u8(hc))
    g = cv2.dilate(al, el(27)); g[:, :489] = 0; g[782:, 600:] = 0; g[1040:] = 0; bg = b.copy(); yy = np.arange(H)
    for x0, x1, xs, no in ((485, 890, slice(490, 496), ()), (890, 930, slice(919, 925), ((655, 702),))):
        col = b[:, xs].astype(np.float32).mean(1); good = np.ones(H, bool)
        for a, c in no: good[a:c] = False
        ok = (q[:, xs.start + 2, 0] > 100) | (v_[:, xs.start + 2] < 60) | (yy < 450); good &= ok; bg[:, x0:x1] = np.stack([np.interp(yy, yy[good], col[good, n_]) for n_ in range(3)], 1)[:, None].round().astype(np.uint8)
    A = lambda m: np.float32(cv2.GaussianBlur(m * 255, (0, 0), .8) / 255.); ch = cv2.dilate(fc, el(19)) | cv2.dilate(z, el(15)); return b, (hp, A(al)), A(fo), mix(b, bg, cv2.GaussianBlur(g * 255, (0, 0), 1.2) / 255.), A(ch)
TILT = ((0, 0), (3, -1.6), (4, -2.2), (8, 2.6), (10, 2.0), (17, 2.0), (20, .6)); DOWN = ((0, 0), (3, -3), (5, -4), (8, 6), (10, 4), (17, 4), (20, 1))
def d12(d):
    """how THOUGHTful: up on the first word, down and to the side on the second; the lock follows a drawing later"""
    b, (hp, ha), fo, bg, ch = doll12(); t = d + F.HALF[0] * .5; R_, A_ = keys(t, *TILT), keys(t, *DOWN); sw = float(np.clip((R_ - keys(t - 2, *TILT)) * 2.6, -9, 9))
    f = mouth(hp, "thoughtful", d, 726, 711, 113, (652, 688, 800, 778), (640, 700)); w = np.float32(np.clip((640 - XX) / 60, 0, 1) * np.clip((YY - 620) / 380, 0, 1)); ha = np.float32(ha)
    if abs(sw) > .2: f, ha = bend(f, (w, 0, 0, 0, sw, 0)), bend(ha, (w, 0, 0, 0, sw, 0)).clip(0, 1)
    T = cv2.getRotationMatrix2D((728, 790), -R_, 1); T[1, 2] += A_; f, ha, ct = [cv2.warpAffine(v, T, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE) for v in (f, ha, np.float32(ch))]; ha = ha.clip(0, 1); im = mix(mix(mix(bg, f, ha), b, fo), f, ha * ct.clip(0, 1))
    dab = 9 if d < 9 and d // 2 % 2 else 0; im = bend(im, (ell(690, 1175, 62, 62, 26), 690, 1100, 0, 0, dab)) if dab else im; im = draw(im, lambda c: fall(c, 696, 1262, d, 12, 9, 2.6, 3))
    return M.bubble(im, "12 %d" % d, "How thoughtful.", (708, 615, 160), (726, 725), [(330, 700, 165)], below=True, chin=(363, 379), pin=(232, 397, 466, 449)) if M.said("thoughtful", d) else im
R13[:] = R13[1:]
DRAW.update({"12": d12, "off": d_off, "trio": d_trio})
if __name__ == "__main__": [DRAW.pop(n) for n in list(DRAW) if n not in {c[0] for c in CU}]
if __name__ == "__main__": F.main()
