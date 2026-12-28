"""Work frame E: Don HANGS by his stuck head. His head, arms and vest from Tomas's picture 2 (cleaned in ny_scene_v6), the legs free from our rig, no chair; flat green.  python3 ny_work_hang.py <green.png> <scene.png>"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); G_, SC = sys.argv[1:3]; sys.argv = ["x", "/tmp/_s.png"]
import ny_scene_v6 as N, cairo, cv2, numpy as np
V, S, a, q = N.V, N.S, N.a, N.q
keep = V.S.chair; V.S.chair = lambda *z, **k: None; V.ARMS = (0, 0); lay, V.S.GA.lay = V.S.GA.lay, lambda *z, **k: None; V.AV = ["A", "/tmp/_l.png"]; V.frame(True); V.S.GA.lay = lay; V.S.chair = keep
r = cv2.imread("/tmp/_l.png").astype(np.float32); Y, X = np.mgrid[0:1920, 0:1080].astype(np.float32); up = np.clip(1030 + (X - 630) * .1 - Y, 0, 1)[..., None]      # above the hem: his picture
grn = np.float32([0, 255, 0]); top = a * q[..., None] + grn * (1 - q[..., None]); w = top * up + r * (1 - up); w = w.clip(0, 255).astype(np.uint8)
m = (w[..., 0] < 60) & (w[..., 2] < 60) & (w[..., 1] > 120); w[m] = (0, 255, 0); cv2.imwrite(G_, w)
base = S.room(V.CAM); c = cairo.Context(base); c.scale(2, 2); import kit; k = kit.Ctx(c, 0)
S.text(c, "2027 LOADING", (V.X0 + V.X1) / 2, 156, 50, (.122, .165, .267), track_=.015, word=.10)
S.soft(c, 390, 806, 104, .17); S.chair(k, 492, 782, V.s, "neutral", -1.50)
g = np.clip(w[..., 1].astype(np.float32) - np.maximum(w[..., 0], w[..., 2]), 0, 255); g[g < 40] = 0; g[685:735, 685:735] = 0; al = 1 - np.clip(g / 200, 0, 1); f = w.astype(np.float32); f[..., 1] = np.where(al < 1, np.minimum(f[..., 1], np.maximum(f[..., 0], f[..., 2])), f[..., 1])
o = np.ascontiguousarray(np.dstack([f * al[..., None], 255 * al]).clip(0, 255).astype(np.uint8)); t = cairo.ImageSurface.create_for_data(o, cairo.FORMAT_ARGB32, 1080, 1920); c.save(); c.identity_matrix(); c.set_source_surface(t, 0, 0); c.paint(); c.restore()
S.text(c, "99.9%", 160, V.TY + V.TH / 2 + 28, 80, S.INK, (1, .97, .88), 11, track_=.01); base.flush(); cv2.imwrite(SC, S.arr(base)[..., :3])
