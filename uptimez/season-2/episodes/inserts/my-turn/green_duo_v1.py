"""*My Turn*, order 63: Don and Ruby side by side on green, for the clip where they sway to his chorus and laugh at the three watching. 1920x1080.   python3 green_duo_v1.py <out.png>
Don: Tomas's own stage picture (rapper_v1/don_Aplus_green.png); Ruby: ruby_talk "who" 130, whole."""
import sys, cv2, numpy as np
from ending_v2 import CANON, size, put, vale_taps, ruby_talk
W, H, Z = 1920, 1080, 1.5
im = np.zeros((int(H * Z), int(W * Z), 3), np.uint8); im[:] = (0, 200, 0)


def cut(q): q = q.copy(); q[..., 3] = cv2.erode(q[..., 3], np.ones((3, 3), np.uint8)); y, x = np.where(q[..., 3] > 40); return q[y.min():y.max() + 1, x.min():x.max() + 1]


a = cv2.imread(CANON + "/../the-blueprint/rough_work/pic_hands/don_gemini/rapper_v1/don_Aplus_green.png"); d = cut(vale_taps.key(a)); u = cut(ruby_talk.frame("who", 130)); print(d.shape, u.shape)
put(im, size(d, int(1290 * Z)), int(165 * Z), int(40 * Z)); put(im, size(u, int(1200 * Z)), int(1085 * Z), int(80 * Z))
cv2.imwrite(sys.argv[1], cv2.resize(im, (W, H), interpolation=cv2.INTER_AREA))
