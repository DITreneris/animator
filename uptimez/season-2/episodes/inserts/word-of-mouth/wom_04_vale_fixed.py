"""The TV hangs in one place, one size, for the whole painting scene; Vale is one size; only he steps sideways (Tomas 29 Dec 10:57, 15:42).
    CLIP=/tmp/g python3 wom_04_vale_fixed.py -> /tmp/v54/fix_*.png"""
import wom_04_vale_cut as T, cv2, numpy as np
Q = T.Q; Z, X0, Y0, TOP = 1.42, -887, -971, 176; S, OY, LEFT, RIGHT = 1.2, -60, -23, 164
def cam(ox): return (S, ox, OY, Z, X0, Y0, TOP)
def st(n, ox): t = T.tip(n); return (t[0] * S + ox - X0) / Z, (t[1] * S + OY - Y0) / Z          # where the brush is on the photo
def specks(i):
    """white crumbs of the old cuff's edge by his hanging hand."""
    i = i.copy(); r = i[1520:1640, 575:700]; b = np.uint8((r.min(2) > 150) & (r.max(2) - r.min(2) < 60)); n, l, s, _ = cv2.connectedComponentsWithStats(b, connectivity=8); m = np.uint8(np.isin(l, [k for k in range(1, n) if s[k, 4] < 70])); i[1520:1640, 575:700] = cv2.inpaint(r, cv2.dilate(m, np.ones((5, 5), np.uint8)), 4, cv2.INPAINT_TELEA); return i
def plan():
    """(clip frame, OX, bob, picture, tip colour, the clip's own sound frame or None), one shot, no cut."""
    S0, RED, S1, S2 = T.S0, specks(T.RED), specks(T.S1), specks(T.S2); L = []; END = 1700.; e = lambda t: t * t * (3 - 2 * t); say = True
    def add(n, ox, pic, col=None, bob=0., snd=True): L.append((n, ox, bob, pic, col, n if snd else None))
    f = None
    for n in range(12, 34):                                                              # red; then the paint runs down by itself while he steps to the right
        if 12 <= n <= 22: f = max(f or 0, st(n, LEFT)[1])
        elif n > 22: f = min(END, f + 24)
        t = e(np.clip((n - 20) / 7., 0, 1)); g = -20 * (1 - e(np.clip((n - 12) / 5., 0, 1))); add(n, LEFT + g + (RIGHT - LEFT) * t, (lambda f=f: Q.strokes(S0, RED, f)) if f else (lambda: S0), bob=-9 * np.sin(np.pi * t))
    f = None
    for n in range(34, 62):                                                              # blue; the brush goes on up to the hair
        if 35 <= n <= 44: f = max(f or 0, st(n, RIGHT)[1])
        elif n > 44: f = min(END, f + 24)
        t = e(np.clip((n - 53) / 8., 0, 1)); add(n, RIGHT - 9 * t, (lambda f=f: Q.strokes(RED, S1, f)) if f else (lambda: RED))
    for i in range(20): add(31, RIGHT - 9, lambda: S1, snd=False); L[-1] = L[-1][:5] + ((62 + i,) if i < 5 else (None,))                        # stopped at the hair (Cain comes in here)
    for n in [32, 33] + list(range(68, 91)): add(n, RIGHT - 9 * (1 - e(np.clip((n - 62) / 8., 0, 1))), lambda: S1, snd=False)
    for n in range(110, 128): add(n, RIGHT, lambda: S1)
    f = 1195.
    for n in range(128, 169): f = max(f, min(f + 14, st(n, RIGHT)[1] + 8)); add(n, RIGHT, lambda f=f: Q.strokes(S1, S2, f), T.TEAL)
    for n in range(36, 44): f = max(f, st(n, RIGHT)[1] + 8); add(n, RIGHT, lambda f=f: Q.strokes(S1, S2, f), T.TEAL, snd=False)
    for n in range(42, 35, -1): f += 20; add(n, RIGHT, lambda f=f: Q.strokes(S1, S2, f), T.TEAL, snd=False)
    D = RIGHT - 16; SD = S2.copy(); p = st(168, D); c = (int(p[0]) - 1, int(p[1]) + 1); cv2.circle(SD, c, 13, (62, 208, 250), -1, cv2.LINE_AA)
    for n in range(169, 180): add(n, RIGHT, lambda: S2, T.TEAL, snd=False)
    for i in range(5): add(179, RIGHT, lambda: S2, T.YEL, snd=False)
    for n in range(178, 167, -1): add(n, RIGHT - 16 * e((178 - n) / 10.), lambda: S2, T.YEL, snd=False)
    for i in range(4): add(168, D, lambda: SD, T.YEL, snd=False)
    for n in range(169, 180): add(n, D + 16 * e((n - 169) / 10.), lambda: SD, T.YEL, snd=False)
    for n in range(204, 217): add(n, RIGHT, lambda: SD, T.YEL, snd=False)
    return L
if __name__ == "__main__":
    import os, glob, subprocess, soundfile as sf
    L = plan(); O = "/tmp/v54/all"; [os.remove(x) for x in glob.glob(O + "/*")]; print(len(L), round(len(L) / 24, 2))
    for i, (n, ox, bob, pic, col, _) in enumerate(L): k = list(cam(ox)); k[2] += bob; cv2.imwrite("%s/%04d.png" % (O, i), T.frame(n, pic(), tuple(k), col), [cv2.IMWRITE_PNG_COMPRESSION, 1])
    a, r = sf.read("/tmp/v54/a48.wav"); w = np.zeros(len(L) * 2000); s = 0
    for i in range(1, len(L) + 1):
        if i == len(L) or L[i][5] is None or L[i - 1][5] is None or L[i][5] != L[i - 1][5] + 1:
            if L[s][5] is not None: x = a[(L[s][5] - 1) * 2000:(L[s][5] - 1 + i - s) * 2000].copy(); w[s * 2000:s * 2000 + len(x)] = x * np.minimum(1, np.minimum(np.arange(len(x)), np.arange(len(x))[::-1]) / 400.)
            s = i
    sf.write("/tmp/v54/cut.wav", w, r); subprocess.run('ffmpeg -v error -y -framerate 24 -i %s/%%04d.png -i /tmp/v54/cut.wav -vf scale=720:-2 -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a aac "/tmp/plan/Vale tapo juodrastis.mp4"' % O, shell=True, check=True)
