"""5a, 3.5 s (Tomas, 2 Jan 09:36): by day the Client goes through the night's recording, and acts: dull, curious, a shock, then love; he runs it back; and the camera goes through his screen into the fire, where 5b takes over in colour. python3 client3.py -> E09_5a.mp4. The Client: E08's own faces (cl/, from client_p5.py)."""
import where as WH
import sys; sys.path.insert(0, WH.E); ST = sys.argv[1:]; sys.argv = ["x"]
import motion as M, client_still as N, key as Q, stills6 as T6, burn, g1_sheet as G1, cv2, cairo, numpy as np, subprocess
from functools import lru_cache
W, H, FPS, L, E = 1080, 1920, 24, 3.5, WH.E; ez, put = M.ez, M.put; Z, BASE = .445, 1301; X0, Y0, X1, Y1 = Q.TV; K = .80 / .86
P, R0, R1, C0, C1 = 1.72, 1.84, 2.30, 2.48, 3.30          # his press; the picture runs back R0-R1; the camera goes in C0-C1
END = 4.5; AY = 715          # the camera's last zoom: the screen fills the picture
SC = (X1 - X0) / 1080. * K          # a pixel of the fire's clip on the wall's plate
AN = (X0 + 545 * (X1 - X0) / 1080., Y0 + (1717 + (330 - 1010) * K - 858) * (Y1 - Y0) / 602.)          # the same point (960, 330 of the clip) is 5b's fixed point (550, 900)
def fire(t):
    f = lambda u: 58 + u * 38
    if t < R0: return f(t)
    if t < R1: return f(R0) + (62 - f(R0)) * ((t - R0) / (R1 - R0))
    return 62 + (t - R1) * 56
@lru_cache(None)
def hall(j): o = put(Q.hall(), M.guard(1), 180 - 947 * .77, 1652 - M.bottom() * .77, .77); c = G1.crouch(); o = put(o, c, 748, 1610 - c.shape[0] * .66, .66); return put(o, burn.key(j), 545 - 960 * K, 1717 - 1010 * K, K)[858:858 + 602]
def screen(t):
    n = N.night(hall(int(np.clip(round(fire(t)), 30, 150))), clock="02:14")
    if R0 <= t < R1:
        n = n.astype(np.float32); h, w = n.shape[:2]; i = int(t * FPS)
        for b in range(3): y = int((h * (b / 3. + .13) - i * 47) % h); n[y:y + 16] = np.roll(n[y:y + 16], 34, 1) * .7 + 70; n[y + 16:y + 20] *= .5
        n = np.ascontiguousarray(np.dstack([np.clip(n, 0, 255), np.full((h, w), 255.)]).astype(np.uint8)); x = cairo.Context(cairo.ImageSurface.create_for_data(n, cairo.FORMAT_ARGB32, w, h)); s = 104; cx, cy = w / 2, h * .50
        for path in (0, 1):
            x.new_path()
            for d in (-s * .98, 0): x.move_to(cx + d, cy); x.line_to(cx + d + s, cy - s * .72); x.line_to(cx + d + s, cy + s * .72); x.close_path()
            x.set_source_rgb(*((.03, .10, .04) if path == 0 else (.95, 1, .95))); x.set_line_join(1); (x.set_line_width(24), x.stroke()) if path == 0 else x.fill()
        n = n[..., :3].copy()
    return n
def green(o):
    """a picture as the night camera sees it"""
    y = cv2.cvtColor(o, cv2.COLOR_BGR2GRAY).astype(np.float32); hot = cv2.GaussianBlur(np.float32((o[..., 2] > 235) & (o[..., 2].astype(int) - o[..., 0] > 140)), (0, 0), 30); y = np.clip(y * .92 + 46 * hot, 0, 255); y[::9] *= .88; y[1::9] *= .88; return np.uint8(np.clip(np.dstack([y * .72, y * 1.08, y * .70]), 0, 255))
@lru_cache(None)
def cl(n): return cv2.imread(E + "cl/%s.png" % n, -1)
def him(t):
    """face and how high he sits: the shock throws him up, love lets him sink"""
    n = "None" if t < .30 else "curious" if t < .56 else "surprise" if t < 1.08 else "admire" if t < 1.38 else "love"
    if t >= P - .36: n = "love"; u = t - P; n = "love_p%d" % (1 if u < -.10 else 2 if u < 0 else 3 if u < .17 else 4) if u < .30 else "love"
    he = 34 + 46 * ez((t - .54) / .10) * (1 - ez((t - .92) / .34)) ; sq = 1 + .035 * ez((t - .54) / .10) * (1 - ez((t - .92) / .34)); return n, he, sq
def cam(t):
    u = float(np.clip((t - C0) / (C1 - C0), 0, 1)); u = u * u * (3 - 2 * u); s = np.exp(np.log(1.17) * (1 - u) + np.log(END) * u); w = (s - 1.17) / (END - 1.17); ax, ay = 540 + (AN[0] - 540) * 1.17, 250 + (AN[1] - 250) * 1.17; return s, ax + (550 - ax) * w, ay + (AY - ay) * w
def frame(t):
    s, ax, ay = cam(t); G = np.float32([[s, 0, ax - AN[0] * s], [0, s, ay - AN[1] * s]]); n, he, sq = him(t); q = cl(n); o = cv2.warpAffine(Q.K.plate(), G, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    tw, th = (X1 - X0) / 1080., (Y1 - Y0) / 602.; S_ = np.float32([[tw * s, 0, X0 * s + G[0, 2]], [0, th * s, Y0 * s + G[1, 2]]]); sc = screen(t); m = cv2.warpAffine(np.full(sc.shape[:2], 255, np.uint8), S_, (W, H))[..., None] / 255.; v = cv2.warpAffine(sc, S_, (W, H), flags=cv2.INTER_AREA if s < 1.3 else cv2.INTER_CUBIC)
    w = float(np.clip((s - 1.9) / 1.5, 0, 1))
    if w > 0: z = SC * s; f = T6.s5b(int(np.clip(round(fire(t)), 30, 150)), z=z); f = cv2.warpAffine(green(f), np.float32([[1, 0, ax - 550], [0, 1, ay - 900]]), (W, H), borderMode=cv2.BORDER_REPLICATE); v = np.uint8(v * (1 - w) + f * w)          # the same fire, drawn as sharp as the camera is near
    o = np.uint8(o * (1 - m) + v * m); a = q[..., 3:].astype(np.float32) / 255; A_ = np.float64([[Z, 0, 300 - 755 * Z], [0, Z * sq, BASE - 1073 * Z * sq - he], [0, 0, 1]]); M_ = np.vstack([G, [0, 0, 1]]) @ A_; c = cv2.warpAffine(np.dstack([q[..., :3] * a, a]), np.float32(M_[:2]), (W, H), flags=cv2.INTER_AREA if s < 2 else cv2.INTER_LINEAR); by = int(np.clip((BASE + 2) * s + G[1, 2], 0, H)); c[by:] = 0; return np.uint8(np.clip(o * (1 - c[..., 3:]) + c[..., :3], 0, 255))
JEND = fire(L); ZEND = SC * END
if __name__ == "__main__":
    print("fire at the end", JEND, "zoom for 5b", ZEND)
    p = subprocess.Popen(f"ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 540x960 -r {FPS} -i - -c:v libx264 -crf 12 -pix_fmt yuv420p {E}E09_5a.mp4", shell=True, stdin=subprocess.PIPE); G_ = []
    for n in range(int(round(L * FPS))): f = cv2.resize(frame(n / FPS), (540, 960), interpolation=cv2.INTER_AREA); p.stdin.write(f.tobytes()); G_.append(f)
    p.stdin.close(); p.wait(); cv2.imwrite("/tmp/a.jpg", np.vstack([np.hstack([G_[i] for i in r]) for r in ((3, 10, 15, 30, 42), (49, 64, 70, 76, 83))]))
