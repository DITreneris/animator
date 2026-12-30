"""The Next Table: the first whole cut from Tomas's own pictures (emotions 1-32, RC 1-32, B1-B6, C1-C4). python3 film.py <work dir> [t ...]"""
import os, sys, math, subprocess, numpy as np, cv2, cairo, soundfile as sf, scipy.signal as sg
H_ = os.path.dirname(os.path.abspath(__file__)); R0 = H_.split('season-2/')[0]; sys.path.insert(0, R0 + 'src'); os.chdir(R0 + 'src'); import speech, speech_gate, kit; sys.path.insert(0, H_); import ruby_face as RF, heads as HD
speech.series_look(); W, H, FP = 1152, 2048, 30; W_ = sys.argv[1]; os.makedirs(W_, exist_ok=True)
rd = lambda p: cv2.resize(cv2.imread(os.path.join(H_, p)), (W, H), interpolation=cv2.INTER_CUBIC); mem = {}
def low(im, src, y=1150):
    """legs, bag and floor of another picture of the same table"""
    im = im.copy(); im[y:] = src[y:]; return im
def twitch(im, a=.17):
    """the wig alone stretches up a little (he lies); nothing of the head is uncovered"""
    z = im[430:700, 620:985].astype(int); m = ((z.min(2) > 140) & (z[..., 0] >= z[..., 2] - 4) & (z[..., 0] < 262)).astype(np.uint8); _, l, s, _ = cv2.connectedComponentsWithStats(m); m = (l == 1 + np.argmax(s[1:, 4])).astype(np.uint8); m = cv2.dilate(cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)), np.ones((11, 11), np.uint8)); M = np.zeros((H, W), np.float32); M[430:700, 620:985] = m
    c = m.any(0); q = np.arange(m.shape[1]); f = lambda v, k: cv2.GaussianBlur(np.interp(q, q[c], v[c]).astype(np.float32)[None], (0, 0), k, borderType=cv2.BORDER_REPLICATE)[0]
    top, bot = f(430. + m.argmax(0), 3), f(430. + len(m) - 1 - m[::-1].argmax(0), 5) - 7; hc = np.maximum(bot - top, 12); d = np.minimum(a * 190, .75 * hc); d = cv2.GaussianBlur(d[None], (0, 0), 7, borderType=cv2.BORDER_REPLICATE)[0]      # each column of hair rises from its own lower edge, so no second edge stays under it
    X, Y = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32)); p = lambda v: np.interp(np.arange(W), 620 + q, v).astype(np.float32)[None]; T_, B_, D_ = p(top), p(bot), p(d); h_ = np.maximum(B_ - T_, 12); Y2 = np.where(Y >= B_, Y, np.where(Y < T_ - D_, Y + D_, (Y + D_ * B_ / h_) / (1 + D_ / h_))).astype(np.float32); g = cv2.GaussianBlur(cv2.remap(M, X, Y2, cv2.INTER_LINEAR), (3, 3), 0)[..., None]; return (im * (1 - g) + cv2.remap(im, X, Y2, cv2.INTER_CUBIC) * g).astype(np.uint8)
VID = {}
def clip_frames(k):
    if k not in VID:
        VID.clear()                                                                              # one clip at a time: seven of them do not fit in the memory
        c = cv2.VideoCapture(os.path.join(H_, 'clips/%s.mp4' % k)); VID[k] = []; ok, a = c.read()
        while ok: VID[k].append(a); ok, a = c.read()
        key = cv2.resize(cv2.imread(os.path.join(H_, 'gemini/video/%s_first.png' % k if k != 'V5' else 'gemini/video/V5_first_and_last.png')), (720, 1280), interpolation=cv2.INTER_AREA); z = VID[k][0].reshape(-1, 3).astype(float); w = key.reshape(-1, 3).astype(float); g = np.abs(z - w).max(1) < 25
        TONE[k] = [np.clip(np.polyval(np.polyfit(z[g, j], w[g, j], 1), np.arange(256)), 0, 255).round().astype(np.uint8) for j in range(3)]; print(k, 'tone', [int(t[128]) for t in TONE[k]], 'off', round(np.abs(z - w).mean(), 2))
    return VID[k]
TONE = {}
def pic(n):
    if n in mem: return mem[n]
    if n[0] == 'V':                                                                              # a frame of his Gemini clips: V1:98
        k, j = n.split(':'); a = clip_frames(k)[int(j)]; a = cv2.merge([cv2.LUT(a[..., i], TONE[k][i]) for i in range(3)]); a = cv2.resize(a, (W, H), interpolation=cv2.INTER_LANCZOS4); b = cv2.GaussianBlur(a, (0, 0), 1.6); a = cv2.addWeighted(a, 1.5, b, -.5, 0); mem.update({n: a} if n == 'V1:97' else {}); return a
    if n[0] == 'X':                                                                              # X<Suzan's head>,<Mike>,<legs and bag>: heads of his own pictures on one table
        a, b, c = n[1:].split(','); im = pic('E' + b).copy(); im[:870, :570] = pic('E' + a)[:870, :570]; return low(im, pic(c)) if c else im
    if n[0] == 'Y': a, c = n[1:].split(','); im = pic(c).copy(); im[:870, :570] = pic('E' + a)[:870, :570]; return im      # Suzan's head only
    if n[0] == 'K':                                                                              # the kick: Suzan's head of one frame stays, so her face does not turn under still hair
        if 'V2b:44' not in mem: mem['V2b:44'] = pic('V2b:44')
        im = pic(n[1:]).copy(); im[:872, :570] = mem['V2b:44'][:872, :570]; return im
    if n[0] in 'TH':
        if n not in mem: mem[n] = twitch(pic(n[1:]), dict(T=.17, H=.42)[n[0]])
        return mem[n]
    if n == 'Q8': im = pic('R8').copy(); m = np.zeros((H, W), np.float32); cv2.ellipse(m, (755, 752), (62, 27), 0, 0, 360, 1, -1); m = cv2.GaussianBlur(m, (0, 0), 3)[..., None]; im = (im * (1 - m) + pic('R14') * m).astype(np.uint8); mem[n] = im; return im      # the Client says No: his own round mouth under the eyes on Mike
    if n == 'Q6': mem[n] = HD.glance(pic('R6')); return mem[n]
    if n == 'Q19': im = pic('R19').copy(); m = np.zeros((H, W), np.float32); cv2.ellipse(m, (755, 752), (62, 27), 0, 0, 360, 1, -1); m = cv2.GaussianBlur(m, (0, 0), 3)[..., None]; im = (im * (1 - m) + pic('R6') * m).astype(np.uint8); mem[n] = im; return im      # he looks away with his mouth shut (lesson 173)
    if n[0] == 'W': im = low(pic('V2:' + n[2:]), pic('V1:97')); mem[n] = im; return im            # her look back to us from the first kick clip; the bag and legs are frame 0's
    k, i = n[0], int(n[1:])
    if k == 'B':
        im = rd('b/B%d.png' % i)
        if i == 5:                                                                               # his jacket's tail and the chair were cut off at y 1122; the sky had a patch
            b = pic('B6'); X, Y = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32)); w = np.clip((Y - 880) / 165, 0, 1) * np.clip((X - 1060) / 14, 0, 1) * 7; im = cv2.remap(im, X + w, Y, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); im[1048:1240, 1019:1110] = b[1048:1240, 1019:1110]; im[380:437] = b[380:437]
    elif k == 'C': im = low(rd('c/ok_C%d.png' % i), pic('B3'))
    elif k == 'E': im = low(rd('emotions/%02d.png' % i), pic('B3'))
    elif k == 'S': im = low(pic('B1'), pic('B6'))                                                # both smile, the bag is out
    else:
        im = rd('rc/%02d.png' % i)
        if 9 <= i <= 12:                                                                         # the light rim over his hair when he nods
            z = im[475:605, 590:905]; r = im[475:605, 562:563].astype(int); d = z.astype(int) - r; q = (d.max(2) > 5) & (d.max(2) < 70) & (z[..., 0] > z[..., 1].astype(int) + 22) & (z[..., 0] > z[..., 2]); z[q] = np.broadcast_to(r, z.shape)[q]
        if i >= 27: im[931:966, 18:62] = pic('R1')[931:966, 8:9]                                 # the cut end of a lock under her arm
    mem[n] = im; return im
POSES = {}
def rub(n, p=None):
    k = (n, None if p is None else tuple(np.round(p).astype(int)))
    if len(POSES) > 24: POSES.clear()
    if k not in POSES: POSES[k] = RF.ruby(int(n[1:].rstrip('wbok')), pic(n.rstrip('wbok')), p, dict(w='wink', b='shut', o='left', k='blink').get(n[-1])); POSES[k] = HD.seam(POSES[k]) if int(n[1:].rstrip('wbok')) >= 25 else POSES[k]      # R28w: she winks, b: both eyes shut, o: wide eyes
    return POSES[k]
V = H_ + '/voices/'; A = {k: sf.read(V + k + '.wav') for k in 'mayor vote show prob none wife smile am know no_c no_m tip windy her smile2'.split()}; D = {k: len(a) / s for k, (a, s) in A.items()}
TXT = dict(mayor='Mike Cain! Our next mayor!', vote='Yes! Vote for me!', smile='Smile, honey.', am='I AM smiling.', know='You two know each other?', no_c='No!', no_m='No!', tip='Ooh! A big tipper!', windy="It's windy!", her='Bring her too!', smile2='Smile, honey.', show='Come on my show.', prob='Bring your problems.', none='I have no problems!', wife="I'm his wife.")
CUT, S = [], {}; t = 0.
def hold(*q):
    """(picture, seconds) ..."""
    global t
    for n, d in q: CUT.append((t, n, None, None)); t += d
def say(k, seq, pre=.08, post=.15):
    """seq: pictures from a shut to an open mouth, chosen by the voice's loudness"""
    global t; CUT.append((t, seq[0], k, seq)); t += pre; S[k] = t; t += D[k] + post
MK, RUN = {}, {}
def run(ks, k, fr, end):
    """while the lines ks are said, a clip goes on under them: '*' in their pictures"""
    for x in ks: RUN[x] = (k, fr, S[ks[0]] - .1, end)
def clip(k, fr, speed=1., mark=None, cam='', pre=''):
    """frames of a clip (a list), 24 a second times speed; mark: {name: frame}"""
    n = max(1, round(len(fr) / 24 / speed * FP)); used = [fr[min(len(fr) - 1, int(i * len(fr) / n))] for i in range(n)]
    for m, j in (mark or {}).items(): MK[m] = t + min(range(n), key=lambda i: abs(used[i] - j)) / FP
    hold(*[(pre + '%s:%d' % (k, j) + cam, 1 / FP) for j in used])
R_ = lambda a, b: list(range(a, b))
hold(('Oout', .46), ('Oover', .08)); MK['hook'] = t; hold(('Oon', .26)); MK['drag'] = t; hold(('Opull', .22), ('Ohid', .36))      # under the table: he steps on the bag and pulls it behind his legs (bag_open.py)
# 28 Dec, his picks: closer on whoever speaks (NEAR), four listeners' reactions, Ruby's faces from the reusables; 'picture|M' is the camera
say('smile', ['E1'], .12, .05); say('am', ['E2'], .10, .30)
clip('V3', R_(40, 96), 1.9, dict(walk=41)); say('mayor', ['R1'], .05, .05); say('vote', ['E2'], .05, .08)
say('know', ['R6'], .05, .06); say('no_c', ['R8', 'Q8'], .05, .22); say('no_m', ['E20'], .03, .0); MK['tw1'] = t; hold(('E20|M', .06), ('TE20|M', .10), ('E20|M', .08), ('TE20|M', .08), ('E20|M', .16))
hold(('R9|C', .08), ('R10|C', .10), ('R11|C', .16), ('R12|C', .06)); hold(('E7|M', .08), ('E8|M', .22), ('E10|M', .12)); hold(('R13|C', .06), ('R14|C', .20), ('Q19|C', .12)); hold(('R17|R', .06), ('R18|R', .08), ('R19|R', .26)); hold(('N3', .36))
say('tip', ['R24'], .06, .08); hold(('R6|C', .22), ('Q6|C', .22), ('Q19|C', .32))                               # reaction 1: the Client looks away
clip('V4', R_(18, 54), 1.75, dict(pat=38), '|M'); say('show', ['R28'], .06, .04); hold(('E18|Z', .66))      # reaction 2: Suzan's fist
say('prob', ['R28'], .03, .10);
say('none', ['E20'], .06, .03); MK['hop'] = t; hold(('TE20|M', .07), ('HE20|M', .14), ('TE20|M', .07)); MK['land'] = t; hold(('E20|M', .07)); clip('V5', R_(131, 143), 1.2, cam='|M')      # the wig hops; the clip's own hop (109-127) is smeared or bald, only his face after it is used
say('windy', ['E20'], .05, .0); MK['tw2'] = t; hold(('E20|M', .06), ('TE20|M', .10), ('E20|M', .08), ('TE20|M', .08), ('E20|M', .08))
hold(('E24|M', .12), ('E25|M', .14)); say('wife', ['E26'], .04, .08); hold(('E27|F', .24), ('E28|F', .36))                            # reaction 3: she squeezes his hand
hold(('R29|R', .10), ('R30|R', .10)); say('her', ['R32'], .08, .12); hold(('A20|M', .62))                                  # reaction 4: he smiles and sweats
clip('V2b', R_(13, 27) + R_(30, 56), 1.3, dict(kick=31), '|K', 'K'); clip('V2b', R_(56, 90), 2.3, cam='|K', pre='K'); say('smile2', ['X4,30,B6'], .06, .14)
clip('V2b', R_(60, 92)[::-1], 2.8, cam='|K', pre='K'); hold(('KV2b:60|K', .20)); END = round(t * FP) / FP; SAY = {k: RF.Say(k, S[k]) for k in ('mayor', 'show', 'prob', 'know', 'tip', 'her')}; HEAD = dict(smile='M1', am='S1', vote='M2', no_m='M20', none='M20', windy='M20', wife='S26', smile2='S4'); LINE = {k: HD.Line(k, S[k]) for k in HEAD}; RUB = {k: HD.Line(k, S[k]) for k in SAY}; BL = dict(smile=.62, am=D['am'] + .08, none=.74, smile2=.50)
def env(k, t): a, s = A[k]; i = int((t - S[k]) * s); return 0. if i < 0 or i >= len(a) else min(1., float(np.sqrt((a[max(0, i - 600):i + 600] ** 2).mean())) / .17)
WINE = None
def view(im, k, x, y):
    if WINE and (k, x, y) == CAM['M']: im = HD.wine(im, *WINE)
    return cv2.warpAffine(im, np.float32([[k, 0, 540 - k * x], [0, k, 960 - k * y]]), (1080, 1920), flags=cv2.INTER_CUBIC if k > 1 else cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE)
FULL = (.9375, 576, 1024); CAM = dict(K=(1.125, 672, 900), F=(3., 866, 622), M=(2., 800, 800), Z=(2., 315, 800), C=(1.8, 744, 830), R=(2.55, 213, 822)); EYE = dict(prob=[(.42, 9., 'w')], her=[(.30, 9., 'b')], tip=[(-1., 9., 'o')], mayor=[(.95, 1.08, 'k')], know=[(.70, .83, 'k')], show=[(.52, .65, 'k')]); CH = dict(R=(236, 850, 236, 735, 118), M=(800, 792, 815, 660, 112), Z=(300, 782, 310, 650, 118), C=(744, 797, 744, 645, 150)); REP = {}      # chin on the skin, head
WHO = dict(mayor='R', vote='M', smile='M', am='Z', know='R', no_c='C', no_m='M', tip='R', windy='M', her='R', smile2='Z', show='R', prob='R', none='M', wife='Z')
def bubble(im, k, n, cam):
    p = lambda x, y: ((x - cam[1]) * cam[0] / 2 + 270, (y - cam[2]) * cam[0] / 2 + 480); cx, cy, hx, hy, r = CH[WHO[k]]
    if n in ('R26', 'R27', 'R28', 'R32'): cx, hx = 205, 205
    b = np.ascontiguousarray(np.dstack([im, np.full(im.shape[:2], 255, np.uint8)])); s = cairo.ImageSurface.create_for_data(memoryview(b), cairo.FORMAT_ARGB32, 1080, 1920); s.set_device_scale(2, 2); c = kit.Ctx(cairo.Context(s), 0)
    hd = (*p(hx, hy), r * cam[0] / 2); box, tip = speech.draw(c, TXT[k], hd, chin=p(cx, cy), below=True, avoid=[speech_gate.RAIL]); s.flush(); REP[k] = (n, [round(v) for v in box] if box else 'NO PLACE', tip); return b[..., :3].copy()
OP = None
def wet(t):
    """the drop on his temple: (way 0..1, size); it stays through the wig's hop and to the end of 'It's windy!'"""
    a, b, c, d = S['none'] + .15, MK['land'] + .07, S['windy'] - .05, MK['tw2'] + .40
    return ((t - a) / (b - a), 7.) if a < t < b else ((t - c) / (d - c), 9.) if c < t < d else (-1, 0)
def frame(i):
    global WINE
    t = i / FP; w = t - S['no_m'] - .04; WINE = (w, 4.2 * min(1, w / .12)) if 0 < w and t < MK['tw1'] + .47 else None      # his first lie: the wine trembles
    c = [q for q in CUT if q[0] <= t + 1e-6][-1]; t0, n, k, seq = c; e = CUT[CUT.index(c) + 1][0] if CUT.index(c) + 1 < len(CUT) else END
    n, _, cam = n.partition('|'); cam = CAM[cam] if cam else CAM[WHO[k]] if k else FULL
    if k in SAY:
        z = ''.join(e for a, b, e in EYE.get(k, []) if a <= t - S[k] < b); im = view(HD.turn_ruby(n, rub(n), rub(n + z, SAY[k].pose(t)), RUB[k].nod(t)), *cam); return bubble(im, k, n, cam) if t >= S[k] - .04 else im
    if k in HEAD: u = t - S[k]; q = HEAD[k]; f = lambda im: HD.sweat(HD.lids(im, q) if k in BL and BL[k] <= u < BL[k] + .11 else im, *wet(t)); im = view(HD.speak(q, pic(n), LINE[k], t, f), *cam); return bubble(im, k, n, cam) if t >= S[k] - .04 else im      # one picture, lips by the sounds, the head and its hair in one piece
    if n == 'A20': u = (t - t0) / (e - t0); im = pic('E20').copy(); im = HD.sweat(HD.sweat(im, .05 + u, 11.), -.25 + 1.2 * u, 7.5, -1); a = (t - t0 - .12); return view(HD.turn('M20', pic('E20'), im, -2.2 * HD.RF.sm(a / .08) if a < .3 else -2.2), *cam)      # he smiles on, two drops run
    if n[:5] == 'KV2b:' and 'kick' in MK and 0 <= t - MK['kick'] < .55: return view(HD.shake(pic(n), t - MK['kick']), *cam)      # the kick shakes the table
    if n == 'E18': u = t - t0; return view(HD.turn('S18', HD.thump(pic(n), u), HD.thump(pic(n), u), 4.5 * (1 - HD.RF.sm(u / .16)) - 1.6 * HD.RF.sm(u / .16) * (1 - HD.RF.sm((u - .18) / .14))), *cam)      # her head snaps to Ruby, hair and all
    if k == 'no_c': u = t - S[k]; n = 'Q8' if .07 < u < .50 else 'R8' if u < .56 else 'Q19'      # n, then his round o
    elif k: v = env(k, math.floor(t * 12) / 12 + .03); n = seq[0] if v < .12 else seq[min(len(seq) - 1, 1 + int(v * (len(seq) - 1) * .999))]
    if '*' in n: h, fr, u0, u1 = RUN[k]; j = fr[min(len(fr) - 1, max(0, int((t - u0) / (u1 - u0) * len(fr))))]; n = n.replace('V2b:*', 'V2b:%d' % j).replace('*', '%s:%d' % (h, j))
    if n[0] == 'O':
        global OP
        if OP is None: import bag_open; OP = bag_open.Open(pic)
        if n not in mem: mem[n] = OP.pose(n[1:])
        k_ = 1.96 + .1 * t / 1.38; return view(mem[n], k_, 1151 - 540 / k_, 1490)
    if n == 'N3': u = (t - t0) / (e - t0); cam = (2.7 + .25 * u, 900, 1400); return view(pic('B3'), *cam)
    if n in ('E20', 'TE20', 'HE20') and wet(t)[1]: return view(HD.sweat(pic(n).copy(), *wet(t)), *cam)
    im = view(rub(n) if n[0] in 'RQ' else pic(n), *cam); return bubble(im, k, n, cam) if k and t >= S[k] - .04 else im
def mix(out):
    SR = 48000; N = int(round(END * SR)); vo, fx = np.zeros(N + SR), np.zeros(N + SR); g = np.random.default_rng(3)
    def add(b, t, s): i = int(t * SR); m = min(len(s), len(b) - i); b[i:i + m] += s[:m]
    def nz(d, dec, lo, hi): z = np.arange(int(d * SR)) / SR; return sg.sosfilt(sg.butter(2, [lo, hi], 'band', fs=SR, output='sos'), g.normal(size=len(z))) * np.exp(-z * dec)
    def tone(f, d, dec): z = np.arange(int(d * SR)) / SR; return np.sin(2 * np.pi * f * z) * np.exp(-z * dec)
    def drag(t, d): x = nz(d, 2, 250, 1700); add(fx, t, .22 * x * np.sin(np.pi * np.linspace(0, 1, len(x))))
    at = lambda n, j=0: [q[0] for q in CUT if q[1].split('|')[0] == n][j]
    for k, (a, s) in A.items(): add(vo, S[k], sg.resample_poly(a, SR // s, 1))
    f0 = at('E18'); add(fx, f0, .55 * nz(.09, 32, 70, 900)); add(fx, f0, .4 * tone(95, .12, 24)); [add(fx, f0 + a, .035 * tone(f, .22, 20)) for a, f in ((.14, 2350), (.25, 2640))]; [add(fx, S['no_m'] + .08 + j * .06, .012 * tone(3100 + 180 * (j % 2), .08, 45)) for j in range(9)]
    add(fx, MK['hook'], .3 * nz(.08, 40, 120, 1200)); drag(MK['drag'], .9); add(fx, MK['kick'], .5 * nz(.07, 35, 200, 2400)); add(fx, MK['kick'], .3 * tone(120, .1, 26)); drag(MK['kick'] + .05, .4); [add(fx, MK['kick'] + a, .05 * (tone(f, .25, 18) + .5 * tone(f * 1.5, .25, 24))) for a, f in ((.22, 2350), (.25, 1480), (.27, 2640), (.38, 2350), (.42, 2640))]
    for j in range(7): add(fx, MK['walk'] + .04 + j * .17, (.13 if j % 2 else .2) * nz(.05, 60, 900 if j % 2 else 90, 3200 if j % 2 else 500))
    for j in ('tw1', 'tw2'): z = np.arange(int(.07 * SR)) / SR; y = .11 * np.sin(2 * np.pi * (520 * z + 3000 * z ** 2)) * np.exp(-z * 30); add(fx, MK[j] + .06, y); add(fx, MK[j] + .24, y)
    z = np.arange(int(.16 * SR)) / SR; add(fx, MK['hop'], .22 * np.sin(2 * np.pi * (320 * z + 2600 * z ** 2)) * np.exp(-z * 14)); add(fx, MK['land'], .4 * nz(.08, 40, 120, 900))
    for j in (0,): add(fx, at('N3', j), .16 * (tone(1568, .5, 7) + .6 * tone(2093, .5, 7)))
    def whistle(t, *f):
        for j, h in enumerate(f): x = np.arange(int(.15 * SR)) / SR; add(fx, t + j * .15, .07 * np.sin(2 * np.pi * h * x + 2 * np.sin(2 * np.pi * 6 * x)) * np.sin(np.pi * x / .15) ** .6)
    whistle(at('E8') + .06, 1050, 1180, 1320); whistle(at('R13') + .06, 1180, 1050); add(fx, MK['pat'], .28 * nz(.09, 30, 100, 700)); add(fx, at('E27') - .02, .3 * nz(.08, 34, 100, 800))
    m = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', R0 + 'season-2/music-bank/terrace/terrace-romance-a-waltz.mp3', '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout, np.float32).astype(float); m = m / np.sqrt((m ** 2).mean()); X_ = int(.9 * SR); c_, s_ = np.cos(np.linspace(0, np.pi / 2, X_)), np.sin(np.linspace(0, np.pi / 2, X_)); g_ = np.where(np.abs(m) > .05)[0]; m = m[g_[0]:g_[-1]]; print('waltz %.1f s' % (len(m) / SR)); o = m
    while len(o) < N + 2 * X_ + SR: o = np.r_[o[:-X_], o[-X_:] * c_ + m[:X_] * s_, m[X_:]]                                             # the tune again under its own end
    z = o[X_:X_ + N + SR].copy(); z[N - X_:N] = z[N - X_:N] * c_ + o[:X_] * s_; m = z                                                   # and the film's end runs into its beginning
    e = np.convolve((np.abs(vo) > .01).astype(float), np.ones(9600) / 9600, 'same')
    x = vo * 1.5 + fx + m * .042 * (1 - .5 * np.clip(e * 1.6, 0, 1)); x = np.tanh(x[:N] * 3.2 / np.abs(x).max()) * .8; x[:64] *= np.linspace(0, 1, 64); x[-64:] *= np.linspace(1, 0, 64); sf.write(out, x, SR, subtype='PCM_16')
if __name__ == '__main__':
    NF = round(END * FP); print('END %.2f' % END, {k: round(v, 2) for k, v in S.items()})
    if len(sys.argv) > 2:
        T = [float(x) for x in sys.argv[2:]] if sys.argv[2] != 'all' else [j * .3 + .1 for j in range(int(END / .3))]; R = [cv2.resize(frame(min(NF - 1, round(x * FP))), (243, 432), interpolation=3) for x in T]; [cv2.putText(q, '%.1f' % x, (180, 20), 0, .5, (255,) * 3, 1, 16) for q, x in zip(R, T)]
        while len(R) % 10: R.append(R[0] * 0)
        cv2.imwrite(W_ + '/stills.jpg', np.vstack([np.hstack(R[i:i + 10]) for i in range(0, len(R), 10)])); print(REP); sys.exit()
    mix(W_ + '/film.wav'); p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', '30', '-i', '-', '-i', W_ + '/film.wav', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-c:v', 'libx264', '-crf', '18', '-preset', 'fast', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', W_ + '/draft.mp4'], stdin=subprocess.PIPE)
    for i in range(NF): p.stdin.write(cv2.cvtColor(frame(i), cv2.COLOR_BGR2RGB).tobytes())
    p.stdin.close(); p.wait()
