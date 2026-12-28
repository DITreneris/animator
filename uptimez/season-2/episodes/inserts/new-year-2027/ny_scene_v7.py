"""The 0:00 frame v7: Tomas's Kick_0N (Don hangs by his stuck head, legs kick) keyed off the green into our room, fallen Dad chair, words, shadow.   python3 ny_scene_v7.py <1-6> <out.png>"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); N_, OUT = sys.argv[1:3]; sys.argv = ["x", "A", "/dev/null"]
import ny_still_v6 as V, cairo, cv2, numpy as np, kit
S = V.S; CH = 84                                                               # the fallen chair lower on the floor: his legs hang clear of it when he is out
def don(n):
    a = cv2.imread(os.path.join(HERE, "kick_gemini", f"Kick_0{n}.png")); a = cv2.resize(a, (1080, 1920), interpolation=cv2.INTER_CUBIC)
    p = lambda *z: np.int32([[(640 + x / 4) * 16, (340 + y / 4) * 16] for x, y in z])                       # the bar now touches his temple: the dark gap between them out, stray dots out
    cv2.fillPoly(a, [p((206, 640), (240, 640), (240, 984), (170, 996), (146, 1030), (132, 1030), (134, 985), (168, 850), (200, 690))], (35, 189, 251), cv2.LINE_AA, 4)
    cv2.polylines(a, [p((228, 560), (229, 760), (229, 984), (185, 998), (160, 1020), (148, 1050), (146, 1080))], False, (24, 28, 42), 7, cv2.LINE_AA, 4)
    cv2.line(a, tuple(p((254, 560))[0].tolist()), tuple(p((254, 960))[0].tolist()), (168, 197, 246), 4, cv2.LINE_AA, 4); a = a.astype(np.float32)
    g = np.clip(a[..., 1] - np.maximum(a[..., 0], a[..., 2]), 0, 255); g[g < 40] = 0; g[685:735, 685:735] = 0
    q = 1 - np.clip(g / 200, 0, 1); q = np.clip(cv2.GaussianBlur(q, (0, 0), .8) * 1.5 - .5, 0, 1); lg = np.s_[685:735, 685:735]; k = a[lg].copy()
    a[..., 1] = np.where(q < 1, np.minimum(a[..., 1], np.maximum(a[..., 0], a[..., 2])), a[..., 1]); a[lg] = k
    return np.ascontiguousarray(np.dstack([a * q[..., None], 255 * q]).clip(0, 255).astype(np.uint8))
def scene(n):
    base = S.room(V.CAM); c = cairo.Context(base); c.scale(2, 2); k = kit.Ctx(c, 0)
    S.text(c, "2027 LOADING", (V.X0 + V.X1) / 2, 147, 45, (.122, .165, .267), track_=.015, word=.10)
    S.soft(c, 390, 806 + CH, 104, .17); S.chair(k, 492, 782 + CH, V.s, "neutral", -1.50)
    o = don(n); t = cairo.ImageSurface.create_for_data(o, cairo.FORMAT_ARGB32, 1080, 1920); c.save(); c.identity_matrix(); c.set_source_surface(t, 0, 0); c.paint(); c.restore()
    for x, y, u, v in ((362, 206, 372, 192), (372, 210, 386, 199), (438, 196, 432, 183)): c.new_path(); c.move_to(x, y); c.line_to(u, v); c.set_line_cap(1); c.set_line_width(4); c.set_source_rgb(1, .97, .88); c.stroke()   # squeeze ticks
    S.text(c, "99.9%", 139, V.TY + V.TH / 2 + 25, 71, S.INK, (1, .97, .88), 11, track_=.01)
    base.flush(); return S.arr(base)[..., :3].copy()
if __name__ == "__main__": cv2.imwrite(OUT, scene(N_))
