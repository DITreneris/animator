"""New Year 2027 "Stuck at 99.9%": covers A/B/C, 1080x1920, drawn by the film's own renderer (ny_film_v15.frame) through a closer camera, the wall's own title off, one gold headline in the film's title type (rules-covers 0, 1.1, 1.5, 1.6, 1.9).   python3 cover_ny2027_v1.py <out dir>"""
import sys, os; OUT = sys.argv[1]; sys.argv = ["x", "/tmp/x", "1080"]
import numpy as np, cv2, cairo, ny_film_v15 as f; kit = f.kit
S, V = f.S, f.V; KA0, KB0, Z0 = f.KA, f.KB, f.CAM[2]; R0 = (f.CAM[0], f.CAM[1] + (f.SKIRT - (.9 * (f.SKIRT - KA0[1]) + KB0[1])) / Z0)
def camera(sk, ka, kb=(0., 0.)):
    """the film's scene through a cover camera: film unit u goes to sk * (u - ka) + kb; the room follows at the same scale"""
    f.SK, f.KA, f.KB, f.ZM = sk, ka, kb, 0.; zr = sk / .9 * Z0; C = (270., 480.)
    cam = tuple((C[i] - sk * (KA0[i] - ka[i]) - kb[i] - (sk / .9) * (C[i] - KB0[i] - Z0 * R0[i])) / zr for i in (0, 1)) + (zr,)
    b = S.room(cam); q = cairo.Context(b); q.scale(2, 2); q.translate(*kb); q.scale(sk, sk); q.translate(-ka[0], -ka[1]); S.soft(q, f.CHX - 100, f.CHF + 22, 96, .15); S.chair(kit.Ctx(q, 0), f.CHX, f.CHF, V.s, 'neutral', -1.50); b.flush(); f.BASE = S.arr(b).copy()
def still(t, sk, ka, num=1., legs=None, pam=(0., 0.)):
    """num: the number on the bar that much bigger; legs: his two legs' swing at the hips (his drawing itself is not touched); pam: her place moved by (dx, dy) units, her size as in the film"""
    camera(sk, ka); st, wd, dr, pa, pf = S.text, f.word, f.DL.Don.draw, f.pam_at, f.PF
    S.text = lambda c, s, *a, **k: None if s == "2027 LOADING" else st(c, s, *a, **k)
    def word(c, s, x, y, size, *a, **k):
        if s == "HAPPY NEW YEAR": return
        if s.endswith("%") and num != 1: y += (num - 1) * size * .345; size *= num
        wd(c, s, x, y, size, *a, **k)
    f.word = word
    if legs: f.DL.Don.draw = lambda s_, M, dl, dr_, *a, **k: dr(s_, M, legs[0], legs[1], *a, **k)
    if pam != (0., 0.): f.pam_at = lambda t_: dict(pa(t_), px=pa(t_)["px"] + pam[0]); f.PF = pf + pam[1]
    try: return np.ascontiguousarray(f.frame(round(t * f.FPS)))
    finally: S.text, f.word, f.DL.Don.draw, f.pam_at, f.PF = st, wd, dr, pa, pf
def headline(a, text, y=184, size=74):
    img = np.dstack([a, np.full(a.shape[:2], 255, np.uint8)]).copy(); s = cairo.ImageSurface.create_for_data(img, cairo.FORMAT_RGB24, 1080, 1920); c = cairo.Context(s); c.scale(2, 2)
    f.F1.word(c, text, 270, y, size, S.GOLD, 1., S.INK, 15, track_=.02, word=.2); s.flush(); return img[..., :3].copy()
COVERS = (("A", 2.93, 1.20, (88., -26.), "ALMOST 2027."), ("B", 5.30, 1.25, (86., -18.), "HAPPY NEW YEAR?"), ("C", 6.53, 1.25, (86., -18.), "NOT YET."),
          ("A2", 3.02, 1.18, (80., -30.), "ALMOST 2027.", dict(num=1.15, legs=(-34., 50.), pam=(-112., 34.)), .92))                    # after the outside review of 13:16 (Tomas: "daryk"): headline -8 %, number +15 %, legs kicking, Pam lower left; Don's drawing as it is   # the whole number stays in the picture: that sets how close the camera can come
if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True); tiles = []
    for name, t, sk, ka, text, *o in COVERS:
        a = headline(still(t, sk, ka, **(o[0] if o else {})), text, size=(74 if len(text) < 13 else 58) * (o[1] if o else 1.)); cv2.imwrite(os.path.join(OUT, "new_year_2027_cover_%s.png" % name), a)
        g = a.copy(); cv2.rectangle(g, (0, 240), (1079, 1680), (0, 0, 255), 3); cv2.rectangle(g, (930, 900), (1079, 1670), (0, 0, 255), 2)
        col = np.full((640, 500, 3), 255, np.uint8); col[:640, :360] = cv2.resize(g, (360, 640), interpolation=cv2.INTER_AREA); col[20:233, 370:490] = cv2.resize(a, (120, 213), interpolation=cv2.INTER_AREA); col[260:420, 370:490] = cv2.resize(a[240:1680], (120, 160), interpolation=cv2.INTER_AREA); cv2.putText(col, name, (372, 470), 0, 1.4, (0, 0, 0), 3); tiles.append(col)
    cv2.imwrite(os.path.join(OUT, "new_year_2027_covers_check.png"), np.hstack(tiles[:3])); cv2.imwrite(os.path.join(OUT, "new_year_2027_cover_A2_check.png"), np.hstack([tiles[0], tiles[3]]))
