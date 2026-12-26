"""LOST COUNT: the timing draft. The board's drawings on the voices' own lengths. python3 animatic.py <season-2> <uptimez> <work dir> [i n | sound | stills t...]"""
import os, subprocess, soundfile as sf, scipy.signal as sg
exec(open(os.path.dirname(os.path.abspath(__file__)) + '/singles.py').read().split("\nif __name__")[0])
VO = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/voices/'; FPS_ = 15
START = dict(d99=.03, q=2.38, d1=4.98, what=5.92, d2=6.95, talk=7.85, count=8.95, skip=9.74, money=11.85, oops=14.0, r1=16.3, d2b=17.2); A_ = {k: sf.read(VO + k.replace('d2b', 'd2') + '.wav') for k in START}; DUR = {k: len(a) / s for k, (a, s) in A_.items()}
CUT = [('open', 0.), ('q', 2.3), ('dead', 3.8), ('sweep', 4.4), ('one', 4.95), ('what', 5.85), ('two', 6.8), ('talk', 7.8), ('out', 8.52), ('count', 8.9), ('skip', 9.7), ('money', 11.75), ('freeze', 13.05), ('finger', 13.85), ('push', 14.75), ('fall', 15.15), ('r1', 16.2), ('two2', 17.05), ('both', 18.05), ('again', 18.45)]; END_ = 19.0; OFF = .40
TXT = dict(d99="Ninety-nine.", q="Where does your|money come from?", d1="One.", what="One what?", d2="Two.", talk="You talk.", count="I'll count.", skip="One, two, skip a few,|ninety-nine.", money="And your money?", oops="Oops.", r1="One.", d2b="Two.")
def env(k, t): a, s = A_[k]; i = int((t - START[k]) * s); return 0. if i < 0 or i >= len(a) else min(1., float(np.sqrt((a[max(0, i - 500):i + 500] ** 2).mean())) / .16)
def lip(k, t): e = env(k, t); return '' if e < .12 else 'C' if e < .35 else 'E' if e < .6 else 'A'
def jaw(im, x, e, y=895):
    if e < .12: return im
    def g(c): h = 12 + 40 * e; c.new_path(); c.arc(x - 34, y + 2, 7, math.pi / 2, 3 * math.pi / 2); c.arc(x + 34, y + 2, 7, -math.pi / 2, math.pi / 2); c.curve_to(x + 26, y + h, x - 26, y + h, x - 34, y + 9); c.close_path(); c.set_source_rgb(*INK); c.fill_preserve(); c.set_line_width(8); c.set_source_rgb(*INK); c.stroke()
    return over_(im[..., :3], cairo_layer(g))
JAW = None; _lv = live_
def live_(im, on=True): return _lv(jaw(im, *JAW) if JAW else im, on)
def dad(f, x, e):
    global JAW; JAW = (x, e); o = f(); JAW = None; return o
def again(n):
    old = MT.tower; im = over_(bg(), LAY); im = over_(im, cairo_layer(lambda c: old(c, TX, TOP, n))); return live_(patch(RIG.frame(.3, im, (783, 895), at=AT1, k=RK, talk=1.2, hold=3., gaze='camera'), 352))
def sweepm(u):
    q = u * u * (3 - 2 * u); im = over_(bg(), mic('dad_wipe_take.jpg', -170)); return live_(over_(im, cairo_layer(lambda c: (c.translate(-330 - 760 * q, 0), HEAP.draw(c, 9)))))
def outm(t):
    im = over_(bg(), cairo_layer(lambda c: MT.note(c, 850, TY - 10, -.03, 1.12, .5))); return live_(patch(RIG.frame(1.2 + t, im, (1080, 900), at=AT, k=RK, talk=1.2, hold=3., gaze='guest'), 600))
PT = PB - 4 + tx - 98; F2 = MT.Fall(TX, TOP, PB, 985, x0=350, x1=660)
def fall2(v, l):
    im = over_(bg(), cairo_layer(lambda c: (c.translate(tx - TX, 0), F2.draw(c, v)))); w = np.array([(PT - AT[0]) / RK, 1080 + (985 - AT[1]) / RK]) - (np.array([FX, FY]) - RM.WR); a1, a2 = r2.solve(w); im = patch(over_(im, pic(r2.draw(a1, a2, r2.a0[2], 0., POSE[l] if l else None), AT)), 672); return live_(over_(im, cairo_layer(lambda c: (c.translate(tx - TX, 0), F2.draw(c, v, over=True)))))
Q_ = {}
def memo(key, f):
    if key not in Q_: Q_.clear() if len(Q_) > 6 else None; Q_[key] = f()
    return Q_[key]
def notes(c, n, x=815):
    MT.note(c, x, TY - 10, -.03, 1.12, .5)
    if n > 1: MT.note(c, x + 9, TY - 34, .05, 1.12, .5)
def say_(l, n): return R_(lambda: live_(patch(RIG.frame(.3, over_(bg(), cairo_layer(lambda c: notes(c, n))), (1500, 895), at=AT, k=RK, talk=9, hold=3., gaze='guest', lips=PZ(l)), 600)))
def out2(t): return live_(patch(RIG.frame(1.2 + t, over_(bg(), cairo_layer(lambda c: notes(c, 2))), (1080, 900), at=AT, k=RK, talk=1.2, hold=3., gaze='guest'), 600))
def two1(u):
    """he puts the second note on the first; the hand comes down with it."""
    y = 60 * (1 - min(1, u / .16)) ** 2; im = over_(over_(bg(), ONE), cairo_layer(table)); im = over_(im, cairo_layer(lambda c: (MT.note(c, 214, TY - 10, -.03, 1.12, .5), MT.note(c, 223, TY - 34 - y, .05, 1.12, .5)))); return live_(over_(im, cv2.warpAffine(OHAND, np.float32([[1, 0, 0], [0, 1, -16 - y]]), (W, H))))
DK = lambda f: cut(f, 1.2, 104, 40, 562, 480)
def fr(t):
    n, a = [c for c in CUT if t >= c[1] - 1e-6][-1]; u = t - a; P = lambda k: lip(k, t)
    if n == 'open': im = jaw(shot(max(0., t - OFF) if t > OFF else 0.), 775, env('d99', t))
    elif n == 'q': l = P('q'); im = memo((n, l), lambda: live_(patch(RIG.frame(.3, over_(over_(bg(), LAY), cairo_layer(lambda c: HEAP.draw(c, 9))), (783, 895), at=AT1, k=RK, talk=1.2, hold=3., gaze='camera', lips=PZ(l)), 352)))
    elif n == 'dead': im = memo(n, lambda: shot(1.8))
    elif n == 'sweep': im = D(lambda: sweepm(min(1, u / .5)), 1.2)
    elif n == 'one': im = DK(lambda: dad(one1, 605, env('d1', t)))
    elif n == 'what': l = P('what'); im = memo((n, l), lambda: say_(l, 1))
    elif n in ('two', 'two2'): im = DK(lambda: dad(lambda: two1(u), 605, env('d2' if n == 'two' else 'd2b', t)))
    elif n == 'talk': l = P('talk'); im = memo((n, l), lambda: say_(l, 2))
    elif n == 'out': im = R_(lambda: out2(u * 1.3))
    elif n == 'count': l = P('count'); im = memo((n, l), lambda: R_(lambda: lay(1, l)))
    elif n == 'skip': v = t - START['skip']; k = 1 if v < .28 else 2 if v < .56 else 2 + int(26 * min(1, (v - .56) / .5)) if v < 1.3 else 30; l = P('skip'); im = memo((n, k, l), lambda: R_(lambda: lay(k, l)))
    elif n == 'money': im = jaw(memo(n, lambda: back()), 775, env('money', t))
    elif n == 'freeze': im = memo(n, lambda: back(0.))
    elif n == 'finger': l = 'U' if P('oops') else ''; im = memo((n, l), lambda: R_(lambda: finger(tx - 98, 985, l)))
    elif n == 'push': im = R_(lambda: finger(tx - 60 + (PT - tx + 60) * (u / .4) ** 1.5, 985))
    elif n == 'fall': im = R_(lambda: fall2(u, ''))
    elif n == 'r1': l = P('r1'); im = memo((n, l), lambda: R_(lambda: lay(0, l, gaze=0.)))
    elif n == 'both': k = 4 + int(10 * u / .4); im = memo((n, k), lambda: R_(lambda: lay(k)))
    elif n == 'again': k = 14 + int(14 * u / .55); im = memo((n, k), lambda: again(k))
    for k in START:
        if START[k] - .03 <= t < START[k] + DUR[k] + .15: im = cap(im, None, TXT[k])
    return im
def mix(out):
    SR = 48000; N = int(END_ * SR); vo, fx = np.zeros(N + SR), np.zeros(N + SR); rng = np.random.default_rng(3)
    def add(b, t, s): i = int(t * SR); m = min(len(s), len(b) - i); b[i:i + m] += s[:m]
    def nz(d, dec, lo, hi): z = np.arange(int(d * SR)) / SR; return sg.sosfilt(sg.butter(2, [lo, hi], 'band', fs=SR, output='sos'), rng.normal(size=len(z))) * np.exp(-z * dec)
    for k, (a, s) in A_.items(): add(vo, START[k], sg.resample_poly(a, 2, 1))
    def crash(t): add(fx, t, .5 * nz(.12, 30, 200, 2500)); [add(fx, t + .05 + i * .035 + rng.uniform(0, .02), rng.uniform(.10, .26) * nz(.09, 34, 1800, 9000)) for i in range(15)]; add(fx, t + .34, .35 * nz(.14, 28, 120, 900))
    crash(1.02); crash(15.12); [add(fx, 4.45 + i * .05, .16 * nz(.09, 24, 1500, 8000)) for i in range(9)]
    for t in [START['skip'] + .56 + .5 * k / 24 for k in range(24)] + [18.05 + .035 * k for k in range(27)]: add(fx, t, .13 * nz(.04, 70, 1800, 8000))
    for t in (4.95, 6.93, 8.92, 9.74, 10.02, 11.05, 16.25, 17.18): add(fx, t, .28 * nz(.07, 45, 300, 5000))
    m = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', S_ + '/music-bank/ruby/good-morning-ruby-theme-a.mp3', '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout, np.float32).astype(float); m = np.tile(m / np.sqrt((m ** 2).mean()), 4)[:N + SR]
    g = np.ones(N + SR); [g.__setitem__(slice(int(a * SR), int(b * SR)), 0.) for a, b in ((1.05, 2.3), (3.8, 4.95), (13.05, 16.2))]; g = np.convolve(g, np.ones(1800) / 1800, 'same'); e = np.convolve((np.abs(vo) > .01).astype(float), np.ones(9600) / 9600, 'same'); x = vo * 1.45 + fx + m * .026 * g * (1 - .55 * np.clip(e * 1.6, 0, 1)); x = np.tanh(x[:N] * 1.15); sf.write(out, np.tanh(1.9 * x / np.abs(x).max()) * .74, SR)
if __name__ == '__main__':
    a = sys.argv[4:]
    if a[0] == 'sound': mix(W_ + '/lc.wav')
    elif a[0] == 'stills': cv2.imwrite(W_ + '/lc.png', np.hstack([cv2.resize(fr(float(t))[..., :3], (324, 576), interpolation=cv2.INTER_AREA) for t in a[1:]]))
    else:
        i, n = int(a[0]), int(a[1]); N = round(END_ * FPS_); p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '540x960', '-r', str(FPS_), '-i', '-', '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', W_ + '/lc%d.mp4' % i], stdin=subprocess.PIPE)
        for g in range(N * i // n, N * (i + 1) // n): p.stdin.write(cv2.cvtColor(cv2.resize(fr(g / FPS_)[..., :3], (540, 960), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2RGB).tobytes())
        p.stdin.close(); p.wait()
