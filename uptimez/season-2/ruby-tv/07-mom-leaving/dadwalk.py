"""Father walks in with his coffee: Tomas's Gemini clip (uptimez gags/library_v1/dad_spill, src/coffee.py), turned over so he walks to the right.
Legs and body are taken from different frames of the same clip: the legs walk and stop (28..62), the body sips and lowers the cup. The planted foot stays where it stands."""
import os, sys, functools, cv2, numpy as np
sys.path.insert(0, os.environ["UPTIMEZ_CANON"] + "/src")
import coffee
MX = 301                                       # the middle between his shoes when he stands, in the clip
@functools.lru_cache(None)
def fig(n):
    """frame n, turned over, only the man (no flying coffee): BGRA premultiplied; the jacket's hem: row, left end"""
    a = coffee.clip(n)[:, ::-1].copy(); k, l, s, _ = cv2.connectedComponentsWithStats((a[..., 3] > 100).astype(np.uint8)); m = l == 1 + s[1:, 4].argmax()
    a[~cv2.dilate(m.astype(np.uint8), np.ones((5, 5))).astype(bool)] = 0; red = (a[..., 2].astype(int) - a[..., 1] > 50) & (a[..., 3] > 200)
    rows = np.nonzero(red[780:920].sum(1) > 70)[0]; xs = np.nonzero(a[840, :, 3] > 127)[0]; return a, 780 + rows.max(), (xs[0] + xs[-1]) / 2
@functools.lru_cache(None)
def legs(key):
    """(53, 8): frame 53 with the back leg swung 8 degrees forward, between the clip's big step and the next one"""
    n, d = key if isinstance(key, tuple) else (key, 0); a, hem, cx = fig(n)
    a = a.copy(); red = (a[..., 2].astype(int) - a[..., 1] > 30); keep = cv2.dilate((a[hem + 18:hem + 19, :, 3] > 60).astype(np.uint8), np.ones((1, 3))); a[:hem - 26] = 0; a[hem - 26:hem + 18] *= keep[..., None]
    r = cv2.dilate(red.astype(np.uint8), np.ones((5, 5)))[..., None] > 0; r[hem + 14:] = False; a = np.where(r & (a[..., 3:] > 0), np.array((30, 26, 26, 255), np.uint8), a)
    if d:
        P = np.zeros(a.shape[:2], np.uint8); cv2.fillPoly(P, [np.int32([(236, 800), (362, 800), (362, 958), (296, 1066), (290, 1130), (150, 1130), (150, 1040), (228, 960)])], 1); leg = a * P[..., None]; rest = a * (1 - P[..., None])
        leg = cv2.warpAffine(leg, cv2.getRotationMatrix2D((302, 868), d, 1), (a.shape[1], a.shape[0]), flags=cv2.INTER_CUBIC); al = leg[..., 3:] / 255.; a = (rest * (1 - al) + leg).clip(0, 255).astype(np.uint8)
    return a, hem, cx
# ---- the way: what the legs do, clip frame by clip frame, and how far the floor has gone under him
STEP = list(range(28, 48)) + [(48, 1.5), (49, 3), (50, 4.5), (51, 6), (52, 7), (53, 8)]; WAY = STEP + STEP + list(range(28, 63)); G = [0.]
def _n(k): return k[0] if isinstance(k, tuple) else k
def _go(n): return 6. if n < 46 else 12. if n < 53 else 24 / 9. if n < 62 else 0.
for a_, b_ in zip(WAY, WAY[1:]):
    # over a join the front shoe stays: its toe in both frames
    G.append(G[-1] + (_go(_n(a_)) if not (isinstance(a_, tuple) and b_ == 28) else 441 - 399 + 6))
G = np.array(G) - G[-1]; N = len(WAY)
def pose(lo, up, bob=0):
    """his legs from frame lo under his body from frame up; returned in the clip's frame, the body moved onto the legs"""
    if up == lo: return fig(up)[0]
    a, h0, c0 = legs(lo); b, h1, c1 = fig(up); o = a.copy(); b = b.copy(); b[h1 + 5:] = 0; dx, dy = c0 - c1, h0 - h1
    e = np.nonzero(b[h1 - 6, :, 3] > 127)[0]; a[:h0 + 8, :max(0, int(e[0] + dx) + 3)] = 0; a[:h0 + 8, int(e[-1] + dx) - 2:] = 0; o = a
    b = cv2.warpAffine(b, np.float32([[1, 0, dx], [0, 1, dy + bob]]), (b.shape[1], b.shape[0]), flags=cv2.INTER_LINEAR); al = b[..., 3:] / 255.; return (o * (1 - al) + b).clip(0, 255).astype(np.uint8)
def walk_up(i): left = N - 1 - i; return 30 + (i % 14 if i % 28 < 14 else 14 - i % 14) if left > 26 else max(1, int(round(1 + 27 * (left / 26.) ** 1.1)))
def walk(i):
    """step i (0..N-1) of the way: the picture, and how far left of his mark the clip's frame stands"""
    i = max(0, min(N - 1, int(i))); return pose(WAY[i], walk_up(i)), float(G[i])
if __name__ == "__main__":
    r = []
    for i in range(14, N, 2):
        a, g = walk(i); v = (a[..., :3] + (1 - a[..., 3:] / 255.) * 200).astype(np.uint8)[200:1130, 40:640]; v = np.ascontiguousarray(v); cv2.putText(v, "%d %s %d" % (i, WAY[i], g), (4, 40), 0, 1.1, (0, 0, 255), 2); r.append(cv2.resize(v, None, fx=.36, fy=.36, interpolation=3))
    while len(r) % 10: r.append(r[0] * 0)
    cv2.imwrite(sys.argv[1], np.vstack([np.hstack(r[i:i + 10]) for i in range(0, len(r), 10)])); print(N, G[0])
    # the planted shoe in the world: how much it slides
