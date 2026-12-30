"""The shaking on Dad's TV while he counts his money (or drinks his coffee): stills and the shot's own drawing.
python3 wom_puppets_tv_shake.py <clip 56b frames %04d.png> <DJ Jay 2.mp4> <canon repo> <out.png> <money|coffee> <clip frame> <cans lit 1-5> [money cell 1-16]"""
import sys, os, cv2, numpy as np
import wom_puppets_still_v1 as P
F, S2 = P.F, P.S2; ST = "/tmp/m/studio"; DX = -135; K = 1.35; TVX, TVY, TW, TH = 15, 215, 1050, 591
def key(i, k):                                                                                                   # a bright green clip, his dark green jacket stays; the clip keeps its colour at half size, so the green is smoothed before the cut
    i = cv2.resize(i, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC); f = i.astype(np.float32); B_, G_, R_ = f[..., 0], f[..., 1].copy(), f[..., 2]; d = cv2.GaussianBlur(G_ - np.maximum(B_, R_), (0, 0), max(.8, 1.15 * k)); a = 1 - np.clip((d - 52) / 62, 0, 1); a = np.clip((a - .12) / .8, 0, 1)
    n = int(5 * k) | 1; e = cv2.dilate(np.uint8(a < .98), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (n, n))) > 0; m = np.maximum(B_, R_); g = np.where(e, np.minimum(G_, m), G_); g = np.where((R_ > 100), np.minimum(g, (B_ + R_) / 2 + 4), g); g = np.where(a < .98, np.minimum(g, m), g)
    f[..., 1] = g; return np.uint8(f.clip(0, 255)), np.float32(a)      # the outlines and the blurred hands lose the green, his jacket keeps it
_c = {}
def studio(jay, z=1, n=None):                                                                                   # wom_jay_studio_wide.py at this scale
    d = ST + ("" if z == 1 else "_hi"); b = "back.png" if n is None else "back_%02d.png" % n
    if "on" not in _c:
        c = cv2.VideoCapture(jay); g = []
        for t in (33.4, 38.0): c.set(1, int(t * 24)); g.append(c.read()[1])
        _c["on"], _c["off"] = g
    for q in (b, "front.png"):
        if d + q not in _c: _c[d + q] = cv2.imread(d + "/" + q, -1 if q == "front.png" else 1)
    return _c[d + b].copy(), _c[d + "front.png"]
STR = (48, 890)
def strip(n):                                                                                                    # Jay's own strip of watering cans, n of them lit
    on, off = _c["on"], _c["off"]; q = lambda i: i[236:424, STR[0]:STR[1]]; o = q(off).copy(); e = int(round(n * o.shape[1] / 5)); o[:, :e] = q(on)[:, :e]; return o
def tv(clip, jay, f, n, z=1, sofia=None, flip=False):
    s, fr = studio(jay, z, sofia); H, W = s.shape[:2]; k = TH / 720 * 1.02 * z; i = cv2.imread(os.path.join(clip, "%04d.png" % f)); i = i[:, ::-1] if flip else i
    i, a = key(i, k); F.put(s, i, a, int((TW // 2 + DX) * z - 640 * k), int(H - i.shape[0] + 24 * z)); F.put(s, fr[..., :3], np.float32(fr[..., 3]) / 255, 0, 0)
    w = int(290 * z); t = cv2.resize(strip(n), (w, int(188 * w / (STR[1] - STR[0]))), interpolation=cv2.INTER_AREA if z == 1 else cv2.INTER_CUBIC); x, y = int((TW // 2 + DX) * z) - w // 2, int(16 * z); s[y:y + t.shape[0], x:x + w] = t; return s
def shot(clip, jay, can, what, f, n, cell=1):
    r = P.room(); M = np.float32([[K, 0, 540 - 541 * K], [0, K, TVY - 262 * K]]); o = cv2.warpAffine(r, M, (1080, 1920), flags=cv2.INTER_CUBIC); o[TVY:TVY + TH, TVX:TVX + TW] = tv(clip, jay, f, n)[:TH]
    L = can + "/the-blueprint/rough_work/pic_hands/father_gemini/"
    if what == "money": g = cv2.imread(L + "money_count_v1/cells/count_%02d.png" % cell, -1); g = cv2.resize(g, None, fx=1.3, fy=1.3, interpolation=cv2.INTER_CUBIC); d, a = g[..., :3], np.float32(g[..., 3]) / 255
    else: d, a = F.cut(F.cell(L + "library_v1/father_library_C_personal.png", 0, cell - 1, m=4), 2.05)
    F.put(o, d, a, 540 - d.shape[1] // 2, 1385 - int(np.where(a.max(1) > .5)[0].max())); t = cv2.resize(r[1366:], None, fx=K, fy=K, interpolation=cv2.INTER_CUBIC)[:, 189:1269]; T = 1372; o[T:] = t[-1:]; o[T:T + min(len(t), 1920 - T)] = t[:1920 - T]; return o
if __name__ == "__main__":
    c, j, can, out, what, f, n = sys.argv[1:8]; cv2.imwrite(out, shot(c, j, can, what, int(f), int(n), int(sys.argv[8]) if len(sys.argv) > 8 else 1))
