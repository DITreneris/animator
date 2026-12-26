"""Ruby TV 2, picture 11: the record as a match-cut montage from Tomas's Gemini takes of 24 Dec 07:07. Test with motion, counter and simple sounds."""
import subprocess, wave
import ruby_tv_1_2_boards_v5 as X, suzan_board_v4 as S4
from ruby_tv_1_2_boards_v5 import *
from paths import *
U = GEM; FPS = 30; OUTD = WORK + 'mont1'; os.makedirs(OUTD, exist_ok=True)
N = dict(rally='44b_rally', rally2='rally_2', metro='metro', mall='mall', stage='stage', pov='pov', you='you')
I = {k: cv2.resize(cv2.imread(U + v + '.jpg'), (1449, 2576), interpolation=cv2.INTER_AREA) for k, v in N.items()}


def feather(dst, src, x0, y0, x1, y1, f=9):
    m = np.zeros(dst.shape[:2], np.uint8); m[y0:y1, x0:x1] = 255; a = cv2.GaussianBlur(m, (f, f), 0)[..., None] / 255.; return (dst * (1 - a) + src * a).astype(np.uint8)


def brown(im, x0, y0, x1, y1):
    """his eyes are brown in the canon sheets; the takes made them blue."""
    r = im[y0:y1, x0:x1]; h = cv2.cvtColor(r, cv2.COLOR_BGR2HSV); m = ((h[..., 0] > 85) & (h[..., 0] < 135) & (h[..., 1] > 45)).astype(np.uint8) * 255; a = cv2.GaussianBlur(m, (3, 3), 0)[..., None] / 255.
    v = h[..., 2:].astype(float) / 255; r[:] = (r * (1 - a) + np.clip(v * np.array([52, 66, 112]) * .95, 0, 255) * a).astype(np.uint8)


for k in ('rally', 'rally2', 'pov', 'you'): I[k] = feather(I[k], I['stage'], 1127, 1054, 1262, 1183)       # one Mike, not two
clean = I['rally']; I['stage'] = feather(I['stage'], clean, 144, 925, 448, 1112); I['stage'] = feather(I['stage'], clean, 0, 915, 46, 1020)
for k in ('rally', 'rally2', 'metro', 'mall'): brown(I[k], 652, 1208, 768, 1262)
brown(I['you'], 640, 1160, 835, 1222); brown(I['stage'], 628, 1050, 722, 1100)


def blank(k, x0, y0, x1, y1, dark):
    r = I[k][y0:y1, x0:x1]; g = cv2.cvtColor(r, cv2.COLOR_BGR2GRAY).astype(int); bg = np.median(r.reshape(-1, 3), 0); s = np.abs(r.astype(int) - bg).max(2) > 26; r[cv2.dilate(s.astype(np.uint8), np.ones((3, 3))) > 0] = bg


blank('metro', 872, 752, 938, 788, True); blank('metro', 625, 908, 676, 958, True); blank('metro', 322, 838, 408, 860, True); blank('mall', 820, 876, 854, 897, False); blank('mall', 1264, 1194, 1310, 1228, False)
CW, Y0 = 1200, 707; K = W / CW
def crop(k, x0=125, y0=Y0):
    im = np.zeros((H, W, 3), np.uint8); im[238:] = cv2.resize(I[k][y0:y0 + int((H - 238) / K), x0:x0 + CW], (W, H - 238), interpolation=cv2.INTER_AREA); return im


PT = dict(rally=[(470, 1650), (1030, 1680)], rally2=[(470, 1650), (1030, 1680)], metro=[(470, 1650), (1030, 1680)], mall=[(470, 1650), (1030, 1680)], stage=[(545, 1545)], pov=[(335, 1845), (1160, 1850)], you=[(780, 2130)])
OFF = dict(stage=(40, 640), you=(125, 660)); BASE = {k: crop(k, *OFF.get(k, (125, Y0))) for k in I}
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); WT = {}
for k in I:
    ox, oy = OFF.get(k, (125, Y0)); WT[k] = sum((1 if i == 0 else -1) * np.exp(-(((xx - (px - ox) * K) / (150 if k != 'you' else 230)) ** 2 + ((yy - 238 - (py - oy) * K) / (130 if k != 'you' else 210)) ** 2) / 2) for i, (px, py) in enumerate(PT[k])).astype(np.float32)


def counter(im, n, hit=0):
    def f(c):
        x, w = 270, 560; box(c, x, 262, w, 150, (.08, .08, .12), 8); text(c, "WORLD RECORD", x + w / 2, 300, 32, (.98, .85, .5)); text(c, f"{n:,}", x + w / 2, 396, 98 + 10 * hit, (1, .85, .25) if hit > 0 else (.35, .95, .5))
    return ink(im, f)


#        picture  frames  first..last number   shakes a second, size
SEQ = [('rally', 45, 4812, 4818, 3, 13), ('rally2', 15, 4819, 4861, 4, 15), ('metro', 15, 4862, 4904, 4, 15), ('mall', 15, 4905, 4947, 4, 15), ('stage', 18, 4948, 4975, 4, 15), ('pov', 21, 4976, 4998, 4, 15), ('you', 42, 4999, 5000, 3, 26)]


def frame(k, j, n, a, b, hz, amp):
    t = j / FPS; dy = amp * math.sin(2 * math.pi * hz * t); im = cv2.remap(BASE[k], xx, yy - dy * WT[k], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    if k == 'you': num = 4999 if j < 15 else 5000; hit = max(0, 1 - (j - 15) / 8) if j >= 15 else 0
    else: num = a + int((b - a) * j / max(1, n - 1)); hit = 0
    im = head(counter(im, num, hit)); return cap(im, "SUZAN", "In shaking hands.") if k == 'rally' else im


if __name__ == "__main__":
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', OUTD + '/v.mp4'], stdin=subprocess.PIPE)
    SR = 48000; tot = sum(s[1] for s in SEQ); au = np.zeros(int(tot / FPS * SR) + SR); f0 = 0; rng = np.random.default_rng(3)
    def add(t, s): i = int(t * SR); au[i:i + len(s)] += s[:len(au) - i]
    def tone(f, d, dec): q = np.arange(int(d * SR)) / SR; return np.sin(2 * np.pi * f * q) * np.exp(-q * dec)
    for k, n, a, b, hz, amp in SEQ:
        for j in range(n):
            im = frame(k, j, n, a, b, hz, amp); p.stdin.write(cv2.cvtColor(im, cv2.COLOR_BGR2RGB).tobytes())
            if j == n // 2: cv2.imwrite(f'{OUTD}/{k}.png', im)
            if j == n - 1: cv2.imwrite(f'{OUTD}/{k}_last.png', im)
        q = np.arange(int(.09 * SR)) / SR; add(f0 / FPS, .35 * rng.normal(size=len(q)) * np.exp(-q * 60) + .5 * tone(150, .09, 40))      # the clap of the grip, on the cut
        for m in range(int(n / FPS * hz * 2)): add(f0 / FPS + m / hz / 2, .16 * tone(1150, .04, 110))
        if k == 'you': [add((f0 + 15) / FPS, .28 * tone(f, .9, 5)) for f in (1318.5, 1976, 2637)]
        f0 += n
    p.stdin.close(); p.wait(); au = au[:int(tot / FPS * SR)]; au *= .7 / np.abs(au).max(); w = wave.open(OUTD + '/a.wav', 'wb'); w.setparams((1, 2, SR, 0, 'NONE', '')); w.writeframes((au * 32767).astype(np.int16).tobytes()); w.close()
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', OUTD + '/v.mp4', '-i', OUTD + '/a.wav', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-shortest', WORK + 'Ruby_TV_2_Record_montage_test.mp4'], check=True); print('frames', tot, 'sec', tot / FPS)
