"""Ruby with her own microphone: library pose R01 (her right hand, the back of the hand to us), cut out of its studio (Tomas 27 Dec 09:17: the rig's folded arm mirrored her hand, a right hand on a left arm).
    place(canvas, at, k, gaze, p, blink): at and k mean what they mean for runway/reusable/ruby-mic Rig, so her head stays where the rig had it."""
import os, sys, cv2, numpy as np, cairo
H = os.path.dirname(os.path.abspath(__file__)); S2 = os.path.abspath(os.path.join(H, "..", "..", "..")); LIB = os.path.join(S2, "characters", "ruby_library"); INK = (24, 32, 48); EYES = ((380, 391), (553, 391)); MOUTH = (463, 527); REST = (100, 17, 22, 0, 24, 0, 0, 0, 0); _c = {}


def base():
    """her picture (BGR), her cut-out, and the microphone's head to lay over the mouth."""
    if "b" in _c: return _c["b"]
    i = cv2.imread(os.path.join(LIB, "ruby_R01.png")); g = cv2.resize(cv2.imread(os.path.join(LIB, "source", "gemini_R01.png")), (1080, 1920), interpolation=cv2.INTER_CUBIC); i, g = i[:1500], g[:1500]
    n, lab = cv2.connectedComponents((i.max(2) > 92).astype(np.uint8), connectivity=4); out = np.zeros(n, bool); out[np.unique(np.r_[lab[0], lab[:, 0], lab[:, -1]])] = True
    for x, y in ((340, 630), (330, 652)): out[lab[y, x]] = True
    out[0] = False; m = (~out[lab]).astype(np.uint8); m[640:652, 270:385] = 0; chest = np.int32([[352, 664], [410, 650], [517, 650], [582, 664], [563, 860], [480, 1010], [448, 1010], [370, 860]]); cv2.fillPoly(m, [chest], 1)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))); n, lab, st, _ = cv2.connectedComponentsWithStats(m); m = (lab == 1 + st[1:, 4].argmax()).astype(np.uint8)
    for a, b in (((350, 663), (412, 650)), ((580, 663), (516, 650))): cv2.line(i, a, b, INK, 10, cv2.LINE_AA); cv2.line(m, a, b, 1, 10)              # the neck's edge: in the studio picture the wall stood for it
    mic = np.zeros(m.shape, np.float32); cv2.ellipse(mic, (463, 678), (54, 59), 0, 0, 360, 1., -1, cv2.LINE_AA); mic = cv2.GaussianBlur(mic, (0, 0), .8)[..., None]
    i = (i * (1 - mic) + g * mic).astype(np.uint8); sk = np.median(i[480:500, 340:400].reshape(-1, 3), 0); mm = np.zeros(m.shape, np.uint8); cv2.fillPoly(mm, [np.int32([[346, 528], [380, 502], [548, 502], [582, 528], [548, 594], [500, 619], [426, 619], [380, 594]])], 1); mm = cv2.GaussianBlur(mm.astype(np.float32), (0, 0), 1.5)[..., None]
    a = cv2.GaussianBlur(cv2.erode(m, np.ones((3, 3), np.uint8)).astype(np.float32), (0, 0), 1.); _c["b"] = (i, a, mic, (i * (1 - mm) + sk * mm).astype(np.uint8), sk); return _c["b"]


def place(im, at, k, gaze="camera", p=None, blink=False):
    sys.path.insert(0, os.path.join(S2, "ruby-tv", "01-otto", "film")); from lips import draw_ruby
    pic, a, mic, clean, sk = base(); o = clean.copy(); x, y = MOUTH; b = np.zeros((200, 260, 4), np.uint8); sf = cairo.ImageSurface.create_for_data(b, cairo.FORMAT_ARGB32, 260, 200); c = cairo.Context(sf); c.translate(130, 60); c.scale(.97, .97); draw_ruby(c, p or REST); sf.flush()
    z = o[y - 60:y + 140, x - 130:x + 130]; q = b[..., 3:] / 255.; z[:] = (z * (1 - q) + b[..., :3]).clip(0, 255); o = (o * (1 - mic) + pic * mic).astype(np.uint8)
    if gaze == "guest":
        for ex, ey in EYES:
            z = o[ey - 42:ey + 42, ex - 74:ex + 74].copy(); X, Y = np.meshgrid(np.arange(148, dtype=np.float32), np.arange(84, dtype=np.float32)); o[ey - 42:ey + 42, ex - 74:ex + 74] = cv2.remap(z, X - 13 * np.exp(-((X - 78) / 27) ** 2 - ((Y - 42) / 18) ** 2).astype(np.float32), Y, cv2.INTER_LINEAR)
    if blink:
        for ex, ey in EYES: d = 1 if ex < MOUTH[0] else -1; cv2.ellipse(o, (ex, ey + 2), (62, 40), 0, 0, 360, [int(v) for v in sk], -1, cv2.LINE_AA); cv2.ellipse(o, (ex + d * 50, ey + 22), (24, 28), 0, 0, 360, [int(v) for v in sk], -1, cv2.LINE_AA); cv2.ellipse(o, (ex, ey - 10), (58, 24), 0, 10, 170, INK, 8, cv2.LINE_AA)
    s = .945 * k / 1.25; M = np.float32([[s, 0, 654 / 1.25 * k + at[0]], [0, s, -1305 / 1.25 * k + at[1]]]); h, w = im.shape[:2]; al = a[..., None]; f = cv2.warpAffine((o * al).astype(np.float32), M, (w, h), flags=cv2.INTER_AREA); al = cv2.warpAffine(a, M, (w, h), flags=cv2.INTER_AREA)[..., None]; return (im * (1 - al) + f).clip(0, 255).astype(np.uint8)
