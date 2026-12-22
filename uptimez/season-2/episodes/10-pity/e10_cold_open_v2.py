"""E10 cold open v2 (after the 22 Dec mute test, Tomas "bc": B a push-in on the empty dome, C a shorter close-up that ends on a swallow).
v1 docstring: 'On the House' (K5): grab -> medium chew -> push-in to an extreme close-up, all from our own
frames (Tomas 22 Dec: "make the extreme push-in from ours and we finish this gag"). Writes frames + a strip; no video.
  python3 e10_cold_open_v1.py <outdir>"""
import os, sys, math, cv2, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
LIB = os.path.join(HERE, "..", "..", "kiosk-pay-library")
GRAB = [1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14, 15, 16]   # 09 = 08, dropped
MED, PUSH, HOLD = 8, 6, 9                                      # chew frames: one chew, 0.5 s push, ECU 0.75 s
DOME_PUSH, DOME_HOLD = 5, 3                                    # B: on grab 16, push to the empty dome (0.67 s)
DOME = (0, 300, 300, 533)                                      # 9:16 round the dome (x 45-140, y 475-580)
SWALLOW = 2                                                    # C: chew stops, the cheek starts to go in (warp)
GULP, SMUG = 3, 4                                              # then the Gemini 21 key: a gulp nod, then held smug
FULL = (0, 0, 1080, 1920)
ECU = (310, 287, 420, 747)        # brows to chin, 9:16; upscale 2.57x

def ease(u): return u * u * (3 - 2 * u)

def crop(img, r):
    x, y, w, h = r
    M = np.float32([[1080 / w, 0, -x * 1080 / w], [0, 1920 / h, -y * 1920 / h]])
    return cv2.warpAffine(img, M, (1080, 1920), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)

def frames():
    out = [("grab %02d" % i, cv2.imread(os.path.join(LIB, "client_grab/%02d.png" % i))) for i in GRAB]
    last = out[-1][1]
    for j in range(1, DOME_PUSH + 1):
        u = ease(j / DOME_PUSH)
        out.append(("dome %d/%d" % (j, DOME_PUSH), crop(last, tuple(a + (b - a) * u for a, b in zip(FULL, DOME)))))
    for _ in range(DOME_HOLD):
        out.append(("dome hold", crop(last, DOME)))
    chew = [cv2.imread(os.path.join(LIB, "client_chew/chew_%02d.png" % (i + 1))) for i in range(16)]
    k = 0
    for _ in range(MED):
        out.append(("chew M %d" % (k % 16 + 1), chew[k % 16])); k += 1
    for j in range(1, PUSH + 1):
        u = ease(j / PUSH)
        r = tuple(a + (b - a) * u for a, b in zip(FULL, ECU))
        out.append(("push %d/%d" % (j, PUSH), crop(chew[k % 16], r))); k += 1
    import client_chew_v1 as cc
    plate = cv2.imread(cc.PLATE)
    big = dict(K_CHEEK=0.32, A_JAW=28.0, B_NOD=8.0)
    keep = {n: getattr(cc, n) for n in big}
    for n, v in big.items(): setattr(cc, n, v)
    for _ in range(HOLD - SWALLOW):                    # bigger chews in the close-up (the hold read frozen)
        out.append(("ECU %d" % (k % 16 + 1), crop(cc.frame(plate, k % 16), ECU))); k += 1
    sx, sy = cc.fields(k % 16)                         # swallow: from where the chew is, to jaw shut + cheek pulled in
    for n, v in keep.items(): setattr(cc, n, v)
    cc.K_CHEEK = -0.18
    sx2, sy2 = cc.fields(0)
    for j in range(SWALLOW):
        u = ease(j / (SWALLOW - 1))
        fx = sx + (sx2 - sx) * u; fy = sy + (sy2 - sy) * u
        f = cv2.remap(plate, fx, fy, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        out.append(("swallow %d" % (j + 1), crop(f, ECU)))
    cc.K_CHEEK = keep["K_CHEEK"]
    sw = cv2.imread(os.path.join(LIB, "client_eat/swallowed.png"))   # Gemini 21: cheeks flat, smug smile
    for j in range(GULP):                                             # the gulp: chin dips and comes back up
        a = math.sin(math.pi * (j + 1) / (GULP + 1)) * 10.0
        cc_x, cc_y, csx, csy = cc.CHIN
        h, w = sw.shape[:2]
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        wj = np.exp(-((xx - cc_x) ** 2) / (2 * csx * csx) - ((yy - cc_y - 40) ** 2) / (2 * 70 * 70))
        f = cv2.remap(sw, xx, yy + wj * a, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        out.append(("gulp %d" % (j + 1), crop(f, ECU)))
    for _ in range(SMUG):
        out.append(("smug", crop(sw, ECU)))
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
    pick = [0, 7, 14, 17, 21, 23, 30, 36, 38, 40, 41, 42, 43, 44, 46, len(F) - 1]
    tiles = []
    for i in pick:
        t = mock(F[i][1]); cv2.putText(t, "%.2fs %s" % (i / 12, F[i][0]), (4, 14), 0, .38, (255, 255, 255), 1, cv2.LINE_AA)
        tiles.append(t)
    cv2.imwrite(os.path.join(od, "e10_cold_open_strip_v2b.png"), np.vstack([np.hstack(tiles[:8]), np.hstack(tiles[8:])]))
