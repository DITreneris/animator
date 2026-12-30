"""One stroke in the scene (test A, 29 Dec 10:20): the clip's own arm, the tip laid back outside the clip, the red goes black only where the brush has been."""
import wom_04_board_v2 as Q, wom_04_vale_clip as C, cv2, numpy as np, os
V, K, E = Q.V, Q.K, Q.E; Z = 1.42; X0, Y0 = 268 - 735 * Z, 250 - 1010 * Z; S = 1.2; OX, OY = 216 - C.PAD * S, -60
room = K.R.load(("podcast", 1)); bg = room.copy(); bg[:E] = cv2.resize(room[790:1110, 240:850], (1920 * 610 // 320, 1920), interpolation=cv2.INTER_CUBIC)[:E, :1080]; x1, y0, y1 = 905, 176, 1310; cv2.rectangle(bg, (-40, y0 - 34), (x1 + 34, y1 + 34), Q.INK, -1); cv2.rectangle(bg, (-40, y0 - 22), (x1 + 22, y1 + 22), (44, 36, 40), -1)
P, e0, u0, d, off = C.brush(10); m = (P[..., 3] > 128) & (off < 24) & (d > 150); tp = e0 + u0 * d[m].max(); os.makedirs("/tmp/v54/o", exist_ok=True); front = 1245.; v = None; N = list(range(4, 41))
for i, n in enumerate(N):
    o, err, v = C.whole(n, 10, v) if 12 <= n <= 28 or 34 <= n else (C.cut(n), 0, None)
    if 12 <= n <= 22: c, s = np.cos(v[2]), np.sin(v[2]); t = np.array([[c, -s], [s, c]]) @ (tp - e0) + v[:2]; front = max(front, (t[1] * S + OY - Y0) / Z)
    pic = Q.strokes(Q.ST[0], V.RED, front) if n >= 12 else Q.ST[0]; f = bg.copy(); w = cv2.warpAffine(pic, np.float32([[Z, 0, X0], [0, Z, Y0]]), (1080, 1920), flags=cv2.INTER_CUBIC); f[y0:y1, :x1] = w[y0:y1, :x1]
    g = o.astype(np.float32); g[..., :3] *= g[..., 3:] / 255.; g = cv2.warpAffine(g, np.float32([[S, 0, OX], [0, S, OY]]), (1080, 1920), flags=cv2.INTER_CUBIC).clip(0, 255); q = g[..., 3:] / 255.; f = np.uint8((f * (1 - q) + g[..., :3]).clip(0, 255)); f[E:] = room[E:]; cv2.imwrite("/tmp/v54/o/%04d.png" % i, f)
