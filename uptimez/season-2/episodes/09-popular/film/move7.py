"""7b, 2.4 s, 24 fps: silence; both guards slowly turn to Dad; his eyes go to one of them, then up to the ceiling. python3 move7.py -> E09_7b.mp4 (540, silent), strip in /tmp/rl"""
import where as WH
import sys; sys.path.insert(0, WH.E); sys.argv = ["x"]
import stills6 as T, stills4 as S, key as Q, cv2, cairo, numpy as np, subprocess
from functools import lru_cache
W, H, FPS, L, I = 1080, 1920, 24, 2.7, T.I; YB, HT = 1470, 1130
def turn(t, a, b, late=0.): return int(round(np.clip(a + (t - .42 - late) * 24, a, b)))          # the clip eases by itself: left 21-41, right 45-66
def eyes(t):
    r = "front"
    for a, n in ((1.10, "t_lev"), (1.62, "t_left"), (2.02, "t_up5"), (2.06, "up")):
        if t >= a - 1e-6: r = n
    return r
def smoke(x, cx, y, t, h=128, s=1.):
    """two threads that climb; the bend climbs with them, the foot stays in his hair"""
    for d, w, al, ph in ((0, 14, .5, 0), (24, 9, .36, 1.3)):
        P = [(cx + d + 15 * s * (u ** .8) * np.sin(7.2 * u - 2.6 * t + ph) * s, y - h * u * (1 if d == 0 else .8)) for u in np.linspace(0, 1, 30)]
        for a, b, u in zip(P, P[1:], np.linspace(0, 1, 29)): x.new_path(); x.move_to(*a); x.line_to(*b); x.set_source_rgba(.45, .44, .46, al * min(1, (1 - u) * 2.4)); x.set_line_cap(0); x.set_line_width(w * (1 - .35 * u)); x.stroke()
@lru_cache(None)
def room():
    c, o = T.room(1.62, 560, 1700, 540, 1440)
    for x_, w_ in ((252, 190), (540, 180), (828, 190)): o = S.shadow(o, I, x_, YB - 4, w_, 14)
    return o
@lru_cache(None)
def spot(side):
    """feet and size from the still, once: nothing may move but the heads"""
    q = T.smoked(side); y0, y1, x0, x1 = T.box(q); k = HT * T.GUARD / float(y1 - y0); hx = np.nonzero((q[y0:y0 + int((y1 - y0) * .2), :, 3] > 60).any(0))[0]; return k, (hx.min() + hx.max()) / 2, y1
@lru_cache(8)
def two(a, b):
    o = room()
    for i, s, cx in ((a, -1, 252), (b, 1, 828)): k, hx, y1 = spot(s); o = I.put(o, T.smoked_turn(i, s), cx - hx * k, YB - 22 - y1 * k, k)
    return o
@lru_cache(None)
def ash():
    """the heap of 7a, in front of Father, where the camera left it"""
    h = S.heap(372, S.FLOOR - 2, 128, 62); return np.dstack([np.uint8(np.clip(h[..., :3] / np.maximum(h[..., 3:] / 255., 1e-3), 0, 255)), h[..., 3:]]), S.Cam(1.62, 372, S.FLOOR, 500, 1620)
def frame(t): o = T.whole(two(turn(t, 21, 41), turn(t, 45, 66, .22)), T.dadw(eyes(t)), 540, YB, HT * T.DAD); h, c = ash(); o = c.put(o, h, 0, 0, 1); y = YB - 22 - HT * T.GUARD + 10; return T.over(o, T.surf(lambda x: (smoke(x, 216, y, t), smoke(x, 840, y, t + .9))))
if __name__ == "__main__":
    p = subprocess.Popen(f"ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 540x960 -r {FPS} -i - -c:v libx264 -crf 14 -pix_fmt yuv420p -movflags +faststart E09_7b.mp4", shell=True, stdin=subprocess.PIPE); G = []
    for n in range(int(round(L * FPS))): f = frame(n / FPS); p.stdin.write(cv2.resize(f, (540, 960), interpolation=cv2.INTER_AREA).tobytes()); G.append(f)
    p.stdin.close(); p.wait(); g = [cv2.resize(f, (270, 480), interpolation=cv2.INTER_AREA).astype(int) for f in G]; print("change", [round(float(abs(a - b).mean()), 2) for a, b in zip(g, g[1:])])
    cv2.imwrite("/tmp/a.jpg", np.vstack([np.hstack([cv2.resize(G[i][150:1000], (560, 441), interpolation=cv2.INTER_AREA) for i in r]) for r in ((0, 16, 22), (27, 32, 36), (40, 46, 60))]))
