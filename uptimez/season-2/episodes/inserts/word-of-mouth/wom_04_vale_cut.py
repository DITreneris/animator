"""Vale paints, all of the clip in the scene (Tomas 29 Dec 10:28 "Tinka" to the first stroke): red, blue, the stop at the hair, the scarf, the one dot too many. No Cain, bag or clock yet.
    CLIP=/tmp/g python3 wom_04_vale_cut.py [--still]"""
import wom_04_board_v2 as Q, wom_04_vale_clip as C, cv2, numpy as np, os, sys, json, subprocess, pickle
V, K, E = Q.V, Q.K, Q.E; H = os.path.dirname(os.path.abspath(__file__)); J = os.path.join(H, "wom04", "vale_brush_fit.json")
if not os.path.exists(J): D, T = pickle.load(open("/tmp/v54/fit.pkl", "rb")); json.dump({str(n): [round(float(x), 5) for x in D[n][0]] + [round(float(D[n][1]), 1)] for n in D}, open(J, "w"))
FIT = {int(n): v for n, v in json.load(open(J)).items()}; P, e0, u0, d_, off_ = C.brush(10); m_ = (P[..., 3] > 128) & (off_ < 24) & (d_ > 150); TIP = e0 + u0 * d_[m_].max(); LEN = d_[m_].max()
def mat(n): v = FIT[n]; c, s = np.cos(v[2]), np.sin(v[2]); R = np.array([[c, -s], [s, c]]); return np.hstack([R, (np.array(v[:2]) - R @ e0)[:, None]])
def tip(n): M = mat(n); return M[:, :2] @ TIP + M[:, 2]
def vale(n, col=None):
    f = C.cut(n).copy(); f[..., :3] *= f[..., 3:] / 255.; M = mat(n); W = (f.shape[1], f.shape[0]); good = FIT[n][3] < 45
    if good and tip(n)[0] < C.PAD + 6:
        p = P.copy(); p[(off_ > 24) | (d_ < 140)] = 0; w = cv2.warpAffine(p, M, W, flags=cv2.INTER_LINEAR); s = np.clip((C.PAD + 4 - np.arange(W[0])) / 4., 0, 1)[None, :, None]; f = f * (1 - s) + w * s
    elif not good or tip(n)[0] >= C.PAD + 6: f[:, :C.PAD + 1] = 0
    if col and good:                                                                 # the paint on the tip: only its dark inside
        z = cv2.warpAffine(np.uint8((off_ < 22) & (d_ > LEN - 40)) * 255, M, W) > 128; g = f[..., :3].max(2); k = cv2.erode(np.uint8(z & (g < 95) & (f[..., 3] > 235)), np.ones((3, 3), np.uint8)); k = cv2.GaussianBlur(k * 255., (0, 0), .9)[..., None] / 255.; f[..., :3] = f[..., :3] * (1 - k) + np.float32(col) * k
    return f
room = K.R.load(("podcast", 1)); wall = room.copy(); wall[:E] = cv2.resize(room[790:1110, 240:850], (1920 * 610 // 320, 1920), interpolation=cv2.INTER_CUBIC)[:E, :1080]
def frame(n, pic, cam, col=None):
    S, OX, OY, Z, X0, Y0, top = cam; o = wall.copy(); x1, y1 = int(1173 * Z / 1.42 * 1.42 * .775 + X0 + .0) if 0 else int(1184 * Z + X0), int(1756 * Z + Y0); y1 = min(y1, 1390); cv2.rectangle(o, (-40, top - 34), (x1 + 34, y1 + 34), Q.INK, -1); cv2.rectangle(o, (-40, top - 22), (x1 + 22, y1 + 22), (44, 36, 40), -1)
    w = cv2.warpAffine(pic, np.float32([[Z, 0, X0], [0, Z, Y0]]), (1080, 1920), flags=cv2.INTER_CUBIC); o[top:y1, :x1] = w[top:y1, :x1]; g = cv2.warpAffine(vale(n, col), np.float32([[S, 0, OX], [0, S, OY]]), (1080, 1920), flags=cv2.INTER_CUBIC).clip(0, 255); q = g[..., 3:] / 255.; o = np.uint8((o * (1 - q) + g[..., :3]).clip(0, 255)); o[E:] = room[E:]; return o
S0, S1, S2 = Q.ST[0], V.ST[1], V.ST[2].copy(); RED = V.RED
A = (1.2, 108, -60, 1.42, 268 - 735 * 1.42, 250 - 1010 * 1.42, 176); B = (1.2, 108, -60, 1.42, 190 - 815 * 1.42, -1115, 230); CC = (1.0, 270, 170, 1.5, 345 - 858 * 1.5, 869 - 1100 * 1.5, 330); SC = (1.2, 108, -60, 1.42, 200 - 775 * 1.42, 850 - 1440 * 1.42, 150)
raw = cv2.imread(V.W4("state2.png")); S2 = raw
def noblue(i):
    """the last blue thread of the old suit at the painted sleeve's edge goes into the outline's ink."""
    i = i.copy(); h = cv2.cvtColor(i, cv2.COLOR_BGR2HSV); n = cv2.dilate(np.uint8(cv2.absdiff(Q.ST[0], cv2.imread(V.W4("state1.png"))).max(2) > 25), np.ones((9, 9), np.uint8)) > 0; m = n & (h[..., 0] > 100) & (h[..., 0] < 125) & (h[..., 1] > 165) & (h[..., 2] > 60); m = cv2.dilate(np.uint8(m), np.ones((3, 3), np.uint8)) > 0; m[:, :600] = False; m &= (h[..., 0] > 95) & (h[..., 1] > 90); k = n & (h[..., 0] > 97) & (h[..., 0] < 130) & (h[..., 1] > 55); k[:, :893] = False; i[m | k] = (34, 30, 32); return i
S1, S2 = noblue(S1), noblue(S2)                                          # his scarf without the extra dot
def dot(cam, n): t = tip(n); return int((t[0] * cam[0] + cam[1] - cam[4]) / cam[3]) + 6, int((t[1] * cam[0] + cam[2] - cam[5]) / cam[3])
DOT = dot(SC, 168); SD = S2.copy(); cv2.circle(SD, DOT, 13, (62, 208, 250), -1, cv2.LINE_AA); TEAL, YEL = (166, 160, 24), (62, 208, 250)
def plan():
    L = []; f = 1245.
    st = lambda n, cam: (tip(n)[1] * cam[0] + cam[2] - cam[5]) / cam[3]
    for n in range(4, 32):
        if 12 <= n <= 22: f = max(f, st(n, A))
        L.append((n, lambda f=f, n=n: Q.strokes(S0, RED, f) if n >= 12 else S0, A, None, n))
    f = 1235.
    for n in range(32, 62):
        if 34 <= n <= 44: f = max(f, st(n, B))
        L.append((n, lambda f=f, n=n: Q.strokes(RED, S1, f) if n >= 34 else RED, B, None, n))
    for n in range(62, 100): L.append((n, lambda: S1, CC, None, n))
    for n in range(110, 128): L.append((n, lambda: S1, CC, None, n))
    f = 1385.
    for n in range(128, 169): f = max(f, st(n, SC) + 8, 1385 + (n - 128) * 3.6); L.append((n, lambda f=f: Q.strokes(S1, S2, f), SC, TEAL, n))
    F = list(range(169, 179)) + [179] * 5 + list(range(178, 167, -1)); L += [(n, lambda: S2, SC, TEAL if i < 12 else YEL, None) for i, n in enumerate(F)]
    L += [(168, lambda: SD, SC, YEL, None)] * 4 + [(n, lambda: SD, SC, YEL, None) for n in list(range(169, 180)) + list(range(204, 217))]; return L
if __name__ == "__main__":
    L = plan(); print(len(L), "frames", round(len(L) / 24, 2), "s; dot", DOT); O = "/tmp/v54/all"; os.makedirs(O, exist_ok=True); [os.remove(os.path.join(O, x)) for x in os.listdir(O)]
    pick = range(len(L)) if "--still" not in sys.argv else [6, 14, 18, 26, 32, 38, 41, 50, 60, 75, 95, 105, 113, 118, 130, 150, 165, 182, 186, 210]
    from multiprocessing import Pool
    global_L = L
    def one(i): n, pic, cam, col, _ = L[i]; cv2.imwrite("%s/%04d.png" % (O, i), frame(n, pic(), cam, col))
    for i in pick: one(i)
    if "--still" not in sys.argv:
        import soundfile as sf; subprocess.run("ffmpeg -v error -y -i /mnt/user-data/uploads/823dc505-gemini_generated_video_fa718e93.mp4 -ar 48000 -ac 1 /tmp/v54/a48.wav", shell=True); a, r = sf.read("/tmp/v54/a48.wav"); w = np.zeros(len(L) * 2000); s = 0
        for i in range(1, len(L) + 1):
            if i == len(L) or L[i][4] is None or L[i - 1][4] is None or L[i][4] != L[i - 1][4] + 1:
                if L[s][4] is not None: x = a[(L[s][4] - 1) * 2000:(L[s][4] - 1 + i - s) * 2000].copy(); k = np.minimum(1, np.minimum(np.arange(len(x)), np.arange(len(x))[::-1]) / 400.); w[s * 2000:s * 2000 + len(x)] = x * k
                s = i
        sf.write("/tmp/v54/cut.wav", w, r); subprocess.run('ffmpeg -v error -y -framerate 24 -i %s/%%04d.png -i /tmp/v54/cut.wav -vf scale=720:-2 -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a aac "/tmp/plan/Vale tapo juodrastis.mp4"' % O, shell=True, check=True)
