"""Ruby TV 6, The Debate: the rhythm draft. The board's drawings and Tomas's take on the voices' own lengths; Ruby's lips move, Cain's jaw too.
python3 draft.py <work dir> [stills t ...]   -> film.wav, <work dir>/draft.mp4"""
import os, sys, math, json, cairo, subprocess, cv2, numpy as np, soundfile as sf, scipy.signal as sg
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); a_ = sys.argv; W_ = a_[1]; os.makedirs(W_, exist_ok=True); import board as B, tug, herhead
W, H, FP = 1080, 1920, 30; VO = B.H_ + '/voices/'; lay, cam, cain = B.lay, B.cam, B.cain; HUG = cv2.imread(B.H_ + '/art/cain_hug.png', -1); HUG = np.vstack([HUG, np.repeat(HUG[-4:-3], 700, 0)]); TUG = tug.read()
for _f in TUG:                                                                                    # her shoes are black in the armchair, so black here too
    z = _f[1620:, :540]; q = z[..., :3].astype(int); m = (q[..., 2] > 70) & (q[..., 1] < 95) & (q[..., 2] - q[..., 1] > 55) & (q[..., 0] < 95); g_ = (q[..., 2] * .16 + 10).clip(0, 60).astype(np.uint8); z[m, 0], z[m, 1], z[m, 2] = (g_ + 6)[m], g_[m], (g_ + 2)[m]
KEYS = 'hi i1 i2 i3 low yes1 high yes2 bag no1 no2 have yes3 fin'.split(); A = {k: sf.read(VO + k + '.wav') for k in KEYS}; D = {k: len(a) / s for k, (a, s) in A.items()}
_n = dict(np=np, math=math, json=json, sf=sf, VOX=VO, sm=lambda u: (lambda u: u * u * (3 - 2 * u))(min(1., max(0., u)))); exec(open(B.S2 + '/ruby-tv/01-otto/film/lips.py').read().split('from moves import *')[1], _n); Say, POSE, draw_ruby = _n['Say'], _n['POSE'], _n['draw_ruby']
CUT, S = [], {}; t = 0.; KR, CL, KL = .34, .84, 1.86                                     # the first kick, the bag hits something out there, the second kick
def shot(n, *L, pre=.10, post=.18):
    """whoever speaks is in the picture (Tomas, 27 Dec: "kas kalba o kas spardo?")"""
    global t; CUT.append((n, t)); t += pre
    for l in L:
        if isinstance(l, str): S[l] = t; t += D[l]
        else: t += l
    t += post
shot('hello', 'hi', .10, 'i1', .16, post=0); S['i2'] = t; t += .92; CUT.append(('guest', t)); t = S['i2'] + D['i2'] + .22; shot('promise', 'i3', pre=.04, post=.14); PR = [CUT[-1][1], S['i3']]
shot('q1', 'low', pre=.05, post=.04); shot('a1', 'yes1', pre=.12, post=.18); shot('q2', 'high', pre=.05, post=.04); shot('a2', 'yes2', pre=.12, post=.62)
shot('q3', 'bag', pre=.08, post=.10); CUT.append(('bagq', t)); t += .60; CUT.append(('wig', t)); W0 = t; S['no1'] = W0 + 2.12; t = S['no1'] + D['no1'] + .22; CUT.append(('kick', t)); K0 = t; S['no2'] = K0 + KL; t = K0 + KL + .86
shot('q4', 'have', pre=.62, post=.06); CUT.append(('dash', t)); t += .42; shot('hug', .22, 'yes3', post=.30); CUT.append(('tug1', t)); T1 = t; t += 10 / 12 + .10; S['fin'] = t; t += D['fin'] + .16; CUT.append(('tug2', t)); T2 = t
P2 = [18, 19, 20, 21, 22, 22, 23, 23, 24, 24, 25, 26, 27, 28, 29, 30, 31, 32, 32, 32, 32, 32, 32, 32]; UP_, DN_ = .34, .46; T3 = T2 + 20 / 12; t = T3 + UP_ + DN_; END = math.ceil(t * FP) / FP; CUT = [(n, round(x * FP) / FP) for n, x in CUT]; AT = dict(CUT); SAY = {k: Say(k, S[k]) for k in KEYS}
TXT = dict(hi=(None, 'Good morning!'), i1=(None, 'Everybody complains|about taxes!'), i2=(None, 'Our guest today:'), i3=(None, 'He promises to fix|everything.'), low=(None, 'Lower taxes?'), yes1=('CAIN', 'Yes.'), high=(None, 'Higher taxes?'), yes2=('CAIN', 'Yes!'), bag=(None, 'Is this your bag?'), no1=('CAIN', 'No.'), no2=('CAIN', 'No!'), have=(None, 'Can I have it?'), yes3=('CAIN', 'Yes.'), fin=(None, 'Finally! Both sides agree.'))
_a, _s = A['i3']; _e = np.convolve(np.abs(_a), np.ones(1200) / 1200, 'same'); _q = np.where(_e < .008)[0]; _q = _q[(_q > .35 * len(_a)) & (_q < .8 * len(_a))]; I3 = (_q.mean() if len(_q) else .6 * len(_a)) / _s      # the pause between her two sentences
CUT = sorted(CUT + [('before', round((S['i3'] + I3) * FP) / FP)], key=lambda c: c[1]); AT = dict(CUT)
HOP1, HOP2 = S['i3'] + I3 - .56, S['yes2'] + D['yes2'] - .04                                            # when he lies the hair lifts: a little, more, then it flies (Tomas, 27 Dec: start with the wig)
def hop(t, t0, Q, f, n): i = int((t - t0) * f + 1e-6); return Q[i] if 0 <= i < len(Q) and t >= t0 else n
DROP, LIFT, LIFT2 = [25, 25, 26, 26, 27, 28, 29, 30, 31, 32], [31, 30, 28, 28, 30, 31], [31, 30, 28, 28, 28, 30, 31, 32]
sm = lambda u: (lambda u: u * u * (3 - 2 * u))(min(1., max(0., u))); out3 = lambda u: 1 - (1 - min(1., max(0., u))) ** 3
def env(k, t): a, s = A[k]; i = int((t - S[k]) * s); return 0. if i < 0 or i >= len(a) else min(1., float(np.sqrt((a[max(0, i - 700):i + 700] ** 2).mean())) / .16)
mem = {}
def keep(k, f):
    if k not in mem: mem[k] = f()
    return mem[k].copy()
def desk(im): im[1354:] = B.ROOM[1354:]; return im
def lips_at(im, p, x, y, k):
    """Ruby's drawn mouth, its corners' middle on (x, y)."""
    w, h0, h1 = int(150 * k), int(45 * k), int(130 * k); b = np.zeros((h0 + h1, 2 * w, 4), np.uint8); s = cairo.ImageSurface.create_for_data(b, cairo.FORMAT_ARGB32, 2 * w, h0 + h1); c = cairo.Context(s); c.translate(w, h0); c.scale(k, k); draw_ruby(c, p); s.flush(); x, y = int(round(x)), int(round(y)); z = im[y - h0:y + h1, x - w:x + w]; a = b[..., 3:] / 255.; z[:] = (z * (1 - a) + b[..., :3]).clip(0, 255); return im
def ruby(n, t, *ks, bl=()):
    """a library picture that speaks: skin over the painted mouth, our lips on the sounds' own times, a blink, a nod on the stressed syllables."""
    im = keep('R' + n, lambda: B.ruby(n)); Y = 238; p = None; nod = 0.
    for k in ks: q = SAY[k].pose(t); p = q if q is not None else p; nod += _n['beats'](SAY[k], t)
    sk = tuple(int(v) for v in np.median(im[Y + 505:Y + 515, 320:340].reshape(-1, 3), 0)); cv2.ellipse(im, (465, Y + 556), (122, 58), 0, 0, 360, sk, -1, cv2.LINE_AA); cv2.ellipse(im, (465, Y + 529), (122, 26), 0, 0, 360, sk, -1, cv2.LINE_AA); im[Y + 470:Y + 501] = keep('R' + n, lambda: 0)[Y + 470:Y + 501]; im = lips_at(im, POSE[''] if p is None else p, 465, Y + 527, 1.)
    if any(0 <= t - b < .12 for b in bl):
        for x in (366, 566): cv2.ellipse(im, (x, Y + 374), (98, 54), 0, 0, 360, sk, -1, cv2.LINE_AA); cv2.ellipse(im, (x, Y + 362), (66, 28), 0, 12, 168, (23, 28, 41), 9, cv2.LINE_AA)
        im[Y + 400:Y + 433, 404:524] = sk; im[Y + 420:Y + 446, 300:428] = sk; im[Y + 420:Y + 446, 502:632] = sk; im[Y + 434:Y + 501, 430:500] = keep('R' + n, lambda: 0)[Y + 434:Y + 501, 430:500]
    d = 7 * nod + 1.5 * math.sin(t * 2.4); o = cv2.warpAffine(im, np.float32([[1.02, 0, -10.8], [0, 1.02, -14 + d]]), (W, H), borderMode=cv2.BORDER_REPLICATE); return o
MO = dict(turn_01=(372, 249), turn_02=(372, 249), turn_03=(321, 238), turn_08=(270, 249), smile_L_01=(300, 255), smile_R_01=(343, 254))
def man(im, n, x, talk=0., k=1.36, y=B.FLOOR):
    """Cain; talk 0..1 opens his drawn mouth."""
    return lay(im, mouth(n, talk), k, x, y, 320, 728)
def mouth(n, talk):
    q = cain[n]
    if talk > .05 and n in MO: mx, my = MO[n]; Y_, X_ = np.mgrid[0:q.shape[0], 0:q.shape[1]].astype(np.float32); r = np.sqrt(((X_ - mx) / 34) ** 2 + ((Y_ - my) / 26) ** 2); w = np.clip(1.25 - r, 0, 1); w = np.clip(w * 1.6, 0, 1); q = cv2.remap(q, X_, Y_ - (Y_ - my + 5) * w * (1 - 1 / (1 + .75 * talk)), cv2.INTER_LINEAR)
    return q
RX = 812                                                                                           # where he stands
SIT = {}
def sit(n):
    """picture n (1-36) of Tomas's second video (Interview.mp4, 27 Dec: 36 drawings, 8 a second); the half windows left behind the flying hair are painted over."""
    if n not in SIT:
        im = cv2.imread(B.H_ + '/take/sit/%02d.jpg' % n)
        if 22 <= n <= 31: z = im[664:704, 830:984]; m = (z[..., 2] > 200) & (z[..., 1] > 165) & (z[..., 0] < 190) & (z[..., 2].astype(int) - z[..., 0] > 55); m = cv2.dilate(m.astype(np.uint8), np.ones((7, 7))) > 0; m[:, 0:0] = 0; hair = (np.abs(z.astype(int).max(-1) - z.astype(int).min(-1)) < 60) & (z[..., 0] > 150); m &= ~(cv2.dilate(hair.astype(np.uint8), np.ones((3, 3))) > 0); z[m] = (95, 88, 156)
        SIT[n] = im
    return SIT[n].copy()
def plate():
    """the studio without people: every wall runs on behind them."""
    im = sit(1); im[640:1055, 100:640] = im[640, 100:640]; im[787:1055, 392:498] = im[830, 470]; im[988:1055, 100:182] = im[1000, 40]; im[652:1055, 640:985] = im[655, 640:985]; im[1055:1316] = im[1055:1316, 562:563]; im[1316:] = np.median(im[1750:1900].reshape(-1, 3), 0); return im
PL = plate()
sys.path.insert(0, B.S2 + '/runway/reusable/ruby-mic'); import ruby_mic as RM
import types; sys.modules['lips'] = types.SimpleNamespace(draw_ruby=draw_ruby)
RIG = RM.Rig(); HEAD = [(860, 46), (930, 48), (1002, 71), (1053, 112), (1086, 163), (1098, 210), (1097, 252), (1088, 292), (1087, 332), (1078, 380), (1080, 400), (1070, 418), (1068, 440), (1079, 460), (1076, 482), (1058, 489), (1040, 478), (1037, 452), (1047, 428), (1036, 416), (1012, 456), (987, 484), (947, 516), (906, 533), (865, 539), (824, 535), (788, 522), (755, 506), (727, 517), (702, 534), (688, 554), (682, 572), (682, 602), (668, 642), (660, 682), (660, 710), (673, 740), (685, 775), (680, 806), (650, 834), (625, 842), (600, 836), (579, 806), (578, 773), (587, 735), (594, 709), (573, 705), (541, 684), (528, 650), (530, 618), (547, 579), (550, 551), (540, 517), (523, 472), (522, 433), (533, 402), (550, 373), (555, 340), (553, 310), (560, 285), (555, 250), (557, 208), (575, 162), (606, 116), (647, 80), (698, 57), (760, 50)]
HM = np.zeros((1080, 1920), np.uint8); cv2.fillPoly(HM, [np.int32(HEAD)], 255, cv2.LINE_AA)
OLD = [(310, 726), (362, 736), (403, 763), (428, 800), (433, 830), (428, 862), (427, 900), (419, 925), (422, 948), (408, 955), (397, 948), (384, 968), (345, 992), (300, 1002), (270, 990), (269, 1002), (262, 1009), (226, 1016), (228, 1045), (218, 1080), (220, 1110), (226, 1140), (222, 1158), (200, 1166), (182, 1168), (150, 1157), (163, 1148), (176, 1133), (178, 1110), (173, 1102), (138, 1100), (115, 1077), (117, 1050), (125, 1020), (122, 990), (109, 960), (111, 935), (125, 905), (127, 860), (130, 810), (147, 773), (183, 742), (225, 729), (270, 729)]
HK = .53; HX, HY = 318.5 - RM.MOUTH[0] * HK, 946 - RM.MOUTH[1] * HK
def bare():
    """his picture without her head: the studio, the chair, her neck and her shoulder run on behind it."""
    im = cv2.imread(B.H_ + '/take/sit/01.jpg'); m = np.zeros(im.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32(OLD)], 255); m = cv2.dilate(m, np.ones((7, 7))) > 0; Y, X = np.mgrid[:im.shape[0], :im.shape[1]]
    INK, CR, SH, SK, DK = (22, 30, 52), [int(v) for v in im[1040, 385]], [int(v) for v in im[1118, 146]], [int(v) for v in im[1020, 285]], [int(v) for v in im[900, 450]]
    u = m & (Y < 1054); im[u] = PL[u]; im[m & (Y < 1054) & (Y > 787) & (X > 207)] = DK; im[m & (Y >= 1054)] = SH; im[m & (Y >= 1054) & (Y < 1074) & (X < 200)] = [int(v) for v in im[1066, 96]]
    im = big(im, 90, 960, 420, 1190, lambda c, P: (cv2.line(c, P(94, 1054), P(200, 1055), INK, 24, cv2.LINE_AA),
        cv2.fillPoly(c, [np.int32([P(*p) for p in ((263, 980), (338, 980), (338, 1016), (268, 1016), (261, 1012))])], SK, cv2.LINE_AA), cv2.line(c, P(263, 984), P(262, 1009), INK, 16, cv2.LINE_AA),
        cv2.fillPoly(c, [np.int32([P(*p) for p in ((180, 1145), (240, 1140), (240, 1160), (205, 1178), (182, 1178))])], SK, cv2.LINE_AA), cv2.line(c, P(180, 1146), P(178, 1178), INK, 18, cv2.LINE_AA),
        cv2.fillPoly(c, [np.int32([P(*p) for p in ((234, 1015), (212, 1028), (199, 1052), (190, 1100), (184, 1150), (204, 1158), (235, 1150), (235, 1040), (229, 1018))])], CR, cv2.LINE_AA),
        cv2.polylines(c, [np.int32([P(*p) for p in ((258, 1011), (234, 1015), (212, 1028), (199, 1052), (190, 1100), (184, 1150), (204, 1158), (222, 1157))])], False, INK, 18, cv2.LINE_AA), cv2.line(c, P(226, 1070), P(222, 1140), INK, 14, cv2.LINE_AA)))
    o = cv2.imread(B.H_ + '/take/sit/01.jpg'); k = np.zeros(m.shape, np.uint8); cv2.fillPoly(k, [np.int32([(236, 1024), (262, 1013), (290, 1030), (350, 1024), (350, 1190), (240, 1190), (232, 1150), (236, 1100)])], 255); k = k > 0; im[k] = o[k]; g = im[:1050, 180:210].copy(); im = herhead.skin(im, 420); im[:1050, 180:210] = g; return im
def big(im, x0, y0, x1, y1, f, k=4):
    c = cv2.resize(im[y0:y1, x0:x1], None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC); f(c, lambda x, y: (int((x - x0) * k), int((y - y0) * k))); im[y0:y1, x0:x1] = cv2.resize(c, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA); return im
def head(gaze, blink, p):
    """our Ruby's own head (the rig of ruby-mic): Gemini drew her another face (Tomas, 27 Dec: "ruby veidas kitoks")."""
    q = RIG.draw(math.radians(85), math.radians(95), math.radians(90), gaze, None if p is None else np.array(p, float), 1. if blink else 0.)[420:].copy()
    if blink:                                                                                      # the rig leaves the lashes of the open eye
        [cv2.rectangle(q, (x0, 272), (x1, y1), (*[int(v) for v in RIG.sk], 255), -1) for x0, x1, y1 in ((728, 872, 360), (872, 900, 347), (900, 1012, 360))]
        for x in (813, 950): cv2.ellipse(q, (x, 316), (46, 20), 0, 12, 168, (*RM.INK, 255), 8, cv2.LINE_AA)
    cv2.polylines(q, [np.int32([(770, 507), (795, 517), (824, 525), (865, 529), (900, 525)])], False, (*RM.INK, 255), 12, cv2.LINE_AA)
    q[..., 3] = np.minimum(q[..., 3], HM); return q
def nodded(d):
    """her head turned d degrees about her chin."""
    r_ = math.radians(d); R = np.array([[math.cos(r_), -math.sin(r_)], [math.sin(r_), math.cos(r_)]]) * HK; q = np.array([865., 539.]); return np.float32(np.hstack([R, (q * HK + (HX, HY) - R @ q)[:, None]]))
def ruby_sit(im, gaze=0., blink=False, p=None, nod=0.):
    k = 'hd%d%d' % (gaze > .5, blink); q = keep(k, lambda: head(gaze, blink, None)) if p is None else head(gaze, blink, p); f = keep('bare', bare); mic = keep('mic', lambda: cv2.imread(B.H_ + '/take/sit/01.jpg')[966:1030, 292:350]); im[960:, :470] = np.where((np.arange(im.shape[1])[None, :470, None] < 430), f[960:, :470], im[960:, :470]); im[:960, :470] = f[:960, :470]; a = q[..., 3:].astype(np.float32) / 255; w = cv2.warpAffine(np.dstack([q[..., :3] * a, q[..., 3:]]).astype(np.float32), nodded(nod), (im.shape[1], im.shape[0]), flags=cv2.INTER_AREA); a = (w[..., 3:] / 255).clip(0, 1); im = (im * (1 - a) + w[..., :3]).clip(0, 255).astype(np.uint8)
    m = np.zeros((64, 58), np.uint8); cv2.ellipse(m, (29, 35), (25, 27), 0, 0, 360, 255, -1, cv2.LINE_AA); cv2.rectangle(m, (4, 44), (53, 64), 255, -1); m = m[..., None] / 255.; z = im[966:1030, 292:350]; z[:] = (z * (1 - m) + mic * m).astype(np.uint8); return im
def view(im, k, x, y, X=540, Y=800): return cv2.warpAffine(im, np.float32([[k, 0, X - x * k], [0, k, Y - y * k]]), (W, H), flags=cv2.INTER_CUBIC if k > 1 else cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE)
WIDE, RUB, MIK, TWO = (.9375, 576, 1080), (1.75, 318, 985), (1.62, 818, 1010), (1.25, 720, 1005)
def studio(k=.94, x=576, y=1315, Y=1192): return keep(('pl', k, x, y, Y), lambda: view(PL, k, x, y, 540, Y))
def sh(im, x, w=150, y=1326):
    q = im[y - 24:y + 24]; m = np.zeros((48, W), np.uint8); cv2.ellipse(m, (int(x), 24), (w, 14), 0, 0, 360, 90, -1, cv2.LINE_AA); q[:] = (q * (1 - m[..., None] / 255.)).astype(np.uint8); return im
def cain_sit(k, t):
    """his own drawn mouths: shut, o, open."""
    u = t - S[k]; e = env(k, t)
    if k.startswith('yes'): return 8 if e < .10 else 10 if u < .16 else 13 if u < D[k] - .16 else 9
    return 14 if e < .10 else 10 if u > .20 else 9
def empty():
    """the picture of the two armchairs without Cain and without the bag: Ruby stays, his chair is drawn on where he sat."""
    im = sit(1).copy(); im[:, 556:] = PL[:, 556:]; o = sit(1); INK, CR, SH, LN = (22, 26, 52), [int(v) for v in o[1300, 610]], [int(v) for v in o[1350, 1010]], (92, 116, 152)
    def f(c, P):
        N = lambda *p: np.int32([P(*q) for q in p]); po = lambda col, *p: (cv2.fillPoly(c, [N(*p)], col, cv2.LINE_AA), cv2.polylines(c, [N(*p)], True, INK, 21, cv2.LINE_AA)); ln = lambda *p, w=8, col=LN: cv2.polylines(c, [N(*p)], False, col, w, cv2.LINE_AA)
        cv2.ellipse(c, P(840, 1560), (270 * 3, 62 * 3), 0, 0, 360, (24, 6, 142), -1, cv2.LINE_AA)
        for p in (((620, 1470), (662, 1470), (650, 1580), (612, 1580)), ((925, 1490), (975, 1490), (992, 1622), (960, 1624)), ((1030, 1455), (1062, 1450), (1088, 1556), (1062, 1560)), ((775, 1485), (800, 1485), (794, 1532), (774, 1532))): po((52, 92, 150), *p)
        po(CR, (712, 1300), (690, 1100), (696, 1076), (716, 1060), (760, 1054), (1040, 1054), (1064, 1068), (1076, 1096), (1070, 1300)); ln((1044, 1070), (1050, 1110), (1034, 1200)); ln((726, 1075), (720, 1110), (728, 1210))
        po(SH, (640, 1240), (690, 1196), (724, 1210), (728, 1330), (640, 1350)); po(CR, (640, 1352), (724, 1316), (920, 1316), (920, 1432), (640, 1428)); ln((652, 1366), (906, 1366)); ln((908, 1358), (906, 1420))
        po(CR, (610, 1428), (920, 1428), (960, 1440), (960, 1508), (780, 1494), (612, 1480))
        po(CR, (592, 1222), (606, 1212), (680, 1195), (702, 1197), (712, 1206), (650, 1232), (636, 1240)); po(CR, (587, 1236), (594, 1222), (608, 1216), (630, 1218), (641, 1230), (644, 1250), (646, 1482), (616, 1478), (606, 1462))
        po(SH, (930, 1250), (960, 1232), (1050, 1204), (1082, 1210), (1091, 1232), (1066, 1440), (1058, 1458), (964, 1508)); po(CR, (922, 1262), (936, 1247), (960, 1244), (974, 1262), (972, 1490), (962, 1508), (928, 1504), (914, 1440))
    im = big(im, 560, 1030, 1130, 1660, f); return im
def put(im, q, k, x, y, ax, ay, d=0.):
    """on the picture's own canvas: q's point (ax, ay) on (x, y), scale k, turned d degrees about it."""
    r_ = math.radians(d); R = np.array([[math.cos(r_), -math.sin(r_)], [math.sin(r_), math.cos(r_)]]) * k; M = np.float32(np.hstack([R, (np.array([x, y]) - R @ np.array([ax, ay]))[:, None]])); h, w = im.shape[:2]; a = q[..., 3:].astype(np.float32) / 255; p = cv2.warpAffine(np.dstack([q[..., :3] * a, q[..., 3:]]).astype(np.float32), M, (w, h), flags=cv2.INTER_AREA); a = (p[..., 3:] / 255).clip(0, 1); return (im * (1 - a) + p[..., :3]).clip(0, 255).astype(np.uint8)
CK, CX, CY = 1.36 / .9375, 772, 1634; BK = .30; AT_R, AT_L, AT_RUBY = 1000, 640, 372                      # Cain's scale and place; the bag at his right foot, at his left foot, at Ruby's shoes
def bagpic(im, x, y=1642, d=0.): return put(im, B.BAG['jammed'], BK, x, y, 600, 800, d)
def shad(im, x, w): m = np.zeros(im.shape[:2], np.uint8); cv2.ellipse(m, (int(x), 1636), (w, 13), 0, 0, 360, 90, -1, cv2.LINE_AA); y0 = 1620; z = im[y0:1655]; z[:] = (z * (1 - m[y0:1655, :, None] / 255.)).astype(np.uint8); return im
def stage(u, gaze=1., blink=False, nod=0., p=None): return shad(shad(ruby_sit(keep('empty', empty), gaze, blink, p, nod), 0, 1), 0, 1)
def kick(u):
    """he is up. The bag goes out to the right; it comes back; so it goes to Ruby. No!"""
    if u < KR + .02: bx = AT_R
    elif u < CL: bx = AT_R + 420 * out3((u - KR) / .30)
    elif u < KL + .02: bx = AT_R + 420 + (AT_L - AT_R - 420) * out3((u - CL - .04) / .56)
    else: bx = AT_L + (AT_RUBY - AT_L) * out3((u - KL) / .44)
    im = stage(u, 1., 1.02 < u < 1.15); y = CY - 90 * (1 - out3(u / .16)); im = shad(shad(im, CX, 130), bx, 150)
    if KR - .05 <= u < KR + .30: n, ax, d = 'smile_R_01', 175, -11 * (1 - sm((u - KR - .06) / .22))
    elif KL - .05 <= u: n, ax, d = 'smile_L_01', 465, 11 * (1 - sm((u - KL - .06) / .24))
    else: n, ax, d = 'turn_04' if u > CL + .30 else 'turn_08', 320, 0.
    im = put(im, mouth(n, env('no2', u + K0)), CK, CX + (ax - 320) * CK, y, ax, 728, d); hop = 30 * math.sin(math.pi * min(1, max(0, (u - KL) / .26))) if u > KL else 0.; return view(bagpic(im, bx, 1642 - hop, -7 * math.sin(math.pi * min(1, max(0, (u - KL) / .30))) if u > KL else 0.), *WIDE)
FEET = (1.45, 392, 1000)
def look(u, t, talk):
    """the bag has stopped at her shoes. She looks at it, then at him."""
    dn = sm(u / .10) * (1 - sm((u - .44) / .10)); im = stage(u, 1., dn > .5, 7 * dn, talk); return bagpic(shad(im, AT_RUBY, 150), AT_RUBY)
SAD = (80, 15, -4, 0, 18, 0, 0, 0, 14)
TURNS = json.load(open(herhead.J)); TK = .775
def pair(n, k, x, y, bg, p=None, base=None):
    """Tomas's take with our Ruby's own head on: her eyes go to the bag's owner, her lips to the words."""
    src = TUG[n - 1] if base is None else base; f = keep('body%d%s' % (n, '' if base is None else 'b'), lambda: herhead.blouse(herhead.skin(herhead.strip(src, None if 20 <= n <= 27 else TURNS[n - 1]), 520))); sad = n >= 26; g_ = 0. if n in (1, 2, 19, 20) else 1.; bl = n in (8, 9, 24)
    q = head(g_, bl, SAD if sad else np.array(POSE['I'], float) * (.92, 1, 1, .7, 1, 1, 1, 1, 1) if p is None else p); T = np.array(TURNS[n - 1]); r = math.radians(1.6); R = np.array([[math.cos(r), -math.sin(r)], [math.sin(r), math.cos(r)]]) * TK; M = np.zeros((2, 3)); M[:, :2] = T[:, :2] @ R; M[:, 2] = T[:, :2] @ (np.array([311., 562.]) - R @ RM.MOUTH) + T[:, 2]
    a = q[..., 3:].astype(np.float32) / 255; w = cv2.warpAffine(np.dstack([q[..., :3] * a, q[..., 3:]]).astype(np.float32), np.float32(M), (f.shape[1], f.shape[0]), flags=cv2.INTER_AREA); a = (w[..., 3:] / 255).clip(0, 1); ao = f[..., 3:] / 255.; an = a + ao * (1 - a); o = np.dstack([((w[..., :3] + f[..., :3] * ao * (1 - a)) / np.maximum(an, 1e-3)).clip(0, 255), an * 255]).astype(np.uint8)
    z = f[660:770, 230:400, :3].astype(int); xs = np.where((z[..., 2] > 170) & (z[..., 1] < 30) & (z[..., 0] < 60))[1] + 230; cx = int((xs.min() + xs.max()) / 2); m = np.zeros(o.shape[:2], np.uint8); cv2.ellipse(m, (cx - 1, 662), (31, 32), 0, 0, 360, 255, -1, cv2.LINE_AA); cv2.rectangle(m, (cx - 24, 662), (cx + 23, 700), 255, -1); m = m[..., None] / 255.; o = (o * (1 - m) + TUG[n - 1] * m).astype(np.uint8)
    return lay(bg, o, k, x, y, 0, 0)
def wig():
    """the wig alone (picture 25, in the air), and that picture without it."""
    im = sit(25); z = (520, 752, 630, 1010); a, b, c, e = z; q = im[a:b, c:e].astype(int); d = np.abs(q - PL[a:b, c:e].astype(int)).max(-1) > 34; m = cv2.morphologyEx(d.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3))); n, l, st, _ = cv2.connectedComponentsWithStats(m); j = l[WY - a, WX - c]; m = (l == j).astype(np.uint8)
    k, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); m = cv2.drawContours(np.zeros_like(m), k, -1, 1, -1); o = np.zeros((*im.shape[:2], 4), np.uint8); o[a:b, c:e, :3] = im[a:b, c:e]; o[a:b, c:e, 3] = (cv2.GaussianBlur(cv2.erode(m, np.ones((3, 3))).astype(np.float32), (3, 3), 0) * 255).astype(np.uint8)
    g = cv2.dilate(m, np.ones((9, 9))) > 0; v = im[a:b, c:e]; v[g] = PL[a:b, c:e][g]; return o, im
WX, WY = 735, 610                                                                                  # the thick of it
def flywig(im, k, x, y, d=0., flip=False):
    o = keep('wig0', lambda: wig()[0])[500:780, 600:1030]; ax, ay = WX - 600, WY - 500
    if flip: o = o[:, ::-1]; ax = o.shape[1] - 1 - ax
    r_ = math.radians(d); R = np.array([[math.cos(r_), -math.sin(r_)], [math.sin(r_), math.cos(r_)]]) * k; M = np.float32(np.hstack([R, (np.array([x, y]) - R @ np.array([ax, ay]))[:, None]])); a = o[..., 3:].astype(np.float32) / 255; p = cv2.warpAffine(np.dstack([o[..., :3] * a, o[..., 3:]]).astype(np.float32), M, (W, H), flags=cv2.INTER_CUBIC if k > 1 else cv2.INTER_AREA); a = (p[..., 3:] / 255).clip(0, 1); return (im * (1 - a) + p[..., :3]).clip(0, 255).astype(np.uint8)
BIGW = 26.
def bald():
    """his standing picture (32) without the wig, and the wig."""
    f = TUG[31].copy(); o = f.copy(); SK, DK, IN = (150, 193, 252, 255), (104, 140, 226, 255), (8, 4, 32, 255); fm = np.zeros(f.shape[:2], np.uint8); cv2.fillPoly(fm, [np.int32([(686, 446), (720, 432), (780, 424), (840, 429), (868, 438), (864, 470), (872, 500), (874, 526), (674, 526), (678, 490), (688, 462)])], 255)
    ear = np.zeros_like(fm); cv2.fillPoly(ear, [np.int32([(618, 484), (650, 484), (664, 512), (668, 530), (618, 530)])], 255); cv2.fillPoly(ear, [np.int32([(930, 492), (902, 492), (890, 516), (882, 530), (930, 530)])], 255)
    m = np.zeros_like(fm); m[250:520, 615:1012] = 255; m[ear > 0] = 0; hm = m.copy(); cv2.polylines(fm2 := fm.copy(), [np.int32([(676, 440), (720, 420), (780, 412), (840, 418), (874, 430)])], False, 255, 3); hm[fm2 > 0] = 0; w = np.zeros_like(f); w[...] = f; w[..., 3] = np.minimum(f[..., 3], hm); z = f[..., :3].astype(int); sk = (z[..., 2] - z[..., 0] > 50) & (z[..., 2] > 120); w[sk, 3] = 0; n, l, st, _ = cv2.connectedComponentsWithStats((w[..., 3] > 128).astype(np.uint8)); w[l != 1 + np.argmax(st[1:, 4]), 3] = 0
    f[m > 0] = 0; X = np.array([(664, 526), (654, 490), (649, 450), (656, 400), (684, 362), (728, 340), (780, 332), (834, 340), (876, 362), (902, 402), (908, 450), (900, 492), (886, 526)], float); from scipy.interpolate import splprep, splev; c = np.int32(np.array(splev(np.linspace(0, 1, 200), splprep(X.T, s=0)[0])).T); d = np.zeros_like(f); cv2.fillPoly(d, [c], SK, cv2.LINE_AA)
    sh_ = d.copy(); cv2.fillPoly(sh_, [np.int32([(868, 526), (870, 440), (862, 396), (836, 344), (930, 330), (930, 526)])], DK, cv2.LINE_AA); d = np.where(d[..., 3:] > 0, sh_, d); cv2.line(d, (724, 372), (776, 360), (205, 228, 255, 255), 9, cv2.LINE_AA); cv2.polylines(d, [c], False, IN, 9, cv2.LINE_AA)
    a = d[..., 3:] / 255.; f = np.where(f[..., 3:] > 200, f, d); q = (cv2.GaussianBlur(cv2.erode(fm, np.ones((9, 9))), (9, 9), 0) / 255.)[..., None]; f = (f * (1 - q) + o * q).astype(np.uint8); g = cv2.dilate(ear, np.ones((3, 3))) > 0; g &= o[..., 3] > 200; f[g] = o[g]; return f, w
def flyown(im, k, x, y, d):
    o = keep('own', lambda: bald()[1])[240:540, 600:1030]; r_ = math.radians(d); R = np.array([[math.cos(r_), -math.sin(r_)], [math.sin(r_), math.cos(r_)]]) * k; M = np.float32(np.hstack([R, (np.array([x, y]) - R @ np.array([230., 105.]))[:, None]])); a = o[..., 3:].astype(np.float32) / 255; p = cv2.warpAffine(np.dstack([o[..., :3] * a, o[..., 3:]]).astype(np.float32), M, (W, H), flags=cv2.INTER_CUBIC if k > 1 else cv2.INTER_AREA); a = (p[..., 3:] / 255).clip(0, 1); return (im * (1 - a) + p[..., :3]).clip(0, 255).astype(np.uint8)
def loop(u, im):
    """the landing shakes the wig off: it comes at us, fills the picture, and falls back over the first picture of the film."""
    if u < UP_:
        q = (u + 1 / FP) / UP_; e = q ** 1.5; return flyown(im, .64 * (BIGW / .64) ** e, 604 - 64 * e, 435 - 110 * math.sin(math.pi * min(1, q * 1.4)) * (q < .714) + 385 * e, 26 * e)
    q = (u - UP_) / DN_; e = 1 - (1 - q) ** 2.4; k0 = WIDE[0]; x1, y1 = 540 + (WX - WIDE[1]) * k0, 800 + (WY - WIDE[2]) * k0
    b = keep('first', lambda: view(ruby_sit(keep('wig1', lambda: wig()[1]), 0., False, np.array(POSE['I'], float) * (.92, 1, 1, .7, 1, 1, 1, 1, 1)), *WIDE)); return flywig(b, BIGW * (k0 / BIGW) ** e, 540 + (x1 - 540) * e, 820 + (y1 - 820) * e, -24 * (1 - e))
def frame(i):
    t = i / FP; n, a = [c for c in CUT if c[1] <= t + 1e-6][-1]; u = t - a
    if n in ('hello', 'guest', 'promise', 'before', 'q1', 'q2', 'q3'):
        ks = dict(hello=('hi', 'i1', 'i2'), guest=('i2',), promise=('i3',), before=('i3',), q1=('low',), q2=('high',), q3=('bag',))[n]; p = None
        for k in ks: q = SAY[k].pose(t); p = q if q is not None else p
        cam_ = n in ('hello', 'promise', 'before'); bl = dict(hello=(1.2, 2.9), before=(S['i3'] + I3 + .02,)).get(n, ()); im = ruby_sit(sit(hop(t, 0, DROP, 11, 1) if n == 'hello' else hop(t, HOP1, LIFT, 11, 1) if n == 'promise' else 1 if cam_ else 8), 0. if cam_ else 1., any(0 <= t - b < .13 for b in bl), np.array(POSE['I'], float) * (.92, 1, 1, .7, 1, 1, 1, 1, 1) if p is None else p)
        z = WIDE if n in ('hello', 'promise') else MIK if n == 'guest' else RUB; k = z[0] * (1 + .012 * u); im = view(im, k, z[1], z[2])
    elif n in ('a1', 'a2'): k = 'yes1' if n == 'a1' else 'yes2'; im = view(ruby_sit(sit(hop(t, HOP2, LIFT2, 12, cain_sit(k, t)) if n == 'a2' else cain_sit(k, t)), 1.), MIK[0], MIK[1], MIK[2])
    elif n == 'wig':
        if t > S['no1'] - .10: im = sit(cain_sit('no1', t))
        else: Q = [15, 16, 16, 17, 18, 18, 18, 22, 23, 24, 25, 25, 26, 27, 28, 29, 30]; im = sit(Q[min(len(Q) - 1, int(u * 8.4))])
        im = view(ruby_sit(im, 1., 1.05 < u < 1.18), *TWO)
    elif n in ('q4', 'dash'):
        p = SAY['have'].pose(t); im = look(u if n == 'q4' else 9., t, np.array(POSE['I'], float) * (.92, 1, 1, .7, 1, 1, 1, 1, 1) if p is None else p)
        if n == 'dash': q = min(5, int(u * 20)); x = CX + 230 - 570 * (u / .42) ** 1.4; im = bagpic(put(shad(im, x, 130), cain['smile_L_%02d' % (q % 6 + 1)], CK, x, CY, 320, 728, -9), AT_RUBY)
        else: im = bagpic(put(im, cain['turn_08'], CK, CX + 300, CY, 320, 728), AT_RUBY)
        im = view(im, *FEET)
    elif n == 'bagq': im = keep(n, lambda: view(sit(1), 2.6, 1002, 1545, 540, 900))
    elif n == 'kick': im = kick(u)
    elif n == 'hug': im = keep(n, lambda: view(PL, 1.45, 620, 960)); r = 4 * math.sin(t * 60) * sm((u - .1) / .2); im = lay(im, HUG, .565, 540 + r * .6, 330 + 8 * env('yes3', t), 724.5, 201)
    elif n == 'tug1': im = pair(min(18, int(u * 12 + 1e-6) + 1), 1., 0, 60, sh(sh(keep(n, lambda: view(PL, 1.2, 600, 960)), 312, 120, 1782), 770, 150, 1782), SAY['fin'].pose(t))
    else: f = P2[min(len(P2) - 1, int(u * 12 + 1e-6))]; im = pair(f, .64, 73, 215, sh(sh(studio(), 210, 110), 545, 130), base=None if t < T3 else keep('bald', lambda: bald()[0]))
    if n == 'tug2' and t >= T3: im = loop(t - T3, im)
    s = [k for k in KEYS if S[k] - .04 <= t < S[k] + D[k] + .14]; s = s[-1] if s else None
    if s and any(x > S[s] + .01 and t >= x for _, x in CUT) and s not in ('i2', 'i3'): s = None
    if s == 'i2' and n == 'guest': return B.air(im, None, 'politician Mike Cain!')
    if s == 'i3' and t > S['i3'] + I3: return B.air(im, None, 'Before the election!')
    return B.air(im, *TXT[s]) if s else B.air(im)
def mix(out):
    SR = 48000; N = int(round(END * SR)); vo, fx = np.zeros(N + SR), np.zeros(N + SR); rng = np.random.default_rng(3)
    def add(b, t, s): i = max(0, int(t * SR)); m = min(len(s), len(b) - i); b[i:i + m] += s[:m]
    def nz(d, dec, lo, hi): z = np.arange(int(d * SR)) / SR; return sg.sosfilt(sg.butter(2, [lo, hi], 'band', fs=SR, output='sos'), rng.normal(size=len(z))) * np.exp(-z * dec)
    def tone(f, d, dec, f2=None): z = np.arange(int(d * SR)) / SR; f_ = f if f2 is None else f + (f2 - f) * z / d; return np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f_, z.shape)) / SR) * np.exp(-z * dec)
    for k, (a, s) in A.items(): add(vo, S[k], sg.resample_poly(a, SR // 24000, 1) if s == 24000 else a)
    def shove(t): add(fx, t, .30 * nz(.06, 45, 200, 2500)); x = nz(.42, 5, 250, 1800); add(fx, t + .02, .17 * x * np.minimum(1, np.arange(len(x)) / 900)); add(fx, t + .38, .10 * tone(120, .08, 40, 70))
    shove(K0 + KR); shove(K0 + KL); add(fx, K0 + CL - .04, .42 * nz(.10, 26, 90, 700) + .30 * tone(120, .10, 24, 60)); x = nz(.50, 4, 250, 1800); add(fx, K0 + CL + .04, .13 * x * np.minimum(1, np.arange(len(x)) / 900)); x = nz(.40, 5, 400, 3500); add(fx, AT['dash'], .16 * x * np.minimum(1, np.arange(len(x)) / 7000)); add(fx, K0, .30 * nz(.08, 40, 120, 1200)); add(fx, AT['bagq'], .34 * tone(70, .5, 7))
    x = np.arange(int(.50 * SR)) / SR; add(fx, W0 + 7 / 8.4, .13 * np.sin(2 * np.pi * np.cumsum(520 + 900 * (x / .5) ** .7) / SR) * np.minimum(1, x * 60) * np.minimum(1, (.5 - x) * 20)); x = np.arange(int(.42 * SR)) / SR; add(fx, W0 + 12 / 8.4, .11 * np.sin(2 * np.pi * np.cumsum(1300 - 850 * (x / .42)) / SR) * np.minimum(1, x * 60) * np.minimum(1, (.42 - x) * 20)); add(fx, W0 + 15 / 8.4, .5 * nz(.07, 34, 120, 900) + .3 * tone(190, .07, 30, 80))      # the hair up, down, plop
    def slide(t, d, a, b, g): x = np.arange(int(d * SR)) / SR; add(fx, t, g * np.sin(2 * np.pi * np.cumsum(a + (b - a) * x / d) / SR) * np.minimum(1, x * 60) * np.minimum(1, (d - x) * 20))
    plop = lambda t, g: add(fx, t, g * (.5 * nz(.07, 34, 120, 900) + .3 * tone(190, .07, 30, 80)))
    slide(.02, .50, 1300, 450, .12); plop(6 / 11, 1.); slide(HOP1, .16, 520, 760, .06); plop(HOP1 + 4 / 11, .45); slide(HOP2, .22, 520, 1000, .09); plop(HOP2 + 5 / 12, .7)
    x = nz(.80, 1, 250, 2600); add(fx, T3, .20 * x * np.sin(np.pi * np.linspace(0, 1, len(x))) ** 2); slide(T3, UP_ + DN_, 420, 1300, .10)
    def yank(t, g): x = nz(.20, 9, 300, 3200); add(fx, t, g * .34 * x * np.minimum(1, np.arange(len(x)) / 1500)); x = np.arange(int(.22 * SR)) / SR; add(fx, t, g * .06 * sg.sawtooth(2 * np.pi * np.cumsum(180 + 420 * x) / SR) * np.exp(-x * 9))
    yank(T1 + 5 / 12, .8); yank(T2 + 1 / 12, 1.2); q = CUT[-1][1] + 13 / 12; add(fx, q, .55 * nz(.12, 24, 80, 600) + 0); add(fx, q, .35 * tone(105, .16, 20, 55)); add(fx, T2 + 9 / 12, .05 * tone(1500, .10, 22, 900))
    for n, x in CUT:
        if n in ('guest',): add(fx, x, .16 * nz(.16, 14, 500, 4000))
    m = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', B.S2 + '/music-bank/ruby/good-morning-ruby-theme-a.mp3', '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout, np.float32).astype(float); m = m / np.sqrt((m ** 2).mean()); M = np.tile(m, 4)[:N + SR]; c0, c1 = AT['bagq'], K0; c = int(c1 * SR); e_ = int(11.99 * SR); M[c:N] = m[e_ - (N - c):e_]
    g = np.ones(N + SR); g[int(c0 * SR):c] = 0; g = np.convolve(g, np.ones(1800) / 1800, 'same'); g[:900] = 1; e = np.convolve((np.abs(vo) > .01).astype(float), np.ones(9600) / 9600, 'same'); amb = sg.sosfilt(sg.butter(2, 300, 'low', fs=SR, output='sos'), rng.normal(size=N + SR)) * .010
    x = vo * 1.5 + fx + amb + M * .050 * g * (1 - .55 * np.clip(e * 1.6, 0, 1)); x = np.tanh(x[:N] * 3.1 / np.abs(x).max()) * .74; x[:200] *= np.linspace(0, 1, 200); x[-200:] *= np.linspace(1, 0, 200); sf.write(out, x, SR, subtype='PCM_16')
if __name__ == '__main__':
    print('END %.2f' % END, [(n, round(x, 2)) for n, x in CUT]); NF = round(END * FP)
    if len(a_) > 2:
        R = [cv2.resize(frame(min(NF - 1, round(float(x) * FP))), (324, 576), interpolation=3) for x in a_[3:]]; [cv2.putText(q, x, (230, 26), 0, .6, (255,) * 3, 1, 16) for q, x in zip(R, a_[3:])]
        while len(R) % 8: R.append(R[0] * 0)
        cv2.imwrite(W_ + '/stills.png', np.vstack([np.hstack(R[i:i + 8]) for i in range(0, len(R), 8)])); sys.exit()
    B.Z.check([(k, B.Z.capbox(*v)) for k, v in TXT.items()] + [('i2b', B.Z.capbox(None, 'politician Mike Cain!')), ('i3b', B.Z.capbox(None, 'Before the election!'))])
    mix(W_ + '/film.wav'); p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', '30', '-i', '-', '-i', W_ + '/film.wav', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-c:v', 'libx264', '-crf', '15', '-preset', 'fast', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', W_ + '/draft.mp4'], stdin=subprocess.PIPE)
    for i in range(NF): p.stdin.write(cv2.cvtColor(frame(i), cv2.COLOR_BGR2RGB).tobytes())
    p.stdin.close(); p.wait()
