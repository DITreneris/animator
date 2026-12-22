"""E10 cold open v1 'On the House' (K5): grab -> medium chew -> push-in to an extreme close-up, all from our own
frames (Tomas 22 Dec: "make the extreme push-in from ours and we finish this gag"). Writes frames + a strip; no video.
  python3 e10_cold_open_v1.py <outdir>"""
import os, sys, math, cv2, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
LIB = os.path.join(HERE, "..", "..", "kiosk-pay-library")
GRAB = [1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14, 15, 16]   # 09 = 08, dropped
MED, PUSH, HOLD = 8, 6, 16                                     # chew frames: one chew, 0.5 s push, one full cycle
FULL = (0, 0, 1080, 1920)
ECU = (310, 287, 420, 747)        # brows to chin, 9:16; upscale 2.57x

def ease(u): return u * u * (3 - 2 * u)

def crop(img, r):
    x, y, w, h = r
    M = np.float32([[1080 / w, 0, -x * 1080 / w], [0, 1920 / h, -y * 1920 / h]])
    return cv2.warpAffine(img, M, (1080, 1920), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)

def frames():
    out = [("grab %02d" % i, cv2.imread(os.path.join(LIB, "client_grab/%02d.png" % i))) for i in GRAB]
    chew = [cv2.imread(os.path.join(LIB, "client_chew/chew_%02d.png" % (i + 1))) for i in range(16)]
    k = 0
    for _ in range(MED):
        out.append(("chew M %d" % (k % 16 + 1), chew[k % 16])); k += 1
    for j in range(1, PUSH + 1):
        u = ease(j / PUSH)
        r = tuple(a + (b - a) * u for a, b in zip(FULL, ECU))
        out.append(("push %d/%d" % (j, PUSH), crop(chew[k % 16], r))); k += 1
    for _ in range(HOLD):
        out.append(("ECU %d" % (k % 16 + 1), crop(chew[k % 16], ECU))); k += 1
    return out

if __name__ == "__main__":
    od = sys.argv[1] if len(sys.argv) > 1 else "."
    os.makedirs(od, exist_ok=True)
    F = frames()
    for i, (_, f) in enumerate(F):
        cv2.imwrite(os.path.join(od, "co_%03d.png" % i), f)
    print(len(F), "frames = %.2f s at 12 fps" % (len(F) / 12))
    g = lambda a: cv2.cvtColor(cv2.resize(a, (270, 480), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY).astype(float)
    st = [round(float(np.abs(g(F[i][1]) - g(F[i + 1][1])).mean()), 1) for i in range(len(F) - 1)]
    print("steps", st)
    def mock(im):
        im = cv2.resize(im, (270, 480), interpolation=cv2.INTER_AREA); o = im.copy()
        for r in ((0, 0, 270, 48), (235, 190, 270, 430), (0, 360, 270, 480)):
            cv2.rectangle(o, r[:2], r[2:], (40, 40, 40), -1)
        return cv2.addWeighted(o, .45, im, .55, 0)
    pick = [0, 4, 7, 11, 14, 15, 19, 23, 24, 26, 28, 29, 33, 37, 41, len(F) - 1]
    tiles = []
    for i in pick:
        t = mock(F[i][1]); cv2.putText(t, "%.2fs %s" % (i / 12, F[i][0]), (4, 14), 0, .38, (255, 255, 255), 1, cv2.LINE_AA)
        tiles.append(t)
    cv2.imwrite(os.path.join(od, "e10_cold_open_strip.png"), np.vstack([np.hstack(tiles[:8]), np.hstack(tiles[8:])]))
