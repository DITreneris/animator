"""Record montage v3: new voters (order 45, Tomas's takes of 24 Dec 07:53), Mike cut from his own green take. v2: Mike is a layer of his own. 1 body, 2 late hair, 4 rising tempo, 5 whip pans, 6 the hit at 5,000, 10 rising sound."""
import subprocess, wave
from mike_cut import *
OUTD = WORK + 'mont3'; os.makedirs(OUTD, exist_ok=True)
NEW = dict(green='45e_empty_hands', baby='45a_baby', glam='45a_glam', bride='45b_bride', oldbride='45b_bride_old', dog='45c_dog', cop='45c_cop', dummy='45d_mannequin')
for k, v in NEW.items(): I[k] = cv2.resize(cv2.imread(U + v + '.jpg'), (1449, 2576), interpolation=cv2.INTER_AREA)
for k in NEW: brown(I[k], 652, 1208, 768, 1262)
for k in ('metro', 'dog', 'cop'): blank(k, 100, 822, 228, 850, True)
for k in NEW: BASE[k] = crop(k); WT[k] = WT['rally']; PT[k] = PT['rally']
for k in BASE: BASE[k][:239] = BASE[k][239]
STAND = ['rally', 'rally2', 'metro', 'mall'] + [k for k in NEW if k != 'green']
g_ = BASE['green'].astype(int); bgc = np.median(g_[300:480].reshape(-1, 3), 0); FULLM = (np.abs(g_ - bgc).max(2) > 34).astype(np.uint8) * 255; FULLM[:240] = 0; FULLM = cv2.morphologyEx(FULLM, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); n_, L_, st_, _ = cv2.connectedComponentsWithStats(FULLM); FULLM = np.where(L_ == 1 + st_[1:, 4].argmax(), 255, 0).astype(np.uint8)
FULLM = cv2.erode(FULLM, np.ones((3, 3), np.uint8))
def match(k):
    gr = lambda q: cv2.cvtColor(BASE[q][540:1300, 420:660], cv2.COLOR_BGR2GRAY).astype(np.float32); m = cv2.erode(FULLM[540:1300, 420:660], np.ones((5, 5), np.uint8)); c, w = cv2.findTransformECC(gr('rally'), gr(k), np.eye(2, 3, dtype=np.float32), cv2.MOTION_TRANSLATION, (3, 80, 1e-5), m, 3); return round(c, 3), w[:, 2].round(1).tolist()
print({k: match(k) for k in STAND + ['green']})
px_, py_ = xx / K + 125, (yy - 238) / K + Y0; HOLD = FULLM.copy(); HOLD[(px_ < 512) & (py_ > 1560) & (py_ < 1760)] = 0; HOLD[(px_ > 985 + (1690 - py_) * .42) & (py_ > 1605) & (py_ < 1780) & (px_ > 960)] = 0     # the clasped hands belong to the picture, the rest is Mike
A = {k: cut(k) for k in ('stage', 'you')}
for k in STAND: A[k] = HOLD
ss = lambda q: q * q * (3 - 2 * q); st = lambda a, b, v: ss(np.clip((v - a) / (b - a), 0, 1))
#        feet  shoulders  neck (x, y)  hair line, hair top, hair pivot  arms
RIG = dict(rally=(1720, 860, (560, 830), 690, 560, (650, 700)), stage=(1395, 700, (600, 690), 550, 460, (690, 560)), you=(2300, 960, (560, 900), 610, 440, (560, 640)))
for k in STAND + ['green']: RIG[k] = RIG['rally']
HAIR = {}; FEA = {}; PL = {k: plate2(k, A[k], RIG[k][2][1]) for k in A}; A['green'] = FULLM; PL['green'] = BASE['green']
for k in A:
    f = RIG[k]; HAIR[k] = (1 - st(f[4], f[3] + 70, yy)).astype(np.float32); FEA[k] = cv2.GaussianBlur(A[k], (3, 3), 0)
HAND = {k: np.clip(np.abs(WT[k]) * 1.5, 0, 1) for k in I if k in WT}


def pose(k, ph, amp, lean=0.):
    """ph: phase of the shake. The hand leads, the shoulders follow, then the head, then the quiff."""
    if k == 'pov': return cv2.remap(BASE[k], xx, yy - amp * math.sin(ph) * WT[k], 1, borderMode=2)
    feet, sh, (nx, ny), hl, ht, (px, py) = RIG[k]; big = 1.5 if k == 'you' else 1.; body = -.62 * amp * abs(math.sin(ph / 2 + .2)) * big + .25 * amp * math.sin(ph - .6); head_a = math.radians(1.9) * math.sin(ph - 1.1) * amp / 13; hair_a = math.radians(4.6) * math.sin(ph - 2.3) * amp / 13; roll = math.radians(.8) * math.sin(ph / 2 - .3) * amp / 13
    wb = 1 - st(sh, feet, yy); wh = 1 - st(ny - 45, ny + 45, yy); free = 1 - HAND[k]
    dx = -roll * (yy - feet) * -1 * wb * free * .35; dy = body * wb * free
    dx = dx - head_a * (yy - ny) * wh; dy = dy + head_a * (xx - nx) * wh
    dx = dx - hair_a * (yy - py) * HAIR[k]; dy = dy + hair_a * (xx - px) * HAIR[k]
    hd = amp * math.sin(ph) * WT[k]; mx, my = (xx - dx).astype(np.float32), (yy - dy - hd).astype(np.float32)
    bg = cv2.remap(PL[k], xx, (yy - hd).astype(np.float32), 1, borderMode=2); rg = cv2.remap(BASE[k], mx, my, 1, borderMode=2); a = cv2.remap(FEA[k], mx, my, 1); return bg, rg, a


def over(bg, rg, a): a3 = cv2.merge([a, a, a]); return cv2.add(cv2.multiply(rg, a3, scale=1 / 255), cv2.multiply(bg, 255 - a3, scale=1 / 255))


def pan(b0, b1, u):
    """the world whips past behind him."""
    s = int(W * ss(u)); wide = np.hstack([b0, b1]); q = wide[:, s:s + W]; v = 6 * u * (1 - u); n = int(20 + 170 * v / 1.5) | 1; return cv2.blur(cv2.copyMakeBorder(q, 0, 0, n, n, cv2.BORDER_REFLECT), (n, 1))[:, n:n + W]


#       picture, frames, shakes a second, size, how it comes in
SEQ = [('rally', 36, 2.5, 13, ''), ('baby', 19, 3, 17, 'cut'), ('bride', 17, 3.2, 14, 'cut'), ('oldbride', 18, 3.2, 14, 'cut'), ('dog', 20, 3.6, 16, 'whip'), ('cop', 14, 4, 15, 'cut'), ('dummy', 24, 4, 17, 'whip'),
       ('stage', 8, 5, 14, 'cut'), ('pov', 8, 5, 16, 'cut'), ('glam', 6, 6, 15, 'cut'), ('metro', 4, 7, 15, 'cut'), ('rally2', 4, 7, 15, 'cut'), ('you', 57, 0, 26, 'cut')]
HIT = 24; TOT = sum(s[1] for s in SEQ); rng = np.random.default_rng(7)
CONF = [dict(x=rng.uniform(-40, 1120), y=rng.uniform(-260, 200), vx=rng.uniform(-90, 90), vy=rng.uniform(330, 760), r=rng.uniform(0, 6), w=rng.uniform(-9, 9), s=rng.uniform(13, 26), c=[(.86, .09, .14), (.13, .30, .75), (.98, .80, .30), (.98, .95, .88), (.55, .25, .65)][i % 5]) for i in range(130)]


def conf(c, P, u):
    for p in P:
        y = p['y'] + p['vy'] * u * (1.35 if u < .3 else 1 + .105 / u); x = p['x'] + p['vx'] * u + 14 * math.sin(p['r'] + 7 * u); q = p['r'] + p['w'] * u; c.save(); c.translate(x, y + 200); c.rotate(q); c.scale(1, .25 + .75 * abs(math.cos(q * 1.7))); c.rectangle(-p['s'] / 2, -p['s'] / 2, p['s'], p['s'] * 1.3); c.set_source_rgb(*p['c']); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2); c.stroke(); c.restore()


def number(g):
    """rises faster and faster to 4,999."""
    a = TOT - SEQ[-1][1]; return 4999 if g >= a else 4812 + int(186 * (g / a) ** 2.2)


def render():
    g = 0; ph = 0.; prev = None; marks = []
    for si, (k, n, hz, amp, how) in enumerate(SEQ):
        for j in range(n):
            t = j / FPS; am = amp; z = 1.; jx = jy = 0
            if k == 'you':
                if j == 0: ph = 0.
                ph = 2 * math.pi * (1.25 * t if j < HIT else 1.25 * HIT / FPS + 2.2 * (j - HIT) / FPS); u = (j - HIT) / FPS; am = 24 if j < HIT else 30 * math.exp(-u * 1.1); z = 1 + .05 * ss(min(1, j / HIT)); 
                if j >= HIT: z += .065 * math.exp(-u * 7) * 1; jx = 15 * math.exp(-u * 8) * math.sin(u * 70); jy = 17 * math.exp(-u * 8) * math.cos(u * 62)
            else: ph += 2 * math.pi * hz / FPS
            if abs(math.sin(ph)) and (j == 0 or int(ph / math.pi) != int((ph - 2 * math.pi * max(hz, 1.25) / FPS) / math.pi)): marks.append((g, j == 0, si))
            r = pose(k, ph, am)
            if isinstance(r, tuple):
                bg, rg, a = r
                if how == 'whip' and j < 6: bg = pan(prev, bg, (j + 1) / 6.5); _, rg, a = pose('green', ph, am)
                elif how != 'whip' or j >= 6: pass
                if k == 'you' and j >= HIT: bg = ink(bg, lambda c: conf(c, CONF[14:], (j - HIT) / FPS))[..., :3]
                im = over(bg, rg, a); prev = bg
            else: im = r; z = 1.03; jy = 5 * math.sin(ph)
            if si and k != 'you' and how == 'cut': z = 1 + .035 * math.exp(-j / 2.2)
            if k == 'rally': z = 1 + .03 * j / n
            jy += 18 if k == 'you' else 0
            if z != 1 or jx or jy: im = cv2.warpAffine(im, np.float32([[z, 0, 540 * (1 - z) + jx], [0, z, 430 * (1 - z) + jy]]), (W, H), flags=1, borderMode=2)
            hit = 0; num = number(g)
            if k == 'you' and j >= HIT:
                u = (j - HIT) / FPS; num = 5000; hit = math.exp(-u * 4)
                im = ink(im, lambda c: conf(c, [p for p in CONF[:14] if not 300 < p['x'] < 800], u))
            im = head(counter(im, num, hit)); im = cap(im, "SUZAN", "In shaking hands.") if si == 0 else im
            yield g, k, j, im, marks; g += 1


def sound(marks):
    SR = 48000; n = int(TOT / FPS * SR); au = np.zeros(n + SR); end = (TOT - SEQ[-1][1]) / FPS; hit = end + HIT / FPS; q = np.arange(n + SR) / SR
    def add(t, s): i = int(t * SR); au[i:i + len(s)] += s[:max(0, len(au) - i)]
    def tone(f, d, dec): z = np.arange(int(d * SR)) / SR; return np.sin(2 * np.pi * f * z) * np.exp(-z * dec)
    F = np.fft.rfftfreq(len(au), 1 / SR); noise = rng.normal(size=len(au)); R = lambda lo, hi, x: np.fft.irfft(np.fft.rfft(x) * np.exp(-((np.log(np.maximum(F, 1)) - math.log((lo * hi) ** .5)) / (math.log(hi / lo) / 2)) ** 2), len(au))
    crowd = R(350, 1400, noise); crowd /= crowd.std(); wob = 1 + .3 * np.sin(2 * np.pi * 3.1 * q) * np.sin(2 * np.pi * 1.3 * q + 1); lev = .025 + .075 * np.clip(q / end, 0, 1) ** 2; lev = np.where(q > end, .05, lev); lev = np.where(q > hit, .17 * np.exp(-(q - hit) * .9) + .03, lev); au += crowd * np.convolve(lev, np.ones(1500) / 1500, 'same') * wob
    for i, (g, first, si) in enumerate(marks):
        semi = 2 ** (min(i, 26) / 24); z = np.arange(int(.08 * SR)) / SR; add(g / FPS, (.5 if first else .28) * (.6 * rng.normal(size=len(z)) * np.exp(-z * 75) + np.sin(2 * np.pi * 260 * semi * z) * np.exp(-z * 42)))
    g = 0
    for k, m, hz, amp, how in SEQ:
        if how == 'whip': d = int(.24 * SR); z = np.linspace(0, 1, d); w = np.convolve(rng.normal(size=d), np.ones(14) / 14, 'same'); add(max(0, g / FPS - .03), .75 * w * np.sin(np.pi * z) ** 2)
        g += m
    for f, v in ((1318.5, .3), (2637, .16), (3956, .08)): add(hit, v * tone(f, 1.0, 3.6))
    add(hit, .6 * tone(75, .3, 13)); au = np.tanh(au[:n] * 1.1); au[-int(.03 * SR):] *= np.linspace(1, 0, int(.03 * SR)); au *= .75 / np.abs(au).max(); w = wave.open(OUTD + '/a.wav', 'wb'); w.setparams((1, 2, SR, 0, 'NONE', '')); w.writeframes((au * 32767).astype(np.int16).tobytes()); w.close()


if __name__ == '__main__':
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '16', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', OUTD + '/v.mp4'], stdin=subprocess.PIPE)
    for g, k, j, im, marks in render(): p.stdin.write(cv2.cvtColor(im, cv2.COLOR_BGR2RGB).tobytes()); cv2.imwrite(f'{OUTD}/f{g:03d}.jpg', cv2.resize(im, (540, 960), interpolation=cv2.INTER_AREA))
    p.stdin.close(); p.wait(); sound(marks); subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', OUTD + '/v.mp4', '-i', OUTD + '/a.wav', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', WORK + 'Ruby_TV_2_Record_montage_v3.mp4'], check=True); print('frames', TOT, 'sec', round(TOT / FPS, 2), 'claps', len(marks))
