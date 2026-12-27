"""E07: every written thing on every picture against the app's zones (numbers from src/speech_gate.py and G3; never typed here).
  python3 e07_zone_gate.py <film.mp4> <the same film with E07_MUTE=1>       exit 1 on a fault
Bubbles = where the two films differ. Counts and signs = the green of the number, the red strap and LIVE of Ruby's TV."""
import sys, os, cv2, numpy as np; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../src")); A, B = sys.argv[1:3]; sys.argv = ["x"]
import speech_gate as G
S = [2 * v for v in G.SAFE]; R = [2 * v for v in G.RAIL]; LOW = 1440; bad = {}; n = 0; seen = {}
def boxes(m, area, close):
    m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((close, close), np.uint8)); k, _, st, _ = cv2.connectedComponentsWithStats(m); return [tuple(int(v) for v in (x, y, x + w, y + h)) for x, y, w, h, a in st[1:] if a > area]
def check(kind, b, t):
    x0, y0, x1, y1 = b; f = [w for w, c in (("left/right edge", x0 < S[0] or x1 > S[2]), ("top", y0 < S[1]), ("app text, low", y1 > LOW), ("buttons, right", x1 > R[0] and y1 > R[1] and y0 < R[3])) if c]; k = seen.setdefault(kind, [t, t, *b]); k[1] = t; k[2:] = [min(k[2], x0), min(k[3], y0), max(k[4], x1), max(k[5], y1)]
    for w in f: q = bad.setdefault((kind, w), [t, t, b]); q[1] = t; q[2] = max(q[2], b, key=lambda v: v[2])
a, b = cv2.VideoCapture(A), cv2.VideoCapture(B)
while True:
    o1, f = a.read(); o2, g = b.read()
    if not (o1 and o2): break
    t = n / 24; n += 1
    if n % 3: continue
    d = cv2.absdiff(f, g).max(2) > 60; cut = "1" if t < 6.04 else "2" if t < 7.79 else "3" if t < 14.4 else "4" if t < 18.9 else "5"
    for q in boxes(d, 6000, 25): check("bubble " + cut, q, t)
    h = f.astype(int); green = (abs(h[..., 2] - 26) < 45) & (abs(h[..., 1] - 158) < 34) & (abs(h[..., 0] - 97) < 34)
    if t > 6.1: 
        k, L, st, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(green.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((21, 21), np.uint8)))
        for x, y, w, hh, ar in st[1:]:
            if ar > 700 and w > 1.5 * hh: check("count " + cut, (int(x), int(y), int(x + w), int(y + hh)), t)
    else:
        for q in boxes((abs(h[..., 2] - 175) < 40) & (h[..., 1] < 45) & (h[..., 0] < 70), 4000, 9): q[3] < 740 and check("TV sign", q, t)
for k, v in seen.items(): print("%-12s %5.2f-%5.2f s  x %d-%d  y %d-%d" % (k, *v[:2], v[2], v[4], v[3], v[5]))
for (k, w), v in bad.items(): print("FAIL %-12s %-16s %5.2f-%5.2f s  %s" % (k, w, *v))
print(n, "pictures;", "FAIL" if bad else "PASS", "| safe", S, "rail", R, "low", LOW); sys.exit(bool(bad))
