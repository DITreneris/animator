"""E09 step 3, motion test, silent, 24 fps. A: "Which one?", Dad shuts his eyes, "The quiet one." B: night, the fire climbs, the grin stays; the Client presses ZOOM, then he smiles.  python3 motion.py [out.mp4] | still t ..."""
import sys; ARG = sys.argv[1:]; sys.argv = ["x"]
import key as Q, client_still as N, guard_clip2 as G, cv2, numpy as np, cairo, subprocess
from functools import lru_cache
W, H, FPS, LA, LB = 1080, 1920, 24, 4.6, 3.7; put = Q.put; ez = lambda u: (lambda v: v * v * (3 - 2 * v))(float(np.clip(u, 0, 1)))
Y, kd, kg = 1150, .76, .73; GY = 1738          # one table of sizes (stills6): a guard is .97 of Don
@lru_cache(None)
def parts(): s = Q.smiling(); return s, Q.border(Q.clean(s)), Q.border(Q.clean(s), 15)
@lru_cache(None)
def guard(j): return Q.ink(Q.clip(j))
@lru_cache(None)
def far(): g = Q.clip(1); g[640:, :862][g[640:, :862, 2] > 90] = 0; return Q.ink(g)
@lru_cache(None)
def bottom(): return np.nonzero(Q.clip(1)[..., 3].max(1) > 60)[0].max()
@lru_cache(None)
def base(pic):
    """the hall, Dad's picture on its TV, the cardboard and the second guard: all that stands still"""
    import tv_asset; r = tv_asset.on_hall(cv2.imread(f"dad/{pic}.png"))          # the TV is its own drawing, set into the clean hall
    r = put(r, Q.cairo_base(W, H, 132, int(Y + 802 * kd)), 0, 0, 1); r = put(r, parts()[1], 132 - 368 * kd, Y - 258 * kd, kd); return put(r, far(), 1000 - 947 * kg, GY - 8 - bottom() * kg, kg)
def bubble(o, text, head, mouth, w, **kw):
    Q.speech.series_look(); Q.speech.SIZE[0] = 35 if "pin" in kw else 40; Q.speech.MAX_W[0] = w;          # a third bigger than the series' 30: five people in the picture, a phone
    z = np.zeros((H, W, 4), np.uint8); x = cairo.Context(cairo.ImageSurface.create_for_data(z, cairo.FORMAT_ARGB32, W, H)); x.scale(2, 2); Q.speech.draw(x, text, head, mouth=mouth, **kw); a = z[..., 3:] / 255.; return np.uint8(np.clip(o * (1 - a) + z[..., :3], 0, 255))
def stretch(p, q, x, yb, k, s):
    """the whole drawing, feet on their place, s times taller (and a hair thinner)"""
    a = q[..., 3:].astype(np.float32) / 255; kx = k / s ** .5; cx = 338; c = cv2.warpAffine(np.dstack([q[..., :3] * a, a * 255]), np.float32([[kx, 0, x + cx * (k - kx)], [0, k * s, yb - q.shape[0] * k * s]]), (W, H)); return np.uint8(np.clip(p * (1 - c[..., 3:] / 255) + c[..., :3], 0, 255))
def dad(t):
    for a, b in ((2.00, "lid_10"), (2.08, "lid_13.5"), (2.21, "lid_17"), (2.33, "lid_20.5"), (2.80, "lid_13.5"), (2.88, "lid_6.5")):
        if t >= a: r = b
    if t < 2.: return "lid_6.5"
    if 3.05 <= t < 3.97: return ["say_C", "say_E", "say_E", "say_A", "say_A", "say_E", "say_C", "say_A", "say_E", "lid_6.5", "say_C"][int((t - 3.05) * 12)]          # the · quiet · one
    return r
def A(t):
    o = base(dad(t)); o = put(o, guard(min(118, int(round(10 + t * FPS)))), 846 - 949 * kg, GY - bottom() * kg, kg)
    u = t - 1.85; s = 1 + .027 * (ez(u / .25) + .35 * np.exp(-max(u - .25, 0) * 9) * np.sin(max(u - .25, 0) * 22)) if u > 0 else 1.          # he thinks they ask who the star is
    o = stretch(o, parts()[0], 381 - 338 * kd, Y - 228 * kd + parts()[0].shape[0] * kd, kd, s)
    if .83 <= t < 1.80: o = bubble(o, "Which one?", (418, 560, 46), (418, 590), 118, others=[], avoid=[], safe=(246, 330, 522, 720), pin=(250, 502, 362, 600))
    if 3.05 <= t < 4.45: o = bubble(o, "The quiet one.", (289, 211, 84), (289, 250), 300, others=[(66, 575, 52), (190, 575, 52), (418, 560, 46)], safe=(18, 300, 522, 480))
    return o
cap = None
@lru_cache(None)
def film():
    c = cv2.VideoCapture("E08_Good_Judgement_1080.mp4"); return [c.read()[1] for _ in range(70)]
@lru_cache(None)
def man(i):
    """the Client and his chair alone, off the known empty office; before the lift (E08) he is set at the height he has after it"""
    f = film()[i]; P = Q.K.plate(); d = np.abs(f.astype(int) - P).max(2); g = np.uint8(d < 16); g[1303:] = 0; g[:716] = 0; g[:, 645:] = 0; n, l, st, _ = cv2.connectedComponentsWithStats(g, connectivity=4); k = np.isin(l, [q for q in range(1, n) if st[q, 4] > 900]); m = np.uint8(~k); m[:716] = 0; m[1303:] = 0; m[:, 645:] = 0; m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); n, l, st, _ = cv2.connectedComponentsWithStats(m); m = np.uint8(l == 1 + st[1:, 4].argmax()); q = np.dstack([f, np.uint8(cv2.GaussianBlur(np.float32(m), (0, 0), .7) * 255)])
    return q
@lru_cache(None)
def rise():
    a, b = film()[0], film()[40]; T = a[840:1000, 500:600]; r = cv2.matchTemplate(b[760:1060, 480:620], T, cv2.TM_SQDIFF); p = cv2.minMaxLoc(r)[2]; return p[0] - 20, p[1] - 80
@lru_cache(None)
def hallcam(n):
    t = n / 12.; g = .25 + .95 * ez(t / 2.6); r = Q.hall(); cx, yb = 545, 1500; j = 1 if t < .5 else min(226, 197 + int((t - .5) * 24)) if t < 1.8 else 226
    import g1_sheet as G1; kc = .66; cr = G1.crouch(); o = put(r, guard(j), 180 - 947 * .77, 1652 - bottom() * .77, .77); o = put(o, cr, 748, 1610 - cr.shape[0] * kc, kc); o = N.smoke(o, cx, yb) if 0 else o
    import burn; q = burn.key(min(150, 34 + int(t * 24 * 1.15))); kb = .80 / .86; r = np.zeros((H, W, 4), np.uint8); return put(o, q, cx - 960 * kb, 1717 - 1010 * kb, kb)[858:858 + 602]          # Tomas's own fire
def B(t):
    im = hallcam(int(t * 12)); z = 1 + 1.15 * ez((t - 1.42) / .30)          # he presses: the camera goes in on the grin
    if z > 1: gx, gy = 560, 262; im = cv2.warpAffine(im, np.float32([[z, 0, gx - gx * z], [0, z, (gy + (300 - gy) * ez((t - 1.42) / .3)) - gy * z]]), (im.shape[1], im.shape[0]), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    n = N.night(im, clock="02:14:%02d" % (7 + int(t))); f = Q.K.plate().copy(); x0, y0, x1, y1 = Q.TV; f[y0:y1, x0:x1] = cv2.resize(n, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA)
    if t < 1.0: q, d = man(40), (0, 0)
    elif t < 1.55: q, d = man(min(12, int((t - 1.0) * 24))), rise()
    elif t < 2.35: q, d = man(40), (0, 0)
    else: q, d = man(min(66, 57 + int((t - 2.35) * 24))), (0, 0)
    desk = f[1303:].copy(); 
    if d != (0, 0): l = man(40).copy(); l[:1262] = 0; f = put(f, l, 0, 0, 1.)          # his legs behind the desk do not leave with him
    f = put(f, q, d[0], d[1], 1.); f[1303:] = desk; tv = f[y0:y1, x0:x1].copy(); f = np.uint8(np.clip(f * light(round(1 + .10 * np.sin(t * 17) * ez(t / 1.5), 2)), 0, 255)); f[y0:y1, x0:x1] = tv; return cv2.warpAffine(f, np.float32([[1.17, 0, 540 - 540 * 1.17], [0, 1.17, 250 - 250 * 1.17]]), (W, H), flags=cv2.INTER_CUBIC)
NIGHT = [True]          # 2 Jan 08:32, Tomas doubted the green wash over the whole room; False = the old one
@lru_cache(4)
def light(a):
    yy, xx = np.mgrid[0:H, 0:W]
    if NIGHT[0]: gl = np.exp(-(((xx - 470) / 420.) ** 2 + ((yy - 640) / 380.) ** 2))[..., None]; d = np.clip((yy - 1290) / 60., 0, 1)[..., None]; top = np.exp(-(((xx - 400) / 330.) ** 2 + ((yy - 760) / 150.) ** 2))[..., None]; return (np.float32((.58, .38, .30)) + gl * np.float32((.14, .34, .20)) * a + top * np.float32((.02, .12, .02)) * a) * (1 + .10 * d)          # a dark blue room; only the screen's light falls on him
    gl = np.exp(-(((xx - 540) / 520.) ** 2 + ((yy - 620) / 560.) ** 2))[..., None]; return np.float32((.66, .52, .46)) + gl * np.float32((.06, .46, .10)) * a
def frame(i): t = i / FPS; return A(t) if t < LA else B(t - LA)
if __name__ == "__main__":
    if ARG and ARG[0] == "still": cv2.imwrite("/tmp/m.jpg", np.hstack([cv2.resize(frame(int(float(t) * FPS)), (405, 720), interpolation=cv2.INTER_AREA) for t in ARG[1:]]))
    else:
        p = subprocess.Popen(f"ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 540x960 -r 24 -i - -vf scale=out_color_matrix=bt709:out_range=tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -crf 15 -pix_fmt yuv420p -movflags +faststart {ARG[0]}".split(), stdin=subprocess.PIPE); last = None
        for i in range(int(round((LA + LB) * FPS))): p.stdin.write(cv2.resize(frame(i), (540, 960), interpolation=cv2.INTER_AREA).tobytes())
        p.stdin.close(); print(p.wait())
