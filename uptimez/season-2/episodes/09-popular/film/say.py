"""every line's bubble on its still: say(picture, text, tip, x of the middle, y0, size, widest) in 540 space; boxes stay clear of the dead zones (y 120-720; x < 470 from y 380)"""
import where as WH
import sys; sys.path.insert(0, WH.E); sys.argv = ["x"]
import key as Q, cv2, cairo, numpy as np
H, W, E = 1920, 1080, WH.E
def say(o, text, tip, cx, y0, size=38, w=300):
    P = Q.speech; P.series_look(); P.SIZE[0] = size; z = np.zeros((H, W, 4), np.uint8); x = cairo.Context(cairo.ImageSurface.create_for_data(z, cairo.FORMAT_ARGB32, W, H)); x.scale(2, 2); k = P.Ctx(x, 0); r, s, f, bw, bh = P._metrics(k, text, False, w); b = (cx - bw / 2, y0, cx + bw / 2, y0 + bh)
    ok = b[0] >= 12 and b[1] >= 120 and b[3] <= 720 and b[2] <= (528 if b[3] < 380 else 470); print(text, [round(v) for v in b], "OK" if ok else "FAIL"); P._paint(k, b, tip, r, s, f); a = z[..., 3:] / 255.; return np.uint8(np.clip(o * (1 - a) + z[..., :3], 0, 255))
LINES = {"1c": ("Goodnight, superstar.", (536, 176), 290, 126, 34, 400), "2a": ("Son. We need to talk.", (246, 300), 130, 395, 34, 190), "2b": ("Get rid of him.", (270, 592), 250, 625, 40, 320), "7a": ("Who did this?", (470, 318), 448, 128, 30, 120), "7a2": ("A fan.", (172, 418), 172, 440, 36, 200)}
if __name__ == "__main__":
    import stills6 as T, lines2 as L, don_curl as C
    o = {"1c": C.close(), "2a": L.s2a(), "2b": T.s2b(), "7a": T.s7a(), "7a2": T.s7a(), "2c": L.s2c(), "10g": L.s10g(), "3b": T.s3b(u=.0), "3b2": T.s3b(u=.55)}
    for n, v in LINES.items(): o[n] = say(o[n], *v)
    for n, i in o.items(): cv2.imwrite(E + "st/%s%s.png" % (n, "_say" if n in LINES else ""), i)
    t = [cv2.resize(i, (486, 864), interpolation=cv2.INTER_AREA) for i in o.values()] + [np.full((864, 486, 3), 255, np.uint8)]; cv2.imwrite("/tmp/a.jpg", np.vstack([np.hstack(t[:5]), np.hstack(t[5:])]))
