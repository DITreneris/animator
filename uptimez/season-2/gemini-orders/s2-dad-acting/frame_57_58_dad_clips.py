"""Start frames of clips 57 (two orders by hand) and 58 (coffee): Dad to the waist, 16:9, 1920x1080, one flat green. Made to be used again: the same size, place and rest pose in both, nothing of the set in the picture.
python3 frame_57_58_dad_clips.py <canon repo>"""
import sys, os, cv2, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + "/../s2-puppets")
import frame_55a_dad_marionettes as F
L = sys.argv[1] + "/the-blueprint/rough_work/pic_hands/father_gemini/library_v1/father_library_"; GREEN = (64, 177, 0); K = 3.0
def face(d):                                                                                                     # his eyes and mouth: both pictures are laid by them
    t = F.G(F.cell(L + "C_personal.png", 0, 0, m=4), K)[180:430, 300:610]; q = cv2.matchTemplate(d, t, cv2.TM_SQDIFF); return cv2.minMaxLoc(q)[2]
for name, sheet, r, c in (("57_dad_orders_start", "B_gestures.png", 1, 1), ("58_dad_coffee_start", "C_personal.png", 0, 0)):
    d, a = F.cut(F.cell(L + sheet, r, c, m=4), K); x, y = face(d); o = np.zeros((1080, 1920, 3), np.uint8); o[:] = GREEN
    e = d.astype(np.float32); edge = cv2.erode(a, np.ones((7, 7))) < .99; e[edge] *= .92; X, Y = 960 - 155 - x, 1080 - int(np.where(a.max(1) > .5)[0].max()); print(name, d.shape, "face", x, y, "at", X, Y, "head top", Y + int(np.where(a.max(1) > .5)[0].min()))
    e = np.uint8(e.clip(0, 255)); e = cv2.addWeighted(e, 1.6, cv2.GaussianBlur(e, (0, 0), 2.2), -.6, 0); F.put(o, e, a, X, Y); cv2.imwrite(H + "/" + name + ".png", o)
