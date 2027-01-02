"""3b (1.3 s): the finger turns the cardboard edge-on, the real Don poses on. 5b (2.1 s): the curl leaves, the grin stays alone, then drops. -> E09_3b.mp4, E09_5b.mp4"""
import where as WH
import sys; sys.path.insert(0, WH.E); WHAT = sys.argv[1:] or ["3b", "5b"]; sys.argv = ["x"]
import stills6 as T, cv2, numpy as np, subprocess
E = WH.E; ez = lambda u: (lambda v: v * v * (3 - 2 * v))(float(np.clip(u, 0, 1)))
def f3(t):
    """the finger turns it edge-on, thin as paper, and lets it come back: the cardboard is never gone (09:36)"""
    a = (ez((t - .22) / .32) - ez((t - .84) / .30)) * np.pi / 2; return T.s3b(u=float(np.cos(a)))
def f5(t):
    """out of the Client's screen: the same fire, from green to its own colours, the camera back a little; the curl leaves; the grin stays alone, then drops"""
    import client3 as C3; j = int(round(np.interp(t, (0, .95, 1.55, 1.60, 2.0), (C3.JEND, 170, 192, 219, 234)))); z = float(C3.ZEND + (2.0 - C3.ZEND) * ez(t / .55)); o = T.s5b(j, z=z); dy = (C3.AY - 900) * (1 - ez(t / .55)); o = cv2.warpAffine(o, np.float32([[1, 0, 0], [0, 1, dy]]), (1080, 1920), borderMode=cv2.BORDER_REPLICATE) if dy < -.5 else o; g = 1 - ez(t / .30); return np.uint8(o * (1 - g) + C3.green(o) * g) if g > 0 else o
def f4a(t):
    """the circle of light comes over the dark wall, finds the grin, stops, and shakes once"""
    u = float(np.clip(t / .42, 0, 1)); u = 1 - (1 - u) ** 2.2; s = max(t - .52, 0); k = np.exp(-9 * s) * np.sin(46 * s) * (t > .52); return T.s4a(-420 + 950 * u + 20 * k, 330 + 460 * u ** 1.6 + 9 * k, 405)
def f4b(t):
    """from their two faces back to the whole of it: one is in the other's arms; only the torch shakes a little"""
    o = T.s4b(1., float(34 * np.exp(-1.6 * t) * np.sin(25 * t))); s = 1 + .95 * (1 - ez((t - .16) / .46)); return cv2.warpAffine(o, np.float32([[s, 0, 540 * (1 - s)], [0, s, 520 * (1 - s)]]), (1080, 1920), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE) if s > 1.002 else o
for n in WHAT:
    f, L = dict(zip(("3b", "5b", "4a", "4b"), ((f3, 1.35), (f5, 2.0), (f4a, .9), (f4b, 1.2))))[n]; G = []; p = subprocess.Popen(f"ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 540x960 -r 24 -i - -c:v libx264 -crf 14 -pix_fmt yuv420p -movflags +faststart {E}E09_{n}.mp4", shell=True, stdin=subprocess.PIPE)
    for i in range(int(round(L * 24))): q = cv2.resize(f(i / 24), (540, 960), interpolation=cv2.INTER_AREA); p.stdin.write(q.tobytes()); G.append(q)
    p.stdin.close(); p.wait(); r = dict(zip(("3b", "5b", "4a", "4b"), ([2, 9, 12, 16, 22, 30], [0, 3, 8, 16, 28, 41], [1, 4, 7, 11, 13, 20], [0, 2, 4, 7, 12, 26])))[n]; cv2.imwrite("/tmp/%s.jpg" % n, np.hstack([cv2.resize(G[i], (400, 711), interpolation=cv2.INTER_AREA) for i in r])); print(n, [round(float(abs(a.astype(int) - b).mean()), 1) for a, b in zip(G, G[1:])])
