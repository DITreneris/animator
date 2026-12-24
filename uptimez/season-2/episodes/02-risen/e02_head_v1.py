"""E02 Risen: Don's head line, whole all the way round (Tomas 23 Dec: "trūksta kontūro ... don galvos").
The halo's mask had cut it on the right, and in the falling-backdrop take Runway lost it on the left cheek. Units: 1080x1920.
  clean(im, cx, cy, a, b)   the head's ellipse redrawn, with a slice of the headset's band, on a picture of Don upright
  mask(cx, cy, a, b)        what stands in front of the halo: head, band, both ear cups, everything under the chin
  python3 e02_head_v1.py <R2_halo_v1.mp4> <out.mp4> <the raw take.mp4>    the take, repaired frame by frame (the head is tracked)"""
import os, sys, math
import cv2, numpy as np
G = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "runway", "e02-gags"); W, H = 1080, 1920; INK = (22, 17, 19); GREY = (112, 112, 108); LW = 4.4
UP = (874.5, 712.5, 110.0, 116.0)                 # key 29-2
CUP = np.float32([(99.5 + 25.5 * math.cos(t) + 3.0 * math.sin(t), 26.5 + 36.5 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 60)])      # the near ear cup, from the head's centre


def arc(cx, cy, a, b, t0, t1, n=90): t = np.radians(np.linspace(t0, t1, n)); return np.stack([cx + a * np.cos(t), cy + b * np.sin(t)], 1)
def fx(p): return [np.int32(np.round(np.float32(p) * 16))]


def band(cx, cy, a, b):
    t = np.linspace(-50, 6, 40); g = 11 * np.sin(np.clip((t + 50) / 30, 0, 1) * math.pi / 2); r = np.radians(t)
    return np.vstack([np.stack([cx + (a + g) * np.cos(r), cy + (b + g) * np.sin(r)], 1), arc(cx, cy, a - 3, b - 3, 6, -50, 40)])


def mask(cx, cy, a, b, chin=True):
    m = np.zeros((H, W), np.uint8); e = .6
    cv2.fillPoly(m, fx(arc(cx, cy, a + e, b + e, 0, 360, 240)), 255, cv2.LINE_AA, 4); cv2.fillPoly(m, fx(band(cx, cy, a, b)), 255, cv2.LINE_AA, 4); cv2.polylines(m, fx(band(cx, cy, a, b)), True, 255, 4, cv2.LINE_AA, 4)
    cv2.fillPoly(m, fx(CUP + (cx, cy)), 255, cv2.LINE_AA, 4); cv2.ellipse(m, (int((cx - 112) * 16), int((cy + 4) * 16)), (int(15.7 * 16), int(34.5 * 16)), 0, 0, 360, 255, -1, cv2.LINE_AA, 4)
    if chin: m[int(cy + 106):] = 255
    return m


def clean(im, cx, cy, a, b, parts=((-93, 6),)):
    o = im.copy(); cup = np.zeros((H, W), np.uint8); cv2.fillPoly(cup, fx(CUP + (cx, cy)), 255, cv2.LINE_AA, 4)
    q = band(cx, cy, a, b); cv2.fillPoly(o, fx(q), GREY, cv2.LINE_AA, 4); cv2.polylines(o, fx(q[:40]), False, INK, 4, cv2.LINE_AA, 4)
    big = np.zeros((1240, 1240), np.uint8)                        # the line at 4x: a true 4.4 px, not a rounded one
    for t0, t1 in parts: cv2.polylines(big, [np.int32(np.round((arc(cx, cy, a - LW / 2, b - LW / 2, t0, t1, 260) - (cx - 155, cy - 155)) * 4 * 16))], False, 255, int(round(LW * 4)), cv2.LINE_AA, 4)
    x, y = cx - 155, cy - 155; ln = cv2.warpAffine(cv2.GaussianBlur(big, (0, 0), 1.6), np.float32([[.25, 0, x], [0, .25, y]]), (W, H), flags=cv2.INTER_AREA)[..., None] / 255.; o = (o * (1 - ln) + np.float32(INK) * ln).astype(np.uint8)
    k = cup[..., None] / 255.; return (o * (1 - k) + im * k).astype(np.uint8)


def layer(n): return cv2.imread(os.path.join(G, n), -1)


def track(f):
    """the head's centre in a take's frame: his skin's left edge at mid height and its top, against frame 0's"""
    g = f.astype(int); s = ((g[..., 2] > 225) & (abs(g[..., 1] - 180) < 40) & (abs(g[..., 0] - 150) < 42) & (g[..., 2] - g[..., 0] > 70)).astype(np.uint8); s[:560] = 0; s[860:] = 0; s[:, :740] = 0
    s = cv2.morphologyEx(s, cv2.MORPH_OPEN, np.ones((7, 7), np.uint8)); s[:, 1010:] = 0
    top = [np.nonzero(s[590:760, x])[0].min() + 590 for x in range(880, 925, 5) if s[590:760, x].any()]; rt = [np.nonzero(s[y, 900:1006])[0].max() + 900 for y in range(640, 690, 5) if s[y, 900:1006].any()]
    return np.median(rt), np.median(top)


def take(src, dst, raw, first=(891.0, 717.5, 107.8, 115.3)):
    import subprocess
    A, B = layer("halo_A_clean.png"), layer("halo_B_tape.png"); c = cv2.VideoCapture(src); fr = []; rw = cv2.VideoCapture(raw)
    while True:
        ok, f = c.read()
        if not ok: break
        g = rw.read()[1]; f[527:548, 636:676] = g[527:548, 636:676]; fr.append(f)            # leftovers of the halo's edge under the ear cup
    big = [cv2.resize(f, (W, H), interpolation=cv2.INTER_CUBIC) for f in fr]; T = np.array([track(f) for f in big]); D = T - T[0]; D = np.stack([np.convolve(np.pad(D[:, k], 1, mode="edge"), [.25, .5, .25], "valid") for k in (0, 1)], 1)
    print("head moves", D.min(0), D.max(0)); p = subprocess.Popen(("ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 720x1280 -r 24 -i - -c:v libx264 -crf 12 -pix_fmt yuv420p " + dst).split(), stdin=subprocess.PIPE)
    for i, f in enumerate(big):
        cx, cy = first[0] + D[i, 0], first[1] + D[i, 1]; a, b = first[2:]; m = mask(cx, cy, a, b)
        ring = np.zeros((H, W), np.uint8); cv2.fillPoly(ring, fx(np.vstack([arc(cx, cy, a + 34, b + 26, -88, 30), arc(cx, cy, a - 6, b - 6, 30, -88)])), 255); ring[int(cy + 78):] = 0
        l = A if i < 49 else B
        k = (l[..., 3:] / 255.) * (cv2.GaussianBlur(ring, (5, 5), 0) / 255. * (1 - m / 255.))[..., None]; o = (f * (1 - k) + l[..., :3] * k).astype(np.uint8)
        p.stdin.write(cv2.resize(clean(o, cx, cy, a, b, ((-93, 6),) if i < 40 else ((-93, 6), (98, 183))), (720, 1280), interpolation=cv2.INTER_AREA).tobytes())
    p.stdin.close(); p.wait()


if __name__ == "__main__": take(sys.argv[1], sys.argv[2], sys.argv[3])
