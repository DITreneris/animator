"""SOT v2: the politician's one source sheet after the turn was picked (23 Dec 15:24); the standing bodies are now drawn like the walking ones. No words on it.   python3 politician_sot2.py"""
import os, cv2, numpy as np
import politician_sot as A
D = A.D; r = lambda n: cv2.imread(os.path.join(D, n + ".png"), -1)


def trim(i):
    ys, xs = np.nonzero(i[..., 3] > 20); return i[ys.min():ys.max() + 1, xs.min():xs.max() + 1]


if __name__ == "__main__":
    g = np.empty((A.H, A.W, 3), np.float32); g[:] = A.BG; F = 850; k = 1.12
    for n, cx in zip(("smile_R_01", "smile_L_01", "turn_02", "turn_03", "turn_05", "turn_07"), (215, 640, 1010, 1330, 1650, 1960)):
        i = trim(r(n)); A.on(g, i, cx, F, i.shape[0] * k)
    for b, cx in (((1835, 55, 2120, 905), 2265), ((2215, 55, 2500, 905), 2570)):
        A.on(g, A.cut(A.A, *b), cx, F, 762)
    v = cv2.imread(os.path.join(D, "SOT_politician_v1.png")).astype(np.float32); g[985:1510] = v[985:1510]
    cv2.imwrite(os.path.join(D, "SOT_politician_v2.png"), np.clip(g, 0, 255).astype(np.uint8))
