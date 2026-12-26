"""Ruby TV 3, LOST COUNT: the film, 18 s, a loop with a hard cut ("Two." -> "Ninety-nine."). 1080x1920, 30 fps.
python3 film.py <season-2> <uptimez repo> <work dir> [i n | sound | stills name t ...]"""
import os, subprocess, json, soundfile as sf, scipy.signal as sg
exec(open(os.path.dirname(os.path.abspath(__file__)) + '/polish.py').read().split("\nif __name__")[0])
import lips as LP; MT.LOOSE = MT.SHADE = True
VO = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/voices/'; LP.VOX = VO; LP.TIMES = json.load(open(VO + 'times.json')); FP = 30
START = dict(d99=.03, q=2.16, d1=4.80, what=5.58, d2=6.52, talk=7.38, count=8.48, skip=9.28, money=11.30, oops=14.10, r1=16.28, d2b=17.10)
class Say2(LP.Say): pass
def mk(k, t):
    if k == 'd2b': LP.TIMES['d2b'] = LP.TIMES['d2']; s = LP.Say('d2', t); return s
    return LP.Say(k, t)
L = {k: mk(k, t) for k, t in START.items()}; DUR = {k: l.end - l.t0 for k, l in L.items()}; A_ = {k: (l.a, l.sr) for k, l in L.items()}
CUT = [('open', 0.), ('q', 2.10), ('dead', 3.55), ('sweep', 4.25), ('one', 4.75), ('what', 5.53), ('two', 6.40), ('talk', 7.33), ('out', 8.06), ('count', 8.43), ('skip', 9.22), ('money', 11.22), ('close', 12.60), ('finger', 13.90), ('push', 14.98), ('fall', 15.26), ('r1', 16.22), ('two2', 16.98)]; END_ = 18.0; OFF = .15; LEAN0, LEANX = .60, .14           # the microphone touches at .60; the tower leans .14 s longer before it gives way
TXT = dict(d99="Ninety-nine.", q="Where does your|money come from?", d1="One.", what="One what?", d2="Two.", talk="You talk.", count="I'll count.", skip="One, two, skip a few,|ninety-nine.", money="And your money?", oops="Whoops.", r1="One.", d2b="Two.")
e01 = lambda t, a, b: sm((t - a) / (b - a)); lam = lambda f: cairo_layer(f)
# --- Ruby: blinks, nods and breath laid over the rig, whichever hand she has
RN = dict(nod=0., blink=False); _rd = RM.Rig.draw; YY_, XX_ = np.mgrid[0:1500, 0:1920].astype(np.float32)
_w = np.clip((1010 - YY_) / 130, 0, 1); _w = _w * _w * (3 - 2 * _w) * np.clip((1150 - XX_) / 45, 0, 1)
def rdraw(s, a1, a2, mic, gaze=1., lips=None, blink=0., lean=0.):
    o = _rd(s, a1, a2, mic, gaze, lips, 1. if RN['blink'] else blink, lean); n = RN['nod']; return cv2.remap(o, XX_, YY_ - n * _w, cv2.INTER_LINEAR) if abs(n) > .15 else o
RM.Rig.draw = rdraw
def ruby_at(t, line=None, blinks=()):
    RN['nod'] = (7.5 * LP.beats(L[line], t) if line else 0.) + 1.3 * math.sin(t * 2.4); RN['blink'] = any(0 <= t - b < .12 for b in blinks); return L[line].pose(t) if line else None
fix = lambda p: (lambda _t: p) if p is not None else None
# --- Father: mouth, lids, pupils, eyebrow and nod drawn into his own layer
X4, Y4 = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32)); FSK = tuple(float(v) / 255 for v in np.median(ONE[790:830, 570:640, :3].reshape(-1, 3), 0)[::-1])
def dl(q, dx=0, say=None, t=0., blink=False, eye=None, br=0., nod=0.):
    """q: his RGBA layer; dx: where it stands (0 the two-shot); say: a line."""
    p = say.pose(t) if say else None; c0 = 775 + dx; rgb = q[..., :3]
    if br > .01: rgb = brow(rgb, br, dx)
    def g(c):
        if eye: c.save(); c.translate(dx, 0); eyes(c, *eye); c.restore()
        if blink:
            for ex in (712.5 + dx, 840.5 + dx):
                c.new_path(); c.move_to(ex - 41, 772); c.curve_to(ex - 42, 808, ex - 20, 829, ex, 829); c.curve_to(ex + 20, 829, ex + 42, 808, ex + 41, 772); c.close_path(); c.set_source_rgb(*FSK); c.fill(); c.move_to(ex - 37, 806); c.curve_to(ex - 18, 822, ex + 18, 822, ex + 37, 806); c.set_source_rgb(*INK); c.set_line_width(9); c.set_line_cap(1); c.stroke()
        if p is not None:
            hw = 17 + 24 * min(1., p[0] / 107); op = max(0., p[3] / 60. - .08); c.rectangle(c0 - 52, 884, 104, 22); c.set_source_rgb(*FSK); c.fill(); h = 36 * op; y = 895 - .28 * h
            def m():                                                                    # flat above, the corners never higher than the middle: he does not smile
                c.new_path(); c.move_to(c0 - hw, y + .45 * h); c.curve_to(c0 - hw * .85, y - .05 * h, c0 + hw * .85, y - .05 * h, c0 + hw, y + .45 * h); c.curve_to(c0 + hw * .9, y + h * 1.08, c0 - hw * .9, y + h * 1.08, c0 - hw, y + .45 * h); c.close_path()
            m(); c.set_line_join(1); c.set_source_rgb(.17, .05, .055); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(11.5); c.stroke()
            if op > .5: m(); c.save(); c.clip(); c.new_path(); c.arc(c0, y + h * 1.15, hw * .55, 0, 7); c.set_source_rgb(.55, .20, .20); c.fill(); c.restore(); m(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    o = np.dstack([over_(rgb, lam(g)), q[..., 3]]); n = nod + 1.1 * math.sin(t * 1.9)
    if say: n += 5. * LP.beats(say, t)
    if abs(n) > .15: w = np.clip((1075 - Y4) / 110, 0, 1); w = w * w * (3 - 2 * w) * np.clip((X4 - (586 + dx)) / 40, 0, 1) if dx == 0 else w * w * (3 - 2 * w); o = cv2.remap(o, X4, Y4 - n * w, cv2.INTER_LINEAR)
    return o
MICD, MICS, WIPE = mic('dad_mic_take_out.jpg'), None, mic('dad_wipe_take.jpg', -170); PUSH = 1.
def live_(im, on=True):
    """the camera: the single's framing and the slow push-in, then the show's own header."""
    k, x, y = CAM if CAM else (1., 0., 0.); z = PUSH; k2, x2, y2 = k * z, x * z + 540 * (1 - z), y * z + 900 * (1 - z)
    if k2 != 1.: im = cv2.warpAffine(np.ascontiguousarray(im[..., :3]), np.float32([[k2, 0, x2], [0, k2, y2]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    return _l(im, on)
_BG = {}
def bg():
    k = booth is wall
    if k not in _BG: _BG[k] = over_(over_(np.zeros((H, W, 3), np.uint8), lam(booth)), lam(table))
    return _BG[k].copy()
def room():
    k = ('r', booth is wall)
    if k not in _BG: _BG[k] = over_(np.zeros((H, W, 3), np.uint8), lam(booth))
    return _BG[k].copy()
_TB = lam(table); PDX = 0
def patch(im, x): q = _TB.copy(); q[:TY - 40] = 0; q[:, int(min(x + PDX, 690)) if PDX else x:] = 0; return over_(im, q)
_HP = lam(lambda c: HEAP.draw(c, 9)); mv = lambda q, x, y: cv2.warpAffine(q, np.float32([[1, 0, x], [0, 1, y]]), (W, H), flags=cv2.INTER_LINEAR)
def lift2(t): e = lambda a, b: sm((t - a) / (b - a)); return 108 - 84 * e(.10, .5) - 24 * e(.68, .84)
def opening(t):
    s = max(0., t - OFF); s = s if s < LEAN0 else LEAN0 + (s - LEAN0) * (BREAK - LEAN0) / (BREAK - LEAN0 + LEANX) if s < BREAK + LEANX else s - LEANX; ruby_at(t, None, (1.35,)); d = lift2(s); kw = dict(say=L['d99'], t=t, blink=0 <= t - 1.62 < .13, eye=look(s) if s > 1.02 else None); im = room()
    if s <= BREAK or d > .5: im = over_(over_(im, dl(BODY, **kw)), mv(HAND, -8 * d / 108, -d))
    else: im = over_(im, dl(LAY, **kw))
    im = over_(im, _TB); p, hy = push_at(s); im = over_(im, lam(lambda c: MT.tower(c, TX, TOP) if p <= 0 else MT.slip(c, TX, TOP, p, hy) if s <= BREAK else FALL.draw(c, s - BREAK)))
    im = patch(RIG.frame(.64 + s, im, (783, 895), at=AT1, k=RK, talk=1.2, hold=3., gaze='camera'), 352)
    if s > BREAK: im = over_(im, lam(lambda c: FALL.draw(c, s - BREAK, over=True)))
    return live_(im)
def two_shot(t, rt, line=None, eye=None, gaze='camera', bl=False):
    p = ruby_at(t, line, (3.35,)); im = over_(over_(over_(room(), dl(LAY, t=t, eye=eye, blink=bl)), _TB), _HP); return live_(patch(RIG.frame(rt, im, (783, 895), at=AT1, k=RK, talk=1.2, hold=3., gaze=gaze, lips=fix(p)), 352))
def note1(c, n, y=0): MT.shade(c, 116, 326, TY + 14); MT.note(c, 214, TY - 10, -.03, 1.12, .5); MT.note(c, 223, TY - 34 - y, .05, 1.12, .5) if n > 1 else None
def desk(t, u, say, n, br=0., bl=False, eye=None):
    """his single: the first or the second note goes down under his hand."""
    y = (60 if n > 1 else 34) * (1 - min(1, u / .15)) ** 2; im = over_(over_(room(), dl(ONE, -170, say=say, t=t, br=br, blink=bl, eye=eye)), _TB); im = over_(im, lam(lambda c: note1(c, 2, y) if n > 1 else MT.shade(c, 116, 316, TY + 14) or MT.note(c, 214, TY - 10 - y, -.03, 1.12, .5))); return live_(over_(im, mv(OHAND, 0, (8 if n < 2 else -16) - y)))
def ask(t, line, n, bl): p = ruby_at(t, line, bl); return live_(patch(RIG.frame(.3 + t % 1, over_(bg(), lam(lambda c: (MT.shade(c, 722, 932, TY + 14), notes(c, n, 822)))), (1500, 895), at=AL, k=RK, talk=9, hold=3., gaze='guest', lips=fix(p)), 600))
tx += 26; PT += 26; F2 = MT.Fall(TX, TOP, PB, 985, x0=350, x1=636); F2.shx = 372; AL = AL0 = (-535, TY + 120); ASKX, CNTX = 165, 26                  # she stands further in: with room before her when she asks, less when the tower is there
def RX(dx, f):
    global AL, PDX; AL, PDX = (AL0[0] + dx, AL0[1]), dx; o = R_(f); AL, PDX = AL0, 0; return o
def lay2(n, p, gaze=1., bob=0.):
    top = TY - 24 - 15 * n - 34 if n else TY - 30; im = bg(); im = over_(im, lam(lambda c: MT.tower(c, tx, TOP, n))) if n else im
    w = np.array([(tx + 6 - AL[0]) / RK, 1080 + (top - bob - AL[1]) / RK]) - np.array([235., 9.]); a1, a2 = r.solve(w); return live_(patch(over_(im, pic(r.draw(a1, a2, r.a0[2], gaze, p), AL)), 660 if n else 540))
def finger2(t, u, tip=None, fall=None):
    """up with the finger (Oops), over to the tower, push."""
    p = ruby_at(t, 'oops' if t < 14.9 else None); im = bg(); k = max(0, (tip or 0) + 4 - (tx - 98))
    if fall is None: im = over_(im, lam(lambda c: MT.slip(c, tx, TOP, k, 985) if tip and k else MT.tower(c, tx, TOP)))
    else: im = over_(im, lam(lambda c: (c.translate(tx - TX, 0), F2.draw(c, fall))))
    if fall is not None:
        def late(c):
            for t0, x, v, ph in ((.0, 742, 440, 0.), (.02, 812, 370, 2.), (.05, 866, 520, 4.)):
                q = fall - t0
                if q > 0: y = 905 + v * q; MT.note(c, x + 46 * math.sin(q * 7 + ph), y, .35 * math.cos(q * 7 + ph), .95, .45 + .35 * abs(math.sin(q * 6 + ph)), 10 * math.sin(q * 9 + ph)) if y < TY - 120 else None
        im = over_(im, lam(late))
    T_ = lambda x: r2.solve(np.array([(x - AL[0]) / RK, 1080 + (985 - AL[1]) / RK]) - (np.array([FX, FY]) - RM.WR)); D_2 = math.radians
    if tip: a1, a2 = T_(tip); m = 0.
    else:
        b1, b2 = T_(tx - 100); up = 1 - (1 - min(1, u / .22)) ** 3; f = min(1, max(0, (u - .74) / .32)); e = f * f * (3 - 2 * f); a1 = lerp_(lerp_(D_2(70), D_2(30), up), b1, e); a2 = lerp_(lerp_(D_2(-72), D_2(-84), up), b2, sm(f * 1.15)); m = lerp_(lerp_(D_2(-62), D_2(-68), up) + D_2(5) * math.sin(max(0, u - .22) * 16) * math.exp(-max(0, u - .22) * 7), 0, e ** 1.2)
    a2 = max(a2, D_2(-89))
    im = patch(over_(im, pic(r2.draw(a1, a2, r2.a0[2] + m, 0. if u < .74 and not tip else 1. if fall is None or fall < .5 else 0., p), AL)), 660)
    if fall is not None:
        im = over_(im, lam(lambda c: (c.translate(tx - TX, 0), F2.draw(c, fall, over=True))))
    return live_(im)
HMM = cv2.resize(RIG.mm, None, fx=HK, fy=HK, interpolation=cv2.INTER_LINEAR)[..., None]; CALM, SMILE = (104, 16, 11, 0, 22, 0, 0, 0, -3), (124, 11, 21, 0, 18, 0, 0, 0, -19)
_looks = looks
def looks(dx, dy, lid=0.):
    """her picture with the drawn mouth: closed, then the corners go up."""
    b = _looks(dx, dy, lid).copy(); x, y = RM.MOUTH * HK; x0, y0 = int((int(RM.MOUTH[0]) - 100) * HK), int((int(RM.MOUTH[1]) - 50) * HK); h, w = HMM.shape[:2]; z = b[y0:y0 + h, x0:x0 + w]; z[:] = z * (1 - HMM) + RIG.sk * HMM; q = np.array(CALM, float) + (np.array(SMILE, float) - CALM) * SMQ
    L_ = np.zeros((*b.shape[:2], 4), np.uint8); sf = cairo.ImageSurface.create_for_data(L_, cairo.FORMAT_ARGB32, b.shape[1], b.shape[0]); c = cairo.Context(sf); c.translate(int(RM.MOUTH[0]) * HK, (int(RM.MOUTH[1]) - 12) * HK); c.scale(.715 * HK, .715 * HK); LP.draw_ruby(c, q); sf.flush(); a = L_[..., 3:] / 255.; return (b * (1 - a) + L_[..., :3]).clip(0, 255).astype(np.uint8)
SMQ = 0.
def closeup(u):
    global SMQ; SMQ = sm((u - 1.0) / .16)
    P = [(0., US), (.12, DADL), (.50, US), (.92, TOWER)]; i = max(j for j, x in enumerate(P) if x[0] <= u); a, b = P[max(0, i - 1)][1], P[i][1]; f = sm((u - P[i][0]) / .07); d = [lerp_(x, y, f) for x, y in zip(a, b)]; k = 1.45 * (1 + .035 * sm(u / 1.3)); return close(*d, k=k, at=(470, 372 - 18 * sm(u / 1.3)))
TOWER = (84, 40); DK2 = lambda f: cut(f, 1.2, 104, 40, 562, 412)
def frame(g):
    global PUSH
    t = g / FP; n, a = [c for c in CUT if t >= c[1] - 1e-6][-1]; u = t - a; PUSH = 1 + .012 * u
    if n == 'open': PUSH = 1.; im = opening(t)
    elif n == 'q': PUSH = 1.; im = two_shot(t, .3, 'q', eye=look(1.8) if u < .3 else (-18 + 5 * e01(u, .3, .4), -12 * (1 - e01(u, .3, .4)) + 1))
    elif n == 'dead': PUSH = 1.; im = two_shot(t, 1.2 + u, gaze='guest', eye=(-8, 6) if u < .42 else (-18, -12), bl=.36 <= u < .47)
    elif n == 'sweep':
        q = sm(u / .46); im = cut(lambda: live_(over_(over_(bg(), dl(mv(WIPE, -12 * q, 0), -170, t=t)), mv(_HP, -330 - 780 * q, 0))), 1.2, 330, 260, 562, 412)
    elif n == 'one': im = DK2(lambda: desk(t, u, L['d1'], 1))
    elif n == 'what': im = RX(ASKX, lambda: ask(t, 'what', 1, (6.28,)))
    elif n == 'two': im = DK2(lambda: desk(t, u, L['d2'], 2, bl=.44 <= u < .55, eye=(-18, -12) if u >= .50 else None))
    elif n == 'talk': im = RX(ASKX, lambda: ask(t, 'talk', 2, ()))
    elif n == 'out': ruby_at(t); im = RX(ASKX + (CNTX - ASKX) * sm(u / .34), lambda: live_(patch(RIG.frame(1.2 + u * 1.25, over_(bg(), lam(lambda c: (MT.shade(c, 722, 932, TY + 14), notes(c, 2, 822)))), (1000 + 0, 900), at=AL, k=RK, talk=1.2, hold=3., gaze='guest'), 600)))
    elif n == 'count': p = ruby_at(t, 'count', (9.1,)); im = RX(CNTX, lambda: lay2(1, p, bob=40 * (1 - min(1, u / .14)) ** 2))
    elif n == 'skip':
        v = t - START['skip']; p = ruby_at(t, 'skip', (11.1,)); k = 1 if v < .28 else 2 if v < .68 else 2 + int(26 * min(1, (v - .68) / .46)) if v < 1.40 else 30; b = [x for x in (0., .28, 1.40) if v >= x]; im = RX(CNTX, lambda: lay2(k, p, bob=30 * max(0, 1 - (v - b[-1]) / .12) ** 2 if b and not .68 <= v < 1.4 else 7 * abs(math.sin(v * 40)) if .68 <= v < 1.14 else 0.))
    elif n == 'money':
        PUSH = 1.; ruby_at(t); im = bg(); im = over_(im, lam(lambda c: MT.tower(c, TX, TOP))); o = np.zeros((1500, 1920, 4), np.uint8); o[420:] = RIG.body; q = RN['nod']; o = cv2.remap(o, XX_, YY_ - q * _w, cv2.INTER_LINEAR); s = 26 * (1 - min(1, u / .16)) ** 2; im = patch(over_(im, pic(o, AT1)), 352); im = live_(over_(im, dl(MICD, t=t, say=L['money'], blink=1.18 <= u < 1.30)))
    elif n == 'close': im = closeup(u)
    elif n == 'finger': PUSH = 1.; im = RX(CNTX, lambda: finger2(t, u))
    elif n == 'push': PUSH = 1.; im = RX(CNTX, lambda: finger2(t, u, tip=tx - 100 + (PT - tx + 100) * (u / .28) ** 1.4))
    elif n == 'fall': PUSH = 1.; im = RX(CNTX, lambda: finger2(t, u, tip=PT, fall=u))
    elif n == 'r1': p = ruby_at(t, 'r1'); im = RX(CNTX, lambda: lay2(0, p, gaze=0., bob=70 * (1 - min(1, u / .16)) ** 2))
    elif n == 'two2': q = e01(u, .36, .48); q = q + .12 * math.sin(math.pi * min(1, max(0, (u - .44) / .2))); im = DK2(lambda: desk(t, u, L['d2b'], 2, br=q))
    for k in START:
        if START[k] - .03 <= t < START[k] + DUR[k] + .14 and [c for c in CUT if START[k] >= c[1]][-1][0] == n: v = t - START[k]; im = cap(im, None, TXT[k] if k != 'skip' else 'One, two,' if v < .66 else 'skip a few,' if v < 1.15 else 'ninety-nine.')
    return im[..., :3]
def mix(out):
    SR = 48000; N = int(END_ * SR); vo, fx = np.zeros(N + SR), np.zeros(N + SR); rng = np.random.default_rng(3)
    def add(b, t, s): i = max(0, int(t * SR)); m = min(len(s), len(b) - i); b[i:i + m] += s[:m]
    def nz(d, dec, lo, hi): z = np.arange(int(d * SR)) / SR; return sg.sosfilt(sg.butter(2, [lo, hi], 'band', fs=SR, output='sos'), rng.normal(size=len(z))) * np.exp(-z * dec)
    def tone(f, d, dec, f2=None): z = np.arange(int(d * SR)) / SR; f_ = f if f2 is None else f + (f2 - f) * z / d; return np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f_, z.shape)) / SR) * np.exp(-z * dec)
    for k, (a, s) in A_.items(): add(vo, START[k], sg.resample_poly(a, 2, 1) * (1.12 if k in ('oops', 'r1', 'd1', 'd2', 'd2b') else 1.))
    def flap(t, g=1.): add(fx, t, g * rng.uniform(.10, .24) * nz(.09, 34, 1800, 9000))
    def crash(t): add(fx, t, .42 * nz(.10, 34, 250, 2500)); [flap(t + .06 + i * .032 + rng.uniform(0, .02)) for i in range(16)]; add(fx, t + .30, .34 * nz(.14, 28, 120, 900)); add(fx, t + .30, .20 * tone(110, .16, 22, 60))
    crash(OFF + .62 + LEANX); crash(15.24); [flap(15.7 + d, .7) for d in (.05, .17, .31)]; [add(fx, 4.27 + i * .045, .15 * nz(.09, 24, 1500, 8000)) for i in range(10)]
    [add(fx, START['skip'] + .68 + .46 * k / 24, .12 * nz(.04, 70, 1800, 8000)) for k in range(24)]; [add(fx, 14.98 + i * .05, .05 * nz(.06, 40, 900, 5000)) for i in range(6)]
    for t in (4.86, 6.53, 8.56, START['skip'] + .01, START['skip'] + .36, START['skip'] + 1.5, 16.36, 17.11): add(fx, t, .26 * nz(.07, 45, 300, 5000)); add(fx, t, .10 * tone(150, .07, 45, 90))
    add(fx, 8.08, .10 * nz(.12, 22, 700, 5000)); [add(fx, 12.6 + d, .035 * tone(1900, .04, 90)) for d in (.12, .50, .92)]
    m = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', S_ + '/music-bank/ruby/good-morning-ruby-theme-a.mp3', '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout, np.float32).astype(float); m = m / np.sqrt((m ** 2).mean()); th = len(m); print('theme %.2f s' % (th / SR)); M_ = np.tile(m, 4)[:N + SR]; c = int(16.2 * SR); M_[c:N] = m[th - (N - c):]
    g = np.ones(N + SR); [g.__setitem__(slice(int(a * SR), int(b * SR)), 0.) for a, b in ((OFF + .62 + LEANX, 2.1), (3.55, 4.75), (12.45, 16.2))]; g = np.convolve(g, np.ones(1800) / 1800, 'same'); g[:900] = 1; e = np.convolve((np.abs(vo) > .01).astype(float), np.ones(9600) / 9600, 'same'); amb = sg.sosfilt(sg.butter(2, 300, 'low', fs=SR, output='sos'), rng.normal(size=N + SR)) * .010
    x = vo * 1.5 + fx + amb + M_ * .027 * g * (1 - .55 * np.clip(e * 1.6, 0, 1)); x = np.tanh(x[:N] * 3.1 / np.abs(x).max()) * .74; x[:200] *= np.linspace(0, 1, 200); x[-200:] *= np.linspace(1, 0, 200); sf.write(out, x, SR, subtype='PCM_16')
if __name__ == '__main__':
    a = sys.argv[4:]
    if a[0] == 'sound': mix(W_ + '/film.wav')
    elif a[0] == 'stills':
        R = []
        for t in a[2:]: f = frame(round(float(t) * FP)); cv2.imwrite(W_ + '/fl_%s.png' % t, f); q = cv2.resize(f, (324, 576), interpolation=cv2.INTER_AREA); cv2.putText(q, t, (230, 26), 0, .6, (255, 255, 255), 1, cv2.LINE_AA); R.append(q)
        while len(R) % 8: R.append(R[0] * 0)
        cv2.imwrite(W_ + '/%s.png' % a[1], np.vstack([np.hstack(R[i:i + 8]) for i in range(0, len(R), 8)]))
    else:
        i = int(a[0]); E_ = [math.ceil(c[1] * FP - 1e-6) for c in CUT] + [round(END_ * FP)];                          # one file a shot: a later fix renders only its shot
        p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', '30', '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-c:v', 'libx264', '-crf', '15', '-preset', 'fast', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', W_ + '/seg%02d.mp4' % i], stdin=subprocess.PIPE)
        for g in range(E_[i], E_[i + 1]): p.stdin.write(cv2.cvtColor(frame(g), cv2.COLOR_BGR2RGB).tobytes())
        p.stdin.close(); p.wait()
