"""The first frame for the second clip, 16:9 on green: the same two men (Tomas's picture, mirrored) carry Ruby out to the left.   python3 start_ruby.py <his picture> <out.png>"""
import sys, os; SRC, O = map(os.path.abspath, sys.argv[1:3]); sys.argv = ["x", "/tmp/mom-leaving"]
from board import *
a = cv2.imread(SRC); h, w = a.shape[:2]; f = a.astype(np.float32); d = cv2.GaussianBlur(f[..., 1] - np.maximum(f[..., 0], f[..., 2]), (0, 0), .8); al = np.clip((150 - d) / 100, 0, 1); f[..., 1] = np.where(d > 8, np.minimum(f[..., 1], np.maximum(f[..., 0], f[..., 2])), f[..., 1])
def part(poly): m = np.zeros((h, w), np.uint8); cv2.fillPoly(m, [np.int32(poly)], 255, cv2.LINE_AA); k = al * (m / 255.); return np.dstack([f * k[..., None], k * 255]).clip(0, 255).astype(np.uint8)
HA = [(860, 543), (848, 549), (849, 553), (836, 551), (822, 562), (806, 565), (797, 574), (797, 580), (785, 583), (771, 580), (767, 588), (772, 600), (800, 614), (840, 612), (866, 598), (880, 610), (900, 600), (900, 540)]
MA = [(830, 60), (830, 262), (853, 277), (872, 291), (886, 318), (886, 338), (871, 400), (879, 416), (878, 432), (868, 507), (860, 543), (848, 549), (849, 620), (820, 941), (1200, 941), (1200, 60)]
HB = [(440, 535), (476, 546), (476, 560), (483, 573), (491, 580), (503, 588), (528, 581), (541, 577), (548, 585), (543, 596), (527, 604), (490, 613), (462, 606), (446, 600), (425, 600)]
MB = [(60, 60), (462, 60), (462, 280), (430, 300), (466, 500), (466, 610), (470, 941), (60, 941)]
fl = lambda l, dx=0: cv2.warpAffine(np.ascontiguousarray(l[:, ::-1]), np.float32([[1, 0, dx], [0, 1, 0]]), (w, h)); A_, A2, B_, B2 = part(MA), part(HA), part(MB), part(HB)
ln = np.zeros((h, w, 4), np.uint8); cv2.polylines(ln, [np.int32([(474, 547), (478, 562), (485, 573), (494, 581)])], False, (22, 18, 34, 255), 6, cv2.LINE_AA); B2 = stack(B2, ln)
SHB = -80; s, rot, px, py = .615, -5.5, 300, 1735                                            # the armchair and Ruby: scale, tilt, the plate's point that lands on (X, Y)
X, Y = 930, 583; M = cv2.getRotationMatrix2D((px, py), rot, s); M[:, 2] += (X - px, Y - py); seat = cv2.warpAffine(stack(CL, fig(6, "ruby")), M, (w, h), flags=cv2.INTER_AREA)
im = np.full((h, w, 3), (0, 255, 0), np.uint8)
for l in (fl(A_), fl(B_, SHB), seat, fl(A2), fl(B2, SHB)): im = over(im, l)
k = .945 * 1920 / w; im = cv2.warpAffine(im, np.float32([[k, 0, 190], [0, k, 1052 - 912 * k]]), (1920, 1080), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 255, 0)); cv2.imwrite(O, im)
