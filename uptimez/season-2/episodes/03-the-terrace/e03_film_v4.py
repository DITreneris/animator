"""E03 film v4, 26 s, 390 drawings: on air everybody smiles, whatever happens.  python3 e03_film_v4.py <dir> [shots] | list
Rules of this cut: a head moves with all its hair or not at all; the terrace never moves; the LIVE lamp stays above y 1440."""
import subprocess
import e03_heart_v4 as Q
from e03_heart_v4 import *
import e03_film_v3 as V
CU = [("1", 9), ("2", 14), ("lens", 20), ("dive", 11), ("3", 18), ("4", 24), ("ins", 14), ("5", 11), ("6", 26), ("8", 11), ("8b", 15), ("drop", 7), ("9", 8), ("10", 27), ("off", 45), ("12", 21), ("13", 25), ("14", 9), ("trio", 35), ("15", 14), ("16", 26)]
a_ = 0; C_ = []
for n_, k_ in CU: C_.append((n_, a_, k_)); a_ += k_
assert a_ == 390, a_
M.CUTS[:] = C_
M.heads = F.heads = lambda im, *a, **k: im                                                            # no nods cut out of a painting: they left the hair behind
# ---- the pour (2, lens, 15): the take's own lamp stands under the captions, so the operator stands in front of it, higher
def lamp_up(im, pulse=0):
    o = im.copy(); o[1690:, :690] = im[1688:1689, :690]; l, a = opcam(o, 1.0, 1292, 420); g = lampglow(); o = cv2.addWeighted(o, 1, g, .30 + pulse, 0); return mix(o, l, a)
@once
def lampglow(): g = np.zeros((H, W, 3), np.uint8); cv2.ellipse(g, (420, 1342), (230, 130), 0, 0, 360, (45, 45, 240), -1); return cv2.resize(cv2.GaussianBlur(cv2.resize(g, (270, 480)), (0, 0), 18), (W, H))
def d2(d): return lamp_up(cam(F.big(F.L2[d]), 1050, 555, 940))
def d15(d): return lamp_up(F.d15(d))
def d_lens(d):
    """the fright; the eyes jump to the lens; a blink; the grin comes on; the hand hurts, a glance at it; back to the lens, wider"""
    if d < 2: return lamp_up(cam(F.big(50), 1050, 555, 940))
    X = lambda v: (380 + v / 2) * 1.5; Y = lambda v: (290 + v / 2) * 1.5; pulse = {2: .55, 3: .35, 4: .12}.get(d, 0)
    if d < 6:
        im = F.big(50).copy(); im = draw(im, lambda c: [eye(c, x, (290 + 132) * 1.5, 39, 45, 0, 2, 18, 9) for x in ((380 + 122) * 1.5, (380 + 210) * 1.5)]); return lamp_up(cam(im, 1050, 555, 940), pulse)
    im = F.big(110).copy(); sk = im[int((290 + 95) * 1.5), int((380 + 175) * 1.5)]; SK = tuple(np.float32(sk)[::-1] / 255.); p = settle(d - 7, .2, 1.7, .5) if d >= 7 else -.35; q = settle(d - 16, .12, 1.8, .5) if d >= 16 else 0; look_ = (7, 17) if 12 <= d < 15 else (0, 1)
    im = patch(im, [((X(208), Y(196)), (X(328), Y(196)), (X(328), Y(312)), (X(208), Y(308))), ((X(380), Y(212)), (X(500), Y(212)), (X(500), Y(322)), (X(380), Y(318)))], sk)
    def f(c):
        for x, y in ((266, 262), (440, 268)):
            if d in (6, 15): Q.shut(c, X(x), Y(y), 40, SK)
            else: eye(c, X(x), Y(y), 37, 41 + 60 * q, *look_, 17, 8.5)
        grin(c, X(355), Y(432), 104 * (1 + p * .6 + q), 74 * (1 + p + q), 8, 8, None, 7); fall(c, 1037, 1660, d, 9, 11, 5, 3)
    return lamp_up(cam(draw(im, f), 1050, 555, 940), pulse)
def dive4(d): return M.dive(d * 19 / 10.5)
def d3(d): return M.d3(min(29, d * 1.68))
def ddrop4(d): return M.ddrop(d * 8 / 6.5)
# ---- 4: "I have a friend.": Ruby's head is the same doll as in shot 12, the painting enlarged into that shot's space and back
S4 = np.float32([[1.42105 / 1.0201, 0, (540 - 400 * 1.42105 + 28.7) / 1.0201], [0, 1.42105 / 1.0201, (960 - 850 * 1.42105 + 125.4) / 1.0201]])
@once
def doll4(): return doll_(cv2.warpAffine(V.wet(T3), S4, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE))
T4 = ((0, 0), (4, 0), (6, -1.8), (10, 2.2), (13, 1.6), (18, 1.6), (21, 0)); D4 = ((0, 0), (4, 0), (6, -3), (10, 4), (13, 3), (18, 3), (21, 0))
def d4(d):
    if d < 3: im = V.wet(P + "n2b.png")
    else: u = (.35, .8)[d - 3] if d < 5 else 1.; im = bend(V.wet(T3), (poly(((640, 800), (690, 860), (725, 890), (718, 945), (608, 945), (610, 905), (640, 890)), 12), 640, 700, 0, -12 * (1 - u), -9 * (1 - u)))
    im = lid(im, M.EYC, bl(d, 19), px(im, 858, 640)); t = d + F.HALF[0] * .5
    if 4 < d < 22:
        b, (hp, ha), fo, bg, ch = doll4(); im1 = mouth(im, "friend", d, 520, 595, 84, (472, 584, 568, 638), (455, 572)); up = lambda v: cv2.warpAffine(v, S4, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); f = up(im1); ring = np.abs(hp.astype(int) - b).max(2) > 0; f[ring] = hp[ring]
        R_, A_ = keys(t, *T4), keys(t, *D4); sw = float(np.clip((R_ - keys(t - 2, *T4)) * 2.6, -9, 9)); w = np.float32(np.clip((640 - XX) / 60, 0, 1) * np.clip((YY - 620) / 380, 0, 1)); ha = np.float32(ha)
        if abs(sw) > .2: f, ha = bend(f, (w, 0, 0, 0, sw, 0)), bend(ha, (w, 0, 0, 0, sw, 0)).clip(0, 1)
        T = cv2.getRotationMatrix2D((728, 790), -R_, 1); T[1, 2] += A_; f, ha, ct = [cv2.warpAffine(v, T, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE) for v in (f, ha, np.float32(ch))]; ha = ha.clip(0, 1); o = mix(mix(mix(bg, f, ha), up(im), fo), f, ha * ct.clip(0, 1))
        z = np.float32(poly(((489, 440), (935, 440), (935, 800), (900, 1010), (489, 1010)), 3)); B4 = cv2.invertAffineTransform(S4); im = mix(im, cv2.warpAffine(o, B4, (W, H), flags=cv2.INTER_AREA), cv2.warpAffine(z, B4, (W, H)))
    im = cam(M.seat(im, d, 5), *F.CAM); w, cx, cy = F.CAM; z = W / w; q = lambda x, y, *r: (540 + (x - cx) * z, 960 + (y - cy) * z, *[v * z for v in r])
    return M.bubble(im, "4 %d" % d, "I have a friend.", q(508, 540, 128), q(520, 600), [q(225, 600, 122), q(862, 600, 125)], below=True, chin=(256, 337), pin=(159, 360, 379, 412)) if M.said("friend", d) else im
# ---- the card knocks the contract off, close on the table
def d_ins(d):
    kx = 540 if d < 4 else keys(d, (4, 440), (5, 250), (7, -150), (9, -205), (11, -190)); kr = 0 if d < 4 else keys(d, (4, 6), (7, 15), (10, 17)); cx = 9999 if d < 2 else keys(d, (2, 1330), (3, 1090), (4, 850), (5, 740), (7, 545), (9, 565)); cr = keys(d, (2, -13), (4, -9), (7, 5), (9, 3)); return K.insert(kx, kr, cx, cr, 640 if d in (4, 5) else 0, 3 if d in (2, 3, 4) else 2 if d == 5 else 0)
def d5(d):
    """Tomas's painting of the card in his hands, framed so the whole card stands over the captions"""
    z = 400 + settle(d, 26, 1.7, .5); a = V.cardcu(); k = 1080 / z; im = cv2.warpAffine(a, np.float32([[k, 0, 540 - 1158 * k], [0, k, 960 - 1045 * k]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); return cv2.addWeighted(im, 1.6, cv2.GaussianBlur(im, (0, 0), 3), -.6, 0)
# ---- the hit: her head jumps whole; the same hit runs on Dad's set
def hit(e):
    """5b, before any camera: e 0 calm, 1-4 the wine arriving, then the stain and her head thrown back and settling"""
    a, b = rd0(P + "5b_2.png"), rd0(P + "5b_1.png")
    if e < 1: im = b
    elif e < 5: r = np.hypot(XX - 335, YY - 1060); k = (150, 330, 520, 2000)[e - 1]; im = mix(a, b, np.clip((r - k) / 8, 0, 1) * (YY < 1130) * (np.abs(cv2.absdiff(a, b).max(2)) > 0)) if e < 4 else a
    else:
        (hp, ha), (bp, ba), bg = cut(); j = e - 5; R_ = -settle(j, 3.6, 1.5, .4); A_ = -settle(j, 15, 1.5, .45); sw = float(np.clip((R_ + settle(j - 2, 3.6, 1.5, .4) if j >= 2 else R_ * .8) * 4, -15, 15)); wl, _ = weights(); f, ha = bend(hp, (wl, 0, 0, 0, sw, 0)), bend(ha, (wl, 0, 0, 0, sw, 0)).clip(0, 1)
        T = cv2.getRotationMatrix2D((470, 670), -R_, 1); T[1, 2] += A_; f, ha = [cv2.warpAffine(v, T, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE) for v in (f, ha)]; ha = ha.clip(0, 1); im = wide_(mix(mix(mix(bg, f, ha), bp, ba), f, ha * cv2.warpAffine(chin(), T, (W, H))))
    return draw(im, lambda c: [fall(c, x, y, e - 6 + o, 40, r, 4.4) for x, y, r, o in ((470, 1010, 11, 0), (560, 1040, 12, 3), (610, 1000, 10, 1))]) if e >= 6 else im
def d8(d): e = d + 1; return cam(hit(e), keys(e, (0, 1010), (4, 1070)), 530, 940)
@once
def room(e): M.office(); cv2.imwrite("/tmp/e03w/tv_%d.png" % (100 + e), cam(hit(e), 1290, 530, 900)); return M.nodad(100 + e)
def dad(i, e, look):
    n = room(e); o = M.body(n, i)
    if look: L = M.office()[2]; o = mix(o, L, poly(((60, 720), (640, 720), (640, 1065), (520, 1062), (500, 1100), (447, 1128), (387, 1144), (270, 1118), (212, 1062), (60, 1058)), 3))
    o[1470:] = n[1470:]; return n, o
def d9(d): return dad(d, max(0, d - 1), False)[1]
def d10(d):
    """he stops counting; the set goes on with the hit; the line"""
    n, im = dad(13 if d else 12, min(18, d + 7), d >= 1); c, e = code("paying", d)
    if e > .05 and d >= 1:
        o = {"A": 26, "E": 18, "O": 24, "U": 13, "C": 13, "F": 7, "M": 0, "": 0}[c] * (.35 + .85 * e)
        if o > 3:
            def f(k): k.rectangle(322, 1062, 78, 22); k.set_source_rgb(*px(im, 360, 1045)); k.fill(); k.save(); k.translate(360, 1073); k.scale(33, o / 2 + 3); k.arc(0, 0, 1, 0, 7); k.restore(); k.set_source_rgb(.24, .05, .06); k.fill_preserve(); k.set_source_rgb(*INK); k.set_line_width(7); k.stroke()
            im = draw(im, f)
    im = lid(im, [(300, 958, 38, 26), (420, 958, 38, 26)], bl(d, 22), px(im, 360, 1000)); up = 5 * e
    if up > .3:                                                                                       # he moves, the wall and the set do not
        m = np.float32(cv2.GaussianBlur(cv2.morphologyEx((cv2.absdiff(im, n).max(2) > 6).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)) * 255, (0, 0), .8) / 255.); w = np.float32(np.clip((1230 - YY) / 90, 0, 1)); im = mix(n, bend(im, (w, 0, 0, 0, 0, up)), bend(m, (w, 0, 0, 0, 0, up)).clip(0, 1))
    return M.bubble(im, "10 %d" % d, "I'm paying her.", (359, 963, 172), (360, 1077), safe=(M.speech.SAFE[0], M.speech.SAFE[1], 464, M.speech.SAFE[3])) if d >= 1 and M.said("paying", d) else im
code = lambda *a: M.code(*a)
DRAW.update({"1": M.d1, "2": d2, "lens": d_lens, "dive": dive4, "3": d3, "4": d4, "ins": d_ins, "5": d5, "6": F.d6, "8": d8, "8b": F.d8b, "drop": ddrop4, "9": d9, "10": d10, "15": d15, "16": M.d16})
if __name__ == "__main__": [DRAW.pop(n) for n in list(DRAW) if n not in {c[0] for c in CU}]; F.main()
