"""The Zoe film: the studio scene in motion (Tomas 28 Dec 07:48 gave Zoe in the chair, order 51a). at(u) -> 1080x1920, u seconds from the scene's first frame.
    python3 wom_zoe_studio_v1.py <out.mp4> [A|B|C]      the motion test, 540 wide with W540=1"""
import os, sys, json, math, subprocess; ARGS = sys.argv[1:]
import cv2, numpy as np, soundfile as sf
import wom_zoe_board_v1 as Z
B, W, HH, S2 = Z.B, Z.W, Z.HH, Z.S2; FPS = 30; D = os.path.join(Z.F.H, "voices_zoe"); VOI = (ARGS[1:] or ["A"])[0]
sys.argv = ["x", os.path.abspath(S2), "/home/claude/uptimez", "/tmp/g", "x"]; import wom_02_ruby as RB
_t = open(os.path.join(S2, "ruby-tv", "01-otto", "film", "lips.py")).read(); _d = {}; exec(_t[_t.index("POSE = {"):_t.index("SND = dict")], _d); POSE = _d["POSE"]
WAV = {n: sf.read("%s/%s.wav" % (D, n), dtype="float32")[0] for n in ("ruby_witness", "ruby_who", "ruby_thanks", "zoe_" + VOI)}; LIPS = json.load(open(D + "/lips.json")); LEN = {n: len(a) / 48000 for n, a in WAV.items()}
#        shot: start; the line in it: its start
c1 = .60; w1 = .72; c2 = w1 + LEN["ruby_witness"] + .22; c3 = c2 + 1.75; w2 = c3 + .10; c4 = w2 + LEN["ruby_who"] + .20; w3 = c4 + 1.45; c5 = w3 + LEN["zoe_" + VOI] + .30; w4 = c5 + .10; c6 = w4 + LEN["ruby_thanks"] + .25; END = c6 + 2.0
SAY = {"ruby_witness": w1, "ruby_who": w2, "zoe_" + VOI: w3, "ruby_thanks": w4}; ease = lambda q: (lambda q: q * q * (3 - 2 * q))(min(1., max(0., q)))


def lip(n, u):
    v = u - SAY[n]; a = WAV[n]
    if not -.03 <= v < LEN[n]: return None, 0.
    i = int(v * 48000); l = float(np.sqrt((a[max(0, i - 700):max(1, i + 700)] ** 2).mean())) / .16; return next((c for x, y, c in LIPS[n] if x <= v + .03 < y), None), min(1., l)


# ---- Ruby: her library poses cut out, over the same studio with the hole behind her closed
_c = {}
def keep(k, f):
    if k not in _c: _c[k] = f()
    return _c[k]
def pose(n):
    f = Z.ruby(n); f[..., 3] = cv2.erode(f[..., 3], np.ones((3, 3), np.uint8)); f[..., 3] = cv2.fillPoly(f[..., 3].copy(), [np.int32([(500, 662), (582, 662), (522, 872), (505, 830)])], 255) if n in ('R01', 'R04', 'R05') else f[..., 3];   # her neck beside the microphone
    return f, cv2.imread(os.path.join(Z.F.H, "wom_zoe/ruby_studio_plate.png"))
KID = 1.25 / .945; AT0 = (-654 / 1.25 * KID, 1305 / 1.25 * KID)
def ruby(n, u, code=None, loud=0., blink=False, lean=0., talk=True):
    f, bg = keep("r" + n, lambda: pose(n)); f = f.copy()
    if talk:
        p = None
        if code: p = list(POSE[code]); p[3] *= .8 + .4 * loud
        r = RB.place(np.zeros((HH, W, 3), np.uint8), AT0, KID, "camera", p, blink)
        for x0, y0, x1, y1 in ((330, 478, 596, 640),) + (((300, 330, 640, 450),) if blink else ()):
            m = np.zeros((HH, W), np.uint8); m[y0 + 6:y1 - 6, x0 + 6:x1 - 6] = 255; m = cv2.GaussianBlur(m, (9, 9), 0)[..., None] / 255.; m = m * (f[..., 3:] > 200) * cv2.erode(np.uint8(r.max(2) > 0), np.ones((5, 5), np.uint8))[..., None]; f[y0:y1, x0:x1, :3] = (f[y0:y1, x0:x1, :3] * (1 - m[y0:y1, x0:x1]) + r[y0:y1, x0:x1] * m[y0:y1, x0:x1]).astype(np.uint8)
    b = 1 + .0045 * math.sin(2 * math.pi * u / 3.1); M = cv2.getRotationMatrix2D((460, 1900), lean, 1.); M = M @ np.vstack([[1, 0, 0], [0, b, 1900 * (1 - b)], [0, 0, 1]]); q = f.astype(np.float32); q[..., :3] *= q[..., 3:] / 255.; q = cv2.warpAffine(q, M, (W, HH), flags=cv2.INTER_LINEAR); a = q[..., 3:] / 255.; o = np.uint8((bg * (1 - a) + q[..., :3]).clip(0, 255)); P = lambda x, y: tuple(M @ np.array([x, y, 1.])); return o, P


# ---- Zoe: order 51a; the frame is x 40-680, y 110-1248 of a cell
def cell(t, n):
    i = cv2.imread(os.path.join(S2, "gemini-orders/s2-zoe/results/51a_%d.jpg" % t)); r, c = divmod(n, 2); return cv2.warpAffine(i[r * 1288 + 4:r * 1288 + 1284, c * 724 + 4:c * 724 + 722], np.float32([[1.6875, 0, -40 * 1.6875], [0, 1.6875, -110 * 1.6875]]), (W, HH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
ZC = [cell(2, 0), cell(2, 1), cell(1, 2), cell(1, 3)]; X_, Y_ = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(HH, dtype=np.float32)); MO = (440, 515, 660, 608)
UP = np.clip((1330 - Y_) / 420, 0, 1) * np.exp(-(np.abs(X_ - 536) / 330) ** 6); UP = UP * UP * (3 - 2 * UP)
def zoe(n, u, code=None, dy=0., strap="???", sy=0., mosaic=1.):
    i = ZC[n].copy()
    if n == 2:                                                                       # her own three mouths: shut, open, round
        s = {None: 0, "M": 0, "F": 0, "O": 3, "U": 3}.get(code, 2); x0, y0, x1, y1 = MO
        if s != 2: m = np.zeros((HH, W), np.uint8); cv2.ellipse(m, (536, 562), (92, 42), 0, 0, 360, 255, -1); m = cv2.GaussianBlur(m, (15, 15), 0)[y0:y1, x0:x1, None] / 255.; i[y0:y1, x0:x1] = (i[y0:y1, x0:x1] * (1 - m) + ZC[s][y0:y1, x0:x1] * m).astype(np.uint8)
    d = 4. * math.sin(2 * math.pi * u / 2.7) + dy; i = cv2.remap(i, X_, Y_ + d * UP, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    if mosaic: Z.square(i, *((352, int(350 - d), 340, 146) if n == 1 else (384, int(340 - d), 304, 124)))
    if strap: y = int(1290 + sy); cv2.rectangle(i, (90, y), (990, y + 130), (40, 30, 170), -1); cv2.rectangle(i, (90, y), (990, y + 130), (236, 244, 250), 8); i = Z.text(i, strap, 540, y + 92, 74, (1, .97, .9))
    return i


# order 54: the way her arms go. Only drawings: nothing is bent (Tomas 19:05: no wavy elbows). (from, picture) after c4 and after the line's start
SH = {n: cv2.warpAffine(cv2.imread(os.path.join(Z.F.H, "wom_zoe/shrug/%s.jpg" % n)), np.float32([[1.3170, 0, -67.5], [0, 1.3170, -185.6]]), (W, HH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE) for n in ("neck", "neck2", "half", "palms", "peak", "drop")}; SH["rest"] = ZC[0]; SH["low"] = ZC[2]
WAY = ((0., "rest"), (.13, "half"), (.23, "neck"), (.40, "neck2"), (.53, "neck"), (.67, "neck2"), (.80, "neck"), (1.00, "half"), (1.10, "drop"), (1.24, "palms")); SAYS = ((-.10, "palms"), (-.02, "peak"), (.42, "palms"), (.52, "low"), (.70, "peak"), (1.08, "palms"), (1.18, "drop"))
def arms(u, code):
    a = [(c4 + t, n) for t, n in WAY] + [(w3 + t, n) for t, n in SAYS]; t0, n = [q for q in a if q[0] <= u + 1e-6][-1]; i = SH[n].copy(); i[1360:] = ZC[0][1360:]; v = u - t0; talk = u >= w3 - .02
    if n in ("peak", "palms"):                                                       # shut from the dropped picture, open her own, wide the same mouth stretched
        x0, y0, x1, y1 = 470, 500, 600, 590; m = np.zeros((HH, W), np.uint8); cv2.ellipse(m, (534, 544), (52, 34), 0, 0, 360, 255, -1); m = cv2.GaussianBlur(m, (11, 11), 0)[y0:y1, x0:x1, None] / 255.
        s = SH["drop"] if not talk or code in (None, "M", "F") else None
        if s is None and code in ("A", "D", "E", "I"): k = 1.45; s = cv2.warpAffine(i, np.float32([[1, 0, 0], [0, k, 540 * (1 - k)]]), (W, HH))
        if s is None and code in ("O", "U"): k = .62; s = cv2.warpAffine(i, np.float32([[k, 0, 534 * (1 - k)], [0, 1.25, 543 * -.25]]), (W, HH)); r_ = np.zeros((HH, W), np.uint8); cv2.ellipse(r_, (534, 546), (25, 30), 0, 0, 360, 255, -1); r_ = cv2.GaussianBlur(r_, (9, 9), 0)[..., None] / 255.; s = np.uint8(SH["drop"] * (1 - r_) + s * r_)
        if s is not None: i[y0:y1, x0:x1] = (i[y0:y1, x0:x1] * (1 - m) + s[y0:y1, x0:x1] * m).astype(np.uint8)
    Z.square(i, 384, 340, 304, 130); y = 1290; cv2.rectangle(i, (90, y), (990, y + 130), (40, 30, 170), -1); cv2.rectangle(i, (90, y), (990, y + 130), (236, 244, 250), 8); return Z.text(i, "???", 540, y + 92, 74, (1, .97, .9))


def bubble(i, name, text, head, mouth, chin, now=None):
    h = lambda q: tuple(v / 2 for v in q); return B.bubble(i, name, text, h(head), h(mouth), h(chin), now=h(now or chin))
def settle(v, a): return a * (1 - ease(v / .16)) if v >= 0 else 0.                                # one push that comes to rest
def at(u):
    if u < c1: return ruby("R19", u, talk=False)[0]
    if u < c2 or c3 <= u < c4:
        n, t, tx, c0 = ("ruby_witness", w1, "Our witness is anonymous.", c1) if u < c2 else ("ruby_who", w2, "Who is he?", c3); c, l = lip(n, u); bl = (c0 + 1.05 < u < c0 + 1.18); i, P = ruby("R01", u, c, l, bl, 1.2 * ease((u - t) / .3))
        return bubble(i, n, tx, (445, 430, 270), (463, 640), (463, 707), P(463, 700)) if u >= t - .02 else i
    if u < c3: v = u - c2; return zoe(0, u, dy=-10 * settle(v, 1.), strap="???" if v > .5 else None, sy=700 * (1 - ease((v - .5) / .2)))
    if u < c5:
        v = u - c4; n = "zoe_" + VOI
        c, l = lip(n, u); i = arms(u, c); return bubble(i, n, "I don't know.", (536, 400, 210), (536, 548), (536, 640)) if u >= w3 - .02 else i
    if u < c6:
        c, l = lip("ruby_thanks", u); i, P = ruby("R07", u, c, l, False, 1.2 * ease((u - w4) / .3)); return bubble(i, "ruby_thanks", "Thank you, Zoe.", (445, 430, 270), (463, 640), (463, 707), P(463, 700)) if u >= w4 - .02 else i
    v = u - c6; flip = .55; st = "???" if v < flip else "WAITRESS, DOWNTIME"; sy = 230 * (ease((v - flip + .12) / .12) if v < flip else 1 - ease((v - flip) / .14)); return zoe(0 if v < flip + .20 else 3, u, dy=14 * settle(v - flip - .20, 1.) if v > flip + .2 else 0., strap=st, sy=sy * (v > flip - .12))


def sound():
    a = np.zeros(int(END * 48000), np.float32)
    for n, t in SAY.items(): i = int(t * 48000); a[i:i + len(WAV[n])] += WAV[n]
    g = np.random.default_rng(3)
    for t, f, k in ((c2 + .5, 220, .10), (c6 + .55, 180, .16)): x = np.arange(int(.09 * 48000)) / 48000; i = int(t * 48000); a[i:i + len(x)] += (np.sin(2 * np.pi * f * x) * np.exp(-x * 45) * k + g.normal(0, .03, len(x)) * np.exp(-x * 90)).astype(np.float32)
    return a * 1.2


if __name__ == "__main__":
    out = ARGS[0]; w = 540 if os.environ.get("W540") else 1080; h = w * 16 // 9; sf.write("/tmp/zoe_st.wav", sound(), 48000); N = int(END * FPS); print("%.2f s" % END, {k: round(v, 2) for k, v in SAY.items()})
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "%dx%d" % (w, h), "-r", "30", "-i", "-", "-i", "/tmp/zoe_st.wav", "-vf", "format=gbrp,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-crf", "18", "-c:a", "aac", "-b:a", "160k", "-shortest", out], stdin=subprocess.PIPE)
    for f in range(N): i = at(f / FPS); p.stdin.write((i if w == 1080 else cv2.resize(i, (w, h), interpolation=cv2.INTER_AREA)).tobytes())
    p.stdin.close(); p.wait(); print(N, B.FAULT[:6], len(B.FAULT))
