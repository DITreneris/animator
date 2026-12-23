"""Vote for Cain v6 (Tomas, 23 Dec 19:57, "darom"): v5 polished. The words, the voices and the music stay.
0:00 his wet hair springs up · the captions a third bigger · the camera flies with the heart · the same Mike burns, from the tip the heart lit · no stars and stripes · the credit bigger.
    RW=/tmp/rw python3 wom_cain_ad_v6.py [out.mp4 | stills | sound]"""
import os, sys, inspect, subprocess, cv2, numpy as np, soundfile as sf
import wom_cain_polish_v6 as Q
P, A, V = Q.P, Q.A, Q.V; W, HH, FPS, SR = P.W, P.HH, P.FPS, P.SR; G0 = 22


# ---- the rally's bunting: gold for the white, no stars
def bunting():
    im = cv2.imread(os.path.join(V.H, "gemini_cain", "43_e_rally_clean.jpg")); k = im.shape[1] / 1600; m = np.zeros(im.shape[:2], np.uint8)
    for p in ([(180, 0), (537, 40), (537, 142), (180, 142)], [(598, 70), (632, 70), (632, 100), (622, 122), (598, 135)], [(944, 60), (1540, 0), (1540, 135), (944, 135)]):
        cv2.fillPoly(m, [np.int32(np.float32(p) * k)], 1)
    h = cv2.cvtColor(im, cv2.COLOR_BGR2HSV); wh = ((h[..., 1] < 62) & (h[..., 2] > 150) & (m > 0)).astype(np.uint8); blue = cv2.dilate(((h[..., 0] > 98) & (h[..., 0] < 125) & (h[..., 1] > 90) & (m > 0)).astype(np.uint8), np.ones((5, 5), np.uint8)); n, lb, st, _ = cv2.connectedComponentsWithStats(wh); o = im.copy()
    for i in range(1, n):
        x, y, w, hh, a = st[i]
        if a < 6:
            continue
        s = lb == i; ring = cv2.dilate(s[max(0, y - 6):y + hh + 6, max(0, x - 6):x + w + 6].astype(np.uint8), np.ones((9, 9), np.uint8)) > 0; b = blue[max(0, y - 6):y + hh + 6, max(0, x - 6):x + w + 6]; star = max(w, hh) < 24 * k and b[ring].mean() > .45
        if star:
            s = cv2.dilate(s.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0; o[s] = (128, 72, 38)
        else:
            v = h[..., 2][s][:, None] / 255.; o[s] = (np.float32([[84, 200, 246]]) * v).astype(np.uint8)
    return o


CLEAN = bunting(); P.RAL = cv2.resize(CLEAN, (1920, 1080), interpolation=cv2.INTER_AREA); P.BD.RALLY = CLEAN; P.PAPER = P.BD.paper()
A.strap = Q.strap; _text = A.text; A.text = lambda c, s, x, y, z, *a, **k: _text(c, s, x, 1078, 62, line=12) if s.startswith("a film") else _text(c, s, x, y, z, *a, **k)
A.V.S.insert(0, ("0", G0 / FPS, None, 0))


# her lips without the gloss dot: at this size it reads as a broken tooth (the shared mouths stay as they are)
_src = inspect.getsource(P.IM.mouth); _cut = _src.index("    if lip_col:                                                   # gloss"); _ns = dict(P.IM.__dict__); exec(_src[:_cut], _ns); P.IM.mouth = _ns["mouth"]; P.BUST = P.busts()


def pong(k, a, b):
    n = b - a; k %= 2 * n; return a + (k if k < n else 2 * n - k)


def frame(f0):
    T = V.T; i = [k for k in T if T[k][0] <= f0 < T[k][0] + T[k][1]][0]; t0, d, l0, l = T[i]; g = f0 - t0; s = g // 2 * 2
    if i == "0":
        n = [112, 112, 111, 110, 100, 86, 76, 70, 67, 66, 66][min(10, g // 2)]; return A.crop(A.rd(n), 1370, 40, 440)
    kn = lambda h: P.K0 + int(h / FPS * 24 * P.XK)
    if i == "k":
        return Q.chase(min(97, kn(s)), P.K0 + g / FPS * 24 * P.XK)
    if i == "4":
        e = kn(T["k"][1] - 1); m = e + int(s / FPS * 24); m = m if m <= 97 else 97 - pong(m - 97, 0, 7); Q.BASE = P.TK(5, m); im = Q.fire_b(s, d, g); ln = P.SAY[l] - 2 <= f0 < P.SAY[l] + len(V.VO[l]) / SR * FPS + 5; return A.strap(im, V.LINES[l][0], min(1, (f0 - l0 + 3) / 5.)) if ln else im
    if i == "6b":
        k = A.strap; A.strap = lambda im, s_, u=1., y=0: k(im, s_, u, 1196)
        try:
            return P.frame(f0)
        finally:
            A.strap = k
    return P.frame(f0)


def mix():
    a = P.mix(); t = np.arange(int(.42 * SR)) / SR; f = 170 + 330 * np.minimum(1, t / .16) + 45 * np.sin(2 * np.pi * 17 * t) * np.exp(-t * 7); x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 8) * np.minimum(1, t * 200); i = int(8 / FPS * SR); a[i:i + len(x)] += (.17 * x).astype(np.float32); return a      # the hair: a small spring


if __name__ == "__main__":
    P.plan(); T = V.T; S = P.SAY; print("%.2f s" % (V.N / FPS), {k: round(v[0] / FPS, 2) for k, v in T.items()})
    if sys.argv[1:] == ["stills"]:
        k, b = T["k"][0], T["4"][0]; q = [0, 12, 20, T["1"][0], S["meet"] + 70, S["yes1"] + 15, T["r"][0] + 12, T["p"][0] + 25, S["everyone"] + 3, S["everyone"] + 27, k + 12, k + 26, k + 40, k + 52, k + 66, b - 1, b, b + 16, b + 30, b + 60, T["5"][0] + 2, T["5"][0] + 30, S["vote"] + 34, S["please"] + 9]; R = []
        for f in q:
            i = frame(f); cv2.imwrite("/tmp/rv/s_%04d.png" % f, i); R.append(cv2.putText(cv2.resize(i, (360, 640), interpolation=cv2.INTER_AREA), "%.2f" % (f / FPS), (6, 24), 0, .7, (0, 255, 0), 2))
        cv2.imwrite("/tmp/rv/v6s.jpg", np.vstack([np.hstack(R[j:j + 8]) for j in (0, 8, 16)])); sys.exit()
    w = "/tmp/cain6.wav"; out = sys.argv[1] if len(sys.argv) > 1 else "/tmp/Vote_for_Cain_v6.mp4"; sf.write(w, mix(), SR)
    if out == "sound":
        sys.exit()
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", "30", "-i", "-", "-i", w, "-af", "loudnorm=I=-13.2:TP=-1.8:LRA=9,aresample=48000", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for f in range(V.N):
        p.stdin.write(np.ascontiguousarray(frame(f)).tobytes())
    p.stdin.close(); p.wait()
