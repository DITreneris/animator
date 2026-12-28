"""The 0:00 frame v6 in the room: Tomas's generated picture 2 (Don stuck, the frame, the bar, the chair) keyed off the green, our room, words, vest logo and shadow.   python3 ny_scene_v6.py <out.png>"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); OUT = sys.argv[1]; sys.argv = ["x", "A", "/dev/null"]
import ny_still_v6 as V, cairo, cv2, numpy as np
S = V.S
a = cv2.imread(os.path.join(HERE, "stuck_gemini", "stuck_2.jpg")); print(a.shape); a = cv2.resize(a, (1080, 1920), interpolation=cv2.INTER_AREA).astype(np.float32)
g = np.clip(a[..., 1] - np.maximum(a[..., 0], a[..., 2]), 0, 255); w = g[685:735, 685:735].copy(); g[g < 40] = 0; g[685:735, 685:735] = 0
q = 1 - np.clip(g / 200, 0, 1); q = np.clip(cv2.GaussianBlur(q, (0, 0), .8) * 1.5 - .5, 0, 1); a[..., 1] = np.where(q < 1, np.minimum(a[..., 1], np.maximum(a[..., 0], a[..., 2])), a[..., 1])
# the real logo: the same vest from our rig
V.ARMS = (0, 0); V.AV = ["A", "/tmp/_logo.png"]; V.S.GA.lay, keep = (lambda *z, **k: None), V.S.GA.lay; V.frame(True); V.S.GA.lay = keep; r = cv2.imread("/tmp/_logo.png").astype(np.float32); b = np.s_[688:726, 690:726]; A, B = a[b], r[b]
old = cv2.dilate(((A[..., 1] - A[..., 2] > 25) & (A[..., 1] > 70)).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0; A[old] = (74, 42, 30)
k_ = np.clip((B[..., 1] - np.maximum(B[..., 0], B[..., 2]) - 4) / 60, 0, 1)[..., None]; a[b] = A * (1 - k_) + np.float32([117, 182, 43]) * k_
for x0, x1 in ((702, 723), (864, 888)):                                   # the skin folds at his temples read as "odd swirls": out
    z = a[478:568, x0:x1]; z[cv2.dilate((z.max(axis=2) < 215).astype(np.uint8), np.ones((3, 3), np.uint8)) > 0] = np.median(a[470:476, 740:850].reshape(-1, 3), axis=0)
base = S.room(V.CAM); c = cairo.Context(base); c.scale(2, 2)
S.text(c, "2027 LOADING", (V.X0 + V.X1) / 2, 156, 50, (.122, .165, .267), track_=.015, word=.10); S.soft(c, 398, 795, 46, .24)
o = np.ascontiguousarray(np.dstack([a * q[..., None], 255 * q]).clip(0, 255).astype(np.uint8)); t = cairo.ImageSurface.create_for_data(o, cairo.FORMAT_ARGB32, 1080, 1920); c.save(); c.identity_matrix(); c.set_source_surface(t, 0, 0); c.paint(); c.restore()
S.text(c, "99.9%", 160, V.TY + V.TH / 2 + 28, 80, S.INK, (1, .97, .88), 11, track_=.01)
S.shake(c, 288, 762, -1, 1.15); S.shake(c, 446, 772, 1, 1.15)
base.flush(); cv2.imwrite(OUT, S.arr(base)[..., :3])
