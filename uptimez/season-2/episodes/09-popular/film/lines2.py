"""E09 v6.2 (2 Jan 07:37): 2a Don takes his selfie while Dad talks; 2c he turns to the cardboard, "It's for you."; 10g the two guards look at each other, "Which one did we burn?". -> st/2a 2c 10g"""
import where as WH
import sys; sys.path.insert(0, WH.E); sys.argv = ["x"]
import stills6 as T6, stills4 as S, don_sheet as D, key as Q, tv_asset as TV, motion as M, cv2, cairo, numpy as np
from functools import lru_cache
W, H, E = 1080, 1920, WH.E; FX = 590; KD = 790 / 1078.
@lru_cache(None)
def turn_phone():
    """pose 2, his phone lowered: it hangs in his other hand, behind the fingers"""
    q = D.cut(2).copy(); h, w = q.shape[:2]; z = np.zeros((h, w, 4), np.uint8); x = cairo.Context(cairo.ImageSurface.create_for_data(z, cairo.FORMAT_ARGB32, w, h)); x.translate(497, 826); x.rotate(.16); r = 13; a, b, c, d = -41, -62, 41, 84
    x.new_path(); x.arc(c - r, b + r, r, -1.571, 0); x.arc(c - r, d - r, r, 0, 1.571); x.arc(a + r, d - r, r, 1.571, 3.1416); x.arc(a + r, b + r, r, 3.1416, 4.712); x.close_path(); x.set_source_rgb(.27, .27, .31); x.fill_preserve(); x.set_source_rgb(.19, .05, .03); x.set_line_width(7); x.stroke(); x.rectangle(a + 11, d - 40, 20, 29); x.set_source_rgb(.13, .13, .16); x.fill()
    m = np.zeros((h, w), np.uint8); P = np.float32([(262, 560), (233, 690), (240, 715), (262, 725), (303, 708), (297, 790), (312, 820), (345, 826), (372, 822), (388, 826), (440, 785), (475, 750), (499, 690), (499, 560)]) / 3 + (380, 560); cv2.fillPoly(m, [np.int32(P * 16)], 255, cv2.LINE_AA, 4); m = cv2.erode(m, np.ones((5, 5), np.uint8)); sl = np.zeros((h, w), np.uint8); sl[:751, :] = 255; keep = np.maximum(m, sl)[..., None] / 255.
    pa = z[..., 3:] / 255. * (1 - keep); qa = q[..., 3:] / 255.; A = pa + qa * (1 - pa); f = (z[..., :3] * (1 - keep) + q[..., :3] * qa * (1 - pa)) / np.maximum(A, 1e-3); return np.uint8(np.clip(np.dstack([f, A * 255]), 0, 255))
def hall2(pic, q, fx, h=1078, X=170):
    r = TV.on_hall(cv2.imread(E + "dad/%s.png" % pic)[..., :3]); c = S.Cam(1.05, 514, 191, 540, 262); o = c.room(r); kd = .76; o = c.put(o, Q.cairo_base(W, H, X, 1759), 0, 0, 1); o = c.put(o, Q.border(Q.clean(Q.smiling())), X - 368 * kd, 1759 - 1060 * kd, kd); o = S.shadow(o, c, FX, 1760, 150, 14); return c.put(o, q, FX - fx * KD, 1768 - h * KD, KD)
def s2a(pic="lid_6.5"): return hall2(pic, D.cut(1), 258)
def over_curl(o, tip=(349, 592), y1=552):
    """his line over the curl, never on it; the tail comes down beside the curl onto the bare head"""
    P = Q.speech; P.series_look(); P.SIZE[0] = 38; z = np.zeros((H, W, 4), np.uint8); x = cairo.Context(cairo.ImageSurface.create_for_data(z, cairo.FORMAT_ARGB32, W, H)); x.scale(2, 2); k = P.Ctx(x, 0); r, sz, f, bw, bh = P._metrics(k, "It's for you.", False, 250); x0 = min(tip[0] - bw * .55, 468 - bw); print("tail", tip[1] - y1, "max", P.TAIL_MAX, "box", x0, y1 - bh, x0 + bw); P._paint(k, (x0, y1 - bh, x0 + bw, y1), tip, r, sz, f); a = z[..., 3:] / 255.; return np.uint8(np.clip(o * (1 - a) + z[..., :3], 0, 255))
def s2c(pic="lid_6.5", words=True):
    o = hall2(pic, turn_phone(), 330); return over_curl(o) if words else o
def s10g(j=1, words=True):
    c, o = T6.room(1.5, 620, 1000, 540, 900); 
    for s, cx in ((-1, 262), (1, 818)):
        q = T6.sg(j, s); y0, y1, x0, x1 = T6.box(q); k = 1250 / (y1 - y0); q = T6.gw(j, s, False); o = T6.I.put(o, q, cx - (x0 + x1) / 2 * k, 575 - y0 * k, k)
    return M.bubble(o, "Which one did we burn?", (150, 398, 95), (206, 518), 330, below=True, chin=(190, 555), pin=(70, 583, 340, 673)) if words else o
if __name__ == "__main__":
    for n in "2a 2c 10g".split(): cv2.imwrite(E + "st/%s.png" % n, globals()["s" + n]())
    cv2.imwrite("/tmp/a.jpg", np.hstack([cv2.resize(cv2.imread(E + "st/%s.png" % n), (648, 1152), interpolation=cv2.INTER_AREA) for n in "2a 2c 10g".split()]))
