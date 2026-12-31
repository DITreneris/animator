"""Gates for v3: text boxes in the safe area, the hat per shot, the loop seam against v2's, untouched frames. Exits 1 on a miss."""
import sys, math, numpy as np, film2 as N
F = N.F
# who stands on whom: the toaster's box (body, toast, hat, feet) against every robot's and HARV's box and Hoody's face, on every frame
WHO = []; CUR_FLY = lambda: N.CUR['shot'] in 'ABCIK'                     # the flame counts too (G: it is behind the list)
def dev(c, x0, y0, x1, y1):
    p = [c.user_to_device(*q) for q in ((x0, y0), (x1, y0), (x0, y1), (x1, y1))]; xs, ys = zip(*p); return min(xs), min(ys), max(xs), max(ys)
_h, _r, _t = N._head_only, F._robot0, N.N._toaster
def h(c, x, y, s, *a, **k): WHO.append(('Hoody face', dev(c, x - 95 * s, y - 40 * s, x + 95 * s, y + 100 * s))); return _h(c, x, y, s, *a, **k)
def rb(c, x, y, s, boss=False, **k): WHO.append(('HARV' if boss else 'robot', dev(c, x - 95 * s, y - 95 * s, x + 95 * s, y + (300 if CUR_FLY() else 235) * s))); return _r(c, x, y, s, boss=boss, **k)
def tt(c, x, y, s, *a, **k): WHO.append(('toaster', dev(c, x - 118 * s, y - max(140, 136 + 90 * k.get('pop', 0)) * s, x + 118 * s, y + 138 * s))); return _t(c, x, y, s, *a, **k)
N._head_only, F._robot0, N.N._toaster = h, rb, tt
def cross(a, b): return max(0, min(a[2], b[2]) - max(a[0], b[0])) * max(0, min(a[3], b[3]) - max(a[1], b[1])) / min((a[2] - a[0]) * (a[3] - a[1]), (b[2] - b[0]) * (b[3] - b[1]))
over = {}
bad = n = 0; hats = {}
arr = lambda s: np.frombuffer(bytes(s.get_data()), np.uint8).reshape(1920, 1080, 4)[:, :, :3].astype(int)
for f in range(N.NF):
    WHO.clear(); s = N.draw(f); shot = [k for k, d in N.SHOTS if N.START[k] <= f < N.START[k] + d][0]
    if f == 0: first = arr(s)
    if f == N.NF - 1: last = arr(s)
    for l, x0, y0, x1, y1 in N.BOXES:
        n += 1
        if x0 < 60 or x1 > 960 or y0 < 210 or y1 > 1600: bad += 1; print('FAIL', f, l, round(x0), round(y0), round(x1), round(y1))
    ts = [b for w, b in WHO if w == 'toaster']
    for w, b in WHO:
        for t in ts:
            if w != 'toaster': over.setdefault((shot, w), []).append(cross(t, b))
    if N.HATS: hats.setdefault(shot, []).append((len(N.HATS), *N.HATS[0]))
for k, v in over.items():
    if max(v) > .02: bad += 1; print('FAIL toaster over', k, 'worst %.0f %%, %d frames' % (100 * max(v), sum(q > .02 for q in v)))
print('toaster against robots, HARV and his face:', len(over), 'pairs, worst %.1f %%' % (100 * max(max(v) for v in over.values())))
print(n, 'boxes,', bad, 'outside')
for k, v in hats.items():
    v = np.array(v); print(k, len(v), 'frames, hats/frame', set(v[:, 0]), 'tip x %d..%d y %d..%d' % (v[:, 1].min(), v[:, 1].max(), v[:, 2].min(), v[:, 2].max()))
for k, d in N.SHOTS:
    if k in 'ABCGHIK' and len(hats.get(k, [])) != d: bad += 1; print('FAIL hat missing in', k)
seam = np.abs(first - last).mean(); print('loop seam %.3f (v2 0.426)' % seam); bad += seam > .45
print('PASS' if not bad else 'FAIL'); sys.exit(bool(bad))
