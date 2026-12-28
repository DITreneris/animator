"""Father with his cup on flat green, the start picture for Tomas's generator (28 Dec 15:30): he will walk in from the right and spill to the left.
  python3 dad_cup_start.py <out.png>"""
import sys, cairo, numpy as np, cv2; OUT = sys.argv[1]; sys.argv = ["x", "/tmp/sp/f1"]
import dad_cup as D; from dad_cup import V, M; import kit
W, H, G = 1080, 1920, (0, 177, 64); SS = 2; Z = 5.9
def draw(bg):
    f = cairo.ImageSurface(cairo.FORMAT_ARGB32, W * SS, H * SS); c = cairo.Context(f); c.scale(SS, SS)
    if bg: c.set_source_rgb(*(v / 255 for v in bg)); c.paint()
    c.translate(720, 1650); c.scale(Z, Z); D.cup_dad(0, 0, .60, "hold", look=(-.9, .1))(M.P.kit.Ctx(c, 0)); f.flush(); return np.ndarray((H * SS, W * SS, 4), np.uint8, f.get_data()).copy()
a = draw(None).astype(np.float32); al = a[..., 3]; al[al < 150] = 0          # the rig's soft drop shadow goes: the green stays one flat colour
al = np.where(al >= 250, 255, al); a = a[..., :3] / np.maximum(a[..., 3:], 1) * 255; k = al[..., None] / 255
im = a * k + np.array(G[::-1], np.float32) * (1 - k); cv2.imwrite(OUT, cv2.resize(im.clip(0, 255).astype(np.uint8), (W, H), interpolation=cv2.INTER_AREA))
