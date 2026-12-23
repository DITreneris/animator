"""Ruby on the phone, speaking (v2): the painted R17 faces of wom_00_ruby_v1.py keep brows and eyes; the mouths are E02's (iwry_mouths, the method of e02_lips.say), in her
painted lips' own red, whole, with no cut edge.    python3 wom_00_ruby_v2.py   (after v1) -> board/ruby/{base,onair}_{C,A,E,O,M,U,F}.png"""
import os, sys, math
H = os.path.dirname(os.path.abspath(__file__)); UZ = os.path.abspath(os.path.join(H, "..", "..", "..", "..")); sys.path.insert(0, os.path.join(UZ, "src")); os.chdir(os.path.join(UZ, "src"))
import cv2, cairo, numpy as np, kit, iwry_mouths as IM
O = os.path.join(H, "board", "ruby"); X, Y = 475, 562
b = cv2.imread(os.path.join(O, "base_X.png")); q = b[540:590, 425:525].reshape(-1, 3).astype(int); q = q[(q[:, 2] - q[:, 1]) > 110]; RED = tuple(np.median(q, 0)[::-1] / 255); print("lips", [round(v, 2) for v in RED])


def say(im, code, w, h, z, tall, dy=0, wide=1., red=RED):
    sk = tuple(np.median(im[470:500, 380:420].reshape(-1, 3), 0)[::-1] / 255); s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920); c = cairo.Context(s); k = kit.Ctx(c, 0); t = np.linspace(0, 2 * math.pi, 80)
    for i, (u, v) in enumerate(zip(np.sign(np.cos(t)) * abs(np.cos(t)) ** .55, np.sign(np.sin(t)) * abs(np.sin(t)) ** .55)): (c.line_to if i else c.move_to)(X + u * w / 2, Y + v * h / 2)
    c.close_path(); c.set_source_rgb(*sk); c.fill(); c.translate(X, Y + dy); c.scale(z * wide, z * tall); IM.mouth(k, 0, 0, code, sk, lip_col=red, inner=(.40, .07, .08), erase=(1, 1), seed=11); s.flush()
    a = np.ndarray((1920, 1080, 4), np.uint8, s.get_data()).astype(np.float32); al = a[..., 3:] / 255; return (im * (1 - al) + a[..., :3]).astype(np.uint8)


for face in ("base", "onair"):
    src = cv2.imread(os.path.join(O, face + "_X.png")); lo = cv2.imread(os.path.join(O, "base_X.png")); src[500:] = lo[500:]                      # her on-air eyes and brows over the plain lower face
    for v in "CAEOUFM":
        cv2.imwrite(os.path.join(O, "%s_%s.png" % (face, v)), say(src, v, 140, 92, 4.6, .72 if v in "AO" else .9, *((0, 1.35, (.64, .14, .28)) if face == "onair" else (0, 1., RED))))
cv2.imwrite("/tmp/r.png", np.vstack([np.hstack([cv2.imread(os.path.join(O, "%s_%s.png" % (f, v)))[380:680, 260:700] for v in "XCAEOUFM"]) for f in ("base", "onair")]))
